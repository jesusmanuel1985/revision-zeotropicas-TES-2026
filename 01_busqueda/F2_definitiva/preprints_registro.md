# Búsqueda complementaria en servidores de preprints · registro

- arXiv: Claude, 2026-12-16, API pública (detalle en `instrucciones_preprints.md`).
- TechRxiv, SSRN y Research Square: el investigador, 2026-12-23 entre 14:28 y 14:45, con las 6 consultas de `instrucciones_preprints.md`. Texto de las páginas de resultados copiado sin editar en `crudos/preprints_manual/`.

## Resultados por consulta

| Servidor | Consulta | Resultados | Copiados | Ya en el conjunto | No estaban |
|---|---|---|---|---|---|
| SSRN | `zeotropic` | 56 | 56 | 26 | 30 |
| SSRN | `"non-azeotropic"` | 10000 | 100 | 8 | 92 |
| SSRN | `"temperature glide"` | 10000 | 100 | 2 | 98 |
| SSRN | `"refrigerant mixture"` | 10000 | 100 | 9 | 91 |
| SSRN | `"mixed working fluid"` | 3019 | 100 | 9 | 91 |
| SSRN | `"Carnot battery" mixture` | 235 | 100 | 8 | 92 |
| Research Square | `zeotropic` | 4 | 4 | 0 | 4 |
| Research Square | `"non-azeotropic"` | 77758 | 0 | 0 | 0 |
| Research Square | `"temperature glide"` | 26903 | 0 | 0 | 0 |
| Research Square | `"refrigerant mixture"` | 4927 | 0 | 0 | 0 |
| Research Square | `"mixed working fluid"` | 77838 | 0 | 0 | 0 |
| Research Square | `"Carnot battery" mixture` | 7668 | 0 | 0 | 0 |
| TechRxiv | `zeotropic` | 4 | 4 | 3 | 1 |
| TechRxiv | `"non-azeotropic"` | 0 | 0 | 0 | 0 |
| TechRxiv | `"temperature glide"` | 1 | 1 | 1 | 0 |
| TechRxiv | `"refrigerant mixture"` | 1 | 1 | 1 | 0 |
| TechRxiv | `"mixed working fluid"` | 0 | 0 | 0 | 0 |
| TechRxiv | `"Carnot battery" mixture` | 3 | 3 | 3 | 0 |

## Limitaciones

- SSRN y Research Square ignoran las comillas: las consultas de frase devuelven miles de resultados por palabras sueltas (por ejemplo, fondos de inversión para "temperature glide"). En SSRN se copiaron los 100 primeros por relevancia; en Research Square no se copió nada. Solo la consulta `zeotropic` funciona como búsqueda en esos dos servidores.
- Los fragmentos de resumen están truncados; Research Square solo muestra el título.

## Filtro por bloques

Los resultados se pasaron por la misma lógica de bloques que OpenAlex (SP1 = mezcla y almacenamiento; SP3 = mezcla y transferencia de calor; SP4 = mezcla, ciclo y experimento), sobre título y fragmento, con una tolerancia mayor en el bloque de mezclas por los fragmentos truncados. De 493 títulos únicos, 34 cumplen algún bloque y 5 no estaban en el conjunto unificado. Varios preprints de `zeotropic` en SSRN no estaban, pero son simulaciones de ciclos sin almacenamiento, transferencia de calor ni experimento: quedan fuera del alcance de las ecuaciones por diseño, no por un fallo de cobertura.

## Registros que pasan al cribado

Los 4 de arXiv y los 5 nuevos que cumplen bloques, en `unificado/complementarios_preprints.csv` (identificadores F2C-01 a F2C-09). Por título, solo arXiv 2605.20446 parece candidato; el resto se espera excluir en el cribado.

Conclusión: la búsqueda complementaria no encontró preprints dentro del alcance que OpenAlex no hubiera recuperado, salvo posiblemente arXiv 2605.20446.

