# Informe de deduplicación

Generado por `herramientas/unificar_exportaciones.py`.

## Registros leídos

| Base | Ecuación | n |
|---|---|---|
| Scopus | E1 | 138 |
| Scopus | E2 | 9 |
| Scopus | E3 | 54 |
| WoS | E1 | 128 |
| WoS | E2 | 9 |
| WoS | E3 | 44 |
| **Total** | | **382** |

## Resultado

- Registros únicos: **225**
- Duplicados eliminados: 157
- En ambas bases: 135 · solo Scopus: 55 · solo WoS: 35
- Sin DOI: 6

## Verificación A · unidos por DOI con títulos distintos (similitud < 0.85)

Ninguno.


## Verificación B · no unidos con títulos muy parecidos (similitud ≥ 0.90)

Ninguno.

## Verificación manual (2026-12-04)

Hecha por Claude (asistente de IA) a pedido del investigador; pendiente de revisión humana de muestra.

- **Fusiones (30 de 135, al azar, semilla 20261204).** En las 30, el DOI y el título coinciden entre bases. Sin fusiones erróneas.
- **Registros sin DOI (6).** F0-015, F0-054, F0-099, F0-101, F0-128, F0-176. F0-101 se fusionó correctamente por título entre Scopus y WoS. Los otros cinco aparecen en una sola base; se buscaron títulos parecidos y no hay duplicados.
- **No fusionados con similitud de título ≥ 0,70 (11 pares).** Todos son publicaciones distintas (DOI, autores y revista diferentes). Caso especial:
  - F0-092 (Li et al., RSER 2023) y F0-140 (Li et al., Journal of Refrigeration 2024, en chino): mismo grupo y tema, publicaciones distintas. Se conservan ambas y se tratan como **informes relacionados** en la tabla de solapamiento.
- **Conclusión.** No se detectan duplicados no eliminados ni fusiones incorrectas. Total de registros únicos: 225.
