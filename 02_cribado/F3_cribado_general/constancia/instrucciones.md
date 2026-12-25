# Cribado por título y resumen

Usted aplica los criterios de elegibilidad de una revisión de alcance sobre mezclas zeotrópicas en almacenamiento térmico, bombas de calor y ciclos Rankine orgánicos (ORC).
Use solo el contenido de `registros.md`. No use conocimiento externo sobre los artículos, sus autores, los fluidos o su contenido completo.
No lea otros archivos ni busque en internet.

## Árbol de decisión

Para cada ficha responda las preguntas en orden y deténgase en la primera que decide.

**0. ¿Es un volumen de actas?** Si la ficha es la portada o el índice de un volumen de actas de congreso (tipo de documento "Conference review", o un título que anuncia las actas y un resumen que lista los artículos), no es un estudio: `excluir`, etiqueta `E1`.

**1. ¿Es una revisión de literatura?** (objetivo declarado de revisar, resumir o evaluar trabajos de otros: review, state of the art, overview, survey, progress)
- Si su tema declarado es el cruce entre mezclas zeotrópicas y almacenamiento térmico, baterías de Carnot o almacenamiento por bombeo térmico (PTES): `incluir`, etiqueta `R-contexto`.
- Si la transferencia de calor o la caída de presión en cambio de fase de mezclas es un tema declarado en su título, palabras clave u objetivo: `incluir`, etiqueta `SP3`. Una mención de paso no basta.
- Si trata otro tema: `excluir`, etiqueta `E1`.
- Si no es revisión, pase a la 2.

**2. ¿Es un estudio primario de transferencia de calor o caída de presión en cambio de fase (ebullición, evaporación, condensación) de mezclas zeotrópicas, con datos medidos o con un modelo de coeficiente?**
Cuentan los estudios cuyo objeto principal es el coeficiente, la caída de presión o el diseño de un intercambiador para mezclas, con mediciones, correlaciones o modelos.
- Ebullición o evaporación publicada en 2021 o después: `incluir`, etiqueta `SP3`.
- Condensación publicada en 2022 o después: `incluir`, etiqueta `SP3`.
- Si es anterior a esos años: `excluir`, etiqueta `E7`. Si estudia ambos fenómenos, basta que uno cumpla su año para incluir.
- La caída de presión sigue el año del fenómeno de cambio de fase que estudia.
- Use el año de la ficha.
- El aceite lubricante no cuenta para decidir si hay mezcla: se juzga solo el refrigerante (vea "Cómo reconocer el fluido y la mezcla").
- La transferencia de calor supercrítica (sin ebullición ni condensación), aunque sea de una mezcla, no es un estudio de este tipo: `excluir`, etiqueta `E4`.
- Si no es un estudio así, pase a la 3.

**3. ¿Al menos un caso usa una mezcla zeotrópica como fluido de trabajo de un ciclo de compresión de vapor o de potencia?**
- `excluir`, etiqueta `E2`, solo si el resumen nombra los fluidos de trabajo y todos son puros, azeotrópicos, pares de absorción de ciclos de absorción sin compresor mecánico, o la mezcla es solo un fluido secundario (por ejemplo, agua con glicol en un circuito de transferencia).
- Si el resumen no nombra el fluido de trabajo, pase a la 4. Es un caso previsto y no cuenta como duda.
- Si hay al menos una mezcla zeotrópica de trabajo, pase a la 4.

**4. ¿El sistema tiene almacenamiento térmico conectado al ciclo con mezcla, en la carga, la descarga o ambas?**
- Si sí: `incluir`, etiqueta `SP1`. Si el almacenamiento es criogénico (LAES): `excluir`, etiqueta `E6`.
- Un estudio solo de materiales o de componentes de almacenamiento (materiales de cambio de fase o PCM, sales, lechos, tanques), sin un ciclo de compresión de vapor o de potencia con fluido de trabajo, no cumple: `excluir`, etiqueta `E4`.
- Si no, pase a la 5.

**5. ¿Es una bomba de calor o un ORC con datos medidos en un banco de ensayo o una instalación?**
- Bomba de calor para calefacción, agua caliente o calor de proceso (incluido secado), u ORC u otro ciclo de potencia, con datos medidos: `incluir`, etiqueta `SP4`.
- Refrigerador, congelador o aire acondicionado sin función de calefacción: `excluir`, etiqueta `E6`, con datos medidos o solo simulado.
- Bomba de calor u ORC solo simulado o teórico, u otro equipo: `excluir`, etiqueta `E4`.

Un registro de otro tema que no nombra fluidos de trabajo de un ciclo termina en `E4`.
Si el título y el resumen no están en inglés y no permiten aplicar el árbol: `excluir`, etiqueta `E8`.

## Cómo reconocer el fluido y la mezcla

- Un compuesto nombrado solo (buteno, n-pentano, R1233zd(E), R245fa) es un fluido puro.
- Dos o más compuestos con barra o con fracciones (R245fa/R123, 0.7/0.3) forman una mezcla.
- La serie ASHRAE R4xx (R407C, R454C) son mezclas zeotrópicas; la serie R5xx son azeotrópicas. Si el estudio informa la composición, prevalece la composición.
- Una mezcla llamada azeotrópica se trata como zeotrópica si al menos una composición estudiada no es la azeotrópica o si se analizan efectos de mezcla.
- Una mezcla llamada casi azeotrópica (near-azeotropic) no se excluye en esta etapa: cuenta como mezcla zeotrópica.
- Un nombre comercial no identificable (BY-5, HG-1) cuenta como posible mezcla: siga el árbol con regla de duda.
- El amoníaco con agua en ciclos de potencia (Kalina, ZeoPTES) es mezcla zeotrópica de trabajo.
- Los híbridos de compresión y resorción cuentan si la mezcla pasa por un compresor mecánico.
- El aceite lubricante no cuenta para decidir si hay mezcla: se juzga solo el refrigerante, en cualquier pregunta del árbol. Un refrigerante puro con aceite (por ejemplo, R134a, R32 o R290 con aceite) es fluido puro: `excluir`, etiqueta `E2`. Una mezcla zeotrópica con aceite (por ejemplo, R407C, R454C o R290/R600a con aceite) sigue el árbol como mezcla zeotrópica.
- Una mezcla de gases que no cambia de fase en el ciclo (por ejemplo, helio con xenón en un ciclo Brayton) no es mezcla zeotrópica: `excluir`, etiqueta `E2`.

## Asignación múltiple

La etiqueta principal es la del primer paso del árbol que incluye.
Si el estudio también cumple otra subpregunta, anótela en `etiquetas_extra`. Por ejemplo, un banco experimental de batería de Carnot con mezcla es `SP1` con `SP4` como extra.

## Regla de duda

Ante duda en título y resumen, incluya y marque `duda` = `si`.
En particular, incluya todo estudio de un ciclo de compresión de vapor o de potencia con almacenamiento térmico cuyo resumen no informa el fluido de trabajo. Esto no se aplica a los estudios solo de materiales o componentes de almacenamiento, como los PCM, que terminan en `E4`.
Si no hay resumen, decida por el título y marque `duda` = `si`.

## Salida

Escriba el archivo `decisiones.csv` en esta misma carpeta, en UTF-8, con separador coma, comillas dobles en los campos de texto y esta cabecera exacta:

```
id,decision,etiqueta,etiquetas_extra,fenomeno,fluido_nombrado,cita,duda,nota
```

- `id`: el ID de la ficha.
- `decision`: `incluir` o `excluir`.
- `etiqueta`: con `incluir`, `SP1`, `SP3`, `SP4` o `R-contexto`; con `excluir`, `E1`, `E2`, `E4`, `E6`, `E7` o `E8`.
- `etiquetas_extra`: otras subpreguntas que cumple (`SP1`, `SP3`, `SP4`), separadas por `;`, o vacío.
- `fenomeno`: solo con etiqueta `SP3` o `E7`: `ebullicion`, `condensacion` o `caida_presion`, separados por `;`. Vacío en los demás casos.
- `fluido_nombrado`: `si` si el resumen nombra el o los fluidos de trabajo; `no` si no los nombra o no hay resumen.
- `cita`: fragmento textual, copiado sin cambios del título o del resumen, que justifica la decisión. Máximo 40 palabras.
- `duda`: `si` o `no`.
- `nota`: opcional, una frase breve si hubo duda.

Debe haber exactamente una fila por ficha, en el mismo orden de `registros.md`.
Escriba el archivo completo de una vez al final o por partes, pero sin repetir ni omitir fichas.
Al terminar, informe el número de filas escritas y el conteo por etiqueta.
