# Consultas de conteo en Scopus (fase 1, prueba de volumen)

**Para qué.** Saber cuántos registros traería cada subpregunta antes de registrar el protocolo. No se exporta nada; solo se anota el número.

**Cómo.**
1. En Scopus, entre a *Advanced document search*.
2. Copie una consulta completa (todo el bloque gris), péguela y ejecute.
3. Anote el número de resultados en la tabla del final, junto con la fecha.
4. Si Scopus marca un error de sintaxis, anote el mensaje en la columna de observaciones y pase a la siguiente.

Son nueve consultas. Las dos primeras miden los bloques por separado y sirven para diagnosticar.

## C1 · B1 · mezcla zeotrópica (bloque solo)

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*" OR "glide match*" OR "gliding temperature" OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixed refrigerant*" OR "mixture refrigerant*" OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) ) OR ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) ) OR ( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" ) W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" ) W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) ) OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A )
```

## C2 · B2 · almacenamiento térmico (bloque solo)

```
TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat" OR "Carnot batter*" OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*" OR "thermally integrated" OR "storage tank*" OR thermocline* OR "packed bed*" OR "molten salt*" OR "phase change material*" OR "latent heat storage" OR "sensible heat storage" OR "hot water storage" OR "stratified tank*" OR "ice storage" OR "thermochemical storage" OR "thermochemical energy storage" OR "sorption storage" OR "sorption thermal storage" OR "compressed CO2 energy storage" )
```

## C3 · SP1 · B1 AND B2

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*" OR "glide match*" OR "gliding temperature" OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixed refrigerant*" OR "mixture refrigerant*" OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) ) OR ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) ) OR ( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" ) W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" ) W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) ) OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat" OR "Carnot batter*" OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*" OR "thermally integrated" OR "storage tank*" OR thermocline* OR "packed bed*" OR "molten salt*" OR "phase change material*" OR "latent heat storage" OR "sensible heat storage" OR "hot water storage" OR "stratified tank*" OR "ice storage" OR "thermochemical storage" OR "thermochemical energy storage" OR "sorption storage" OR "sorption thermal storage" OR "compressed CO2 energy storage" )
```

## C4 · SP1, variante de precisión · B1 AND B2 AND B3

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*" OR "glide match*" OR "gliding temperature" OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixed refrigerant*" OR "mixture refrigerant*" OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) ) OR ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) ) OR ( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" ) W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" ) W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) ) OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat" OR "Carnot batter*" OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*" OR "thermally integrated" OR "storage tank*" OR thermocline* OR "packed bed*" OR "molten salt*" OR "phase change material*" OR "latent heat storage" OR "sensible heat storage" OR "hot water storage" OR "stratified tank*" OR "ice storage" OR "thermochemical storage" OR "thermochemical energy storage" OR "sorption storage" OR "sorption thermal storage" OR "compressed CO2 energy storage" ) AND TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR "vapor compression" OR "vapour compression" OR compressor* OR expander* OR turbine* )
```

## C5 · SP4 · B1 AND B3 AND B4, todos los años

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*" OR "glide match*" OR "gliding temperature" OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixed refrigerant*" OR "mixture refrigerant*" OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) ) OR ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) ) OR ( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" ) W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" ) W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) ) OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR "vapor compression" OR "vapour compression" OR compressor* OR expander* OR turbine* ) AND TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*" OR "test facility" OR "experimental setup" OR "experimental set-up" OR prototype* OR "pilot plant" OR measured OR laboratory )
```

## C6 · SP4 desde 2025 · C5 con PUBYEAR > 2024

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*" OR "glide match*" OR "gliding temperature" OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixed refrigerant*" OR "mixture refrigerant*" OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) ) OR ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) ) OR ( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" ) W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" ) W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) ) OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR "vapor compression" OR "vapour compression" OR compressor* OR expander* OR turbine* ) AND TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*" OR "test facility" OR "experimental setup" OR "experimental set-up" OR prototype* OR "pilot plant" OR measured OR laboratory ) AND PUBYEAR > 2024
```

## C7 · SP3 primarios · B1 AND B5, todos los años

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*" OR "glide match*" OR "gliding temperature" OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixed refrigerant*" OR "mixture refrigerant*" OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) ) OR ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) ) OR ( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" ) W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" ) W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) ) OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling" OR "boiling heat transfer" OR "pool boiling" OR "condensation heat transfer" OR "in-tube condensation" OR "mass transfer resistance" OR "film theory" OR ghaly OR shakir OR schlunder OR "Schlünder" OR "pressure drop" OR "heat transfer degradation" )
```

## C8 · SP3 primarios con corte ilustrativo · C7 con PUBYEAR > 2020

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*" OR "glide match*" OR "gliding temperature" OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixed refrigerant*" OR "mixture refrigerant*" OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) ) OR ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) ) OR ( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" ) W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" ) W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) ) OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling" OR "boiling heat transfer" OR "pool boiling" OR "condensation heat transfer" OR "in-tube condensation" OR "mass transfer resistance" OR "film theory" OR ghaly OR shakir OR schlunder OR "Schlünder" OR "pressure drop" OR "heat transfer degradation" ) AND PUBYEAR > 2020
```

## C9 · SP3 revisiones · B1 AND B5 AND filtro de revisión de F0

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*" OR "glide match*" OR "gliding temperature" OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixed refrigerant*" OR "mixture refrigerant*" OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) ) OR ( ( binary OR multicomponent OR "multi-component" OR ternary ) W/3 ( mixture* OR blend* ) AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) ) OR ( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" ) W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" ) W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) ) OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling" OR "boiling heat transfer" OR "pool boiling" OR "condensation heat transfer" OR "in-tube condensation" OR "mass transfer resistance" OR "film theory" OR ghaly OR shakir OR schlunder OR "Schlünder" OR "pressure drop" OR "heat transfer degradation" ) AND ( DOCTYPE( re ) OR TITLE( review OR overview OR "state of the art" OR "state-of-the-art" OR survey OR "systematic mapping" OR "scoping review" OR "meta-analys*" OR bibliometric* OR "research progress" OR "recent progress" OR "recent advances" OR "recent developments" ) OR AUTHKEY( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* ) OR ABS( "this review" OR "this paper reviews" OR "this article reviews" OR "this work reviews" OR "we review" OR "literature review" OR "comprehensive review" OR "critical review" OR "systematic review" OR "scoping review" ) )
```

## Resultados

Fecha de ejecución: ____

| Consulta | Qué mide | Resultados | Observaciones |
|---|---|---|---|
| C1 | B1 · mezcla zeotrópica (bloque solo) |  |  |
| C2 | B2 · almacenamiento térmico (bloque solo) |  |  |
| C3 | SP1 · B1 AND B2 |  |  |
| C4 | SP1, variante de precisión · B1 AND B2 AND B3 |  |  |
| C5 | SP4 · B1 AND B3 AND B4, todos los años |  |  |
| C6 | SP4 desde 2025 · C5 con PUBYEAR > 2024 |  |  |
| C7 | SP3 primarios · B1 AND B5, todos los años |  |  |
| C8 | SP3 primarios con corte ilustrativo · C7 con PUBYEAR > 2020 |  |  |
| C9 | SP3 revisiones · B1 AND B5 AND filtro de revisión de F0 |  |  |

## Comprobación de ESCI en Web of Science

1. En Web of Science, abra la búsqueda de la Core Collection.
2. Junto a *Search in: Web of Science Core Collection* abra el menú *Editions*.
3. Anote qué ediciones aparecen y el rango de años de cada una, en especial ESCI.
4. Si ve un selector de rango de años (por ejemplo *Custom year range*), anote si permite elegir años anteriores a 2021 para ESCI.

Resultado: ESCI disponible desde ____ (  ) límite de la suscripción  (  ) opción de la pantalla que se puede cambiar
