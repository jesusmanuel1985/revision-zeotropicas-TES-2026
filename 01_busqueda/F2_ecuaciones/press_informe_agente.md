# Revisión PRESS 2015 · informe del agente independiente

**Revisor.** Agente de IA lanzado desde Claude Code (modelo Claude, Anthropic, misma familia que el ejecutor), sin el historial de trabajo y con instrucción de no abrir archivos del proyecto. Recibió solo la pregunta, los criterios, las ecuaciones de Scopus, Web of Science y OpenAlex, los resultados de la prueba de recuperación y la regla de gobernanza de términos.
**Fecha.** 15 de diciembre de 2026.
**Declaración del agente.** No abrió archivos, no ejecutó búsquedas y no consultó la web; trabajó con su conocimiento de la sintaxis de cada base. Marca "verificar" donde no está seguro.

Abreviaturas: **A** = agregado. **CE** = cambio estructural.

## 1. Traducción de la pregunta

- **1.1 Menor (A).** Falta el ciclo de compresión-resorción con amoníaco-agua y los ciclos Goswami y Uehara: `"compression-resorption" OR "compression resorption" OR "resorption heat pump*" OR "absorption-compression heat pump*" OR "hybrid absorption-compression" OR osenbr* OR "Goswami cycle*" OR "Uehara cycle*"`.
- **1.2 Menor (A).** Falta el ciclo de Lorenz: `"Lorenz cycle*" OR "Lorentz cycle*"`.
- **1.3 Menor (A).** Faltan mezclas nombradas por sus componentes: `( ( CO2 OR "carbon dioxide" OR R744 ) W/3 ( mixture* OR blend* ) ) OR ( ( propane OR isobutane OR butane OR pentane OR isopentane OR R290 OR R600a OR R1270 OR siloxane* ) W/3 ( mixture* OR blend* ) )`.
- **1.4 Sugerencia (CE, no recomendado).** SP1 no exige ciclo; problema de precisión que se resuelve en el cribado. Mantener.
- **1.5 Sugerencia (A, requiere decidir alcance).** Almacenamiento en frío: `"cold storage" OR "cold thermal energy storage" OR "cool storage" OR "chilled water storage"`.
- **1.6 Menor (A).** Ampliar control de composición: `composition W/2 ( ... OR control* OR variab* OR separat* )`, `"variable composition"`, `"composition-adjustable"`.

## 2. Operadores booleanos y de proximidad

- **2.1 Crítico (corrección de error).** En WoS, #13 = #12 AND #8 hereda el límite de año de #12; las revisiones de SP3 quedarían limitadas por fecha, a diferencia de Scopus. Cambio: `#13 = #10 AND #11 AND #8`.
- **2.2 Menor.** `PUBYEAR > X` en Scopus equivale a `PY=(X+1)-2026` en WoS. Documentar el tratamiento de los registros Early Access.
- **2.3 Sugerencia.** W/n y NEAR/n son equivalentes en lo esencial; diferencias menores explican parte de la diferencia de conteos.
- **2.4 Sin problema.** Anidamiento y precedencia correctos.

## 3. Encabezamientos de materia

- **3.1** No aplica en sentido estricto. Documentar que `TITLE-ABS-KEY` incluye INDEXTERMS y `TS=` incluye Keywords Plus.
- **3.2 Sugerencia.** Revisar los INDEXTERMS de 2 o 3 registros de control y agregar como texto libre los términos que falten.

## 4. Búsqueda en texto libre

- **4.1 Crítico/menor (A).** Los códigos sin guion (`R407C`) probablemente no recuperan "R-407C". Agregar las formas con guion entre comillas y `"HFC-407C"`.
- **4.2 Menor (A).** Faltan códigos R4xx usados en bombas de calor y ORC: R407A, R407H, R436A, R436B, R441A, R442A, R444A, R444B, R445A, R446A, R447A, R447B, R450A, R451A, R451B, R453A, R456A, R460A, R466A, R469A, R470A, R471A, R472A, R474A (verificar cada uno). Antiguos opcionales. Documentar la exclusión deliberada de R410A.
- **4.3 Menor (A).** `"mixed refrigerant*" OR "refrigerant blend*" OR ( ( binary OR multicomponent OR "multi-component" OR ternary OR quaternary ) W/2 ( "working fluid*" OR refrigerant* ) )`. Decidir "near-azeotrop*".
- **4.4 Menor (A).** `( glide W/3 ( temperature OR match* OR evaporat* OR condens* OR heat ) ) OR "temperature gliding"`.
- **4.5 Menor (A).** Variantes de amoníaco-agua: `"aqua-ammonia" OR "aqua ammonia" OR "NH3-water" OR "H2O-NH3" OR "H2O/NH3" OR "water/ammonia"`; verificar el guion largo; Kalina `"KCS-11" OR "KCS-34"` (opcional).
- **4.6 Menor (A).** Forma genérica de almacenamiento en B2: `( ( thermal OR heat OR "hot water" OR latent OR sensible OR thermochemical ) W/3 storage ) OR "heat accumulator*" OR "thermal accumulator*" OR "steam accumulator*" OR "buffer tank*" OR "buffer storage" OR "hot water tank*" OR "thermal stratification" OR "pumped heat" OR "electro-thermal energy storage" OR "electrothermal energy storage" OR ETES OR "power-to-heat-to-power" OR "Rankine batter*" OR "Lamm-Honigmann" OR "absorption storage" OR "absorption thermal storage" OR "absorption energy storage" OR "seasonal storage" OR "borehole thermal" OR "aquifer thermal" OR PCM OR PCMs OR "latent storage" OR "sand batter*" OR "particle storage"`. Evitar PHES y TES sueltos.
- **4.7 Menor (A).** B3e: `kalina OR rankine OR "trilateral flash" OR "organic flash" OR "heat pump water heater*" OR "water heater*" OR "heat pump dryer*" OR "compression-resorption" OR "transcritical cycle*" OR "Lorenz cycle*"`.
- **4.8 Menor (A).** B4e: `"field test*" OR "field trial*" OR "field measurement*" OR monitoring OR "test stand*" OR "test loop*" OR testbed* OR "test bed*" OR "test apparatus" OR "pilot-scale" OR "pilot scale" OR "demonstration plant" OR "drop-in test*"`.
- **4.9 Menor (A).** B5: título `vapori* OR dryout OR "critical heat flux"`; frases `"evaporation heat transfer" OR "flow condensation" OR "condensation pressure drop" OR "evaporation pressure drop" OR "Bennett-Chen" OR "Silver-Bell" OR "Bell-Ghaly" OR "Schluender" OR "diffusion resistance" OR "concentration boundary layer" OR "void fraction" OR "flow pattern*"`; B1ht opcional `mixture* W/3 ( boiling OR condens* OR evaporat* )` con prueba de volumen.
- **4.10 Sugerencia.** Variantes ortográficas cubiertas.

## 5. Ortografía, sintaxis y números de línea

- **5.1 Crítico.** Mismo error de #13.
- **5.2 Menor.** Nombres con paréntesis, como R1234ze(E), siempre entre comillas.
- **5.3 Sugerencia (A).** Agregar `Schluender`.
- **5.4 Sugerencia (A).** En WoS, agregar variantes con guion de frases clave: `"phase-change material*"`, `"thermal-energy storage"`, `"heat-pump*"`.
- **5.5 Sin error.** Comodines dentro de comillas aceptados.
- **5.6 Sugerencia.** Registrar los índices de la Core Collection; WoS no incluye preprints.
- **5.7 Menor.** Alinear OpenAlex con B1c (mixed refrigerant, refrigerant blend, zeotrope, multicomponent, códigos y variantes de amoníaco-agua). Verificar que los preprints de SSRN y Research Square lleven `type:preprint`.

## 6. Límites y filtros

- **6.1 Aceptable.** B5 restringido al título, compensado por frases; aplicar 4.9.
- **6.2 Menor.** Variante estrecha de SP4: hacer una prueba de sensibilidad (amplia NOT estrecha, muestra aleatoria de unos 100 registros, proporción de relevantes). Las adiciones de 4.7 y 4.8 la mitigan.
- **6.3 Aceptable (A).** Filtro de revisión: `"advances in" OR "progress in" OR perspective* OR "status and prospects" OR "challenges and opportunities" OR roadmap`. No usar DOCTYPE(cr).
- **6.4 Sin problema.** Sin filtros accidentales.

## Veredicto del agente

**Revisión requerida (acotada).** Estrategia sólida y validada (32/32). Un error de líneas en WoS (#13) y omisiones de recuperación corregibles con agregados.

Cambios prioritarios según el agente:
1. Corregir #13 en WoS.
2. Códigos de refrigerante con guion y faltantes.
3. Términos de población que faltan (mixed refrigerant, compresión-resorción, Lorenz, mezclas con CO2 y de hidrocarburos, multicomponente cerca de working fluid).
4. Ampliar B3e y B4e en SP4, y prueba de sensibilidad entre variantes.
5. Forma genérica de almacenamiento en B2.
