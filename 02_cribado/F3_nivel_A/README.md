# Nivel A de supervisión humana

## Muestra

- 40 registros de la muestra del segundo modelo en los que Claude y Gemini coincidieron en la decisión: 20 incluidos y 20 excluidos.
- Estratificación implícita por subpregunta y base, con muestra sistemática de arranque aleatorio (semilla 20261230). `herramientas/preparar_nivel_A.py`.
- Las decisiones de ambos modelos están en `clave_nivel_A.csv`, que el investigador no abre hasta terminar. El orden de presentación está en `orden_nivel_A.csv`.

## Ficha

- `imprimible/ficha_nivel_A.pdf`, con títulos y resúmenes traducidos al español por Claude solo para esta ficha (`imprimible/traducciones_es.json`), y el título original bajo cada traducción.
- La ficha no muestra ninguna decisión. El investigador decide cada registro con el árbol de las instrucciones v3.

## Después

Las respuestas del investigador se transcriben a `respuestas_investigador.csv` y se comparan con la decisión concordante. Con 40 registros y ningún error, el límite superior unilateral del 95 % de la tasa de error concordante es 7,5 %.
