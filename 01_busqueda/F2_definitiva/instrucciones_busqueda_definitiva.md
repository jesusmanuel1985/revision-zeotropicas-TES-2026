# Búsqueda definitiva · instrucciones de ejecución

Generado por `herramientas/ejecucion_definitiva.py` a partir de `herramientas/ecuaciones_definitivas.py` (Enmienda 1). No editar a mano.

## Antes de empezar

1. Hacer Scopus y Web of Science el **mismo día**, en una sola sesión si es posible. OpenAlex lo ejecuta Claude ese mismo día.
2. Sin límites ni filtros de ningún tipo: ni años, ni idioma, ni tipo de documento, ni área temática. El protocolo exige enmienda para agregarlos.
3. Guardar los archivos tal como salen de la base, sin abrirlos en Excel ni modificarlos, en `01_busqueda/F2_definitiva/crudos/`.
4. Anotar en la tabla del final la fecha, el conteo de cada búsqueda y los datos de cobertura. Basta con enviármelos y yo los registro.

### Nombres de archivo

`F2_<búsqueda>_<base>_<tanda>_ref.<ext>`. Ejemplos: `F2_SP1_scopus_a_ref.csv`, `F2_SP3_wos_0001-1000_ref.txt`. Si una búsqueda sale en un solo archivo, la tanda es `a`.

## Scopus · Advanced document search

Copiar cada consulta completa (el bloque entero) en *Advanced document search* y pulsar *Search*. No usar Scopus AI.
Trabajar en la pestaña *Documents*. No exportar *Secondary documents* ni *Patents*.

**Exportación.** Seleccionar todos los resultados, *Export* → *CSV*, marcar **todos** los campos de información (incluidos *Abstract*, *Author keywords*, *Index keywords*, *Document type* y *References*).
Si Scopus no deja exportar todos los registros con todos los campos de una vez, dividir por años agregando al final de la consulta `AND PUBYEAR < 2016` (tanda `a`) y `AND PUBYEAR > 2015` (tanda `b`). Comprobar que las tandas suman el total; si alguna sigue siendo demasiado grande, partirla de nuevo y anotar los cortes usados.

### S1 · SP1 y SP2

Combinación: `B1c AND B2`. Exportar. Antes de exportar, ordenar por **Relevance**. Archivo: `F2_SP1_scopus_a_ref.csv`.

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
  OR "R-404A" OR "R-407A" OR "R-407C" OR "R-407F" OR "R-407H" OR "R-417A" OR "R-422D" OR "R-427A" OR "R-436A" OR "R-436B" OR "R-438A" OR "R-441A" OR "R-442A" OR "R-444A" OR "R-444B" OR "R-445A" OR "R-446A" OR "R-447A" OR "R-447B" OR "R-448A" OR "R-449A" OR "R-450A" OR "R-451A" OR "R-451B" OR "R-452A" OR "R-452B" OR "R-453A" OR "R-454A" OR "R-454B" OR "R-454C" OR "R-455A" OR "R-456A" OR "R-457A" OR "R-459A" OR "R-460A" OR "R-463A" OR "R-465A" OR "R-466A" OR "R-468A" OR "R-469A" OR "R-470A" OR "R-471A" OR "R-472A" OR "R-474A" OR "HFC-407C" ) AND TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat"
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

### S2 · SP1, variante de precisión

Combinación: `B1c AND B2 AND B3e`. Solo anotar el conteo. No exportar.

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
  OR "R-404A" OR "R-407A" OR "R-407C" OR "R-407F" OR "R-407H" OR "R-417A" OR "R-422D" OR "R-427A" OR "R-436A" OR "R-436B" OR "R-438A" OR "R-441A" OR "R-442A" OR "R-444A" OR "R-444B" OR "R-445A" OR "R-446A" OR "R-447A" OR "R-447B" OR "R-448A" OR "R-449A" OR "R-450A" OR "R-451A" OR "R-451B" OR "R-452A" OR "R-452B" OR "R-453A" OR "R-454A" OR "R-454B" OR "R-454C" OR "R-455A" OR "R-456A" OR "R-457A" OR "R-459A" OR "R-460A" OR "R-463A" OR "R-465A" OR "R-466A" OR "R-468A" OR "R-469A" OR "R-470A" OR "R-471A" OR "R-472A" OR "R-474A" OR "HFC-407C" ) AND TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat"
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
  OR "compressed CO2 energy storage" OR CCES ) AND TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR rankine OR kalina
  OR "vapor compression" OR "vapour compression" OR "trilateral flash" OR "organic flash"
  OR "heat pump water heater*" OR "water heater*" OR "heat pump dryer*" OR "compression-resorption"
  OR "transcritical cycle*" OR "Lorenz cycle*" )
```

### S3 · SP3, todos los años

Combinación: `B1ht AND B5`. Exportar. El año de corte se aplica después, sobre esta exportación. Archivo: `F2_SP3_scopus_a_ref.csv`.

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
  W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) ) AND ( TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
  OR "condensation heat transfer" OR "condensing heat transfer" OR "in-tube condensation" OR "flow condensation"
  OR "evaporation heat transfer" OR "condensation pressure drop" OR "evaporation pressure drop"
  OR "mass transfer resistance" OR "diffusion resistance" OR "concentration boundary layer" OR "film theory"
  OR ghaly OR shakir OR schlunder OR "Schlünder" OR Schluender OR "Bennett-Chen" OR "Silver-Bell" OR "Bell-Ghaly"
  OR "heat transfer degradation" OR "heat transfer deterioration" OR "two-phase pressure drop" OR "frictional pressure drop"
  OR "void fraction" OR "flow pattern*" ) OR TITLE( boiling OR condens* OR evaporat* OR vapori* OR dryout OR "critical heat flux" OR "heat transfer"
  OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" ) )
```

### S4 · SP3, revisiones

Combinación: `B1ht AND B5 AND REV`. Exportar. Archivo: `F2_SP3rev_scopus_a_ref.csv`.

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
  W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) ) AND ( TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
  OR "condensation heat transfer" OR "condensing heat transfer" OR "in-tube condensation" OR "flow condensation"
  OR "evaporation heat transfer" OR "condensation pressure drop" OR "evaporation pressure drop"
  OR "mass transfer resistance" OR "diffusion resistance" OR "concentration boundary layer" OR "film theory"
  OR ghaly OR shakir OR schlunder OR "Schlünder" OR Schluender OR "Bennett-Chen" OR "Silver-Bell" OR "Bell-Ghaly"
  OR "heat transfer degradation" OR "heat transfer deterioration" OR "two-phase pressure drop" OR "frictional pressure drop"
  OR "void fraction" OR "flow pattern*" ) OR TITLE( boiling OR condens* OR evaporat* OR vapori* OR dryout OR "critical heat flux" OR "heat transfer"
  OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" ) ) AND ( DOCTYPE( re ) OR TITLE( review OR overview OR "state of the art" OR "state-of-the-art" OR survey OR "systematic mapping"
    OR "scoping review" OR "meta-analys*" OR bibliometric* OR "research progress" OR "recent progress"
    OR "recent advances" OR "recent developments" OR "advances in" OR "progress in" OR perspective*
    OR "status and prospects" OR "challenges and opportunities" OR roadmap ) OR AUTHKEY( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* ) OR ABS( "this review" OR "this paper reviews" OR "this article reviews" OR "this work reviews" OR "we review"
    OR "literature review" OR "comprehensive review" OR "critical review" OR "systematic review" OR "scoping review" ) )
```

### S5 · SP4, variante estrecha

Combinación: `B1c AND B3e AND B4e`. Exportar. Archivo: `F2_SP4_scopus_a_ref.csv`.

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
  OR "R-404A" OR "R-407A" OR "R-407C" OR "R-407F" OR "R-407H" OR "R-417A" OR "R-422D" OR "R-427A" OR "R-436A" OR "R-436B" OR "R-438A" OR "R-441A" OR "R-442A" OR "R-444A" OR "R-444B" OR "R-445A" OR "R-446A" OR "R-447A" OR "R-447B" OR "R-448A" OR "R-449A" OR "R-450A" OR "R-451A" OR "R-451B" OR "R-452A" OR "R-452B" OR "R-453A" OR "R-454A" OR "R-454B" OR "R-454C" OR "R-455A" OR "R-456A" OR "R-457A" OR "R-459A" OR "R-460A" OR "R-463A" OR "R-465A" OR "R-466A" OR "R-468A" OR "R-469A" OR "R-470A" OR "R-471A" OR "R-472A" OR "R-474A" OR "HFC-407C" ) AND TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR rankine OR kalina
  OR "vapor compression" OR "vapour compression" OR "trilateral flash" OR "organic flash"
  OR "heat pump water heater*" OR "water heater*" OR "heat pump dryer*" OR "compression-resorption"
  OR "transcritical cycle*" OR "Lorenz cycle*" ) AND TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*" OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" OR "pilot-scale" OR "pilot scale" OR "demonstration plant"
  OR "field test*" OR "field trial*" OR "field measurement*" OR monitoring OR "test stand*" OR "test loop*"
  OR testbed* OR "test bed*" OR "test apparatus" OR "drop-in test*" )
```

### S6 · SP4, diferencia amplia menos estrecha

Combinación: `B1c AND B3 AND B4 AND NOT (B3e AND B4e)`. Exportar. De aquí sale la muestra de 100 registros de la prueba de sensibilidad. Archivo: `F2_SP4dif_scopus_a_ref.csv`.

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
  OR "R-404A" OR "R-407A" OR "R-407C" OR "R-407F" OR "R-407H" OR "R-417A" OR "R-422D" OR "R-427A" OR "R-436A" OR "R-436B" OR "R-438A" OR "R-441A" OR "R-442A" OR "R-444A" OR "R-444B" OR "R-445A" OR "R-446A" OR "R-447A" OR "R-447B" OR "R-448A" OR "R-449A" OR "R-450A" OR "R-451A" OR "R-451B" OR "R-452A" OR "R-452B" OR "R-453A" OR "R-454A" OR "R-454B" OR "R-454C" OR "R-455A" OR "R-456A" OR "R-457A" OR "R-459A" OR "R-460A" OR "R-463A" OR "R-465A" OR "R-466A" OR "R-468A" OR "R-469A" OR "R-470A" OR "R-471A" OR "R-472A" OR "R-474A" OR "HFC-407C" ) AND TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR rankine OR kalina
  OR "vapor compression" OR "vapour compression" OR "trilateral flash" OR "organic flash"
  OR "heat pump water heater*" OR "water heater*" OR "heat pump dryer*" OR "compression-resorption"
  OR "transcritical cycle*" OR "Lorenz cycle*" OR compressor* OR expander* OR turbine* ) AND TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*" OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" OR "pilot-scale" OR "pilot scale" OR "demonstration plant"
  OR "field test*" OR "field trial*" OR "field measurement*" OR monitoring OR "test stand*" OR "test loop*"
  OR testbed* OR "test bed*" OR "test apparatus" OR "drop-in test*" OR measured OR laboratory ) AND NOT ( TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR rankine OR kalina
  OR "vapor compression" OR "vapour compression" OR "trilateral flash" OR "organic flash"
  OR "heat pump water heater*" OR "water heater*" OR "heat pump dryer*" OR "compression-resorption"
  OR "transcritical cycle*" OR "Lorenz cycle*" ) AND TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*" OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" OR "pilot-scale" OR "pilot scale" OR "demonstration plant"
  OR "field test*" OR "field trial*" OR "field measurement*" OR monitoring OR "test stand*" OR "test loop*"
  OR testbed* OR "test bed*" OR "test apparatus" OR "drop-in test*" ) )
```

### S7 · R-contexto

Combinación: `B1c AND B2 AND REV`. Exportar. Archivo: `F2_Rctx_scopus_a_ref.csv`.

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
  OR "R-404A" OR "R-407A" OR "R-407C" OR "R-407F" OR "R-407H" OR "R-417A" OR "R-422D" OR "R-427A" OR "R-436A" OR "R-436B" OR "R-438A" OR "R-441A" OR "R-442A" OR "R-444A" OR "R-444B" OR "R-445A" OR "R-446A" OR "R-447A" OR "R-447B" OR "R-448A" OR "R-449A" OR "R-450A" OR "R-451A" OR "R-451B" OR "R-452A" OR "R-452B" OR "R-453A" OR "R-454A" OR "R-454B" OR "R-454C" OR "R-455A" OR "R-456A" OR "R-457A" OR "R-459A" OR "R-460A" OR "R-463A" OR "R-465A" OR "R-466A" OR "R-468A" OR "R-469A" OR "R-470A" OR "R-471A" OR "R-472A" OR "R-474A" OR "HFC-407C" ) AND TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat"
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
  OR "compressed CO2 energy storage" OR CCES ) AND ( DOCTYPE( re ) OR TITLE( review OR overview OR "state of the art" OR "state-of-the-art" OR survey OR "systematic mapping"
    OR "scoping review" OR "meta-analys*" OR bibliometric* OR "research progress" OR "recent progress"
    OR "recent advances" OR "recent developments" OR "advances in" OR "progress in" OR perspective*
    OR "status and prospects" OR "challenges and opportunities" OR roadmap ) OR AUTHKEY( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* ) OR ABS( "this review" OR "this paper reviews" OR "this article reviews" OR "this work reviews" OR "we review"
    OR "literature review" OR "comprehensive review" OR "critical review" OR "systematic review" OR "scoping review" ) )
```

## Web of Science Core Collection · Advanced search

Ejecutar las líneas en este orden, una por una, para que la numeración del historial coincida. Si alguna línea queda con otro número, avisar antes de seguir.
Rechazar siempre la sugerencia *Did you mean?*. Ediciones: todas las disponibles en la suscripción. Período: todos los años.
Antes de empezar, abrir el selector de ediciones y anotar exactamente qué índices y qué años aparecen.

**Exportación.** Desde el historial, pulsar el número de resultados de la línea, luego *Export* → *Plain text file*, contenido **Full Record and Cited References**.
La ventana fija un máximo de registros por tanda. Exportar en tandas consecutivas (1–1000, 1001–2000, …, o del tamaño que permita), sin huecos, y nombrar cada archivo con su rango: `F2_SP3_wos_0001-1000_ref.txt`.

### Líneas #1 a #8 (bloques)

#### #1 B1c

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

#### #2 rama de transferencia de calor de B1ht

```
TS=( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" OR "ternary mixture*" )
  NEAR/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) )
```

#### #3 B2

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

#### #4 B3e

```
TS=( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR rankine OR kalina
  OR "vapor compression" OR "vapour compression" OR "trilateral flash" OR "organic flash"
  OR "heat pump water heater*" OR "water heater*" OR "heat pump dryer*" OR "compression-resorption"
  OR "transcritical cycle*" OR "Lorenz cycle*" OR "heat-pump*" )
```

#### #5 B4e

```
TS=( experiment* OR "test rig*" OR "test bench*" OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" OR "pilot-scale" OR "pilot scale" OR "demonstration plant"
  OR "field test*" OR "field trial*" OR "field measurement*" OR monitoring OR "test stand*" OR "test loop*"
  OR testbed* OR "test bed*" OR "test apparatus" OR "drop-in test*" )
```

#### #6 B5, frases en tema

```
TS=( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
  OR "condensation heat transfer" OR "condensing heat transfer" OR "in-tube condensation" OR "flow condensation"
  OR "evaporation heat transfer" OR "condensation pressure drop" OR "evaporation pressure drop"
  OR "mass transfer resistance" OR "diffusion resistance" OR "concentration boundary layer" OR "film theory"
  OR ghaly OR shakir OR schlunder OR "Schlünder" OR Schluender OR "Bennett-Chen" OR "Silver-Bell" OR "Bell-Ghaly"
  OR "heat transfer degradation" OR "heat transfer deterioration" OR "two-phase pressure drop" OR "frictional pressure drop"
  OR "void fraction" OR "flow pattern*" )
```

#### #7 B5, términos generales en título

```
TI=( boiling OR condens* OR evaporat* OR vapori* OR dryout OR "critical heat flux" OR "heat transfer"
  OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" )
```

#### #8 filtro de revisión

```
DT=(Review) OR TI=( review OR overview OR "state of the art" OR "state-of-the-art" OR survey OR "systematic mapping"
    OR "scoping review" OR "meta-analys*" OR bibliometric* OR "research progress" OR "recent progress"
    OR "recent advances" OR "recent developments" OR "advances in" OR "progress in" OR perspective*
    OR "status and prospects" OR "challenges and opportunities" OR roadmap ) OR AK=( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* ) OR AB=( "this review" OR "this paper reviews" OR "this article reviews" OR "this work reviews" OR "we review"
    OR "literature review" OR "comprehensive review" OR "critical review" OR "systematic review" OR "scoping review" )
```

### Líneas #9 a #19 (combinaciones)

| Línea | Búsqueda | Texto a pegar | Acción | Archivo |
|---|---|---|---|---|
| #9 | SP1 y SP2 | `#1 AND #3` | Exportar. | `F2_SP1_wos_<rango>_ref.txt` |
| #10 | B1ht | `#1 OR #2` | No exportar. | — |
| #11 | B5 | `#6 OR #7` | No exportar. | — |
| #12 | SP3, todos los años | `#10 AND #11` | Exportar. El año de corte se aplica después. | `F2_SP3_wos_<rango>_ref.txt` |
| #13 | SP3, revisiones | `#12 AND #8` | Exportar. | `F2_SP3rev_wos_<rango>_ref.txt` |
| #14 | SP4, variante estrecha | `#1 AND #4 AND #5` | Exportar. | `F2_SP4_wos_<rango>_ref.txt` |
| #15 | R-contexto | `#9 AND #8` | Exportar. | `F2_Rctx_wos_<rango>_ref.txt` |
| #16 | términos extra de B3 amplio | `TS=( compressor* OR expander* OR turbine* )` | No exportar. | — |
| #17 | términos extra de B4 amplio | `TS=( measured OR laboratory )` | No exportar. | — |
| #18 | SP4, diferencia amplia menos estrecha | `(#1 AND (#4 OR #16) AND (#5 OR #17)) NOT #14` | Exportar. | `F2_SP4dif_wos_<rango>_ref.txt` |
| #19 | SP1, variante de precisión | `#9 AND #4` | Solo anotar el conteo. | — |

La línea de año de corte de SP3 (`#12 AND PY=…`, Enmienda 1) no se ejecuta en esta sesión: el año de corte se fija después de cribar las revisiones de SP3 y se aplica sobre la exportación de #12, con el campo de año de publicación (PY). El resultado es el mismo y la búsqueda queda hecha en una sola fecha.

## Tabla para enviar

| Dato | Valor |
|---|---|
| Fecha y hora de Scopus | |
| Fecha y hora de Web of Science | |
| Ediciones e índices de WoS con sus años | |
| Institución por la que se accede | |
| Scopus S1 (SP1 y SP2) | |
| Scopus S2 (SP1, variante de precisión) | |
| Scopus S3 (SP3, todos los años) | |
| Scopus S4 (SP3, revisiones) | |
| Scopus S5 (SP4, variante estrecha) | |
| Scopus S6 (SP4, diferencia amplia menos estrecha) | |
| Scopus S7 (R-contexto) | |
| WoS #9 (SP1 y SP2) | |
| WoS #10 (B1ht) | |
| WoS #11 (B5) | |
| WoS #12 (SP3, todos los años) | |
| WoS #13 (SP3, revisiones) | |
| WoS #14 (SP4, variante estrecha) | |
| WoS #15 (R-contexto) | |
| WoS #16 (términos extra de B3 amplio) | |
| WoS #17 (términos extra de B4 amplio) | |
| WoS #18 (SP4, diferencia amplia menos estrecha) | |
| WoS #19 (SP1, variante de precisión) | |
| WoS #1 B1c | |
| WoS #2 rama de transferencia de calor de B1ht | |
| WoS #3 B2 | |
| WoS #4 B3e | |
| WoS #5 B4e | |
| WoS #6 B5, frases en tema | |
| WoS #7 B5, términos generales en título | |
| WoS #8 filtro de revisión | |
| Tandas usadas en Scopus o WoS (si hubo) | |
| Algo raro (mensajes de error, sugerencias, consultas rechazadas) | |
