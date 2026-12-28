# Comparación de Gemini con Claude en la muestra de 200

Lotes con respuesta: M01, M02, M03, M04, M05, M06, M07, M08 (200 registros comparables).

## Problemas de formato y citas

- M07 F2-1486: cita no textual

Citas con fragmentos textuales unidos por puntos suspensivos (válidas, cada fragmento verificado): 20 (F2-3539, F2-7699, F2-2410, F2-1612, F2-6026, F2-5765, F2-6084, F2-6789, F2-5482, F2-0380, F2-6003, F2-3298, F2-5700, F2-7483, F2-7480, F2-7277, F2-5554, F2-4563, F2-6615, F2-6671).

## Concordancia

- Decisión: 189/200 coinciden; kappa = 0.890 (umbral 0,80).
- Subpregunta, en los incluidos por ambos: 89/91; kappa = 0.965 (umbral 0,60).
- Tasa de desacuerdo: 5.5% (IC 95 % de Wilson 3.1% a 9.6%); interruptor en 25 %.
- Exclusiones de Claude que Gemini incluye: 2/100 (2.0%, IC 0.6% a 7.0%). Es el desacuerdo bruto; la tasa de la auditoría se calcula tras la adjudicación (umbral 3 %, límite superior 5 %).

## Desacuerdo por estrato

| Estrato | Valor | Desacuerdos | n |
|---|---|---|---|
| decision_claude | excluir | 2 | 100 |
| decision_claude | incluir | 9 | 100 |
| subpregunta | OASP3 | 0 | 1 |
| subpregunta | Rctx+SP1 | 0 | 2 |
| subpregunta | SP1 | 3 | 42 |
| subpregunta | SP1+SP1prec | 0 | 2 |
| subpregunta | SP1+SP1prec+SP4 | 0 | 1 |
| subpregunta | SP1+SP3 | 0 | 4 |
| subpregunta | SP3 | 2 | 67 |
| subpregunta | SP3+SP4 | 0 | 6 |
| subpregunta | SP3+SP4dif | 0 | 1 |
| subpregunta | SP4 | 6 | 70 |
| subpregunta | SP4dif | 0 | 4 |
| base | OpenAlex | 0 | 2 |
| base | Scopus | 3 | 43 |
| base | Scopus+WoS | 5 | 123 |
| base | WoS | 3 | 32 |
