# Comparación de Gemini con Claude en la muestra de 200

Lotes con respuesta: M01, M02, M03 (75 registros comparables).

## Problemas de formato y citas

Ninguno.

Citas con fragmentos textuales unidos por puntos suspensivos (válidas, cada fragmento verificado): 6 (F2-3539, F2-7699, F2-2410, F2-1612, F2-6026, F2-5765).

## Concordancia

- Decisión: 69/75 coinciden; kappa = 0.840 (umbral 0,80).
- Subpregunta, en los incluidos por ambos: 32/32; kappa = 1.000 (umbral 0,60).
- Tasa de desacuerdo: 8.0% (IC 95 % de Wilson 3.7% a 16.4%); interruptor en 25 %.
- Exclusiones de Claude que Gemini incluye: 1/38 (2.6%, IC 0.5% a 13.5%). Es el desacuerdo bruto; la tasa de la auditoría se calcula tras la adjudicación (umbral 3 %, límite superior 5 %).

## Desacuerdo por estrato

| Estrato | Valor | Desacuerdos | n |
|---|---|---|---|
| decision_claude | excluir | 1 | 38 |
| decision_claude | incluir | 5 | 37 |
| subpregunta | Rctx+SP1 | 0 | 1 |
| subpregunta | SP1 | 1 | 15 |
| subpregunta | SP1+SP3 | 0 | 3 |
| subpregunta | SP3 | 1 | 24 |
| subpregunta | SP3+SP4 | 0 | 2 |
| subpregunta | SP4 | 4 | 27 |
| subpregunta | SP4dif | 0 | 3 |
| base | Scopus | 3 | 20 |
| base | Scopus+WoS | 3 | 40 |
| base | WoS | 0 | 15 |
