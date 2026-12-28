#!/usr/bin/env python3
"""Compara las respuestas de Gemini con las decisiones de Claude en la muestra de 200.

Uso, desde la raíz del repositorio:
    python3 -I herramientas/comparar_segundo_modelo.py

Lee 02_cribado/F3_segundo_modelo/respuestas/Mnn.csv (solo los lotes con contenido) y escribe
comparacion.md (formato, citas, kappa, desacuerdo por estrato) y desacuerdos.csv para adjudicar.
"""
import csv
import io
import math
import re
from collections import Counter
from pathlib import Path

REPO = Path.cwd()
SAL = REPO / "02_cribado/F3_segundo_modelo"
CAMPOS = ["id", "decision", "etiqueta", "etiquetas_extra", "fenomeno", "fluido_nombrado", "cita", "duda", "nota"]
ETIQ = {"incluir": {"SP1", "SP3", "SP4", "R-contexto"}, "excluir": {"E1", "E2", "E4", "E6", "E7", "E8"}}


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def kappa(pares):
    n = len(pares)
    if not n:
        return float("nan")
    po = sum(a == b for a, b in pares) / n
    ca, cb = Counter(a for a, _ in pares), Counter(b for _, b in pares)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n ** 2
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def wilson(k, n, z=1.96):
    if not n:
        return (float("nan"),) * 2
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return c - h, c + h


def main():
    clave = list(csv.DictReader(open(SAL / "clave_muestra_segundo_modelo.csv", encoding="utf-8")))
    por_lote = {}
    for c in clave:
        por_lote.setdefault(c["lote_gemini"], []).append(c)
    problemas, filas, hechos, elididas = [], {}, [], []
    for lote, regs in sorted(por_lote.items()):
        p = SAL / "respuestas" / f"{lote}.csv"
        txt = p.read_text(encoding="utf-8").strip() if p.exists() else ""
        if not txt:
            continue
        txt = re.sub(r"(?m)^```.*$", "", txt).strip()
        hechos.append(lote)
        fichas = (SAL / "lotes" / f"{lote}.md").read_text(encoding="utf-8").split("# Fichas del lote", 1)[1]
        textos = {}
        for parte in re.split(r"(?m)^## ", fichas)[1:]:
            textos[parte.split("\n", 1)[0].strip()] = norm(parte)
        rows = list(csv.DictReader(io.StringIO(txt)))
        if rows and list(rows[0].keys()) != CAMPOS:
            problemas.append((lote, "", f"cabecera distinta: {list(rows[0].keys())}"))
        ids = [r.get("id", "").strip() for r in rows]
        esperados = [r["id"] for r in regs]
        if ids != esperados:
            faltan = [i for i in esperados if i not in ids]
            sobran = [i for i in ids if i not in esperados]
            rep = [i for i, n in Counter(ids).items() if n > 1]
            problemas.append((lote, "", f"ids distintos u otro orden; faltan {faltan}, sobran {sobran}, repetidos {rep}"))
        for r in rows:
            i = r.get("id", "").strip()
            if i not in esperados:
                continue
            d, e = r.get("decision", "").strip(), r.get("etiqueta", "").strip()
            if d not in ETIQ or e not in ETIQ[d]:
                problemas.append((lote, i, f"decisión o etiqueta inválida: {d} {e}"))
            trozos = [t for t in re.split(r"\.\.\.|\u2026", r.get("cita", "")) if norm(t).strip(" .;,")]
            malos = [t for t in trozos if norm(t).strip(" .;,") not in textos.get(i, "")]
            if malos or not trozos:
                problemas.append((lote, i, "cita no textual"))
            elif len(trozos) > 1:
                elididas.append((lote, i))
            filas[i] = r

    out = ["# Comparación de Gemini con Claude en la muestra de 200", ""]
    out.append(f"Lotes con respuesta: {', '.join(hechos) or 'ninguno'} ({len(filas)} registros comparables).")
    out += ["", "## Problemas de formato y citas", ""]
    out += [f"- {l} {i}: {m}" for l, i, m in problemas] or ["Ninguno."]
    if elididas:
        out.append("")
        out.append(f"Citas con fragmentos textuales unidos por puntos suspensivos (válidas, cada fragmento verificado): {len(elididas)} ({', '.join(i for _, i in elididas)}).")
    comp = [c for c in clave if c["id"] in filas]
    dec = [(c["decision_claude"], filas[c["id"]]["decision"].strip()) for c in comp]
    sub = [(c["etiqueta_claude"], filas[c["id"]]["etiqueta"].strip()) for c in comp
           if c["decision_claude"] == "incluir" and filas[c["id"]]["decision"].strip() == "incluir"]
    des = [c for c in comp if c["decision_claude"] != filas[c["id"]]["decision"].strip()]
    out += ["", "## Concordancia", ""]
    if comp:
        k = len(des)
        lo, hi = wilson(k, len(comp))
        out.append(f"- Decisión: {len(comp) - k}/{len(comp)} coinciden; kappa = {kappa(dec):.3f} (umbral 0,80).")
        out.append(f"- Subpregunta, en los incluidos por ambos: {sum(a == b for a, b in sub)}/{len(sub)}; kappa = {kappa(sub):.3f} (umbral 0,60).")
        out.append(f"- Tasa de desacuerdo: {k / len(comp):.1%} (IC 95 % de Wilson {lo:.1%} a {hi:.1%}); interruptor en 25 %.")
        ex = [c for c in comp if c["decision_claude"] == "excluir"]
        kx = sum(1 for c in ex if filas[c["id"]]["decision"].strip() == "incluir")
        lo, hi = wilson(kx, len(ex))
        out.append(f"- Exclusiones de Claude que Gemini incluye: {kx}/{len(ex)} ({kx / max(len(ex), 1):.1%}, IC {lo:.1%} a {hi:.1%}). Es el desacuerdo bruto; la tasa de la auditoría se calcula tras la adjudicación (umbral 3 %, límite superior 5 %).")
        out += ["", "## Desacuerdo por estrato", "", "| Estrato | Valor | Desacuerdos | n |", "|---|---|---|---|"]
        for campo in ("decision_claude", "subpregunta", "base"):
            for v in sorted({c[campo] for c in comp}):
                g = [c for c in comp if c[campo] == v]
                out.append(f"| {campo} | {v} | {sum(1 for c in g if c in des)} | {len(g)} |")
    (SAL / "comparacion.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    with open(SAL / "desacuerdos.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lote_gemini", "id", "decision_claude", "etiqueta_claude", "decision_gemini", "etiqueta_gemini",
                    "cita_gemini", "nota_gemini", "adjudicacion", "razon"])
        for c in des:
            r = filas[c["id"]]
            w.writerow([c["lote_gemini"], c["id"], c["decision_claude"], c["etiqueta_claude"], r["decision"], r["etiqueta"],
                        r["cita"], r.get("nota", ""), "", ""])
    print("\n".join(out))


if __name__ == "__main__":
    main()
