# Insumo · propuesta Fondecyt Regular 2026 del proyecto

Fuente: `../../../ProposedResearchRegEng RB2026.pdf` (10 páginas, sin lista de referencias en el archivo).
Título: *Experimental investigation of Carnot battery performance utilizing zeotropic mixtures in heat pump and organic Rankine cycle systems*.

**Uso en la revisión.** Las brechas que afirma la propuesta se tratan como **hipótesis que la revisión verifica**, no como hechos.
Cada una se convierte en un concepto de la matriz. La revisión puede confirmarlas, matizarlas o refutarlas.
La propuesta no limita el alcance. Los conceptos no previstos en ella siguen entrando por la matriz inductiva de F4.

## Brechas que afirma la propuesta

| # | Afirmación de la propuesta | Concepto para la revisión | Qué haría falta para verificarla |
|---|---|---|---|
| P1 | Hay mucha simulación de baterías de Carnot con mezclas y pocos estudios experimentales. Los modelos suponen intercambiadores ideales, sin caída de presión y con eficiencias isentrópicas fijas. | Tipo de estudio (simulación, experimental, mixto) y supuestos del modelo | Faceta "tipo de investigación" e indicador F4 (simulado ≫ real). Campo "supuestos" en la extracción. |
| P2 | Las correlaciones de ebullición y condensación vienen de fluidos puros o de mezclas con deslizamiento menor a 10 K. Las aplicaciones requieren 20 a 40 K. No hay datos experimentales en intercambiadores relevantes para baterías de Carnot. | Modelo de transferencia de calor usado; rango de deslizamiento de los datos experimentales de HTC | Mapear los rangos de deslizamiento de las bases de datos experimentales de HTC de mezclas, al menos desde las revisiones del eje B (F0-003, F0-040, F0-074, F0-163). |
| P3 | El ajuste dinámico de composición se ha estudiado numéricamente. Faltan bancos que demuestren separación, recombinación y control en lazo cerrado durante ciclos de carga y descarga. | Ajuste y control de composición: método, escala, validación | Registrar si el ajuste es simulado o demostrado, y en qué sistema (HP, ORC, batería de Carnot). |
| P4 | No hay evidencia de estabilidad química y mecánica a largo plazo: retorno de aceite, desgaste del compresor, compatibilidad de sellos, cientos de ciclos. | Confiabilidad y degradación | Registrar si el estudio reporta horas o ciclos de operación y cambio de composición. |
| P5 | El trilema de la batería de Carnot (eficiencia de ida y vuelta, densidad de almacenamiento, aprovechamiento de la fuente) solo se ha estudiado con simulaciones idealizadas. | Indicadores de desempeño reportados y tipo de optimización | Registrar qué indicadores reporta cada estudio y si hay optimización multiobjetivo. |

## Otros elementos útiles

- **Incertidumbre de propiedades de mezcla.** La propuesta reconoce que REFPROP y CoolProp tienen incertidumbre cuando las reglas de mezcla no están validadas. Coincide con la candidata 4 de la conversación del 4 de diciembre.
- **Operación transitoria y fuera de diseño.** La propuesta la incluye en su metodología (tanque estratificado, mapas de compresor) pero no la declara como brecha. Candidata 1.
- **Medio de almacenamiento.** La propuesta fija almacenamiento sensible (Therminol VP-1). El acople con otros medios (latente, termoquímico) no aparece. Candidata 3, propia de la revisión.
- **Máquinas reversibles** no aparecen en la propuesta. Candidata 6.
- **Artículo A1** (año 1): *Review of Heat Transfer Design Criteria for Carnot Batteries Utilizing Zeotropic Mixtures in ORC and HP*. Es un borrador incipiente del investigador, sin decisión de desarrollarlo (aclaración del 4 de diciembre de 2026). No orienta el alcance. El mapa de la revisión puede ayudar a decidir si vale la pena.
- **Estudios citados** que son candidatos al conjunto de control con procedencia propia: Lu et al. (ajuste de composición en ORC y en baterías de Carnot), Chen et al. (HTHP con separación de líquido), Huang et al. (LEHP y batería de Carnot integrada térmicamente), Li et al. (evaporador con ajuste de líquido), Mehmood et al. (termoeconomía), Frate et al. y Laterre et al. (trilema), y las tablas de estudios experimentales de ORC (tabla 1) y HP (tabla 2). Falta la lista de referencias para identificarlos con DOI.
