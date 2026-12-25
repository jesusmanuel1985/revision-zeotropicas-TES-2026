#!/usr/bin/env python3
"""Arma los lotes del cribado general (título y resumen) en carpetas aisladas.

Uso, desde la raíz del repositorio:
    python3 -I herramientas/preparar_lotes_cribado.py

Corpus:
  - registros de SP1, SP4, R-contexto y preprints de OpenAlex de SP1 y SP4;
  - primarios de SP3 (solo SP3) publicados después de 2020 (corte mínimo; el de condensación,
    2021, se aplica en el cribado con E7);
  - menos las revisiones ya decididas en el lote R01 (SP3_rev, E1, R-contexto, E8);
  - más los 9 preprints complementarios (F2C-01 a F2C-09);
  - más la muestra de 100 registros de la diferencia amplia menos estrecha de SP4 (prueba de sensibilidad).
Cada lote recibe 4 respuestas conocidas sin marcar (2 elegibles, 1 frontera, 1 no elegible), en rotación.

Crea ~/cribado_aislado_zeotropicas_TES/Gnn/ (instrucciones.md, registros.md, permisos.json, ejecutar.sh),
~/cribado_aislado_zeotropicas_TES/ejecutar_lotes.sh y, en el repositorio, 02_cribado/F3_cribado_general/.
"""
import csv
import json
import math
import random
import shutil
from pathlib import Path

SEMILLA = 20261224
TAM_LOTE = 200
N_SP4DIF = 100
REPO = Path.cwd()
UNIF = REPO / "01_busqueda/F2_definitiva/unificado/registros_unificados.csv"
R01 = REPO / "02_cribado/F3_revisiones_SP3/salida/decisiones.csv"
CLAVE = REPO / "02_cribado/respuestas_conocidas/clave_respuestas_conocidas.csv"
SAL = REPO / "02_cribado/F3_cribado_general"
F2C = SAL / "f2c_resumenes.json"
RAIZ = Path.home() / "cribado_aislado_zeotropicas_TES"
R01_INY = {"F2-7724", "F2-5355"}  # inyectados en R01, no son revisiones SP3

INSTRUCCIONES = r"""# Cribado por título y resumen

Usted aplica los criterios de elegibilidad de una revisión de alcance sobre mezclas zeotrópicas en almacenamiento térmico, bombas de calor y ciclos Rankine orgánicos (ORC).
Use solo el contenido de `registros.md`. No use conocimiento externo sobre los artículos, sus autores, los fluidos o su contenido completo.
No lea otros archivos ni busque en internet.

## Árbol de decisión

Para cada ficha responda las preguntas en orden y deténgase en la primera que decide.

**0. ¿Es un volumen de actas?** Si la ficha es la portada o el índice de un volumen de actas de congreso (tipo de documento "Conference review", o un título que anuncia las actas y un resumen que lista los artículos), no es un estudio: `excluir`, etiqueta `E1`.

**1. ¿Es una revisión de literatura?** (objetivo declarado de revisar, resumir o evaluar trabajos de otros: review, state of the art, overview, survey, progress)
- Si su tema declarado es el cruce entre mezclas zeotrópicas y almacenamiento térmico, baterías de Carnot o almacenamiento por bombeo térmico (PTES): `incluir`, etiqueta `R-contexto`.
- Si la transferencia de calor o la caída de presión en cambio de fase de mezclas es un tema declarado en su título, palabras clave u objetivo: `incluir`, etiqueta `SP3`. Una mención de paso no basta.
- Si trata otro tema: `excluir`, etiqueta `E1`.
- Si no es revisión, pase a la 2.

**2. ¿Es un estudio primario de transferencia de calor o caída de presión en cambio de fase (ebullición, evaporación, condensación) de mezclas zeotrópicas, con datos medidos o con un modelo de coeficiente?**
Cuentan los estudios cuyo objeto principal es el coeficiente, la caída de presión o el diseño de un intercambiador para mezclas, con mediciones, correlaciones o modelos.
- Ebullición o evaporación publicada en 2021 o después: `incluir`, etiqueta `SP3`.
- Condensación publicada en 2022 o después: `incluir`, etiqueta `SP3`.
- Si es anterior a esos años: `excluir`, etiqueta `E7`. Si estudia ambos fenómenos, basta que uno cumpla su año para incluir.
- La caída de presión sigue el año del fenómeno de cambio de fase que estudia.
- Use el año de la ficha.
- El aceite lubricante no cuenta para decidir si hay mezcla: se juzga solo el refrigerante (vea "Cómo reconocer el fluido y la mezcla").
- La transferencia de calor supercrítica (sin ebullición ni condensación), aunque sea de una mezcla, no es un estudio de este tipo: `excluir`, etiqueta `E4`.
- Si no es un estudio así, pase a la 3.

**3. ¿Al menos un caso usa una mezcla zeotrópica como fluido de trabajo de un ciclo de compresión de vapor o de potencia?**
- `excluir`, etiqueta `E2`, solo si el resumen nombra los fluidos de trabajo y todos son puros, azeotrópicos, pares de absorción de ciclos de absorción sin compresor mecánico, o la mezcla es solo un fluido secundario (por ejemplo, agua con glicol en un circuito de transferencia).
- Si el resumen no nombra el fluido de trabajo, pase a la 4. Es un caso previsto y no cuenta como duda.
- Si hay al menos una mezcla zeotrópica de trabajo, pase a la 4.

**4. ¿El sistema tiene almacenamiento térmico conectado al ciclo con mezcla, en la carga, la descarga o ambas?**
- Si sí: `incluir`, etiqueta `SP1`. Si el almacenamiento es criogénico (LAES): `excluir`, etiqueta `E6`.
- Un estudio solo de materiales o de componentes de almacenamiento (materiales de cambio de fase o PCM, sales, lechos, tanques), sin un ciclo de compresión de vapor o de potencia con fluido de trabajo, no cumple: `excluir`, etiqueta `E4`.
- Si no, pase a la 5.

**5. ¿Es una bomba de calor o un ORC con datos medidos en un banco de ensayo o una instalación?**
- Bomba de calor para calefacción, agua caliente o calor de proceso (incluido secado), u ORC u otro ciclo de potencia, con datos medidos: `incluir`, etiqueta `SP4`.
- Refrigerador, congelador o aire acondicionado sin función de calefacción: `excluir`, etiqueta `E6`, con datos medidos o solo simulado.
- Bomba de calor u ORC solo simulado o teórico, u otro equipo: `excluir`, etiqueta `E4`.

Un registro de otro tema que no nombra fluidos de trabajo de un ciclo termina en `E4`.
Si el título y el resumen no están en inglés y no permiten aplicar el árbol: `excluir`, etiqueta `E8`.

## Cómo reconocer el fluido y la mezcla

- Un compuesto nombrado solo (buteno, n-pentano, R1233zd(E), R245fa) es un fluido puro.
- Dos o más compuestos con barra o con fracciones (R245fa/R123, 0.7/0.3) forman una mezcla.
- La serie ASHRAE R4xx (R407C, R454C) son mezclas zeotrópicas; la serie R5xx son azeotrópicas. Si el estudio informa la composición, prevalece la composición.
- Una mezcla llamada azeotrópica se trata como zeotrópica si al menos una composición estudiada no es la azeotrópica o si se analizan efectos de mezcla.
- Una mezcla llamada casi azeotrópica (near-azeotropic) no se excluye en esta etapa: cuenta como mezcla zeotrópica.
- Un nombre comercial no identificable (BY-5, HG-1) cuenta como posible mezcla: siga el árbol con regla de duda.
- El amoníaco con agua en ciclos de potencia (Kalina, ZeoPTES) es mezcla zeotrópica de trabajo.
- Los híbridos de compresión y resorción cuentan si la mezcla pasa por un compresor mecánico.
- El aceite lubricante no cuenta para decidir si hay mezcla: se juzga solo el refrigerante, en cualquier pregunta del árbol. Un refrigerante puro con aceite (por ejemplo, R134a, R32 o R290 con aceite) es fluido puro: `excluir`, etiqueta `E2`. Una mezcla zeotrópica con aceite (por ejemplo, R407C, R454C o R290/R600a con aceite) sigue el árbol como mezcla zeotrópica.
- Una mezcla de gases que no cambia de fase en el ciclo (por ejemplo, helio con xenón en un ciclo Brayton) no es mezcla zeotrópica: `excluir`, etiqueta `E2`.

## Asignación múltiple

La etiqueta principal es la del primer paso del árbol que incluye.
Si el estudio también cumple otra subpregunta, anótela en `etiquetas_extra`. Por ejemplo, un banco experimental de batería de Carnot con mezcla es `SP1` con `SP4` como extra.

## Regla de duda

Ante duda en título y resumen, incluya y marque `duda` = `si`.
En particular, incluya todo estudio de un ciclo de compresión de vapor o de potencia con almacenamiento térmico cuyo resumen no informa el fluido de trabajo. Esto no se aplica a los estudios solo de materiales o componentes de almacenamiento, como los PCM, que terminan en `E4`.
Si no hay resumen, decida por el título y marque `duda` = `si`.

## Salida

Escriba el archivo `decisiones.csv` en esta misma carpeta, en UTF-8, con separador coma, comillas dobles en los campos de texto y esta cabecera exacta:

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

Debe haber exactamente una fila por ficha, en el mismo orden de `registros.md`.
Escriba el archivo completo de una vez al final o por partes, pero sin repetir ni omitir fichas.
Al terminar, informe el número de filas escritas y el conteo por etiqueta.
"""

PERMISOS = {
    "permissions": {
        "defaultMode": "dontAsk",
        "allow": ["Read(./registros.md)", "Read(./instrucciones.md)", "Edit(./decisiones.csv)"],
        "deny": [
            "Read(//home/jesus/Nubes/**)", "Read(//home/jesus/repos/**)", "Read(~/.claude/**)",
            "Read(./permisos.json)", "Read(./ejecutar.sh)", "Bash", "WebFetch", "WebSearch",
        ],
    }
}

EJECUTAR = r"""#!/usr/bin/env bash
# Abre una sesión nueva y aislada de Claude Code para este lote. Ejecutar: bash ejecutar.sh
set -euo pipefail
cd "$(dirname "$0")"
test -f registros.md && test -f instrucciones.md
if [ -e decisiones.csv ]; then echo "Ya existe decisiones.csv en $(basename "$PWD"); muévalo antes de repetir." >&2; exit 1; fi
{
  echo "fecha_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "claude_code: $(claude --version)"
  echo "--- archivos de la carpeta"; ls -la
  echo "--- sha256"; sha256sum instrucciones.md registros.md permisos.json
  echo "--- CLAUDE.md en la carpeta, sus padres y ~/.claude"
  d="$PWD"; while [ "$d" != "/" ]; do ls "$d"/CLAUDE.md "$d"/CLAUDE.local.md "$d"/.claude/CLAUDE.md 2>/dev/null || true; d="$(dirname "$d")"; done
  ls ~/.claude/CLAUDE.md 2>/dev/null || echo "sin ~/.claude/CLAUDE.md"
} > constancia_entorno.txt 2>&1
CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 claude -p \
  --model claude-opus-5-5 \
  --safe-mode --restricted --strict-mcp-config \
  --settings permisos.json \
  --tools "Read,Write" \
  --permission-mode dontAsk \
  --no-session-persistence \
  --output-format json \
  "Lea instrucciones.md y aplíquelas a todas las fichas de registros.md. Escriba decisiones.csv como se indica." \
  > registro_corrida.json
echo "Listo $(basename "$PWD")."
"""

EJECUTAR_LOTES = r"""#!/usr/bin/env bash
# Corre en orden los lotes Gnn que todavía no tienen decisiones.csv. Cada lote es una sesión nueva.
# Uso: bash ejecutar_lotes.sh [primer_lote] [ultimo_lote]   (por ejemplo: bash ejecutar_lotes.sh G01 G05)
set -uo pipefail
cd "$(dirname "$0")"
desde="${1:-G00}"; hasta="${2:-G99}"
for d in G[0-9][0-9]; do
  [[ "$d" < "$desde" || "$d" > "$hasta" ]] && continue
  [ -e "$d/decisiones.csv" ] && { echo "$d ya tiene decisiones.csv, se salta"; continue; }
  echo "=== $d $(date +%H:%M:%S)"
  if ! bash "$d/ejecutar.sh"; then echo "Falló $d; se detiene." >&2; exit 1; fi
  [ -s "$d/decisiones.csv" ] || { echo "$d terminó sin decisiones.csv; se detiene." >&2; exit 1; }
done
echo "Terminado $(date +%H:%M:%S)"
"""


def tags(x):
    return {t.split(":")[1] for t in x["fuentes"].split(" | ") if ":" in t}


def ficha(x):
    kws, vistos = [], set()
    for k in (x.get("kw_autor", "") + ";" + x.get("kw_indice", "")).split(";"):
        k = k.strip()
        if k and k.lower() not in vistos:
            vistos.add(k.lower())
            kws.append(k)
    res = (x.get("resumen") or "").strip()
    if not res or "no abstract available" in res.lower():
        res = "(sin resumen)"
    return (f"## {x['id']}\n\n**Título.** {x['titulo']}\n\n**Año.** {x['anio']}\n\n"
            f"**Tipo de documento.** {x['tipo_doc']}\n\n**Palabras clave.** {'; '.join(kws) or '(sin palabras clave)'}\n\n"
            f"**Resumen.** {res}\n")


def main():
    regs = list(csv.DictReader(open(UNIF, encoding="utf-8")))
    por = {x["id"]: x for x in regs}
    r01 = {x["id"]: x["decision"] for x in csv.DictReader(open(R01, encoding="utf-8"))}
    clave = list(csv.DictReader(open(CLAVE, encoding="utf-8")))
    ids_clave = {c["id"] for c in clave}

    corpus = []
    pleno = {"SP1", "SP4", "Rctx", "OASP1", "OASP4"}
    for x in regs:
        t, a = tags(x), int(x["anio"] or 0)
        if not (t & pleno or (t & {"SP3", "SP3rev", "OASP3"} and a > 2020)):
            continue
        if x["id"] not in R01_INY and r01.get(x["id"]) in ("SP3_rev", "E1", "R-contexto", "E8"):
            continue
        corpus.append(dict(x, tipo="corpus"))

    # Preprints complementarios
    f2c_csv = list(csv.DictReader(open(REPO / "01_busqueda/F2_definitiva/unificado/complementarios_preprints.csv", encoding="utf-8")))
    f2c = json.load(open(F2C, encoding="utf-8"))
    for c in f2c_csv:
        d = f2c[c["identificador"] or c["titulo"]]
        corpus.append({"id": c["id"], "titulo": d["titulo"], "anio": d["anio"] or "s/f", "tipo_doc": "preprint",
                       "kw_autor": "", "kw_indice": "", "resumen": d["resumen"], "tipo": "complementario"})

    rnd = random.Random(SEMILLA)
    sp4dif = sorted((x for x in regs if tags(x) == {"SP4dif"} and x["id"] not in ids_clave), key=lambda x: x["id"])
    muestra = rnd.sample(sp4dif, N_SP4DIF)
    corpus += [dict(x, tipo="muestra_SP4dif") for x in muestra]

    rnd.shuffle(corpus)
    n_lotes = math.ceil(len(corpus) / TAM_LOTE)
    lotes = [corpus[i::n_lotes] for i in range(n_lotes)]

    grupos = {g: [c for c in clave if c["grupo"].startswith(g)] for g in ("elegible", "frontera", "no_elegible")}
    cupo = {"elegible": 2, "frontera": 1, "no_elegible": 1}
    puntero = {g: 0 for g in grupos}
    asign = []
    if RAIZ.exists() and any(RAIZ.glob("G[0-9][0-9]")):
        raise SystemExit(f"Ya hay lotes G en {RAIZ}; no se sobrescriben.")
    for k, lote in enumerate(lotes, 1):
        nombre = f"G{k:02d}"
        presentes = {x["id"] for x in lote}
        iny = []
        for g, n in cupo.items():
            elegidos, intentos = 0, 0
            while elegidos < n and intentos < len(grupos[g]):
                c = grupos[g][puntero[g] % len(grupos[g])]
                puntero[g] += 1
                intentos += 1
                if c["id"] not in presentes and c["id"] not in {i["id"] for i in iny}:
                    iny.append(dict(por[c["id"]], tipo=f"inyectado_{g}"))
                    elegidos += 1
        for x in iny:
            lote.insert(rnd.randrange(len(lote) + 1), x)
        d = RAIZ / nombre
        d.mkdir(parents=True)
        (d / "instrucciones.md").write_text(INSTRUCCIONES, encoding="utf-8")
        (d / "registros.md").write_text(f"# Fichas del lote {nombre} ({len(lote)} registros)\n\n" + "\n".join(ficha(x) for x in lote), encoding="utf-8")
        (d / "permisos.json").write_text(json.dumps(PERMISOS, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (d / "ejecutar.sh").write_text(EJECUTAR, encoding="utf-8")
        (d / "ejecutar.sh").chmod(0o755)
        for i, x in enumerate(lote, 1):
            asign.append([nombre, i, x["id"], x["tipo"]])
    (RAIZ / "ejecutar_lotes.sh").write_text(EJECUTAR_LOTES, encoding="utf-8")
    (RAIZ / "ejecutar_lotes.sh").chmod(0o755)

    SAL.mkdir(parents=True, exist_ok=True)
    with open(SAL / "asignacion_lotes.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lote", "posicion", "id", "tipo"])
        w.writerows(asign)
    const = SAL / "constancia"
    const.mkdir(exist_ok=True)
    for n in ("instrucciones.md", "permisos.json", "ejecutar.sh"):
        shutil.copy2(RAIZ / "G01" / n, const / n)
    shutil.copy2(RAIZ / "ejecutar_lotes.sh", const / "ejecutar_lotes.sh")
    from collections import Counter
    print(f"Registros a cribar: {len(corpus)} en {n_lotes} lotes;", dict(Counter(x['tipo'] for x in corpus)))
    print("Filas por lote (con inyectados):", dict(Counter(a[0] for a in asign)))


if __name__ == "__main__":
    main()
