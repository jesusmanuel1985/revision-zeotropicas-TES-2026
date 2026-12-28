#!/usr/bin/env python3
"""Prepara la muestra del nivel A de supervisión humana (protocolo v1.3).

Uso, desde la raíz del repositorio:
    python3 -I herramientas/preparar_nivel_A.py

Toma 40 registros de la muestra del segundo modelo en los que Claude y Gemini coincidieron en la
decisión: 20 incluidos y 20 excluidos. Estratificación implícita por subpregunta y base: dentro de
cada decisión se ordena por (subpregunta, base, año, id) y se toma una muestra sistemática con
arranque aleatorio (semilla 20261230). El orden de presentación es aleatorio.

Escribe 02_cribado/F3_nivel_A/clave_nivel_A.csv (con las decisiones de ambos modelos, no se entrega
al investigador) y 02_cribado/F3_nivel_A/orden_nivel_A.csv (solo código de ficha e id).
"""
import csv
import random
from pathlib import Path

SEMILLA = 20261230
N = 20
REPO = Path.cwd()
SM = REPO / "02_cribado/F3_segundo_modelo"
SAL = REPO / "02_cribado/F3_nivel_A"


def main():
    if (SAL / "clave_nivel_A.csv").exists():
        raise SystemExit("Ya existe la muestra del nivel A; no se sobrescribe.")
    clave = list(csv.DictReader(open(SM / "clave_muestra_segundo_modelo.csv", encoding="utf-8")))
    gem = {}
    for f in sorted((SM / "respuestas").glob("M*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            gem[r["id"].strip()] = r
    conc = [dict(c, decision_gemini=gem[c["id"]]["decision"], etiqueta_gemini=gem[c["id"]]["etiqueta"])
            for c in clave if c["id"] in gem and gem[c["id"]]["decision"].strip() == c["decision_claude"]]
    rnd = random.Random(SEMILLA)
    muestra = []
    for dec in ("incluir", "excluir"):
        g = sorted((c for c in conc if c["decision_claude"] == dec),
                   key=lambda c: (c["subpregunta"], c["base"], c["anio"], c["id"]))
        paso = len(g) / N
        ini = rnd.random() * paso
        muestra += [g[int(ini + k * paso)] for k in range(N)]
    rnd.shuffle(muestra)
    SAL.mkdir(parents=True, exist_ok=True)
    campos = ["codigo", "id", "lote_gemini", "base", "anio", "subpregunta", "decision_claude", "etiqueta_claude",
              "decision_gemini", "etiqueta_gemini"]
    with open(SAL / "clave_nivel_A.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        w.writeheader()
        for k, m in enumerate(muestra, 1):
            m["codigo"] = f"A{k:02d}"
            w.writerow(m)
    with open(SAL / "orden_nivel_A.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["codigo", "id"])
        w.writerows([m["codigo"], m["id"]] for m in muestra)
    from collections import Counter
    print(len(conc), "concordantes;", Counter(m["decision_claude"] for m in muestra))
    print("subpregunta", Counter(m["subpregunta"] for m in muestra))
    print("etiqueta", Counter(m["etiqueta_claude"] for m in muestra))
    print("base", Counter(m["base"] for m in muestra))


if __name__ == "__main__":
    main()
