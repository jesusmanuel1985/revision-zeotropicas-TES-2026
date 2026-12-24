#!/usr/bin/env python3
"""Recoge y valida la salida de los lotes del cribado general.

Uso, desde la raíz del repositorio:
    python3 -I herramientas/revisar_lotes_cribado.py

Copia decisiones.csv, registro_corrida.json y constancia_entorno.txt de cada lote terminado
(~/cribado_aislado_zeotropicas_TES/Gnn/) a 02_cribado/F3_cribado_general/salida/Gnn/ y escribe
validacion_lotes.md con: formato, citas textuales, respuestas conocidas (inyectadas y naturales),
alarma de recalibración (dos o más elegibles fallados en un lote) y conteos.
"""
import csv
import json
import re
import shutil
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path.cwd()
D = REPO / "02_cribado/F3_cribado_general"
RAIZ = Path.home() / "cribado_aislado_zeotropicas_TES"
UNIF = REPO / "01_busqueda/F2_definitiva/unificado/registros_unificados.csv"
CLAVE = REPO / "02_cribado/respuestas_conocidas/clave_respuestas_conocidas.csv"
INC = {"SP1", "SP3", "SP4", "R-contexto"}
EXC = {"E1", "E2", "E4", "E6", "E7", "E8"}
FEN = {"ebullicion", "condensacion", "caida_presion"}


def norm(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def main():
    regs = {r["id"]: r for r in csv.DictReader(open(UNIF, encoding="utf-8"))}
    f2c = json.load(open(D / "f2c_resumenes.json", encoding="utf-8"))
    f2c_csv = list(csv.DictReader(open(REPO / "01_busqueda/F2_definitiva/unificado/complementarios_preprints.csv", encoding="utf-8")))
    for c in f2c_csv:
        x = f2c[c["identificador"] or c["titulo"]]
        regs[c["id"]] = {"titulo": x["titulo"], "resumen": x["resumen"]}
    clave = {c["id"]: c for c in csv.DictReader(open(CLAVE, encoding="utf-8"))}
    asign = defaultdict(list)
    for a in csv.DictReader(open(D / "asignacion_lotes.csv", encoding="utf-8")):
        asign[a["lote"]].append(a)

    out = ["# Validación de los lotes del cribado general", ""]
    resumen = ["| Lote | Filas | Incluir | Excluir | Dudas | Problemas | Conocidas acertadas | Elegibles fallados | Min | USD |",
               "|---|---|---|---|---|---|---|---|---|---|"]
    detalle, alarmas, tot = [], [], Counter()
    for lote in sorted(asign):
        src = RAIZ / lote
        if not (src / "decisiones.csv").exists():
            continue
        dst = D / "salida" / lote
        dst.mkdir(parents=True, exist_ok=True)
        for n in ("decisiones.csv", "registro_corrida.json", "constancia_entorno.txt"):
            if (src / n).exists():
                shutil.copy2(src / n, dst / n)
        dec = list(csv.DictReader(open(dst / "decisiones.csv", encoding="utf-8")))
        orden = [a["id"] for a in asign[lote]]
        probl = []
        if [x["id"] for x in dec] != orden:
            probl.append(f"IDs u orden distintos ({len(dec)} filas de {len(orden)}); faltan {sorted(set(orden) - {x['id'] for x in dec})[:10]}")
        for x in dec:
            d, e = x.get("decision"), x.get("etiqueta")
            if not ((d == "incluir" and e in INC) or (d == "excluir" and e in EXC)):
                probl.append(f"{x['id']}: decisión o etiqueta inválida ({d}, {e})")
            extra = {s for s in (x.get("etiquetas_extra") or "").split(";") if s.strip()}
            if extra - {"SP1", "SP3", "SP4"}:
                probl.append(f"{x['id']}: etiquetas_extra inválidas {x['etiquetas_extra']!r}")
            fs = {s.strip() for s in (x.get("fenomeno") or "").split(";") if s.strip()}
            if e in ("SP3", "E7") and x["id"] in regs and fs - FEN:
                probl.append(f"{x['id']}: fenómeno inválido {x['fenomeno']!r}")
            if x.get("duda") not in ("si", "no") or x.get("fluido_nombrado") not in ("si", "no"):
                probl.append(f"{x['id']}: duda o fluido_nombrado inválidos")
            r = regs.get(x["id"])
            if r and norm(x.get("cita", "")) not in norm(r["titulo"] + " " + (r.get("resumen") or "")):
                probl.append(f"{x['id']}: la cita no aparece textual")
        por = {x["id"]: x for x in dec}
        ok_n, n_con, fall_eleg = 0, 0, []
        for a in asign[lote]:
            c = clave.get(a["id"])
            x = por.get(a["id"])
            if not c or not x:
                continue
            n_con += 1
            ok = x["decision"] == c["decision_esperada"]
            if ok and c["criterio_comparacion"] != "solo_decision":
                ok = x["etiqueta"] == c["etiqueta_esperada"]
            ok_n += ok
            if not ok:
                detalle.append(f"| {lote} | {a['id']} | {a['tipo']} | {c['grupo']} | {c['decision_esperada']} {c['etiqueta_esperada']} | {x['decision']} {x['etiqueta']} | {x.get('cita', '')[:120]} |")
                if c["grupo"] == "elegible":
                    fall_eleg.append(a["id"])
        if len(fall_eleg) >= 2:
            alarmas.append(f"- {lote}: {len(fall_eleg)} elegibles fallados ({', '.join(fall_eleg)}). Recalibrar antes de seguir.")
        try:
            corr = json.load(open(dst / "registro_corrida.json", encoding="utf-8"))
        except (OSError, ValueError):
            corr = {}
        c_dec = Counter(x["decision"] for x in dec)
        tot.update(x["etiqueta"] for x in dec if x["id"] in regs and next((a for a in asign[lote] if a["id"] == x["id"]), {}).get("tipo", "").startswith(("corpus", "complementario", "muestra")))
        resumen.append(f"| {lote} | {len(dec)} | {c_dec['incluir']} | {c_dec['excluir']} | {sum(x.get('duda') == 'si' for x in dec)} | {len(probl)} | "
                       f"{ok_n}/{n_con} | {len(fall_eleg)} | {corr.get('duration_ms', 0) / 60000:.0f} | {corr.get('total_cost_usd', 0):.2f} |")
        if probl:
            out_p = dst / "problemas.txt"
            out_p.write_text("\n".join(probl) + "\n", encoding="utf-8")
    out += resumen
    out += ["", "## Alarmas", ""] + (alarmas or ["Ninguna."])
    out += ["", "## Respuestas conocidas falladas", "", "| Lote | ID | Tipo en el lote | Grupo | Esperado | Obtenido | Cita |", "|---|---|---|---|---|---|---|"] + (detalle or ["| — | | | | | | |"])
    out += ["", "## Conteo por etiqueta (sin inyectados)", ""] + [f"- {k}: {v}" for k, v in tot.most_common()]
    (D / "validacion_lotes.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(resumen))
    print("Alarmas:", alarmas or "ninguna")


if __name__ == "__main__":
    main()
