# Diccionario del formulario de extracción · v0.3

Versión 0.3 del 11 de diciembre de 2026 (protocolo v1.3): dos campos de deslizamiento y campo `cubierto_por_revision` en SP3. La versión 0.2 del 10 de diciembre de 2026 Aplica los once cambios del piloto del formulario (`piloto/informe_piloto_formulario.md`).
La versión 0.1 queda en el historial de git.

Hay dos formularios:
- `formulario_extraccion.csv` para SP1, SP2 y SP4 (estudios de sistemas y ciclos);
- `formulario_SP3.csv` para SP3 (revisiones y estudios primarios de transferencia de calor). Es el cambio 9.

## Reglas generales

1. **Una fila por estudio** (cambio 1). Si compara varias configuraciones o mezclas, se listan todas separadas por punto y coma. Los indicadores se reportan para el mejor caso con mezcla y para el caso de referencia.
2. **Valores para datos ausentes** (cambios 8 y 11):
   - `no reportado`: el estudio no da el dato;
   - `no reportado (calculable)`: no lo da, pero se puede calcular con REFPROP o CoolProp a partir de la mezcla, la composición y la presión;
   - `no reportado en texto (ver figura N)` o `(ver tabla N)`: el dato solo está en una figura o tabla extensa. No se leen valores de figuras sin marcarlos;
   - `n.a.`: no aplica a ese estudio.
3. **Deslizamiento en dos campos.** `deslizamiento_evap_K` y `deslizamiento_cond_K`, a la presión de evaporación y de condensación. Si el estudio solo informa uno, el otro queda `no reportado`.
4. **Deslizamiento calculado.** Cuando el deslizamiento es calculable, se calcula en la síntesis como paso declarado, con la fuente de propiedades indicada. Nunca se mezcla en la misma columna un valor reportado con uno calculado sin marcarlo.

## Formulario principal (SP1, SP2, SP4)

Solo se describen los campos nuevos o cambiados en v0.2.

| Campo | Valores | Cambio |
|---|---|---|
| `ubicacion_mezcla` | `bomba de calor`, `ciclo de potencia`, `ambos`, con la composición en cada uno (ej. `ambos; HP 0,59/0,41; ORC 0,89/0,11`) | 2 |
| `integracion_termica` | `sí (fuente a T °C)` o `no`. Indica si la batería usa calor residual, lo que hace que la eficiencia de ida y vuelta no sea comparable con sistemas sin integración | 7 |
| `validacion` | `datos medidos propios`, `datos medidos de otros`, `otra simulación`, `ninguna` | 6 |
| `P2_modelo_htc` | una de las categorías de abajo | 3 y 4 |
| `reconoce_limitacion_htc` | `sí` con una cita breve, o `no`. Indica si el estudio reconoce que el coeficiente de mezclas difiere del de fluidos puros | 5 |

### Categorías de `P2_modelo_htc`

| Código | Significado |
|---|---|
| 1a | No calcula el coeficiente: diferencia de temperatura mínima (pinch) fija |
| 1b | No calcula el coeficiente: U o UA fijo, usado para dimensionar |
| 2 | Correlación de fluido puro aplicada con propiedades de mezcla |
| 3 | Corrección por mezcla en ebullición (Schlünder, Thome-Shakir u otra) |
| 4 | Método de equilibrio (Silver, Bell-Ghaly) |
| 5 | Modelo de película con transferencia de masa (Colburn-Drew, Maxwell-Stefan) |
| 6 | Correlación propia de mezclas ajustada con datos |
| 7 | Simulación numérica detallada (CFD u otra) |
| 8a | Medición de coeficiente local |
| 8b | Medición de coeficiente global o UA |

Un estudio puede tener más de un código (ej. `1a; 1b` si usa pinch fijo para el ciclo y U fijo para el costo).

## Formulario SP3 (cambios 9 y 10)

| Campo | Valores |
|---|---|
| `tipo_documento` | `revisión` o `primario` |
| `fenomeno` | `ebullición en piscina`, `ebullición en flujo`, `condensación`, `caída de presión` (puede haber más de uno) |
| `geometria` | tubo liso, microaletas, placas, minicanal u otra, con diámetro |
| `metodo_busqueda_declarado` | `sí` con bases y fecha, o `no`. Solo revisiones |
| `n_estudios_revisados` | número, o `no reportado`. Solo revisiones |
| `modelos_o_correlaciones` | nombres de los modelos o correlaciones revisados, propuestos o comparados |
| `categoria_modelo` | códigos 2 a 8b de la tabla anterior |
| `fluidos_composiciones` | mezclas y composiciones de los datos (cambio 10) |
| `condiciones_datos` | presión o temperatura de saturación, flujo másico, flujo de calor (cambio 10) |
| `rango_deslizamiento_K` | rango de deslizamiento de los datos |
| `origen_deslizamiento` | `reportado` o `calculado (fuente de propiedades)` |
| `desempeno_correlaciones` | error medio que informa el estudio, si lo hay |
| `vacios_declarados` | vacíos que declaran los autores |
| `cubierto_por_revision` | Solo estudios primarios. ID de la revisión de SP3 que ya lo cubre, o `no`. Se usa si no hay año de corte (C8 < 800) |
