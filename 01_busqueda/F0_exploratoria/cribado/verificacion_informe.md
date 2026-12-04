# Verificación humana a ciegas del cribado de F0

**Fecha:** 2026-12-04 · **Muestra:** 45 registros (20 %, estratificada por categoría, semilla 20261204) · **Evaluador humano:** investigador, sin acceso a las decisiones de Claude · **Archivo:** `verificacion_ciega_muestra.csv` (se conserva sin cambios como registro de la pasada a ciegas).

## Acuerdo (pasada a ciegas)

| Medida | Acuerdo observado | Acuerdo esperado | Kappa de Cohen |
|---|---|---|---|
| Incluir o excluir | 42/45 (0,933) | 0,507 | **0,865** |
| Categoría completa (nivel 1–3 o código X1–X4) | 33/45 (0,733) | 0,186 | **0,672** |

Ambas superan el umbral κ ≥ 0,6 (§0.4 del marco). Entre los registros incluidos por ambos, el nivel coincide en 14/18; entre los excluidos por ambos, el código coincide en 19/24.

## Desacuerdos y su resolución

| Patrón | Registros | Causa | Resolución |
|---|---|---|---|
| Claude excluye, investigador incluye (nivel 3) | F0-014, F0-048, F0-131 | Revisiones amplias que tratan las mezclas como sección o factor; el investigador aplicó la regla de duda | Regla R2 (criterios v1.1); se recribaron los 41 X3 |
| Nivel 2 frente a 3 | F0-062, F0-203, F0-219, F0-074 | Alcance de las revisiones de almacenamiento termomecánico | El investigador corrigió después sus tres decisiones de almacenamiento termomecánico a nivel 3 (corrección **no ciega**, tras ver las decisiones; se registra como aclaración de criterio, no como parte de la medición). Regla R4. F0-074 queda en nivel 2 por R5 |
| Código de exclusión distinto | F0-012, F0-079, F0-095, F0-128 | Claude no aplicó primero el código X1 | Regla R1; se revisaron todos los excluidos (F0-013 y F0-165 pasan a X1) |
| X3 frente a X2 | F0-052 | Par de absorción | Regla R3 (F0-022 pasa a X2) |

## Efecto en el conjunto

15 registros cambiaron (columna `motivo_cambio` de `cribado_F0.csv`): 9 por adoptar la decisión humana de la muestra y 6 por aplicar las reglas v1.1 al resto. Incluidos: de 91 a 97 (nivel 2: 32 → 33; nivel 3: 59 → 64).
