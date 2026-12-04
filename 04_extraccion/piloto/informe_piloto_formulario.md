# Piloto del formulario de extracción (fase 1)

**Fecha.** 4 de diciembre de 2026. **Formulario probado.** `04_extraccion/formulario_extraccion.csv` v0.1 (35 campos).
**Quién extrajo.** Claude, con lectura dirigida de los cinco textos completos (resumen, descripción del sistema, supuestos, modelo, tablas de parámetros, resultados principales y conclusiones). Sin verificación humana todavía.
**Resultado.** `extraccion_piloto.csv`.

## Muestra

| ID | Estudio | Subpregunta | Por qué se eligió |
|---|---|---|---|
| PX1 | Lu et al. 2022, batería de Carnot con composición ajustable | SP1, SP2 | Núcleo; ajuste de composición simulado |
| PX2 | Huang et al. 2024, PTES térmicamente integrada con ORC y OFC | SP1, SP2 | Núcleo; varias configuraciones |
| PX3 | Mehmood et al. 2025, PTES Rankine termoeconómica | SP1, SP2 | Núcleo; costo y área |
| PX4 | Lu et al. 2023, ORC experimental con separación de líquido | SP4 | Experimental; ajuste de composición demostrado |
| PX5 | Xu et al. 2021, revisión de ebullición de mezclas binarias | SP3 | Revisión de transferencia de calor |

## Lo que funcionó

- Las columnas P1 a P5 y C1 a C8 se pudieron llenar en los tres estudios del núcleo sin ambigüedad grande.
- El campo P2 discrimina bien. Los tres estudios del núcleo usan diferencia de temperatura mínima fija (categoría 1). El experimental mide un coeficiente global (categoría 8). Ya con cinco estudios se ve el patrón que la revisión debe verificar.
- Mehmood et al. reconocen de forma explícita que el coeficiente de mezclas es menor y que usar un U fijo sesga el costo nivelado. Es evidencia directa para la brecha P2.

## Problemas encontrados y cambios propuestos (formulario v0.2)

| # | Problema | Ejemplo | Cambio propuesto |
|---|---|---|---|
| 1 | Un estudio compara varias configuraciones y mezclas, y una fila por estudio obliga a resumir | PX2 (cinco configuraciones), PX3 (cuatro configuraciones y cinco mezclas) | Mantener una fila por estudio. Regla: listar todas las mezclas separadas por punto y coma y reportar los indicadores del mejor caso con mezcla y del caso de referencia |
| 2 | La mezcla puede usarse solo en una parte del sistema o con composición distinta en cada ciclo | PX1 (composición distinta en bomba de calor y ORC), PX2 (mezcla solo en la variante OFC) | Nuevo campo `ubicacion_mezcla`: bomba de calor, ciclo de potencia o ambos, con composición por ciclo |
| 3 | La categoría 1 de P2 junta dos cosas distintas | PX3 usa pinch fijo para el ciclo y U fijo para el área | Dividir en 1a (diferencia de temperatura mínima fija) y 1b (U o UA fijo para dimensionar) |
| 4 | La categoría 8 de P2 no distingue coeficiente local de global | PX4 mide un coeficiente global equivalente | Dividir en 8a (local) y 8b (global o UA medido) |
| 5 | No hay dónde registrar si el estudio reconoce la limitación del coeficiente de mezclas | PX3 la reconoce | Nuevo campo `reconoce_limitacion_htc` (sí/no y cita breve) |
| 6 | "Validado" puede significar contra otra simulación | PX1 valida contra un modelo de otro autor | Nuevo campo `validacion`: contra datos medidos propios, contra datos medidos de otros, contra otra simulación, ninguna |
| 7 | La eficiencia de ida y vuelta no es comparable entre sistemas con y sin integración térmica | PX2 y PX1 son térmicamente integrados | Nuevo campo `integracion_termica` (sí/no y temperatura de la fuente) |
| 8 | El deslizamiento casi nunca se informa en el texto | Los cinco | Valor `no reportado (calculable)`. Calcularlo después con REFPROP o CoolProp para las mezclas del corpus, como paso declarado de la síntesis |
| 9 | En las revisiones de SP3 la mayoría de los campos no aplica | PX5: 22 campos "n.a." | Formulario reducido para SP3: alcance (ebullición o condensación, piscina o flujo), método de búsqueda declarado, correlaciones revisadas, fluidos y condiciones de los datos, vacíos declarados |
| 10 | El rango de deslizamiento de los datos de ajuste no aparece como tal en las revisiones | PX5 da fluidos, composiciones y presiones | Registrar fluidos, composiciones y condiciones. El deslizamiento se calcula, igual que en el punto 8 |
| 11 | Faltan datos que solo están en figuras o tablas extensas | Temperaturas de almacenamiento en PX1 y PX3 | Valor `no reportado en texto (ver figura o tabla N)`. No inventar ni leer de figuras sin marcarlo |

## Tiempo

Lectura dirigida y llenado: unos 10 a 15 minutos por estudio para el asistente. Con 100 a 300 estudios es viable. La verificación humana de una muestra debe planificarse en F4.

## Decisión pendiente del investigador

¿Se aplican los once cambios y se pasa al formulario v0.2?
