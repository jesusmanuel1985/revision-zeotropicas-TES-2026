#!/usr/bin/env python3
"""Valida la salida del lote R01 y arma la tabla de candidatas al año de corte de SP3.

Uso, desde la raíz del repositorio, después de copiar decisiones.csv y registro_corrida.json
a 02_cribado/F3_revisiones_SP3/salida/:
    python3 -I herramientas/revisar_lote_R01.py
"""
import csv
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

REPO = Path.cwd()
D = REPO / "02_cribado/F3_revisiones_SP3"
UNIF = REPO / "01_busqueda/F2_definitiva/unificado/registros_unificados.csv"
VALIDAS = {"SP3_rev", "R-contexto", "E1", "E8", "no_revision"}
FEN = {"ebullicion", "condensacion", "caida_presion", "general"}


def norm(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def main():
    regs = {r["id"]: r for r in csv.DictReader(open(UNIF, encoding="utf-8"))}
    orden = [r["id"] for r in csv.DictReader(open(D / "constancia/orden_lote.csv", encoding="utf-8"))]
    dec = list(csv.DictReader(open(D / "salida/decisiones.csv", encoding="utf-8")))
    clave = list(csv.DictReader(open(D / "clave_lote_R01.csv", encoding="utf-8")))
    probl = []

    ids = [x["id"] for x in dec]
    if ids != orden:
        falt = set(orden) - set(ids)
        sobr = set(ids) - set(orden)
        probl.append(f"IDs u orden distintos: faltan {sorted(falt)}, sobran {sorted(sobr)}, filas {len(ids)} de {len(orden)}")
    for x in dec:
        if x["decision"] not in VALIDAS:
            probl.append(f"{x['id']}: decisión inválida {x['decision']!r}")
        if x["duda"] not in {"si", "no"}:
            probl.append(f"{x['id']}: duda inválida {x['duda']!r}")
        if x["decision"] == "SP3_rev":
            fs = {f.strip() for f in x["fenomeno"].split(";") if f.strip()}
            if not fs or fs - FEN:
                probl.append(f"{x['id']}: fenómeno inválido {x['fenomeno']!r}")
        elif x["fenomeno"] or x["periodo_busqueda"]:
            probl.append(f"{x['id']}: fenómeno o período fuera de SP3_rev")
        r = regs.get(x["id"])
        if r and norm(x["cita"]) not in norm(r["titulo"] + " " + r["resumen"]):
            probl.append(f"{x['id']}: la cita no aparece textual en título o resumen")

    por = {x["id"]: x for x in dec}
    ctrl = []
    for c in clave:
        x = por.get(c["id"], {})
        ok = x.get("decision") == c["decision_esperada"]
        if ok and c["fenomeno_esperado"]:
            ok = c["fenomeno_esperado"] in x.get("fenomeno", "")
        ctrl.append((c, x, ok))

    try:
        corr = json.load(open(D / "salida/registro_corrida.json", encoding="utf-8"))
    except (OSError, ValueError):
        corr = {}

    sp3 = [x for x in dec if x["decision"] == "SP3_rev" and x["id"] in regs]
    out = ["# Lote R01, revisiones de SP3: validación y candidatas al año de corte", ""]
    out.append(f"Filas: {len(dec)} de {len(orden)}. Conteo por decisión: "
               + ", ".join(f"{k} {v}" for k, v in Counter(x['decision'] for x in dec).most_common()) + ".")
    out.append(f"Dudas: {sum(x['duda'] == 'si' for x in dec)}.")
    if corr:
        out.append(f"Corrida: modelo(s) {', '.join(corr.get('modelUsage', {}).keys()) or 'no informado'}, "
                   f"duración {corr.get('duration_ms', 0) / 60000:.1f} min, costo informado USD {corr.get('total_cost_usd', 'n/d')}.")
    out += ["", "## Problemas de formato", ""]
    out += [f"- {p}" for p in probl] or ["Ninguno."]
    out += ["", "## Controles", "", "| ID | Tipo | Esperado | Obtenido | Resultado |", "|---|---|---|---|---|"]
    for c, x, ok in ctrl:
        out.append(f"| {c['id']} | {c['tipo']} | {c['decision_esperada']} {c['fenomeno_esperado']} | "
                   f"{x.get('decision', '—')} {x.get('fenomeno', '')} | {'acierto' if ok else 'FALLO'} |")
    for fen in ("ebullicion", "condensacion", "caida_presion", "general"):
        sel = sorted((x for x in sp3 if fen in x["fenomeno"]), key=lambda x: regs[x["id"]]["anio"], reverse=True)
        out += ["", f"## SP3_rev con fenómeno {fen} ({len(sel)})", "",
                "| ID | Año | Título | DOI | Período declarado | Duda |", "|---|---|---|---|---|---|"]
        for x in sel:
            r = regs[x["id"]]
            out.append(f"| {x['id']} | {r['anio']} | {r['titulo'].replace('|', '/')} | {r['doi']} | "
                       f"{x['periodo_busqueda']} | {x['duda']} |")
    (D / "validacion_lote_R01.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[:12]))
    print(f"... informe completo en {D / 'validacion_lote_R01.md'}")


if __name__ == "__main__":
    main()
