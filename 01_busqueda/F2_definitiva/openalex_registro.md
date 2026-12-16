# OpenAlex · búsqueda definitiva de preprints

Ejecutada por Claude el 2026-12-16 a las 07:38 (-03, UTC-0300), con `herramientas/openalex_definitiva.py`.
Filtro: `title_and_abstract.search:<consulta>,type:preprint`. Consultas en `01_busqueda/F2_ecuaciones/openalex_definitivas.json` (Enmienda 1).

## Prueba de recuperación

| Control | Consulta | Recuperado |
|---|---|---|
| `10.36227/techrxiv.176344281.11557880/v1` | OA-SP1 | sí |
| `10.36227/techrxiv.176478421.10869135/v2` | OA-SP1 | sí |
| `10.17185/duepublico/84666` | OA-SP1 | sí |
| `10.1016/j.csite.2026.107985` | OA-SP4 | sí |

El último no es preprint: se prueba sin el filtro de tipo, como verificación de que la consulta de SP4 lo recupera.

## Cosecha

| Consulta | Preprints | Archivo |
|---|---|---|
| OA-SP1 | 23 | `crudos/F2_OASP1_openalex_ref.json` |
| OA-SP3 | 16 | `crudos/F2_OASP3_openalex_ref.json` |
| OA-SP4 | 13 | `crudos/F2_OASP4_openalex_ref.json` |

## Deduplicación

Tras unir con Scopus y WoS: 52 preprints leídos, 45 solo en OpenAlex, 3 ya presentes en Scopus. Total del conjunto unificado: 8115 registros únicos.

Preprints solo en OpenAlex con un título muy parecido a un registro publicado de Scopus o WoS (posible versión publicada; el protocolo conserva la publicada). Se resuelven en el cribado:

| Preprint | Publicado | Similitud de título |
|---|---|---|
| F2-7010 (SSRN 2025) | F2-7550, 10.1016/j.est.2026.120631 (control de SP1) | 1,00 |
| F2-7270 (SSRN 2025) | F2-7814, 10.1016/j.csite.2025.107612 | 1,00 |
| F2-6923 (SSRN 2024) | F2-7246, 10.1016/j.applthermaleng.2025.126184 | 0,92 |
| F2-3324 (SSRN 2014) | F2-4421, 10.1016/j.ijheatmasstransfer.2018.04.116 | 0,81 |

Pendiente según el protocolo (sección de fuentes): búsqueda puntual complementaria en TechRxiv, SSRN, Research Square y arXiv.
