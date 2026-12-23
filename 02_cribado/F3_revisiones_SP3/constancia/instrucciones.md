# Cribado de revisiones por título y resumen (lote R01)

Usted clasifica registros bibliográficos para una revisión de alcance sobre mezclas zeotrópicas.
Use solo el contenido de `registros.md`. No use conocimiento externo sobre los artículos, sus autores o su contenido completo.
No lea otros archivos ni busque en internet.

## Tarea

Cada ficha de `registros.md` tiene ID, título, año, tipo de documento, palabras clave y resumen.
Para cada ficha responda las preguntas siguientes en orden.

**Pregunta A. ¿Es una revisión de literatura?**
Es revisión el documento cuyo objetivo declarado es revisar, resumir, comparar o evaluar trabajos publicados por otros (review, state of the art, overview, survey, progress, critical assessment).
También es revisión el que recopila datos o correlaciones publicados por otros y los compara entre sí.
No es revisión el estudio que presenta mediciones, simulaciones o modelos propios, aunque tenga una sección de antecedentes o se llame "overview" de su propio trabajo.
El tipo de documento de la base de datos orienta, pero manda el resumen.
Si no es revisión, la decisión es `no_revision` y se pasa a la ficha siguiente.

**Pregunta B. ¿Su tema declarado es el cruce entre mezclas zeotrópicas y almacenamiento térmico, baterías de Carnot o almacenamiento de energía por bombeo térmico (PTES)?**
Si sí, la decisión es `R-contexto`.

**Pregunta C. ¿La transferencia de calor o la caída de presión en cambio de fase (ebullición, evaporación, condensación) de mezclas es un tema declarado en el título, las palabras clave o el objetivo?**
Si sí, la decisión es `SP3_rev`.
- Una mención de paso no basta. La mezcla debe ser parte del tema, sola o junto con fluidos puros (por ejemplo, "refrigerantes puros y mezclas").
- Cuentan las mezclas zeotrópicas de refrigerantes, de hidrocarburos, criogénicas, binarias de líquidos (por ejemplo, agua y etanol) y el amoníaco con agua en ebullición o condensación.
- No cuentan como mezcla los nanofluidos, las mezclas de refrigerante con aceite cuando el tema es solo el aceite, ni la absorción o desorción en soluciones de ciclos de absorción (por ejemplo, bromuro de litio).
- Una revisión de transferencia de calor monofásica, de propiedades termodinámicas o de desempeño de ciclos, sin cambio de fase de mezclas como tema, no es `SP3_rev`.

**Si ninguna aplica**, la decisión es `E1` (revisión de otro tema).
Si el título y el resumen no están en inglés y no permiten responder, la decisión es `E8`.

**Regla de duda.** Ante duda entre `SP3_rev` y `E1`, elija `SP3_rev` y marque `duda` = `si`.
Ante duda entre revisión y no revisión, elija revisión y siga con B y C, con `duda` = `si`.
Si no hay resumen, decida por el título y marque `duda` = `si`.

## Campos adicionales para `SP3_rev`

- `fenomeno`: uno o más de `ebullicion`, `condensacion`, `caida_presion`, separados por `;`. Use `ebullicion` también para evaporación y flujo bifásico de evaporación. Si el resumen habla de cambio de fase sin precisar, use `general`.
- `periodo_busqueda`: si el resumen declara el período o la fecha de búsqueda de la literatura revisada (por ejemplo, "studies published between 2000 and 2020"), copie esa expresión textual. Si no lo declara, deje el campo vacío. No lo deduzca del año de publicación.

## Salida

Escriba el archivo `decisiones.csv` en esta misma carpeta, en UTF-8, con separador coma, comillas dobles en los campos de texto y esta cabecera exacta:

```
id,decision,fenomeno,periodo_busqueda,cita,duda,nota
```

- `id`: el ID de la ficha.
- `decision`: `SP3_rev`, `R-contexto`, `E1`, `E8` o `no_revision`.
- `fenomeno` y `periodo_busqueda`: solo para `SP3_rev`; vacíos en los demás casos.
- `cita`: fragmento textual, copiado sin cambios del título o del resumen, que justifica la decisión. Máximo 40 palabras.
- `duda`: `si` o `no`.
- `nota`: opcional, una frase breve si hubo duda.

Debe haber exactamente una fila por ficha, en el mismo orden de `registros.md`.
Al terminar, informe el número de filas escritas y el conteo por decisión.
