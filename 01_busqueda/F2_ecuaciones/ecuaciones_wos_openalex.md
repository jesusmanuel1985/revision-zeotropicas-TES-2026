# Ecuaciones de Web of Science y OpenAlex (fase 2)

Traducción de los bloques de Scopus validados con los conjuntos de control (`../F2_control/`). Generado por `herramientas/ecuaciones_wos_openalex.py`.

## Web of Science Core Collection · búsqueda avanzada, línea por línea

Pegar cada línea por separado en *Advanced search*. Web of Science numera las líneas en el historial (#1, #2, ...). Si la numeración del historial no coincide con la de abajo, usar la del historial al combinar.

### #1 B1c

```
TS=( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*"
  OR "glide match*" OR "gliding temperature" OR "high glide" OR "high-glide"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) NEAR/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) NEAR/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( composition NEAR/2 ( adjust* OR regulat* OR tunab* OR shift* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary ) NEAR/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       NEAR/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A )
```

### #2 rama de transferencia de calor de B1ht

```
TS=( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" OR "ternary mixture*" )
  NEAR/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) )
```

### #3 B2

```
TS=( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat"
  OR "Carnot batter*" OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*"
  OR "thermally integrated" OR "storage tank*" OR thermocline* OR "packed bed*"
  OR "molten salt*" OR "phase change material*" OR "latent heat storage"
  OR "sensible heat storage" OR "hot water storage" OR "stratified tank*" OR "ice storage"
  OR "thermochemical storage" OR "thermochemical energy storage" OR "sorption storage"
  OR "sorption thermal storage" OR "compressed CO2 energy storage" OR CCES )
```

### #4 B3e

```
TS=( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*"
  OR "vapor compression" OR "vapour compression" )
```

### #5 B4e

```
TS=( experiment* OR "test rig*" OR "test bench*" OR "test facility"
  OR "experimental setup" OR "experimental set-up" OR prototype* OR "pilot plant" )
```

### #6 B5, frases en tema

```
TS=( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling"
  OR "boiling heat transfer" OR "pool boiling" OR "condensation heat transfer"
  OR "condensing heat transfer" OR "in-tube condensation" OR "mass transfer resistance"
  OR "film theory" OR ghaly OR shakir OR schlunder OR "Schlünder"
  OR "heat transfer degradation" OR "heat transfer deterioration"
  OR "two-phase pressure drop" OR "frictional pressure drop" )
```

### #7 B5, términos generales en título

```
TI=( boiling OR condens* OR evaporat* OR "heat transfer" OR "pressure drop"
  OR "phase change" OR "phase-change" OR "two-phase" )
```

### #8 filtro de revisión

```
DT=(Review) OR TI=( review OR overview OR "state of the art" OR "state-of-the-art"
  OR survey OR "systematic mapping" OR "scoping review" OR "meta-analys*" OR bibliometric*
  OR "research progress" OR "recent progress" OR "recent advances" OR "recent developments" )
  OR AK=( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* )
  OR AB=( "this review" OR "this paper reviews" OR "this article reviews" OR "this work reviews"
  OR "we review" OR "literature review" OR "comprehensive review" OR "critical review"
  OR "systematic review" OR "scoping review" )
```

### Combinaciones

| Línea | Combinación |
|---|---|
| #9 SP1 (y SP2) | `#1 AND #3` |
| #10 B1ht | `#1 OR #2` |
| #11 B5 | `#6 OR #7` |
| #12 SP3 primarios (agregar el límite de año de corte) | `#10 AND #11` |
| #13 SP3 revisiones | `#12 AND #8` |
| #14 SP4 (variante estrecha) | `#1 AND #4 AND #5` |
| #15 R-contexto | `#9 AND #8` |

### Resultados por línea en Web of Science

Web of Science muestra una sugerencia ortográfica (*Did you mean?*) que reemplaza ZeoPTES y varios códigos R4xx. No se aceptó: los conteos corresponden a las cadenas originales.

| Línea | Qué es | Resultados | Fecha | Observaciones |
|---|---|---|---|---|
| #1 | B1c, mezcla zeotrópica | 33681 | 2026-12-15 |  |
| #2 | Rama de transferencia de calor de B1ht | 828 | 2026-12-15 |  |
| #3 | B2, almacenamiento térmico | 147427 | 2026-12-15 |  |
| #4 | B3e, ciclo (estrecho) | 57028 | 2026-12-15 |  |
| #5 | B4e, experimental (estrecho) | 9271365 | 2026-12-15 | Bloque muy amplio (experiment* en todas las áreas); solo se usa combinado |
| #6 | B5, frases en tema | 63044 | 2026-12-15 |  |
| #7 | B5, términos generales en título | 295013 | 2026-12-15 |  |
| #8 | Filtro de revisión | 5010590 | 2026-12-15 | Sin errores de sintaxis; bloque amplio, solo se usa combinado |
| #9 | SP1: #1 AND #3 | 412 | 2026-12-15 | Ejecutada pegando el texto de #1 y #3 unidos con AND (equivalente) |
| #10 | B1ht: #1 OR #2 | 34378 | 2026-12-15 | La rama #2 agrega 697 registros a #1 |
| #11 | B5: #6 OR #7 | 324387 | 2026-12-15 |  |
| #12 | SP3 primarios: #10 AND #11 | 2350 | 2026-12-15 | Sin año de corte (Scopus: 2606) |
| #13 | SP3 revisiones: #12 AND #8 | 85 | 2026-12-15 | Scopus: 82 |
| #14 | SP4 estrecha: #1 AND #4 AND #5 | 927 | 2026-12-15 | Scopus: 953 (B1c anterior) |
| #15 | R-contexto: #9 AND #8 | 35 | 2026-12-15 | Scopus: 16 (B1c anterior) |

## Prueba de recuperación en Web of Science

Igual que en Scopus: *a* cuenta los estudios de control presentes; *b* los que encuentra la combinación. Ejecutar después de las líneas #1 a #15.

### W1a · SP1 presentes

```
DO=(10.1016/j.est.2026.120631 OR 10.1016/j.energy.2025.138972 OR 10.1016/j.enconman.2025.121009 OR 10.1016/j.applthermaleng.2024.124652 OR 10.1016/j.energy.2026.142356 OR 10.1002/ente.202502620 OR 10.1016/j.energy.2026.142944 OR 10.1016/j.energy.2024.133328 OR 10.1016/j.apenergy.2024.123693 OR 10.1016/j.enconman.2022.116117)
```

### W1b · SP1 recuperados

```
#9 AND DO=(10.1016/j.est.2026.120631 OR 10.1016/j.energy.2025.138972 OR 10.1016/j.enconman.2025.121009 OR 10.1016/j.applthermaleng.2024.124652 OR 10.1016/j.energy.2026.142356 OR 10.1002/ente.202502620 OR 10.1016/j.energy.2026.142944 OR 10.1016/j.energy.2024.133328 OR 10.1016/j.apenergy.2024.123693 OR 10.1016/j.enconman.2022.116117)
```

### W3a · SP3 presentes

```
DO=(10.1016/j.ijheatmasstransfer.2020.120570 OR 10.3390/en15062241 OR 10.3390/en16041951 OR 10.1016/j.enconman.2025.120562 OR 10.1016/j.applthermaleng.2026.130711 OR 10.3390/en18082074 OR 10.1016/j.applthermaleng.2026.132164 OR 10.1016/j.ijrefrig.2025.11.025 OR 10.1016/j.applthermaleng.2025.128465 OR 10.1016/j.ijheatmasstransfer.2026.129557 OR 10.1016/j.applthermaleng.2022.119418 OR 10.1016/j.ijthermalsci.2021.107090)
```

### W3b · SP3 recuperados

```
#12 AND DO=(10.1016/j.ijheatmasstransfer.2020.120570 OR 10.3390/en15062241 OR 10.3390/en16041951 OR 10.1016/j.enconman.2025.120562 OR 10.1016/j.applthermaleng.2026.130711 OR 10.3390/en18082074 OR 10.1016/j.applthermaleng.2026.132164 OR 10.1016/j.ijrefrig.2025.11.025 OR 10.1016/j.applthermaleng.2025.128465 OR 10.1016/j.ijheatmasstransfer.2026.129557 OR 10.1016/j.applthermaleng.2022.119418 OR 10.1016/j.ijthermalsci.2021.107090)
```

### W4a · SP4 presentes

```
DO=(10.1016/j.energy.2026.140352 OR 10.1016/j.energy.2025.137333 OR 10.1016/j.applthermaleng.2026.130721 OR 10.1016/j.ijrefrig.2024.11.034 OR 10.1016/j.ijrefrig.2025.01.008 OR 10.1016/j.csite.2026.107985 OR 10.1016/j.ijrefrig.2023.11.018 OR 10.3390/en17081981 OR 10.1016/j.enconman.2023.117540 OR 10.1016/j.energy.2022.126188)
```

### W4b · SP4 recuperados

```
#14 AND DO=(10.1016/j.energy.2026.140352 OR 10.1016/j.energy.2025.137333 OR 10.1016/j.applthermaleng.2026.130721 OR 10.1016/j.ijrefrig.2024.11.034 OR 10.1016/j.ijrefrig.2025.01.008 OR 10.1016/j.csite.2026.107985 OR 10.1016/j.ijrefrig.2023.11.018 OR 10.3390/en17081981 OR 10.1016/j.enconman.2023.117540 OR 10.1016/j.energy.2022.126188)
```

| Consulta | Qué mide | Resultado | Fecha |
|---|---|---|---|
| W1a | SP1 presentes | 10 | 2026-12-15 |
| W1b | SP1 recuperados | 10 | 2026-12-15 |
| W3a | SP3 presentes | 12 | 2026-12-15 |
| W3b | SP3 recuperados | 12 | 2026-12-15 |
| W4a | SP4 presentes | 10 | 2026-12-15 | incluye 10.1016/j.csite.2026.107985, ausente en Scopus |
| W4b | SP4 recuperados | 10 | 2026-12-15 |

**Conclusión (2026-12-15).** Las 15 líneas corrieron sin errores de sintaxis (se ignoró la sugerencia ortográfica de WoS). Recuperación: SP1 10/10, SP3 12/12, SP4 10/10. Pasa en Web of Science.

## OpenAlex · preprints

Búsqueda booleana en título y resumen (`title_and_abstract.search`), con filtro `type:preprint`. OpenAlex no admite proximidad ni comodines y aplica lematización, por lo que las ramas con proximidad de Scopus se traducen como frases o se omiten. La ejecuta Claude y registra fecha y conteos.

### OA-SP1

```
(zeotropic OR "non-azeotropic" OR nonazeotropic OR "temperature glide" OR "glide matching" OR "gliding temperature" OR "high glide" OR ZeoPTES OR Kalina OR "refrigerant mixture" OR "mixed working fluid" OR "mixture working fluid" OR "binary mixture" OR "ternary mixture" OR "composition adjustment" OR "composition adjustable" OR "ammonia-water" OR R407C OR R448A OR R449A OR R454B OR R454C OR R455A) AND ("thermal energy storage" OR "thermal storage" OR "heat storage" OR "Carnot battery" OR "pumped thermal" OR PTES OR "thermal battery" OR "thermally integrated" OR "storage tank" OR thermocline OR "packed bed" OR "molten salt" OR "phase change material" OR "latent heat storage" OR "sensible heat storage" OR "hot water storage" OR "thermochemical storage" OR "sorption storage")
```

### OA-SP3

```
(zeotropic OR "non-azeotropic" OR nonazeotropic OR "temperature glide" OR "glide matching" OR "gliding temperature" OR "high glide" OR ZeoPTES OR Kalina OR "refrigerant mixture" OR "mixed working fluid" OR "mixture working fluid" OR "binary mixture" OR "ternary mixture" OR "composition adjustment" OR "composition adjustable" OR "ammonia-water" OR R407C OR R448A OR R449A OR R454B OR R454C OR R455A) AND ("heat transfer coefficient" OR "flow boiling" OR "pool boiling" OR "boiling heat transfer" OR "condensation heat transfer" OR "in-tube condensation" OR "mass transfer resistance" OR "two-phase pressure drop" OR "film theory")
```

### OA-SP4

```
(zeotropic OR "non-azeotropic" OR nonazeotropic OR "temperature glide" OR "glide matching" OR "gliding temperature" OR "high glide" OR ZeoPTES OR Kalina OR "refrigerant mixture" OR "mixed working fluid" OR "mixture working fluid" OR "binary mixture" OR "ternary mixture" OR "composition adjustment" OR "composition adjustable" OR "ammonia-water" OR R407C OR R448A OR R449A OR R454B OR R454C OR R455A) AND ("heat pump" OR "organic Rankine" OR ORC OR "power cycle" OR "Rankine cycle" OR "vapor compression" OR "vapour compression") AND (experiment OR experimental OR "test rig" OR "test bench" OR "test facility" OR prototype OR "pilot plant")
```


### Prueba en OpenAlex (Claude, 2026-12-14)

| Consulta | Preprints que recupera | Controles |
|---|---|---|
| OA-SP1 | 22 | 3/3 preprints de control (2 TechRxiv, 1 DuEPublico) |
| OA-SP3 | 12 | sin preprints de control |
| OA-SP4 | 9 | 10.1016/j.csite.2026.107985 (artículo no indexado aún en Scopus) recuperado sin el filtro de preprint |

Volumen pequeño: los preprints se criban completos.
