# Criterios de cribado de la fase 0 (revisiones previas)

**Fecha de fijación:** 2026-12-04, antes de cribar.
**Propósito:** decidir qué revisiones de las búsquedas exploratorias E1–E3 entran a la tabla de solapamiento de F0.
**Aplicación:** cribado por título, resumen y palabras clave. Una sola persona (Claude, asistente de IA, a pedido del investigador). Las decisiones las verifica el investigador sobre una muestra (ver al final).
**Regla de duda:** ante duda, incluir.

## Inclusión

Un registro se incluye si cumple I1 e I2.

- **I1 · Es una revisión de literatura**: narrativa, sistemática, de alcance, bibliométrica o basada en datos de la literatura. Un estudio primario (experimento, simulación o caso) no cuenta, aunque la base lo clasifique como *Review*.
- **I2 · Su alcance se cruza con el tema** en al menos un eje, como tema central o como sección sustantiva:
  - **Eje A · Mezclas como fluido de trabajo**: mezclas zeotrópicas (o mezclas con deslizamiento de temperatura) en ciclos termodinámicos: bombas de calor, ORC y otros ciclos de potencia, refrigeración por cascada automática o ciclos con regulación de composición.
  - **Eje B · Fenómenos de las mezclas**: ebullición, condensación, transferencia de calor, separación o regulación de composición de mezclas zeotrópicas o binarias de refrigerantes y fluidos de trabajo.
  - **Eje C · Almacenamiento por ciclos térmicos**: baterías de Carnot, PTES o almacenamiento termomecánico que usa bombas de calor y motores térmicos.

## Nivel de solapamiento (solo incluidos)

- **Nivel 1 · directo**: cruza A o B con C (mezclas en almacenamiento por ciclos térmicos).
- **Nivel 2 · temático**: A, B o C es el **tema central** de la revisión.
- **Nivel 3 · marginal**: A, B o C es una **sección sustantiva** de una revisión más amplia.

Los niveles 1 y 2 se leen a texto completo para la tabla de solapamiento. El nivel 3 se registra con los datos del resumen.

## Exclusión (un código por registro)

- **X1 · No es revisión**: estudio primario, aunque esté indexado como revisión.
- **X2 · Falso positivo de vocabulario o dominio ajeno**: la palabra mezcla tiene otro sentido (aceite y refrigerante, nanorrefrigerantes, gotas, gases ultrafríos, separación o reciclaje de refrigerantes, propiedades de mezclas con lubricante) o el dominio no es de ciclos térmicos (química, física, criogenia de gas natural o hidrógeno, combustión).
- **X3 · Mezclas no centrales**: revisión de fluidos de trabajo, refrigerantes o ciclos que menciona las mezclas solo como una opción más, sin analizar su comportamiento zeotrópico (deslizamiento, composición o transferencia de calor), y que no cumple el eje C.
- **X4 · Almacenamiento fuera del eje C**: almacenamiento que no usa ciclos de bomba de calor y motor térmico (aire líquido o comprimido, termoquímico, materiales de cambio de fase, sales fundidas, almacenamiento térmico sin ciclo) y que no cumple los ejes A o B.

## Verificación

- El investigador revisa a ciegas una muestra del 20 % de las decisiones (estratificada: incluidos y cada código de exclusión), sin ver la decisión original.
- Se informa el acuerdo observado y kappa. Si el desacuerdo se concentra en un código, se refina el criterio y se recriban los registros afectados.

---

## Refinamiento v1.1 (2026-12-04, después de la verificación a ciegas)

Origen: desacuerdos concentrados en la verificación humana de la muestra (ver `verificacion_informe.md`). Las reglas se aplicaron a todo el conjunto, no solo a la muestra.

- **R1 · Orden de los códigos de exclusión.** Primero se decide si es una revisión. Si no lo es, el código es X1 aunque además sea de otro dominio. Después X2, X4 y X3, en ese orden.
- **R2 · Límite entre nivel 3 y X3.**
  - Nivel 3 si el resumen nombra las mezclas (o las mezclas binarias como factor) entre los temas que la revisión cubre, en bombas de calor, ORC, ciclos de potencia o transferencia de calor con cambio de fase.
  - X3 si las mezclas no aparecen, aparecen solo de pasada o solo como trabajo futuro.
  - Las revisiones de **sustitución de refrigerantes en refrigeración y aire acondicionado** quedan en X3 salvo que analicen el comportamiento zeotrópico (deslizamiento, fraccionamiento o composición) o que las mezclas sean su tema principal.
- **R3 · Pares de absorción.** En los ciclos de absorción, el par refrigerante-absorbente no cuenta como mezcla zeotrópica del tema: X2.
- **R4 · Nivel en el eje C.** Nivel 2 si el objeto declarado (título o resumen) es la batería de Carnot o PTES, aunque mencione aire líquido o comprimido como variantes. Nivel 3 si el objeto es el almacenamiento termomecánico en general y PTES es una familia más.
- **R5 · Decisiones de la muestra.** En los 45 registros verificados se adopta la decisión del investigador.
