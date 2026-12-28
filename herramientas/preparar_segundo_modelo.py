#!/usr/bin/env python3
"""Prepara la muestra del segundo modelo (protocolo v1.3): 200 registros en 8 lotes de 25.

Uso, desde la raíz del repositorio:
    python3 -I herramientas/preparar_segundo_modelo.py

Muestra: 100 incluidos y 100 excluidos por Claude en el cribado general (instrucciones v3), sin las
respuestas conocidas inyectadas ni las fichas de la clave. Estratificación implícita por subpregunta,
base y año: dentro de cada decisión se ordena por (subpregunta, base, año, id) y se toma una muestra
sistemática con arranque aleatorio (semilla 20261229). La subpregunta es la etiqueta de Claude en los
incluidos y la cadena de búsqueda de origen en los excluidos.

Cada lote es un solo archivo de texto para pegar en una conversación nueva de Gemini: instrucciones
(las v3 de Claude, adaptadas a la salida en el chat) y 25 fichas idénticas a las que recibió Claude.
La decisión y la cita de Claude no se entregan; quedan en la clave fuera de los lotes.
"""
import csv
import glob
import random
import re
from pathlib import Path

SEMILLA = 20261229
N_LOTE = 25
REPO = Path.cwd()
GEN = REPO / "02_cribado/F3_cribado_general"
UNIF = REPO / "01_busqueda/F2_definitiva/unificado/registros_unificados.csv"
CLAVE = REPO / "02_cribado/respuestas_conocidas/clave_respuestas_conocidas.csv"
SAL = REPO / "02_cribado/F3_segundo_modelo"
RAIZ = Path.home() / "cribado_aislado_zeotropicas_TES"

SALIDA_CHAT = """## Salida

Responda solo con un bloque de código CSV, en este formato, con separador coma, comillas dobles en los campos de texto y esta cabecera exacta:

```
id,decision,etiqueta,etiquetas_extra,fenomeno,fluido_nombrado,cita,duda,nota
```

- `id`: el ID de la ficha.
- `decision`: `incluir` o `excluir`.
- `etiqueta`: con `incluir`, `SP1`, `SP3`, `SP4` o `R-contexto`; con `excluir`, `E1`, `E2`, `E4`, `E6`, `E7` o `E8`.
- `etiquetas_extra`: otras subpreguntas que cumple (`SP1`, `SP3`, `SP4`), separadas por `;`, o vacío.
- `fenomeno`: solo con etiqueta `SP3` o `E7`: `ebullicion`, `condensacion` o `caida_presion`, separados por `;`. Vacío en los demás casos.
- `fluido_nombrado`: `si` si el resumen nombra el o los fluidos de trabajo; `no` si no los nombra o no hay resumen.
- `cita`: fragmento textual, copiado sin cambios del título o del resumen, que justifica la decisión. Máximo 40 palabras.
- `duda`: `si` o `no`.
- `nota`: opcional, una frase breve si hubo duda.

Debe haber exactamente una fila por ficha, en el mismo orden de las fichas, sin repetir ni omitir ninguna.
Después del bloque CSV, informe en una línea el número de filas y el conteo por etiqueta.
"""


def instrucciones_chat():
    t = (GEN / "constancia/instrucciones.md").read_text(encoding="utf-8")
    t = t.replace("Use solo el contenido de `registros.md`.", "Use solo el contenido de las fichas de este mensaje.")
    t = t.replace("No lea otros archivos ni busque en internet.", "No busque en internet, no use otras conversaciones ni memoria guardada.")
    assert "registros.md" not in t.split("## Salida")[0]
    return t.split("## Salida")[0].rstrip() + "\n\n" + SALIDA_CHAT


def fichas_lote(lote):
    txt = (RAIZ / lote / "registros.md").read_text(encoding="utf-8")
    partes = re.split(r"(?m)^## ", txt)[1:]
    return {p.split("\n", 1)[0].strip(): "## " + p.rstrip("\n") + "\n" for p in partes}


def base(fuentes, tipo):
    if tipo == "complementario":
        return "F2C"
    b = sorted({t.split(":")[0] for t in fuentes.split(" | ") if ":" in t})
    return "+".join(b)


def subp_busqueda(fuentes):
    t = sorted({t.split(":")[1] for t in fuentes.split(" | ") if ":" in t})
    return "+".join(t)


def sistematica(pob, n, rnd):
    paso = len(pob) / n
    inicio = rnd.random() * paso
    return [pob[int(inicio + k * paso)] for k in range(n)]


def main():
    if SAL.exists() and any(SAL.glob("lotes/M*.md")):
        raise SystemExit(f"Ya hay lotes en {SAL}; no se sobrescriben.")
    unif = {x["id"]: x for x in csv.DictReader(open(UNIF, encoding="utf-8"))}
    clave = {c["id"] for c in csv.DictReader(open(CLAVE, encoding="utf-8"))}
    tipo = {(r["lote"], r["id"]): r["tipo"] for r in csv.DictReader(open(GEN / "asignacion_lotes.csv", encoding="utf-8"))}
    pob = []
    for f in sorted(glob.glob(str(GEN / "salida/G*/decisiones.csv"))):
        lote = Path(f).parent.name
        for x in csv.DictReader(open(f, encoding="utf-8")):
            t = tipo[(lote, x["id"])]
            if t.startswith("inyectado") or x["id"] in clave:
                continue
            u = unif.get(x["id"], {})
            pob.append({
                "id": x["id"], "lote_claude": lote, "tipo": t,
                "decision_claude": x["decision"], "etiqueta_claude": x["etiqueta"],
                "extra_claude": x["etiquetas_extra"], "duda_claude": x["duda"],
                "base": base(u.get("fuentes", ""), t), "anio": u.get("anio", "") or "s/f",
                "subpregunta": x["etiqueta"] if x["decision"] == "incluir" else subp_busqueda(u.get("fuentes", "")) or "F2C",
            })
    rnd = random.Random(SEMILLA)
    muestra = []
    for dec in ("incluir", "excluir"):
        grupo = sorted((p for p in pob if p["decision_claude"] == dec),
                       key=lambda p: (p["subpregunta"], p["base"], p["anio"], p["id"]))
        muestra += sistematica(grupo, 100, rnd)
    rnd.shuffle(muestra)

    instr = instrucciones_chat()
    cache = {}
    (SAL / "lotes").mkdir(parents=True, exist_ok=True)
    (SAL / "respuestas").mkdir(exist_ok=True)
    for k in range(0, len(muestra), N_LOTE):
        nombre = f"M{k // N_LOTE + 1:02d}"
        lote = muestra[k:k + N_LOTE]
        fichas = []
        for i, p in enumerate(lote, 1):
            if p["lote_claude"] not in cache:
                cache[p["lote_claude"]] = fichas_lote(p["lote_claude"])
            fichas.append(cache[p["lote_claude"]][p["id"]])
            p["lote_gemini"], p["posicion"] = nombre, i
        texto = instr + f"\n# Fichas del lote {nombre} ({len(lote)} registros)\n\n" + "\n".join(fichas)
        (SAL / "lotes" / f"{nombre}.md").write_text(texto, encoding="utf-8")
        (SAL / "respuestas" / f"{nombre}.csv").write_text("", encoding="utf-8")
    campos = ["lote_gemini", "posicion", "id", "lote_claude", "tipo", "base", "anio", "subpregunta",
              "decision_claude", "etiqueta_claude", "extra_claude", "duda_claude"]
    with open(SAL / "clave_muestra_segundo_modelo.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        w.writeheader()
        w.writerows(muestra)
    from collections import Counter
    print(len(muestra), Counter(p["decision_claude"] for p in muestra))
    print("incluidos por etiqueta", Counter(p["etiqueta_claude"] for p in muestra if p["decision_claude"] == "incluir"))
    print("excluidos por código", Counter(p["etiqueta_claude"] for p in muestra if p["decision_claude"] == "excluir"))
    print("base", Counter(p["base"] for p in muestra))
    print("lotes", Counter(p["lote_gemini"] for p in muestra))


if __name__ == "__main__":
    main()
