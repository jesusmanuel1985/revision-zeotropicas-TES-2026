# Insumo · modelos de transferencia de calor en cambio de fase de mezclas

Origen: texto que el investigador trajo de una búsqueda aparte (4 de diciembre de 2026). Las referencias clásicas se deben confirmar con la fuente original antes de citarlas.

**Uso en la revisión.** Sirve como marco conceptual y para definir las categorías del campo de extracción "modelo de transferencia de calor". Las referencias clásicas quedan fuera de la ventana temporal y no forman parte del corpus.

## Resumen del texto

- **Condensación.** El método riguroso es la teoría de película de Colburn y Drew, que resuelve a la vez transferencia de calor y de masa en la película de vapor. Para más de dos componentes se generaliza con las ecuaciones de Maxwell-Stefan (Toor; Krishna y Standart). El método de Silver y Bell-Ghaly es una aproximación de equilibrio: supone que el vapor sigue la curva de condensación en equilibrio y agrega la resistencia sensible del vapor, sin modelar explícitamente la transferencia de masa.
- **Ebullición nucleada.** El modelo de Schlünder parte del equilibrio de fases y de un balance de difusión en la interfaz. Obtiene el aumento local de la temperatura de saturación por el agotamiento del componente volátil y de ahí la penalización del coeficiente. La correlación de Thome y Shakir deriva de ese desarrollo y usa el rango de ebullición (deslizamiento).
- **Límite común.** Ningún modelo es puramente analítico. Siempre hay un parámetro de cierre ajustado con experimentos, como el coeficiente de transferencia de masa en el líquido de Schlünder o la turbulencia en la película.

## Complementos de Claude, para verificar

- El texto no trata la **ebullición en flujo**, que es la que ocurre en evaporadores de tubos y placas. Ahí el coeficiente combina una parte nucleada y una convectiva. Las correcciones por mezcla suelen aplicarse solo a la parte nucleada (enfoque de Thome y colaboradores). También hay métodos tipo Silver-Bell-Ghaly para evaporación convectiva.
- El texto se conecta con la crítica del director sobre la "degradación". En el enfoque de Schlünder, parte de la caída aparente del coeficiente se debe a que se define con la temperatura de saturación del seno del fluido, mientras que la fuerza impulsora real en la interfaz es menor. Es decir, la "degradación" depende en parte de cómo se define el coeficiente. Esto se contrasta con las revisiones del eje B en la fase 4.
- El límite común conecta con la brecha P2 de la propuesta. Si los parámetros de cierre se ajustaron con datos de mezclas de deslizamiento pequeño (menos de 10 K), su validez para 20 a 40 K no está probada. Dato a extraer: rango de deslizamiento de los datos con que se ajustó cada correlación.

## Categorías propuestas para el campo "modelo de transferencia de calor"

1. No calcula el coeficiente (diferencia de temperatura mínima o UA fijos).
2. Correlación de fluido puro aplicada con propiedades de mezcla.
3. Corrección por mezcla en ebullición nucleada (Schlünder, Thome-Shakir u otra).
4. Método de equilibrio en condensación o evaporación (Silver, Bell-Ghaly).
5. Modelo de película con transferencia de masa (Colburn-Drew, Maxwell-Stefan).
6. Correlación empírica específica de mezclas ajustada con datos propios.
7. Simulación numérica detallada (CFD u otra).
8. Medición experimental.

## Términos para la búsqueda

film theory, Colburn-Drew, Silver-Bell-Ghaly, equilibrium method, Schlünder, Thome-Shakir, Maxwell-Stefan, mass transfer resistance, boiling range, heat transfer degradation, mixture effect.
