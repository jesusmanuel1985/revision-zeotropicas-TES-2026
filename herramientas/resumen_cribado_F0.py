#!/usr/bin/env python3
"""Genera resumen_cribado_F0.md a partir de cribado_F0.csv.

Uso (desde la raíz del proyecto de revisión):
    python3 -I herramientas/resumen_cribado_F0.py 01_busqueda/F0_exploratoria/cribado 01_busqueda/coleccion_inicial/inventario.csv
"""
import collections
import csv
import os
import sys

csv.field_size_limit(10**9)


def main(carpeta, inventario):
    rows = list(csv.DictReader(open(os.path.join(carpeta, "cribado_F0.csv"))))
    col = {r["doi"].lower(): r["archivo"] for r in csv.DictReader(open(inventario))}
    cat = lambda r: f"I-N{r['nivel']}" if r["decision"] == "incluir" else r["codigo_exclusion"]
    cnt = collections.Counter(cat(r) for r in rows)
    inc = [r for r in rows if r["decision"] == "incluir"]
    ej = collections.Counter(r["ejes"] for r in inc)
    L = ["# Resumen del cribado de la fase 0\n",
         "Criterios: `criterios_cribado_F0.md` (v1.0 fijada antes de cribar; v1.1 tras la verificación). "
         "Decisiones: `cribado_F0.csv`. Verificación: `verificacion_informe.md`.\n",
         "Cribado por título, resumen y palabras clave hecho por Claude (asistente de IA), con verificación humana "
         "a ciegas del 20 % (κ = 0,87 en incluir/excluir).\n",
         "## Flujo\n", "| Paso | n |", "|---|---|",
         "| Registros leídos (6 búsquedas) | 382 |", "| Duplicados eliminados | 157 |",
         f"| Registros únicos cribados | {len(rows)} |"]
    for k, t in [("X1", "Excluidos X1 · no es revisión"), ("X2", "Excluidos X2 · falso positivo o dominio ajeno"),
                 ("X3", "Excluidos X3 · mezclas no centrales"), ("X4", "Excluidos X4 · almacenamiento fuera del eje C")]:
        L.append(f"| {t} | {cnt[k]} |")
    L += [f"| **Incluidos** | **{len(inc)}** |", f"| · Nivel 1 (directo) | {cnt.get('I-N1', 0)} |",
          f"| · Nivel 2 (temático) | {cnt['I-N2']} |", f"| · Nivel 3 (marginal) | {cnt['I-N3']} |\n",
          f"Incluidos por eje: A (mezclas como fluido) {ej['A']} · B (fenómenos de mezclas) {ej['B']} · "
          f"C (almacenamiento por ciclos térmicos) {ej['C']}.\n",
          "## Hallazgo principal\n",
          "Ninguna revisión cruza las mezclas zeotrópicas (ejes A o B) con el almacenamiento por ciclos térmicos (eje C): "
          "el nivel 1 está vacío. Lo más cercano es F0-187 (Gonidaki y Bellos 2026), centrada en bombas de calor con mezclas "
          "para calefacción, que menciona las baterías de Carnot como trabajo futuro. Debe confirmarse leyendo a texto completo "
          "las revisiones de baterías de Carnot del nivel 2.\n",
          "## Revisiones de nivel 2 (lectura a texto completo)\n",
          "| ID | Año | Primer autor | Eje | Tema | ¿En la colección inicial? |", "|---|---|---|---|---|---|"]
    for r in sorted([r for r in inc if r["nivel"] == "2"], key=lambda r: (r["ejes"], r["anio"])):
        d = r["doi"].lower()
        L.append(f"| {r['id']} | {r['anio']} | {r['primer_autor']} | {r['ejes']} | {r['justificacion']} | "
                 f"{'sí · ' + col[d] if d in col else 'no · DOI ' + r['doi']} |")
    L += ["\n## Notas abiertas\n",
          "- **Bomba de calor con almacenamiento térmico sin conversión a electricidad** (F0-102). Decidir en la fase 1 si entra "
          "a la pregunta. Por ahora se incluyó por la regla de duda.",
          "- **Propiedades termofísicas de mezclas** (F0-025, F0-110). Incluidas por la regla de duda; no están en el eje B tal "
          "como se redactó.",
          "- **F0-048** quedó en nivel 3 por decisión humana con duda declarada (el deslizamiento puede ser del sumidero y no de "
          "mezclas). Confirmar a texto completo si se usa.",
          "- **Informes relacionados.** F0-092 (Li et al. 2023) y F0-140 (Li et al. 2024, en chino), mismo grupo y tema."]
    open(os.path.join(carpeta, "resumen_cribado_F0.md"), "w").write("\n".join(L) + "\n")
    print(f"{len(inc)} incluidos · N2={cnt['I-N2']} · N3={cnt['I-N3']}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
