# Revisión de alcance: mezclas zeotrópicas en almacenamiento térmico

Revisión del estado del arte según el **Marco ESR-Ingeniería v1.3**
(`UACh/Metodología investigación/Metodologia-conducir-revisiones-de-estado-del-arte-en-ingenieria.md`).
Perfil cartográfico (PRISMA-ScR). Iniciada el 2026-12-04.

## Estado

| Fase | Estado |
|---|---|
| F0 Diagnóstico | **Cerrada** (G0 aprobada el 2026-12-04). Revisión nueva, perfil cartográfico. `00_protocolo/F0_diagnostico.pdf` |
| F1 Protocolo | **Cerrada** (G1 aprobada el 2026-12-11). Protocolo v1.3 registrado en OSF: https://osf.io/9hdca (embargo hasta 2028-12-31) |
| F2 Búsqueda | Por iniciar |
| F3–F5 | No iniciadas |

## Estructura (§0.1 del marco)

```text
00_protocolo/        protocolo.tex, registro_decisiones.md
01_busqueda/
  coleccion_inicial/ 87 PDFs reunidos antes del protocolo (NO es el corpus)
02_cribado/  03_calidad/  04_extraccion/  05_sintesis/  05a_visualizacion/
06_reporte/          estado_del_arte.tex (esqueleto PRISMA-ScR)
07_enmiendas.md      desviaciones del protocolo registrado
FICHA.yaml           ficha de instanciación (borrador)
herramientas/        scripts reutilizables
plantillas/          preámbulo LaTeX común
```

## Regenerar el inventario de la colección inicial

Editar solo `01_busqueda/coleccion_inicial/clasificacion_manual.csv`. Después, desde esta carpeta:

```bash
python3 -I herramientas/inventario_coleccion.py "../Referencias PDF" 01_busqueda/coleccion_inicial
cd 01_busqueda/coleccion_inicial && latexmk -pdf inventario_coleccion_inicial.tex
```

Si se agrega un PDF nuevo, el script se detiene hasta que tenga una fila en `clasificacion_manual.csv`.
Los metadatos de Crossref quedan en caché en `crossref/` (consultados el 2026-12-04).

Los archivos de `generado/`, `inventario.csv` y `coleccion_inicial.bib` se regeneran. No editarlos a mano.
