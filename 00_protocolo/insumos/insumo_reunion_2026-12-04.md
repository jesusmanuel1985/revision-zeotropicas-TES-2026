# Insumo de expertos · reunión del 4 de diciembre de 2026

Reunión del equipo del proyecto (director del proyecto, un estudiante de doctorado, una estudiante de pregrado que se inicia en el tema y el investigador).
Se registran solo los puntos técnicos útiles para el protocolo.
Se omiten los temas logísticos y los datos personales.

La transcripción automática asignaba mal algunos hablantes.
El investigador confirmó la atribución el 4 de diciembre de 2026. El estudiante de doctorado explicó la transferencia de masa y la programación por módulos. El resto de los puntos técnicos son del director del proyecto. El investigador intervino en menor medida.

**Uso en la revisión.** Estas ideas orientan el diseño del protocolo (preguntas, campos de extracción y términos de búsqueda).
No son evidencia y no entran a la síntesis como resultados.
Lo que se afirma aquí se contrasta con el corpus en la fase 4.

## Puntos técnicos

| # | Punto | Fuente | Uso propuesto en la revisión |
|---|---|---|---|
| 1 | La caída del coeficiente de transferencia de calor en ebullición de mezclas se atribuye a una resistencia de transferencia de masa en la interfaz, porque el componente más volátil se evapora primero. Hay dos familias de modelos. Unos agregan una resistencia extra (correcciones empíricas). Otros acoplan transferencia de calor y de masa, pero son pocos y complejos. | Estudiante de doctorado | Campo de extracción "modelo de transferencia de calor usado" con categorías: correlación de fluido puro, corrección por mezcla, modelo acoplado calor-masa, medición experimental. Alimenta el vacío ya identificado en F0. |
| 2 | El concepto de "degradación" se discute. Compara la mezcla con un fluido ficticio que promedia linealmente a los componentes puros. Lo que cambia en realidad son las propiedades locales del fluido. | Director del proyecto | Tema para la síntesis. Registrar cómo define cada estudio la degradación y contra qué referencia la mide. |
| 3 | No toda composición mejora el ciclo. Hay que buscar la composición óptima. Un coeficiente menor o una diferencia de temperatura menor exige más área de intercambio. Reducir irreversibilidades no basta como argumento. | Director del proyecto | Campos de extracción: tipo de evaluación (primera ley, exergía, dimensionamiento de intercambiadores, costo) y si se estudia la composición como variable. Indicador cartográfico: cuántos estudios cuantifican el área o el costo. |
| 4 | Las fuentes y sumideros reales no tienen temperatura constante, salvo que cambien de fase. El acople del deslizamiento depende del diseño del intercambiador y de los caudales. | Director del proyecto | Campo de extracción: modelado de la fuente y el sumidero (temperatura constante o corriente de capacidad finita). En almacenamiento sensible esto define el acople del deslizamiento con el medio. |
| 5 | La comparación justa es contra la mejor configuración con fluido puro, incluida la regenerativa. | Director del proyecto | Campo de extracción: caso de referencia (fluido puro en ciclo simple, fluido puro optimizado, ninguno). Criterio de calidad de la comparación. |
| 6 | Hay pocos trabajos que recirculan el líquido saturado para enriquecer la mezcla en un componente. El tema está en la propuesta del proyecto. Una analogía es el domo de una caldera, que limita el rango de calidad para evitar el secado de pared. | Director del proyecto, a partir de una pregunta de la estudiante de pregrado | Subtema del concepto "ajuste y control de composición". Términos para la búsqueda: liquid separation, phase separator, composition-adjustable, composition regulation, separated condensation. Revisar si hay estudios fuera de almacenamiento que deban entrar por el eje B. |
| 7 | Herramientas de propiedades: EES, CoolProp y REFPROP, con preferencia por Python y REFPROP. | Equipo | Campo de extracción: fuente de propiedades y modelo de mezcla. Permite mapear la incertidumbre de las propiedades de mezcla en el corpus. |
| 8 | El estudiante de doctorado tiene un artículo con mezclas que la estudiante replicará. | Director del proyecto | Candidato al conjunto de control con procedencia propia. Identificar la referencia. |
