# Informe del piloto de criterios (fase 1)

**Fecha.** 10 de diciembre de 2026. **Criterios probados.** Protocolo v0.4, sección 5.
**Evaluadores.** Investigador (a ciegas) y Claude (decisiones guardadas en git el 4 de diciembre, antes de la evaluación del investigador).

## Comparación

| Ficha | Estudio | Investigador | Claude | Acuerdo |
|---|---|---|---|---|
| P01 | Steinmann 2019, PTES con buteno | incluir SP4 | excluir E2 | no |
| P02 | Mateu-Royo 2018, bomba de calor teórica con fluidos puros | incluir SP4 | excluir E2 | no |
| P03 | Frate 2020, PTES sin fluido en el resumen | incluir SP4 | incluir SP1 (duda) | decisión sí, subpregunta no |
| P04 | Feng 2017, ORC experimental con R245fa/R123 | incluir SP1 | incluir SP4 | decisión sí, subpregunta no |
| P05 | Zhang 2017, bomba de calor experimental con BY-5 | incluir SP4 | incluir SP4 (duda) | sí |
| P06 | Shahrooz 2022, ORC simulado con mezclas | incluir SP4 | excluir E4 | no |
| P07 | Bamigbetan 2018, fluidos para bomba de calor, teórico | incluir SP4 | excluir E4 (duda) | no |
| P08 | Xu 2021, revisión de mezclas en ORC | incluir SP3 (duda) | excluir E1 | no |
| P09 | Wang 2021, condensación experimental de mezclas | incluir SP3 | excluir E4 (duda) | no |
| P10 | Mehmood 2025, PTES con mezclas | incluir SP1 | incluir SP1 | sí |

- Acuerdo en incluir o excluir: 4 de 10. Kappa = 0, porque el investigador incluyó los diez.
- Acuerdo en la subpregunta, entre los incluidos por ambos: 2 de 4.
- Dudas declaradas: 1 del investigador (P08) y 4 de Claude (P03, P05, P07, P09). Total 5.

**Resultado según la regla del marco.** Más de dos dudas y desacuerdo sistemático. Los criterios se reescriben antes del registro.

## Diagnóstico

1. **Elegir la subpregunta como primer paso confunde.** Las etiquetas SP1, SP3 y SP4 son abstractas. P03 y P04 quedaron con las subpreguntas cruzadas.
2. **El requisito de datos medidos de SP4 no se vio.** P02, P06 y P07 son teóricos o simulados y quedaron en SP4.
3. **E2 no se aplicó a fluidos puros explícitos.** P01 dice buteno y P02 nombra fluidos puros.
4. **SP3 se leyó como transferencia de calor de mezclas en general**, sin la condición de ser revisión (P09), o como cualquier revisión de mezclas (P08).
5. **Faltan reglas explícitas** para los tres casos que generaron dudas de Claude: resumen sin fluido (P03), mezcla casi azeotrópica sin deslizamiento informado (P05) y orden de códigos cuando el primero es incierto (P07).

Parte del desacuerdo puede ser de alcance y no de comprensión. El investigador puede querer incluir estudios que los criterios excluyen, como ciclos simulados con mezclas o estudios primarios de transferencia de calor. Se aclara con el investigador antes de reescribir.

## Propuesta para los criterios v0.5

Reemplazar la elección de subpregunta por un árbol de preguntas sucesivas que asigna la subpregunta al final.

1. ¿Es una revisión? Si es de transferencia de calor o caída de presión de mezclas, SP3. Si no, E1.
2. ¿Al menos un caso usa una mezcla zeotrópica como fluido de trabajo? Si no, E2. Si el resumen no lo dice, seguir (regla de duda).
3. ¿Hay almacenamiento térmico conectado al ciclo con mezcla? Si sí, SP1.
4. ¿Es una bomba de calor o un ORC con datos medidos? Si sí, SP4.
5. Si nada de lo anterior, E4.

Reglas nuevas. Resumen sin fluido, incluir para texto completo. E3 solo se aplica a texto completo cuando el deslizamiento es conocido. Se asigna el primer código que se cumple con certeza.
