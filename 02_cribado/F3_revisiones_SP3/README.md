# Cribado de las revisiones de SP3 (lote R01)

Fija el año de corte de SP3 por fenómeno (ebullición y condensación) antes de cribar los estudios primarios (protocolo, sección de criterios).

## Lote

- 185 registros de la consulta de revisiones de SP3 (`B1ht AND B5 AND REV`, Scopus y WoS, deduplicados), más 2 estudios primarios de control de SP3 inyectados.
- Las 3 revisiones de control de SP3 ya están en el lote y actúan como respuestas conocidas naturales.
- Orden aleatorio con semilla 20261223, en `constancia/orden_lote.csv`.
- Se aplica solo la pregunta 1 del árbol (revisión, con R-contexto, SP3 o E1). Los registros que no son revisiones quedan como `no_revision` y se criban con los estudios primarios.
- Las 25 respuestas conocidas del protocolo se preparan para el cribado general. Este lote usa los 5 controles descritos arriba.

## Carpeta aislada

`~/cribado_aislado_zeotropicas_TES/R01_revisiones_SP3/`, fuera del repositorio y de OneDrive.
Contiene solo `instrucciones.md`, `registros.md`, `permisos.json` y `ejecutar.sh`.
La clave (`clave_lote_R01.csv`) queda en el repositorio.

La sesión se abre con `claude -p --safe-mode --restricted --strict-mcp-config`, herramientas Read y Write, reglas de permisos que niegan el repositorio y `~/.claude`, sin persistencia de sesión y sin memoria automática.
La prueba de aislamiento está en `constancia/prueba_aislamiento.md`.

## Pasos

1. Ejecutar `bash ejecutar.sh` en la carpeta aislada. Escribe `decisiones.csv`, `registro_corrida.json` y `constancia_entorno.txt`.
2. Copiar esos tres archivos a `salida/` y ejecutar `python3 -I herramientas/revisar_lote_R01.py`. Valida formato, citas textuales y controles, y produce `validacion_lote_R01.md` con las revisiones SP3 ordenadas por año para cada fenómeno.
3. Si falla un control de revisión, recalibrar las instrucciones antes de seguir.
4. Para las revisiones más recientes de ebullición y de condensación, leer el texto completo y anotar el año de búsqueda declarado (o el año de publicación menos uno).
5. Registrar los dos años de corte en `registro_decisiones.md` antes de cribar los estudios primarios.

## Resultado (2026-12-23)

- Lote R01: 62 revisiones SP3, 90 E1, 35 no revisiones, 5/5 controles acertados (`validacion_lote_R01.md`).
- Años de corte aprobados: **ebullición 2020** (F2-5303) y **condensación 2021** (F2-5709), con la regla de la Enmienda 3. Lectura en `textos_completos/indice_corte.csv`.
- Los PDF de `textos_completos/` no se versionan (derechos de autor).
