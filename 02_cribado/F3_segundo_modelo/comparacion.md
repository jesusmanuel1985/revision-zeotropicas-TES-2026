# Comparación de Gemini con Claude en la muestra de 200

Lotes con respuesta: M01, M02 (50 registros comparables).

## Problemas de formato y citas

Ninguno.

Citas con fragmentos textuales unidos por puntos suspensivos (válidas, cada fragmento verificado): 6 (F2-3539, F2-7699, F2-2410, F2-1612, F2-6026, F2-5765).

## Concordancia

- Decisión: 46/50 coinciden; kappa = 0.834 (umbral 0,80).
- Subpregunta, en los incluidos por ambos: 18/18; kappa = 1.000 (umbral 0,60).
- Tasa de desacuerdo: 8.0% (IC 95 % de Wilson 3.2% a 18.8%); interruptor en 25 %.
- Exclusiones de Claude que Gemini incluye: 1/29 (3.4%, IC 0.6% a 17.2%). Es el desacuerdo bruto; la tasa de la auditoría se calcula tras la adjudicación (umbral 3 %, límite superior 5 %).

## Desacuerdo por estrato

| Estrato | Valor | Desacuerdos | n |
|---|---|---|---|
| decision_claude | excluir | 1 | 29 |
| decision_claude | incluir | 3 | 21 |
| subpregunta | Rctx+SP1 | 0 | 1 |
| subpregunta | SP1 | 1 | 11 |
| subpregunta | SP1+SP3 | 0 | 3 |
| subpregunta | SP3 | 1 | 14 |
| subpregunta | SP3+SP4 | 0 | 2 |
| subpregunta | SP4 | 2 | 16 |
| subpregunta | SP4dif | 0 | 3 |
| base | Scopus | 2 | 13 |
| base | Scopus+WoS | 2 | 28 |
| base | WoS | 0 | 9 |
