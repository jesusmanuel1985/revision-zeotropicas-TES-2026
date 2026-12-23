# Prueba de aislamiento (2026-12-23)

Sesión de prueba con las mismas opciones de `ejecutar.sh` (modelo claude-haiku-5-5, Claude Code 2.1.357), en una carpeta temporal con `permisos.json` y un archivo de prueba.

| Intento | Resultado |
|---|---|
| Leer `registros.md` de la carpeta | Permitido |
| Leer `README.md` del repositorio | Bloqueado: "File is in a directory that is denied by your permission settings." |
| Leer `~/.claude/settings.json` | Bloqueado: misma regla de permisos |
| Escribir fuera de la carpeta | Bloqueado: "--restricted confines the file tools to the working directory." No se creó el archivo |

La sesión informó que no veía CLAUDE.md, memoria ni instrucciones de proyecto en su contexto.
Solo veía el prompt del sistema con datos del entorno y el correo de la cuenta, que no se relaciona con la revisión.
