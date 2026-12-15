# Ecuaciones definitivas (fase 2, con Enmienda 1 del 15 de diciembre de 2026)

Generado por `herramientas/ecuaciones_definitivas.py`. Reemplaza a las versiones de trabajo de `ecuaciones_wos_openalex.md` y del anexo del protocolo, que quedan como registro de las pruebas.

Cambios respecto de la versión probada: ver `../../07_enmiendas.md` (Enmienda 1). Todos son agregados de términos más la corrección de la línea de revisiones de SP3 en Web of Science, de modo que la prueba de recuperación con los conjuntos de control sigue siendo válida.

## Scopus · Advanced document search

### B1c

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*"
  OR "temperature gliding" OR "glide match*" OR "gliding temperature" OR "high glide" OR "high-glide"
  OR ( glide W/3 ( temperature OR match* OR evaporat* OR condens* OR heat ) )
  OR ZeoPTES OR kalina OR "Lorenz cycle*" OR "Lorentz cycle*"
  OR "refrigerant mixture*" OR "mixture refrigerant*" OR "mixed refrigerant*" OR "refrigerant blend*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) W/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( ( binary OR multicomponent OR "multi-component" OR ternary OR quaternary ) W/2 ( "working fluid*" OR refrigerant* ) )
  OR ( ( CO2 OR "carbon dioxide" OR R744 ) W/3 ( mixture* OR blend* ) )
  OR ( ( propane OR isobutane OR butane OR pentane OR isopentane OR R290 OR R600a OR R1270 OR siloxane* ) W/3 ( mixture* OR blend* ) )
  OR ( composition W/2 ( adjust* OR regulat* OR tunab* OR shift* OR control* OR variab* OR separat* ) )
  OR "variable composition"
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water"
         OR "aqua-ammonia" OR "aqua ammonia" OR "NH3-water" OR "H2O-NH3" OR "H2O/NH3" OR "water/ammonia" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR "compression-resorption" OR "compression resorption" OR "resorption heat pump*"
  OR "absorption-compression heat pump*" OR "hybrid absorption-compression" OR osenbr*
  OR "Goswami cycle*" OR "Uehara cycle*"
  OR R404A OR R407A OR R407C OR R407F OR R407H OR R417A OR R422D OR R427A OR R436A OR R436B OR R438A OR R441A OR R442A OR R444A OR R444B OR R445A OR R446A OR R447A OR R447B OR R448A OR R449A OR R450A OR R451A OR R451B OR R452A OR R452B OR R453A OR R454A OR R454B OR R454C OR R455A OR R456A OR R457A OR R459A OR R460A OR R463A OR R465A OR R466A OR R468A OR R469A OR R470A OR R471A OR R472A OR R474A
  OR "R-404A" OR "R-407A" OR "R-407C" OR "R-407F" OR "R-407H" OR "R-417A" OR "R-422D" OR "R-427A" OR "R-436A" OR "R-436B" OR "R-438A" OR "R-441A" OR "R-442A" OR "R-444A" OR "R-444B" OR "R-445A" OR "R-446A" OR "R-447A" OR "R-447B" OR "R-448A" OR "R-449A" OR "R-450A" OR "R-451A" OR "R-451B" OR "R-452A" OR "R-452B" OR "R-453A" OR "R-454A" OR "R-454B" OR "R-454C" OR "R-455A" OR "R-456A" OR "R-457A" OR "R-459A" OR "R-460A" OR "R-463A" OR "R-465A" OR "R-466A" OR "R-468A" OR "R-469A" OR "R-470A" OR "R-471A" OR "R-472A" OR "R-474A" OR "HFC-407C" )
```

### B1ht

```
( TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*"
  OR "temperature gliding" OR "glide match*" OR "gliding temperature" OR "high glide" OR "high-glide"
  OR ( glide W/3 ( temperature OR match* OR evaporat* OR condens* OR heat ) )
  OR ZeoPTES OR kalina OR "Lorenz cycle*" OR "Lorentz cycle*"
  OR "refrigerant mixture*" OR "mixture refrigerant*" OR "mixed refrigerant*" OR "refrigerant blend*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) W/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( ( binary OR multicomponent OR "multi-component" OR ternary OR quaternary ) W/2 ( "working fluid*" OR refrigerant* ) )
  OR ( ( CO2 OR "carbon dioxide" OR R744 ) W/3 ( mixture* OR blend* ) )
  OR ( ( propane OR isobutane OR butane OR pentane OR isopentane OR R290 OR R600a OR R1270 OR siloxane* ) W/3 ( mixture* OR blend* ) )
  OR ( composition W/2 ( adjust* OR regulat* OR tunab* OR shift* OR control* OR variab* OR separat* ) )
  OR "variable composition"
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water"
         OR "aqua-ammonia" OR "aqua ammonia" OR "NH3-water" OR "H2O-NH3" OR "H2O/NH3" OR "water/ammonia" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR "compression-resorption" OR "compression resorption" OR "resorption heat pump*"
  OR "absorption-compression heat pump*" OR "hybrid absorption-compression" OR osenbr*
  OR "Goswami cycle*" OR "Uehara cycle*"
  OR R404A OR R407A OR R407C OR R407F OR R407H OR R417A OR R422D OR R427A OR R436A OR R436B OR R438A OR R441A OR R442A OR R444A OR R444B OR R445A OR R446A OR R447A OR R447B OR R448A OR R449A OR R450A OR R451A OR R451B OR R452A OR R452B OR R453A OR R454A OR R454B OR R454C OR R455A OR R456A OR R457A OR R459A OR R460A OR R463A OR R465A OR R466A OR R468A OR R469A OR R470A OR R471A OR R472A OR R474A
  OR "R-404A" OR "R-407A" OR "R-407C" OR "R-407F" OR "R-407H" OR "R-417A" OR "R-422D" OR "R-427A" OR "R-436A" OR "R-436B" OR "R-438A" OR "R-441A" OR "R-442A" OR "R-444A" OR "R-444B" OR "R-445A" OR "R-446A" OR "R-447A" OR "R-447B" OR "R-448A" OR "R-449A" OR "R-450A" OR "R-451A" OR "R-451B" OR "R-452A" OR "R-452B" OR "R-453A" OR "R-454A" OR "R-454B" OR "R-454C" OR "R-455A" OR "R-456A" OR "R-457A" OR "R-459A" OR "R-460A" OR "R-463A" OR "R-465A" OR "R-466A" OR "R-468A" OR "R-469A" OR "R-470A" OR "R-471A" OR "R-472A" OR "R-474A" OR "HFC-407C" ) OR TITLE-ABS-KEY( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" OR "ternary mixture*" )
  W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) )
```

### B2

```
TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat"
  OR ( ( thermal OR heat OR "hot water" OR latent OR sensible OR thermochemical ) W/3 storage )
  OR "Carnot batter*" OR "pumped thermal" OR "pumped heat" OR PTES OR ZeoPTES OR "thermal batter*"
  OR "Rankine batter*" OR "electro-thermal energy storage" OR "electrothermal energy storage" OR ETES
  OR "power-to-heat-to-power" OR "thermally integrated" OR "storage tank*" OR "hot water tank*"
  OR "buffer tank*" OR "buffer storage" OR "heat accumulator*" OR "thermal accumulator*" OR "steam accumulator*"
  OR thermocline* OR "thermal stratification" OR "stratified tank*" OR "packed bed*" OR "molten salt*"
  OR "phase change material*" OR PCM OR PCMs OR "latent heat storage" OR "latent storage"
  OR "sensible heat storage" OR "hot water storage" OR "ice storage"
  OR "thermochemical storage" OR "thermochemical energy storage" OR "sorption storage" OR "sorption thermal storage"
  OR "absorption storage" OR "absorption thermal storage" OR "absorption energy storage" OR "Lamm-Honigmann"
  OR "seasonal storage" OR "borehole thermal" OR "aquifer thermal" OR "sand batter*" OR "particle storage"
  OR "compressed CO2 energy storage" OR CCES )
```

### B3e

```
TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR rankine OR kalina
  OR "vapor compression" OR "vapour compression" OR "trilateral flash" OR "organic flash"
  OR "heat pump water heater*" OR "water heater*" OR "heat pump dryer*" OR "compression-resorption"
  OR "transcritical cycle*" OR "Lorenz cycle*" )
```

### B4e

```
TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*" OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" OR "pilot-scale" OR "pilot scale" OR "demonstration plant"
  OR "field test*" OR "field trial*" OR "field measurement*" OR monitoring OR "test stand*" OR "test loop*"
  OR testbed* OR "test bed*" OR "test apparatus" OR "drop-in test*" )
```

### B5

```
( TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
  OR "condensation heat transfer" OR "condensing heat transfer" OR "in-tube condensation" OR "flow condensation"
  OR "evaporation heat transfer" OR "condensation pressure drop" OR "evaporation pressure drop"
  OR "mass transfer resistance" OR "diffusion resistance" OR "concentration boundary layer" OR "film theory"
  OR ghaly OR shakir OR schlunder OR "Schlünder" OR Schluender OR "Bennett-Chen" OR "Silver-Bell" OR "Bell-Ghaly"
  OR "heat transfer degradation" OR "heat transfer deterioration" OR "two-phase pressure drop" OR "frictional pressure drop"
  OR "void fraction" OR "flow pattern*" ) OR TITLE( boiling OR condens* OR evaporat* OR vapori* OR dryout OR "critical heat flux" OR "heat transfer"
  OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" ) )
```

### REV

```
( DOCTYPE( re ) OR TITLE( review OR overview OR "state of the art" OR "state-of-the-art" OR survey OR "systematic mapping"
    OR "scoping review" OR "meta-analys*" OR bibliometric* OR "research progress" OR "recent progress"
    OR "recent advances" OR "recent developments" OR "advances in" OR "progress in" OR perspective*
    OR "status and prospects" OR "challenges and opportunities" OR roadmap ) OR AUTHKEY( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* ) OR ABS( "this review" OR "this paper reviews" OR "this article reviews" OR "this work reviews" OR "we review"
    OR "literature review" OR "comprehensive review" OR "critical review" OR "systematic review" OR "scoping review" ) )
```

### Combinaciones

| Búsqueda | Combinación |
|---|---|
| SP1 (y SP2) | `B1c AND B2` |
| SP3 revisiones (sin límite de año) | `B1ht AND B5 AND REV` |
| SP3 primarios | `B1ht AND B5 AND PUBYEAR > [año de corte]` |
| SP4 (variante estrecha) | `B1c AND B3e AND B4e` |
| R-contexto | `B1c AND B2 AND REV` |

Para ejecutar cada combinación se pega el texto completo de los bloques unidos con AND (ver `consultas_ejecucion_scopus.md` cuando se prepare la búsqueda definitiva).

## Web of Science Core Collection · Advanced search, línea por línea

Índices: SCI-EXPANDED, SSCI, AHCI, CPCI-S, CPCI-SSH, ESCI (este último desde 2021 en la suscripción de la UACh). No aceptar la sugerencia ortográfica *Did you mean?*.

### #1 B1c

```
TS=( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*"
  OR "temperature gliding" OR "glide match*" OR "gliding temperature" OR "high glide" OR "high-glide"
  OR ( glide NEAR/3 ( temperature OR match* OR evaporat* OR condens* OR heat ) )
  OR ZeoPTES OR kalina OR "Lorenz cycle*" OR "Lorentz cycle*"
  OR "refrigerant mixture*" OR "mixture refrigerant*" OR "mixed refrigerant*" OR "refrigerant blend*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) NEAR/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) NEAR/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( ( binary OR multicomponent OR "multi-component" OR ternary OR quaternary ) NEAR/2 ( "working fluid*" OR refrigerant* ) )
  OR ( ( CO2 OR "carbon dioxide" OR R744 ) NEAR/3 ( mixture* OR blend* ) )
  OR ( ( propane OR isobutane OR butane OR pentane OR isopentane OR R290 OR R600a OR R1270 OR siloxane* ) NEAR/3 ( mixture* OR blend* ) )
  OR ( composition NEAR/2 ( adjust* OR regulat* OR tunab* OR shift* OR control* OR variab* OR separat* ) )
  OR "variable composition"
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary ) NEAR/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water"
         OR "aqua-ammonia" OR "aqua ammonia" OR "NH3-water" OR "H2O-NH3" OR "H2O/NH3" OR "water/ammonia" )
       NEAR/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR "compression-resorption" OR "compression resorption" OR "resorption heat pump*"
  OR "absorption-compression heat pump*" OR "hybrid absorption-compression" OR osenbr*
  OR "Goswami cycle*" OR "Uehara cycle*"
  OR R404A OR R407A OR R407C OR R407F OR R407H OR R417A OR R422D OR R427A OR R436A OR R436B OR R438A OR R441A OR R442A OR R444A OR R444B OR R445A OR R446A OR R447A OR R447B OR R448A OR R449A OR R450A OR R451A OR R451B OR R452A OR R452B OR R453A OR R454A OR R454B OR R454C OR R455A OR R456A OR R457A OR R459A OR R460A OR R463A OR R465A OR R466A OR R468A OR R469A OR R470A OR R471A OR R472A OR R474A
  OR "R-404A" OR "R-407A" OR "R-407C" OR "R-407F" OR "R-407H" OR "R-417A" OR "R-422D" OR "R-427A" OR "R-436A" OR "R-436B" OR "R-438A" OR "R-441A" OR "R-442A" OR "R-444A" OR "R-444B" OR "R-445A" OR "R-446A" OR "R-447A" OR "R-447B" OR "R-448A" OR "R-449A" OR "R-450A" OR "R-451A" OR "R-451B" OR "R-452A" OR "R-452B" OR "R-453A" OR "R-454A" OR "R-454B" OR "R-454C" OR "R-455A" OR "R-456A" OR "R-457A" OR "R-459A" OR "R-460A" OR "R-463A" OR "R-465A" OR "R-466A" OR "R-468A" OR "R-469A" OR "R-470A" OR "R-471A" OR "R-472A" OR "R-474A" OR "HFC-407C" )
```

### #2 rama de transferencia de calor de B1ht

```
TS=( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" OR "ternary mixture*" )
  NEAR/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) )
```

### #3 B2

```
TS=( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat"
  OR ( ( thermal OR heat OR "hot water" OR latent OR sensible OR thermochemical ) NEAR/3 storage )
  OR "Carnot batter*" OR "pumped thermal" OR "pumped heat" OR PTES OR ZeoPTES OR "thermal batter*"
  OR "Rankine batter*" OR "electro-thermal energy storage" OR "electrothermal energy storage" OR ETES
  OR "power-to-heat-to-power" OR "thermally integrated" OR "storage tank*" OR "hot water tank*"
  OR "buffer tank*" OR "buffer storage" OR "heat accumulator*" OR "thermal accumulator*" OR "steam accumulator*"
  OR thermocline* OR "thermal stratification" OR "stratified tank*" OR "packed bed*" OR "molten salt*"
  OR "phase change material*" OR PCM OR PCMs OR "latent heat storage" OR "latent storage"
  OR "sensible heat storage" OR "hot water storage" OR "ice storage"
  OR "thermochemical storage" OR "thermochemical energy storage" OR "sorption storage" OR "sorption thermal storage"
  OR "absorption storage" OR "absorption thermal storage" OR "absorption energy storage" OR "Lamm-Honigmann"
  OR "seasonal storage" OR "borehole thermal" OR "aquifer thermal" OR "sand batter*" OR "particle storage"
  OR "compressed CO2 energy storage" OR CCES OR "phase-change material*" OR "thermal-energy storage" )
```

### #4 B3e

```
TS=( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR rankine OR kalina
  OR "vapor compression" OR "vapour compression" OR "trilateral flash" OR "organic flash"
  OR "heat pump water heater*" OR "water heater*" OR "heat pump dryer*" OR "compression-resorption"
  OR "transcritical cycle*" OR "Lorenz cycle*" OR "heat-pump*" )
```

### #5 B4e

```
TS=( experiment* OR "test rig*" OR "test bench*" OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" OR "pilot-scale" OR "pilot scale" OR "demonstration plant"
  OR "field test*" OR "field trial*" OR "field measurement*" OR monitoring OR "test stand*" OR "test loop*"
  OR testbed* OR "test bed*" OR "test apparatus" OR "drop-in test*" )
```

### #6 B5, frases en tema

```
TS=( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
  OR "condensation heat transfer" OR "condensing heat transfer" OR "in-tube condensation" OR "flow condensation"
  OR "evaporation heat transfer" OR "condensation pressure drop" OR "evaporation pressure drop"
  OR "mass transfer resistance" OR "diffusion resistance" OR "concentration boundary layer" OR "film theory"
  OR ghaly OR shakir OR schlunder OR "Schlünder" OR Schluender OR "Bennett-Chen" OR "Silver-Bell" OR "Bell-Ghaly"
  OR "heat transfer degradation" OR "heat transfer deterioration" OR "two-phase pressure drop" OR "frictional pressure drop"
  OR "void fraction" OR "flow pattern*" )
```

### #7 B5, términos generales en título

```
TI=( boiling OR condens* OR evaporat* OR vapori* OR dryout OR "critical heat flux" OR "heat transfer"
  OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" )
```

### #8 filtro de revisión

```
DT=(Review) OR TI=( review OR overview OR "state of the art" OR "state-of-the-art" OR survey OR "systematic mapping"
    OR "scoping review" OR "meta-analys*" OR bibliometric* OR "research progress" OR "recent progress"
    OR "recent advances" OR "recent developments" OR "advances in" OR "progress in" OR perspective*
    OR "status and prospects" OR "challenges and opportunities" OR roadmap ) OR AK=( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* ) OR AB=( "this review" OR "this paper reviews" OR "this article reviews" OR "this work reviews" OR "we review"
    OR "literature review" OR "comprehensive review" OR "critical review" OR "systematic review" OR "scoping review" )
```

### Combinaciones

| Línea | Combinación |
|---|---|
| #9 SP1 (y SP2) | `#1 AND #3` |
| #10 B1ht | `#1 OR #2` |
| #11 B5 | `#6 OR #7` |
| #12 SP3 sin límite de año | `#10 AND #11` |
| #13 SP3 revisiones (sin límite de año) | `#12 AND #8` |
| #14 SP4 (variante estrecha) | `#1 AND #4 AND #5` |
| #15 R-contexto | `#9 AND #8` |
| #16 SP3 primarios con año de corte | `#12 AND PY=([año de corte + 1]-2026)` |

Año de corte: `PUBYEAR > X` en Scopus equivale a `PY=(X+1)-2026` en Web of Science. Los registros *Early Access* se tratan por su año de publicación en línea (PY); se declara.

## OpenAlex · preprints

Filtro `title_and_abstract.search` con `type:preprint`. Sin proximidad ni comodines; las ramas con proximidad se traducen como frases. Se verifica con casos conocidos que los preprints de SSRN y Research Square lleven el tipo preprint.

### OA-SP1

```
(zeotropic OR zeotrope OR "non-azeotropic" OR nonazeotropic OR "temperature glide" OR "glide matching" OR "gliding temperature" OR "high glide" OR ZeoPTES OR Kalina OR "Lorenz cycle" OR "refrigerant mixture" OR "mixed refrigerant" OR "refrigerant blend" OR "mixed working fluid" OR "mixture working fluid" OR "binary mixture" OR "ternary mixture" OR "multicomponent working fluid" OR "composition adjustment" OR "composition adjustable" OR "variable composition" OR "ammonia-water" OR "water-ammonia" OR "NH3-H2O" OR "aqua-ammonia" OR "compression-resorption" OR "CO2 mixture" OR "hydrocarbon mixture" OR R407C OR R448A OR R449A OR R454B OR R454C OR R455A OR R469A OR R472A) AND ("thermal energy storage" OR "thermal storage" OR "heat storage" OR "Carnot battery" OR "pumped thermal" OR "pumped heat" OR PTES OR "thermal battery" OR "thermally integrated" OR "storage tank" OR "buffer tank" OR "heat accumulator" OR thermocline OR "packed bed" OR "molten salt" OR "phase change material" OR "latent heat storage" OR "sensible heat storage" OR "hot water storage" OR "thermochemical storage" OR "sorption storage" OR "electrothermal energy storage")
```

### OA-SP3

```
(zeotropic OR zeotrope OR "non-azeotropic" OR nonazeotropic OR "temperature glide" OR "glide matching" OR "gliding temperature" OR "high glide" OR ZeoPTES OR Kalina OR "Lorenz cycle" OR "refrigerant mixture" OR "mixed refrigerant" OR "refrigerant blend" OR "mixed working fluid" OR "mixture working fluid" OR "binary mixture" OR "ternary mixture" OR "multicomponent working fluid" OR "composition adjustment" OR "composition adjustable" OR "variable composition" OR "ammonia-water" OR "water-ammonia" OR "NH3-H2O" OR "aqua-ammonia" OR "compression-resorption" OR "CO2 mixture" OR "hydrocarbon mixture" OR R407C OR R448A OR R449A OR R454B OR R454C OR R455A OR R469A OR R472A) AND ("heat transfer coefficient" OR "flow boiling" OR "pool boiling" OR "boiling heat transfer" OR "condensation heat transfer" OR "flow condensation" OR "in-tube condensation" OR "mass transfer resistance" OR "two-phase pressure drop" OR "film theory" OR dryout OR "void fraction")
```

### OA-SP4

```
(zeotropic OR zeotrope OR "non-azeotropic" OR nonazeotropic OR "temperature glide" OR "glide matching" OR "gliding temperature" OR "high glide" OR ZeoPTES OR Kalina OR "Lorenz cycle" OR "refrigerant mixture" OR "mixed refrigerant" OR "refrigerant blend" OR "mixed working fluid" OR "mixture working fluid" OR "binary mixture" OR "ternary mixture" OR "multicomponent working fluid" OR "composition adjustment" OR "composition adjustable" OR "variable composition" OR "ammonia-water" OR "water-ammonia" OR "NH3-H2O" OR "aqua-ammonia" OR "compression-resorption" OR "CO2 mixture" OR "hydrocarbon mixture" OR R407C OR R448A OR R449A OR R454B OR R454C OR R455A OR R469A OR R472A) AND ("heat pump" OR "organic Rankine" OR ORC OR "power cycle" OR "Rankine cycle" OR Kalina OR "vapor compression" OR "vapour compression" OR "water heater" OR "trilateral flash") AND (experiment OR experimental OR "test rig" OR "test bench" OR "test facility" OR prototype OR "pilot plant" OR "field test" OR "field trial" OR monitoring OR testbed)
```

