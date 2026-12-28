# Comparación de Gemini con Claude en la muestra de 200

Lotes con respuesta: M01, M02, M03, M04, M05, M06 (150 registros comparables).

## Problemas de formato y citas

Ninguno.

Citas con fragmentos textuales unidos por puntos suspensivos (válidas, cada fragmento verificado): 13 (F2-3539, F2-7699, F2-2410, F2-1612, F2-6026, F2-5765, F2-6084, F2-6789, F2-5482, F2-0380, F2-6003, F2-3298, F2-5700).

## Concordancia

- Decisión: 142/150 coinciden; kappa = 0.893 (umbral 0,80).
- Subpregunta, en los incluidos por ambos: 71/73; kappa = 0.957 (umbral 0,60).
- Tasa de desacuerdo: 5.3% (IC 95 % de Wilson 2.7% a 10.2%); interruptor en 25 %.
- Exclusiones de Claude que Gemini incluye: 1/70 (1.4%, IC 0.3% a 7.7%). Es el desacuerdo bruto; la tasa de la auditoría se calcula tras la adjudicación (umbral 3 %, límite superior 5 %).

## Desacuerdo por estrato

| Estrato | Valor | Desacuerdos | n |
|---|---|---|---|
| decision_claude | excluir | 1 | 70 |
| decision_claude | incluir | 7 | 80 |
| subpregunta | Rctx+SP1 | 0 | 2 |
| subpregunta | SP1 | 2 | 32 |
| subpregunta | SP1+SP1prec | 0 | 2 |
| subpregunta | SP1+SP1prec+SP4 | 0 | 1 |
| subpregunta | SP1+SP3 | 0 | 3 |
| subpregunta | SP3 | 1 | 48 |
| subpregunta | SP3+SP4 | 0 | 4 |
| subpregunta | SP3+SP4dif | 0 | 1 |
| subpregunta | SP4 | 5 | 53 |
| subpregunta | SP4dif | 0 | 4 |
| base | OpenAlex | 0 | 1 |
| base | Scopus | 3 | 33 |
| base | Scopus+WoS | 4 | 90 |
| base | WoS | 1 | 26 |
