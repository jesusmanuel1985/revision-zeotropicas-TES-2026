# Cribado general por título y resumen (lotes G01 a G21)

## Corpus

| Componente | Registros |
|---|---|
| SP1, SP4, R-contexto y preprints de OpenAlex (SP1, SP4) más primarios de SP3 publicados después de 2020, sin las revisiones ya decididas en R01 | 3954 |
| Muestra aleatoria de la diferencia amplia menos estrecha de SP4 (prueba de sensibilidad, Enmienda 1d) | 100 |
| Preprints complementarios F2C-01 a F2C-09 (resúmenes de arXiv y OpenAlex en `f2c_resumenes.json`; tres sin resumen) | 9 |
| **Total** | **4063** |

Los primarios de SP3 publicados hasta 2020 quedan fuera por el año de corte de ebullición (equivale a `PUBYEAR > 2020` en la ecuación). Los de condensación de 2021 entran y se excluyen con E7 en el cribado.

## Lotes

- 21 lotes de 193 o 194 registros, en orden aleatorio (semilla 20261224), más 4 respuestas conocidas inyectadas sin marcar en cada uno (2 elegibles, 1 frontera, 1 no elegible, en rotación; cerca del 2 %).
- Asignación completa en `asignacion_lotes.csv` (columna `tipo`: corpus, muestra_SP4dif, complementario, inyectado_*).
- Las respuestas conocidas que caen de forma natural en un lote también se evalúan.

## Carpeta aislada

`~/cribado_aislado_zeotropicas_TES/Gnn/`, una por lote, con las mismas opciones que R01 (`--safe-mode --restricted`, permisos que niegan el repositorio y `~/.claude`). Instrucciones efectivas, permisos y órdenes en `constancia/`.

## Calibración con G01

La primera corrida de G01 (2026-12-24, instrucciones v1) pasó la validación, pero la sesión declaró seis criterios propios donde las instrucciones dejaban margen. El investigador los resolvió y se agregaron a las instrucciones v2 de los 21 lotes.

| Caso | Decisión |
|---|---|
| Fluido con aceite lubricante | Se juzga solo el refrigerante: puro con aceite es E2, mezcla zeotrópica con aceite sigue el árbol (v3) |
| Mezcla de gases sin cambio de fase (Brayton) | E2 |
| Estudio solo de materiales de almacenamiento (PCM, sales) sin ciclo | E4 |
| Transferencia de calor supercrítica de mezclas | E4 |
| Volumen de actas (Conference review) | E1 |
| Refrigeración o aire acondicionado sin calefacción, medido o simulado | E6 |

G01 se corrió de nuevo con la v2. La v2 trataba todo fluido con aceite como puro, lo que excluía mezclas zeotrópicas cuyo resumen menciona el aceite. Se corrigió en la v3 y G01 se corrió por tercera vez. Las corridas v1 y v2 quedan en `calibracion_G01_v1/` y `calibracion_G01_v2/` con sus instrucciones.

## Pasos

1. Correr G01 solo: `bash ~/cribado_aislado_zeotropicas_TES/ejecutar_lotes.sh G01 G01`.
2. Validar: `python3 -I herramientas/revisar_lotes_cribado.py`. Revisa formato, citas, respuestas conocidas y la alarma de recalibración (dos o más elegibles fallados en un lote).
3. Si G01 está bien, correr el resto: `bash ~/cribado_aislado_zeotropicas_TES/ejecutar_lotes.sh G02 G21`, y validar.
4. Después: estabilidad (50 registros re-corridos en otra fecha), muestra de 200 para el segundo modelo y muestra A de 40 registros para el investigador.

## Estabilidad

El 2026-12-28 se re-corrieron 50 registros al azar (semilla 20261228) con las instrucciones v3, en la carpeta aislada `S01_estabilidad` (`herramientas/preparar_estabilidad.py`). La concordancia de decisión fue 49/50 (98 %), sobre el mínimo de 95 % del protocolo. Muestra, salida y comparación en `estabilidad/`.
