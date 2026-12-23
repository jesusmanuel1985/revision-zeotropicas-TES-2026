#!/usr/bin/env python3
"""Arma el lote R01 (revisiones de SP3) en una carpeta aislada fuera del repositorio.

Uso, desde la raíz del repositorio:
    python3 -I herramientas/preparar_lote_revisiones_SP3.py

Crea:
  ~/cribado_aislado_zeotropicas_TES/R01_revisiones_SP3/
      instrucciones.md   instrucciones efectivas
      registros.md       fichas en orden aleatorio (semilla fija)
      permisos.json      reglas de permisos de la sesión
      ejecutar.sh        orden que abre la sesión aislada
  02_cribado/F3_revisiones_SP3/
      clave_lote_R01.csv          respuestas esperadas (NO va a la carpeta aislada)
      constancia/                 copia de instrucciones, permisos y orden
"""
import csv
import hashlib
import random
import shutil
from pathlib import Path

SEMILLA = 20261223
LOTE = "R01_revisiones_SP3"
REPO = Path.cwd()
UNIF = REPO / "01_busqueda/F2_definitiva/unificado/registros_unificados.csv"
AISLADA = Path.home() / "cribado_aislado_zeotropicas_TES" / LOTE
SALIDA_REPO = REPO / "02_cribado/F3_revisiones_SP3"

# Controles. Las tres revisiones de control de SP3 ya están en el lote.
# Se inyectan dos estudios primarios de control de SP3 (no son revisiones).
CONTROLES_NATURALES = {
    "F2-5303": ("SP3_rev", "ebullicion", "control SP3, revisión de ebullición de mezclas binarias"),
    "F2-5709": ("SP3_rev", "condensacion", "control SP3, revisión de condensación de mezclas zeotrópicas"),
    "F2-5999": ("SP3_rev", "ebullicion", "control SP3, revisión de ebullición en tubos microaletados con mezclas"),
}
INYECTADOS = {
    "F2-7724": ("no_revision", "", "control SP3 primario, correlación de condensación (inyectado)"),
    "F2-5355": ("no_revision", "", "control SP3 primario, condensación R1234yf/R32 (inyectado)"),
}

INSTRUCCIONES = r"""# Cribado de revisiones por título y resumen (lote R01)

Usted clasifica registros bibliográficos para una revisión de alcance sobre mezclas zeotrópicas.
Use solo el contenido de `registros.md`. No use conocimiento externo sobre los artículos, sus autores o su contenido completo.
No lea otros archivos ni busque en internet.

## Tarea

Cada ficha de `registros.md` tiene ID, título, año, tipo de documento, palabras clave y resumen.
Para cada ficha responda las preguntas siguientes en orden.

**Pregunta A. ¿Es una revisión de literatura?**
Es revisión el documento cuyo objetivo declarado es revisar, resumir, comparar o evaluar trabajos publicados por otros (review, state of the art, overview, survey, progress, critical assessment).
También es revisión el que recopila datos o correlaciones publicados por otros y los compara entre sí.
No es revisión el estudio que presenta mediciones, simulaciones o modelos propios, aunque tenga una sección de antecedentes o se llame "overview" de su propio trabajo.
El tipo de documento de la base de datos orienta, pero manda el resumen.
Si no es revisión, la decisión es `no_revision` y se pasa a la ficha siguiente.

**Pregunta B. ¿Su tema declarado es el cruce entre mezclas zeotrópicas y almacenamiento térmico, baterías de Carnot o almacenamiento de energía por bombeo térmico (PTES)?**
Si sí, la decisión es `R-contexto`.

**Pregunta C. ¿La transferencia de calor o la caída de presión en cambio de fase (ebullición, evaporación, condensación) de mezclas es un tema declarado en el título, las palabras clave o el objetivo?**
Si sí, la decisión es `SP3_rev`.
- Una mención de paso no basta. La mezcla debe ser parte del tema, sola o junto con fluidos puros (por ejemplo, "refrigerantes puros y mezclas").
- Cuentan las mezclas zeotrópicas de refrigerantes, de hidrocarburos, criogénicas, binarias de líquidos (por ejemplo, agua y etanol) y el amoníaco con agua en ebullición o condensación.
- No cuentan como mezcla los nanofluidos, las mezclas de refrigerante con aceite cuando el tema es solo el aceite, ni la absorción o desorción en soluciones de ciclos de absorción (por ejemplo, bromuro de litio).
- Una revisión de transferencia de calor monofásica, de propiedades termodinámicas o de desempeño de ciclos, sin cambio de fase de mezclas como tema, no es `SP3_rev`.

**Si ninguna aplica**, la decisión es `E1` (revisión de otro tema).
Si el título y el resumen no están en inglés y no permiten responder, la decisión es `E8`.

**Regla de duda.** Ante duda entre `SP3_rev` y `E1`, elija `SP3_rev` y marque `duda` = `si`.
Ante duda entre revisión y no revisión, elija revisión y siga con B y C, con `duda` = `si`.
Si no hay resumen, decida por el título y marque `duda` = `si`.

## Campos adicionales para `SP3_rev`

- `fenomeno`: uno o más de `ebullicion`, `condensacion`, `caida_presion`, separados por `;`. Use `ebullicion` también para evaporación y flujo bifásico de evaporación. Si el resumen habla de cambio de fase sin precisar, use `general`.
- `periodo_busqueda`: si el resumen declara el período o la fecha de búsqueda de la literatura revisada (por ejemplo, "studies published between 2000 and 2020"), copie esa expresión textual. Si no lo declara, deje el campo vacío. No lo deduzca del año de publicación.

## Salida

Escriba el archivo `decisiones.csv` en esta misma carpeta, en UTF-8, con separador coma, comillas dobles en los campos de texto y esta cabecera exacta:

```
id,decision,fenomeno,periodo_busqueda,cita,duda,nota
```

- `id`: el ID de la ficha.
- `decision`: `SP3_rev`, `R-contexto`, `E1`, `E8` o `no_revision`.
- `fenomeno` y `periodo_busqueda`: solo para `SP3_rev`; vacíos en los demás casos.
- `cita`: fragmento textual, copiado sin cambios del título o del resumen, que justifica la decisión. Máximo 40 palabras.
- `duda`: `si` o `no`.
- `nota`: opcional, una frase breve si hubo duda.

Debe haber exactamente una fila por ficha, en el mismo orden de `registros.md`.
Al terminar, informe el número de filas escritas y el conteo por decisión.
"""

PERMISOS = {
    "permissions": {
        "defaultMode": "dontAsk",
        "allow": ["Read(./registros.md)", "Read(./instrucciones.md)", "Edit(./decisiones.csv)"],
        "deny": [
            "Read(//home/jesus/Nubes/**)",
            "Read(//home/jesus/repos/**)",
            "Read(~/.claude/**)",
            "Read(./permisos.json)",
            "Read(./ejecutar.sh)",
            "Bash",
            "WebFetch",
            "WebSearch",
        ],
    }
}

EJECUTAR = r"""#!/usr/bin/env bash
# Abre una sesión nueva y aislada de Claude Code para el lote R01.
# Ejecutar desde esta carpeta: bash ejecutar.sh
set -euo pipefail
cd "$(dirname "$0")"
test -f registros.md && test -f instrucciones.md
if [ -e decisiones.csv ]; then echo "Ya existe decisiones.csv; muévalo antes de repetir." >&2; exit 1; fi
# Constancia: archivos visibles para la sesión y ausencia de instrucciones que se carguen solas.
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
echo "Listo. Revise decisiones.csv y registro_corrida.json."
"""


def ficha(r):
    kw = "; ".join(x for x in (r["kw_autor"], r["kw_indice"]) if x).strip() or "(sin palabras clave)"
    res = r["resumen"].strip()
    if not res or "no abstract available" in res.lower():
        res = "(sin resumen)"
    return (f"## {r['id']}\n\n**Título.** {r['titulo']}\n\n**Año.** {r['anio']}\n\n"
            f"**Tipo de documento.** {r['tipo_doc']}\n\n**Palabras clave.** {kw}\n\n**Resumen.** {res}\n")


def main():
    regs = list(csv.DictReader(open(UNIF, encoding="utf-8")))
    por_id = {r["id"]: r for r in regs}
    lote = [r for r in regs if "SP3rev" in r["fuentes"]]
    for k in CONTROLES_NATURALES:
        assert k in {r["id"] for r in lote}, k
    for k in INYECTADOS:
        assert k in por_id and "SP3rev" not in por_id[k]["fuentes"], k
        lote.append(por_id[k])
    random.Random(SEMILLA).shuffle(lote)

    if AISLADA.exists():
        raise SystemExit(f"Ya existe {AISLADA}; no se sobrescribe.")
    AISLADA.mkdir(parents=True)
    (AISLADA / "instrucciones.md").write_text(INSTRUCCIONES, encoding="utf-8")
    cab = f"# Fichas del lote R01 ({len(lote)} registros)\n\n"
    (AISLADA / "registros.md").write_text(cab + "\n".join(ficha(r) for r in lote), encoding="utf-8")
    import json
    (AISLADA / "permisos.json").write_text(json.dumps(PERMISOS, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (AISLADA / "ejecutar.sh").write_text(EJECUTAR, encoding="utf-8")
    (AISLADA / "ejecutar.sh").chmod(0o755)

    SALIDA_REPO.mkdir(parents=True, exist_ok=True)
    with open(SALIDA_REPO / "clave_lote_R01.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "tipo", "decision_esperada", "fenomeno_esperado", "razon"])
        for k, (d, fe, ra) in CONTROLES_NATURALES.items():
            w.writerow([k, "natural", d, fe, ra])
        for k, (d, fe, ra) in INYECTADOS.items():
            w.writerow([k, "inyectado", d, fe, ra])
    const = SALIDA_REPO / "constancia"
    const.mkdir(exist_ok=True)
    for n in ("instrucciones.md", "permisos.json", "ejecutar.sh"):
        shutil.copy2(AISLADA / n, const / n)
    with open(const / "orden_lote.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["posicion", "id"])
        for i, r in enumerate(lote, 1):
            w.writerow([i, r["id"]])
    h = hashlib.sha256((AISLADA / "registros.md").read_bytes()).hexdigest()
    print(f"Lote {LOTE}: {len(lote)} fichas ({len(lote) - len(INYECTADOS)} + {len(INYECTADOS)} inyectadas)")
    print(f"Carpeta aislada: {AISLADA}")
    print(f"sha256 registros.md: {h}")


if __name__ == "__main__":
    main()
