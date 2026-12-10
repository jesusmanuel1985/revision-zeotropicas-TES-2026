# Informe del piloto de criterios 2 (fase 1)

**Fecha.** 10 de diciembre de 2026. **Criterios probados.** Protocolo v0.6, árbol de decisión de cinco preguntas, con año de corte provisional 2021 para SP3.
**Evaluadores.** Investigador (a ciegas, en `fichas_y_respuestas.md`) y Claude (decisiones guardadas en git antes de la evaluación del investigador).
El resultado del investigador se tomó de la primera pregunta que decide, como indica el árbol.

## Comparación

| Ficha | Estudio | Investigador | Claude | Acuerdo |
|---|---|---|---|---|
| Q01 | Bamorovat Abadi 2017, revisión de ORC con mezclas | E1 (duda) | E1 | sí |
| Q02 | Braimakis 2023, ORC con mezclas simulado | E4 | E4 | sí |
| Q03 | Huang 2024, PTES con mezclas | SP1 | SP1 | sí |
| Q04 | Jung 2015, ORC experimental con mezcla | SP4 | SP4 | sí |
| Q05 | Wang 2023, ORC experimental con mezclas | SP4 | SP4 | sí |
| Q06 | Yang 2018, ebullición en flujo, 2018 | E4 | E4 (duda) | sí |
| Q07 | Wongwises 2005, refrigerador doméstico experimental | E4 (duda) | E4 | sí |
| Q08 | Staub 2018, bomba de calor y ORC con tanque de agua, fluido no indicado | E2 | SP1 | no |
| Q09 | Dumont 2020, PTES, fluido no indicado | SP1 (duda) | SP1 | sí |
| Q10 | Li 2025, evaporador con ajuste de líquido | SP3 | SP3 (duda) | sí |

- Acuerdo en incluir o excluir: 9 de 10. Kappa = 0,80.
- Acuerdo en la categoría completa (subpregunta o código): 9 de 10.
- Dudas declaradas: 3 del investigador (Q01, Q07, Q09) y 2 de Claude (Q06, Q10). Total 5.
- Comparado con el piloto 1: acuerdo de 4 a 9 de 10, kappa de 0 a 0,80.

## Diagnóstico

El árbol de decisión funcionó. El único desacuerdo y las cinco dudas apuntan a casos frontera que los criterios no resuelven de forma explícita.

| Caso | Ficha | Aclaración propuesta |
|---|---|---|
| Resumen que no indica el fluido | Q08 (desacuerdo), Q09 (duda) | La respuesta "no" a la pregunta 3 exige que el resumen nombre los fluidos y que todos sean puros. No se usa conocimiento externo a la ficha. Si el resumen no nombra el fluido, se sigue a la pregunta 4 sin que eso cuente como duda |
| Refrigeración y aire acondicionado | Q07 | SP4 cubre bombas de calor para calefacción o calor de proceso y ORC. Refrigeradores, congeladores y aire acondicionado sin función de calefacción quedan fuera (E4) |
| Revisión que toca la transferencia de calor de paso | Q01 | Una revisión entra a SP3 solo si la transferencia de calor o la caída de presión es un tema declarado en su título, palabras clave u objetivo |
| Mezcla llamada azeotrópica pero estudiada en varias composiciones | Q06 | Se trata como mezcla zeotrópica si al menos una composición estudiada no es la azeotrópica o si los autores analizan efectos de mezcla. E2 solo si todas las composiciones son azeotrópicas |
| Estudio de diseño que calcula coeficientes locales | Q10 | La pregunta 2 incluye estudios cuyo objeto principal es el coeficiente, la caída de presión o el diseño de un intercambiador para mezclas, con mediciones, correlaciones o modelos |

## Decisión pendiente del investigador

La regla del marco (más de dos dudas, reescribir) se activa por el número total de dudas. Las dudas son de casos frontera y el acuerdo es alto.
Propuesta: aplicar las cinco aclaraciones como criterios v0.6 sin un tercer piloto, y declararlo en el protocolo.
