# Comparación de Gemini con Claude en la muestra de 200

Lotes con respuesta: M01, M02, M03, M04, M05, M06, M07 (175 registros comparables).

## Problemas de formato y citas

- M07 F2-1486: cita no textual

Citas con fragmentos textuales unidos por puntos suspensivos (válidas, cada fragmento verificado): 13 (F2-3539, F2-7699, F2-2410, F2-1612, F2-6026, F2-5765, F2-6084, F2-6789, F2-5482, F2-0380, F2-6003, F2-3298, F2-5700).

## Concordancia

- Decisión: 165/175 coinciden; kappa = 0.886 (umbral 0,80).
- Subpregunta, en los incluidos por ambos: 79/81; kappa = 0.961 (umbral 0,60).
- Tasa de desacuerdo: 5.7% (IC 95 % de Wilson 3.1% a 10.2%); interruptor en 25 %.
- Exclusiones de Claude que Gemini incluye: 2/86 (2.3%, IC 0.6% a 8.1%). Es el desacuerdo bruto; la tasa de la auditoría se calcula tras la adjudicación (umbral 3 %, límite superior 5 %).

## Desacuerdo por estrato

| Estrato | Valor | Desacuerdos | n |
|---|---|---|---|
| decision_claude | excluir | 2 | 86 |
| decision_claude | incluir | 8 | 89 |
| subpregunta | OASP3 | 0 | 1 |
| subpregunta | Rctx+SP1 | 0 | 2 |
| subpregunta | SP1 | 3 | 37 |
| subpregunta | SP1+SP1prec | 0 | 2 |
| subpregunta | SP1+SP1prec+SP4 | 0 | 1 |
| subpregunta | SP1+SP3 | 0 | 4 |
| subpregunta | SP3 | 2 | 57 |
| subpregunta | SP3+SP4 | 0 | 5 |
| subpregunta | SP3+SP4dif | 0 | 1 |
| subpregunta | SP4 | 5 | 61 |
| subpregunta | SP4dif | 0 | 4 |
| base | OpenAlex | 0 | 2 |
| base | Scopus | 3 | 37 |
| base | Scopus+WoS | 5 | 107 |
| base | WoS | 2 | 29 |
