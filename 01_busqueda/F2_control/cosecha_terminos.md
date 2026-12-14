# Cosecha de términos desde los conjuntos de control

Regla del protocolo (sección de estrategia de búsqueda): sin enmienda solo se pueden **agregar** sinónimos, variantes, códigos de refrigerante y truncamientos cosechados del conjunto de control. Se registra fecha, responsable, término y estudio que lo motivó.

**Método.** Se aplicaron los bloques vigentes (anexo del protocolo v1.3) a título, resumen y palabras clave de OpenAlex de los 32 estudios de control. Solo 13 tienen resumen público, así que la simulación es aproximada. La prueba válida es la consulta en Scopus (`prueba_recuperacion_scopus.md`).

| Fecha | Responsable | Bloque | Término agregado | Estudio que lo motivó | Razón |
|---|---|---|---|---|---|
| 2026-12-14 | Claude | B1c (y B1ht) | `( mixture* OR blend* ) W/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc )` | 10.1016/j.energy.2026.142944 (CO2/R32-based mixture cycled Carnot battery) | "mixture" junto al sistema y no junto a "working fluid" |
| 2026-12-14 | Claude | B1c (y B1ht) | `"mixed working fluid*"` | Variante del anterior; vocabulario de la búsqueda exploratoria | Sinónimo frecuente de mezcla de trabajo |
| 2026-12-14 | Claude | B1c (y B1ht) | `( composition W/2 ( adjust* OR regulat* OR tunab* OR shift* ) )` | 10.1016/j.enconman.2022.116117 (composition adjustable Carnot battery) y 10.1016/j.energy.2026.140352 | Título sin la palabra mezcla; el ajuste de composición implica mezcla |
| 2026-12-14 | Claude | B1c (y B1ht) | `"high glide" OR "high-glide"` | 10.3390/en17081981 (high-glide refrigerant mixtures) | Variante de deslizamiento |

**Efecto en el volumen.** Los términos agregados amplían B1c. Los conteos de la prueba de volumen del 11 de diciembre corresponden a la versión anterior y se repetirán con la búsqueda definitiva.

**Verificación del responsable.** Si en la prueba de recuperación algún estudio de control no aparece, se diagnostica la causa por estudio y se registra aquí cada término agregado.
