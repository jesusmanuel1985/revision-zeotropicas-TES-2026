# Piloto de criterios de elegibilidad (fase 1)

**Para qué sirve.** Probar si los criterios del protocolo v0.3 se entienden y se aplican sin ambigüedad.
Regla del marco: si el piloto genera **más de dos dudas**, se reescriben los criterios antes del registro.
No se mide quién acierta. Se buscan los puntos donde los criterios no alcanzan.

**Muestra.** Diez estudios de la colección inicial, sorteados por estratos (núcleo, contexto de almacenamiento, ciclos experimentales, ciclos simulados, fenómenos de transferencia de calor, periféricos y revisiones) con semilla 20261204. Se presentan en orden aleatorio en `fichas_piloto.md`.

**A ciegas.** Claude ya registró sus decisiones en `respuestas_claude_NO_ABRIR.csv` (guardadas en git antes de su evaluación). No abra ese archivo ni `clave_piloto.csv` hasta terminar.

## Qué hacer

1. Lea cada ficha de `fichas_piloto.md`. Use solo el título, las palabras clave y el resumen. No abra los PDF.
2. Llene `respuestas_investigador.csv`:

| Columna | Valores |
|---|---|
| `decision` | `incluir` o `excluir` |
| `subpregunta` | Si incluye: `SP1` (almacenamiento térmico con mezcla), `SP3` (revisión de transferencia de calor de mezclas) o `SP4` (bomba de calor u ORC experimental con mezcla) |
| `codigo_exclusion` | Si excluye: un solo código, `E1` a `E5` |
| `duda` | `sí` si los criterios no le permitieron decidir con seguridad; `no` si fue claro |
| `comentario` | Breve. Sobre todo, por qué dudó |

## Criterios (protocolo v0.3, sección 5)

**Inclusión**
- **I1 · Tipo.** SP1, SP2 y SP4: estudio primario en revista o actas revisadas. SP3: revisión sobre transferencia de calor o caída de presión en cambio de fase de mezclas.
- **I2 · Fluido.** Al menos un caso usa una mezcla zeotrópica como fluido de trabajo de un ciclo de compresión de vapor o de potencia (incluye amoníaco-agua en Kalina o ZeoPTES).
- **I3 · Contexto SP1.** Hay almacenamiento térmico conectado al ciclo con mezcla.
- **I4 · Contexto SP4.** Bomba de calor u ORC con mezcla y datos medidos en banco o instalación.

**Exclusión** (un solo código, en este orden)
- **E1 · Tipo de documento.** Editorial, errata, resumen sin texto, o revisión fuera de SP3.
- **E2 · No es mezcla zeotrópica de trabajo.** Fluido puro, azeótropo, par de absorción o mezcla solo como fluido secundario.
- **E3 · Deslizamiento despreciable.** Mezcla casi azeotrópica (menos de 1 K) tratada como fluido puro.
- **E4 · Fuera de contexto.** Sin almacenamiento térmico conectado (SP1) y sin datos experimentales de bomba de calor u ORC (SP4).
- **E5 · Sin texto completo.** No aplica en este piloto.

**Regla de duda.** Ante duda en título y resumen, se incluye.

## Después

Avise a Claude. Compara las dos planillas, cuenta las dudas de ambos y propone la versión 0.4 de los criterios si hace falta.
