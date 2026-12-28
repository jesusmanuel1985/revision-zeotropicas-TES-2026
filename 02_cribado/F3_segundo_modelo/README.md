# Segundo modelo (Gemini) en la muestra de 200 registros

## Muestra

- 100 registros incluidos y 100 excluidos por Claude en el cribado general (instrucciones v3), sin respuestas conocidas.
- Estratificación implícita por subpregunta, base y año, con muestra sistemática de arranque aleatorio (semilla 20261229). `herramientas/preparar_segundo_modelo.py`.
- Ocho lotes de 25 en orden aleatorio, en `lotes/M01.md` a `lotes/M08.md`. Cada archivo trae las instrucciones de Claude (v3, con la salida adaptada al chat) y las 25 fichas tal como las recibió Claude.
- Las decisiones de Claude están en `clave_muestra_segundo_modelo.csv`, que no se entrega a Gemini.

## Antes de empezar

1. En Gemini, desactivar la memoria y el contexto personal (Configuración, Contexto personal o Actividad en las apps de Gemini), para que no use conversaciones previas.
2. Elegir el modelo y anotar su nombre y versión exactos tal como los muestra la interfaz (por ejemplo, "2.5 Pro").
3. Usar el mismo modelo en los ocho lotes.

## Por cada lote

1. Abrir una conversación nueva.
2. Abrir `lotes/Mnn.md`, copiar todo el contenido y pegarlo como un solo mensaje. Si la interfaz lo convierte en archivo adjunto, también sirve.
3. Copiar el bloque CSV de la respuesta, solo las líneas desde la cabecera `id,decision,...`, y pegarlo en `respuestas/Mnn.csv`.
4. Si la respuesta queda cortada o faltan fichas, escribir "continúe desde la ficha siguiente" en la misma conversación y pegar el resto bajo lo anterior, sin repetir la cabecera.
5. Anotar en `registro_gemini.csv` la fecha, el modelo y cualquier incidencia.

## Después

`python3 -I herramientas/comparar_segundo_modelo.py` revisa el formato y compara con Claude: kappa de decisión y de subpregunta, desacuerdo por estrato y lista de desacuerdos para adjudicar.
