# Búsqueda complementaria en servidores de preprints

El protocolo prevé una búsqueda puntual en cada servidor, además de OpenAlex. Sirve para detectar preprints que OpenAlex no indexa. Son consultas cortas y simples porque estos buscadores no admiten ecuaciones booleanas largas.

## arXiv (hecho por Claude, 2026-12-16, API pública)

| Consulta (API arXiv) | Resultados |
|---|---|
| `all:zeotropic` | 1 |
| `all:zeotrope` | 1 |
| `all:"non-azeotropic"` | 1 |
| `all:"temperature glide"` | 0 |
| `all:glide AND all:mixture AND all:"heat pump"` | 0 |
| `all:"refrigerant mixture"` | 1 |
| `all:"refrigerant blend"` | 1 |
| `all:"mixed refrigerant"` | 0 |
| `all:"mixed working fluid"` | 0 |
| `all:"Carnot battery" AND all:mixture` | 0 |
| `all:"pumped thermal" AND all:mixture` | 0 |
| `all:"organic Rankine" AND all:mixture` | 1 |
| `all:"heat pump" AND all:mixture` | 2 |
| `all:"flow boiling" AND all:mixture` | 1 |
| `all:condensation AND all:"binary mixture" AND all:refrigerant` | 0 |

8 registros distintos: 4 ya estaban en el conjunto unificado. De los 4 nuevos, 3 están fuera de tema (capilaridad, modelo COSMO-RS, motor térmico de flujo burbujeante) y 1 es candidato: arXiv 2605.20446, *Evaluating Blended Refrigerants for Thermochemical Energy Storage and Circular Refrigerant Recovery…* (2026). Los 4 pasan al cribado como registros de búsqueda complementaria.

## Instrucciones para TechRxiv, SSRN y Research Square

1. Mismo día para los tres servidores. Anotar la fecha.
2. En cada servidor, ejecutar las 6 consultas tal cual, con las comillas. Sin filtros de fecha ni de área.
3. Anotar el número de resultados de cada consulta en la tabla.
4. Si una consulta da **100 resultados o menos**: seleccionar con el mouse toda la lista de resultados en pantalla (todas las páginas), copiar y pegar el texto crudo en un archivo de texto. No hace falta darle formato; yo extraigo los títulos. Un archivo por servidor, con las consultas una tras otra y una línea `=== consulta N ===` entre ellas.
5. Si da **más de 100**: no copiar nada, solo anotar el número. Yo propongo cómo acotar.
6. Guardar en `01_busqueda/F2_definitiva/crudos/preprints_manual/` con el nombre `F2_preprints_<servidor>.txt` (`techrxiv`, `ssrn`, `researchsquare`).

No hay que decidir si cada resultado es relevante: eso se hace en el cribado, como con el resto.

## Consultas

| N | Consulta |
|---|---|
| 1 | `zeotropic` |
| 2 | `"non-azeotropic"` |
| 3 | `"temperature glide"` |
| 4 | `"refrigerant mixture"` |
| 5 | `"mixed working fluid"` |
| 6 | `"Carnot battery" mixture` |

### TechRxiv

https://www.techrxiv.org · caja de búsqueda de la portada.

| N | Resultados | ¿Copiado? |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |

### SSRN

https://papers.ssrn.com/sol3/DisplayAbstractSearch.cfm · búsqueda avanzada, campo *Title, Abstract & Keywords*.

| N | Resultados | ¿Copiado? |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |

### Research Square

https://www.researchsquare.com/browse · caja de búsqueda de *Browse*.

| N | Resultados | ¿Copiado? |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |

## Para enviar

Fecha de la búsqueda y las tres tablas con los números. Avisar si algún buscador no acepta comillas o da error.
