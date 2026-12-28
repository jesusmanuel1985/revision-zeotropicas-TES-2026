#!/usr/bin/env python3
"""Prepara la prueba de estabilidad del cribado general (protocolo v1.3, sección de IA).

Uso, desde la raíz del repositorio:
    python3 -I herramientas/preparar_estabilidad.py

Toma 50 registros al azar (semilla 20261228) de los 4063 del cribado general, sin las respuestas
conocidas inyectadas, y los copia con la misma ficha que recibieron en su lote original.
Crea ~/cribado_aislado_zeotropicas_TES/S01_estabilidad/ con las instrucciones v3 sin cambios,
los mismos permisos y la misma orden de ejecución. Escribe 02_cribado/F3_cribado_general/estabilidad/muestra.csv.
"""
import csv
import random
import re
import shutil
from pathlib import Path

SEMILLA = 20261228
N = 50
REPO = Path.cwd()
SAL = REPO / "02_cribado/F3_cribado_general"
RAIZ = Path.home() / "cribado_aislado_zeotropicas_TES"
DEST = RAIZ / "S01_estabilidad"


def fichas(lote):
    txt = (RAIZ / lote / "registros.md").read_text(encoding="utf-8")
    partes = re.split(r"(?m)^## ", txt)[1:]
    return {p.split("\n", 1)[0].strip(): "## " + p.rstrip("\n") + "\n" for p in partes}


def main():
    if DEST.exists():
        raise SystemExit(f"Ya existe {DEST}; no se sobrescribe.")
    asig = [r for r in csv.DictReader(open(SAL / "asignacion_lotes.csv", encoding="utf-8"))
            if not r["tipo"].startswith("inyectado")]
    asig.sort(key=lambda r: r["id"])
    rnd = random.Random(SEMILLA)
    muestra = rnd.sample(asig, N)
    cache, salida = {}, []
    for r in muestra:
        if r["lote"] not in cache:
            cache[r["lote"]] = fichas(r["lote"])
        salida.append((r, cache[r["lote"]][r["id"]]))
    DEST.mkdir(parents=True)
    (DEST / "registros.md").write_text(
        f"# Fichas del lote S01_estabilidad ({N} registros)\n\n" + "\n".join(f for _, f in salida), encoding="utf-8")
    for n in ("instrucciones.md", "permisos.json", "ejecutar.sh"):
        shutil.copy2(RAIZ / "G01" / n, DEST / n)
    out = SAL / "estabilidad"
    out.mkdir(exist_ok=True)
    with open(out / "muestra.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["posicion", "id", "lote_original", "tipo"])
        for i, (r, _) in enumerate(salida, 1):
            w.writerow([i, r["id"], r["lote"], r["tipo"]])
    print(f"{N} registros en {DEST}")


if __name__ == "__main__":
    main()
