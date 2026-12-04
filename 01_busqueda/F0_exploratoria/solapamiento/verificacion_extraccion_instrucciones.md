# Verificación de la extracción de la fase 0

> **No aplicada.** El 4 de diciembre de 2026 el investigador decidió no verificar la extracción en esta revisión y declararlo como limitación. La muestra y la planilla quedan disponibles por si se retoma más adelante.

**Objetivo.** Comprobar que la tabla de solapamiento describe bien a las revisiones previas antes de cerrar la compuerta G0.

**Muestra.** Ocho revisiones de nivel 2.
Tres son fijas porque sostienen la decisión (F0-155, F0-195, F0-218).
Cinco se sortearon con semilla 20261204 entre las demás con texto completo en inglés: tres del eje C y dos de los ejes A y B.

**A ciegas.** No abrir `tabla_solapamiento.csv` ni `F0_diagnostico.pdf` hasta terminar.

## Qué llenar en `verificacion_extraccion_muestra.csv`

Las rutas de `archivo` son relativas a `01_busqueda/F0_exploratoria/`.

| Columna | Qué poner |
|---|---|
| `tratamiento_del_otro_eje` | En revisiones del eje C (F0-155, F0-195, F0-218, F0-158, F0-037, F0-094), cuánto tratan las mezclas zeotrópicas. En las de ejes A y B (F0-018, F0-040), cuánto tratan el almacenamiento. Valores: `subsección` (sección propia), `párrafos` (varios párrafos), `mención` (una a tres frases), `ninguna`. |
| `donde` | Sección o página donde aparece, si aplica. |
| `declara_bases_y_consulta` | `sí` si informa bases de datos y consulta o términos de búsqueda; `no` si no. |
| `n_referencias` | Número de referencias de la bibliografía. |
| `notas` | Dudas o comentarios. |

**Cómo buscar rápido.** En el PDF, buscar *zeotropic*, *mixture*, *glide*, *blend* (eje C) o *storage*, *Carnot*, *PTES* (ejes A y B), y leer el contexto de cada resultado.

**Después.** Avisar a Claude, que compara y registra el acuerdo en `verificacion_extraccion_informe.md`.
Si hay discrepancias en la profundidad de F0-155, F0-195 o F0-218, o una revisión con `ninguna` o `mención` resulta tener más, se revisa la extracción completa.
