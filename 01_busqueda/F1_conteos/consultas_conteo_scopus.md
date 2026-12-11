# Consultas de conteo en Scopus · versión 1.3 (fase 1, prueba de volumen)

Reemplaza la versión anterior de este archivo, que no debe usarse.

**Para qué.** Saber cuántos registros traería cada subpregunta antes de registrar el protocolo. No se exporta nada; solo se anota el número.

**Cómo.**
1. En Scopus, entre a *Advanced document search*.
2. Copie una consulta completa (todo el bloque gris), péguela y ejecute.
3. Anote el número de resultados y la fecha en la tabla del final.
4. Si Scopus marca un error de sintaxis, anote el mensaje y pase a la siguiente.

Son doce consultas. Las tres primeras y la última miden bloques sueltos y sirven para diagnosticar.

## C1 · B1c · mezcla, versión de ciclos (bloque solo)

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A )
```

## C2 · B1ht · mezcla, versión de transferencia de calor (bloque solo)

```
( TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) OR TITLE-ABS-KEY(
  ( "binary mixture*" OR "multicomponent mixture*"
    OR "multi-component mixture*" OR "ternary mixture*" )
  W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) )
```

## C3 · B2 · almacenamiento térmico (bloque solo)

```
TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage"
  OR "heat storage" OR "storage of heat" OR "Carnot batter*"
  OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*"
  OR "thermally integrated" OR "storage tank*" OR thermocline*
  OR "packed bed*" OR "molten salt*" OR "phase change material*"
  OR "latent heat storage" OR "sensible heat storage"
  OR "hot water storage" OR "stratified tank*" OR "ice storage"
  OR "thermochemical storage" OR "thermochemical energy storage"
  OR "sorption storage" OR "sorption thermal storage"
  OR "compressed CO2 energy storage" OR CCES )
```

## C4 · SP1 · B1c AND B2

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage"
  OR "heat storage" OR "storage of heat" OR "Carnot batter*"
  OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*"
  OR "thermally integrated" OR "storage tank*" OR thermocline*
  OR "packed bed*" OR "molten salt*" OR "phase change material*"
  OR "latent heat storage" OR "sensible heat storage"
  OR "hot water storage" OR "stratified tank*" OR "ice storage"
  OR "thermochemical storage" OR "thermochemical energy storage"
  OR "sorption storage" OR "sorption thermal storage"
  OR "compressed CO2 energy storage" OR CCES )
```

## C5 · SP1, variante de precisión · B1c AND B2 AND B3e

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage"
  OR "heat storage" OR "storage of heat" OR "Carnot batter*"
  OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*"
  OR "thermally integrated" OR "storage tank*" OR thermocline*
  OR "packed bed*" OR "molten salt*" OR "phase change material*"
  OR "latent heat storage" OR "sensible heat storage"
  OR "hot water storage" OR "stratified tank*" OR "ice storage"
  OR "thermochemical storage" OR "thermochemical energy storage"
  OR "sorption storage" OR "sorption thermal storage"
  OR "compressed CO2 energy storage" OR CCES ) AND TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc
  OR "power cycle*" OR "Rankine cycle*" OR "vapor compression"
  OR "vapour compression" )
```

## C6 · SP4 amplia · B1c AND B3 AND B4

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc
  OR "power cycle*" OR "Rankine cycle*" OR "vapor compression"
  OR "vapour compression" OR compressor* OR expander* OR turbine* ) AND TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*"
  OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" OR measured OR laboratory )
```

## C7 · SP4 estrecha · B1c AND B3e AND B4e

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc
  OR "power cycle*" OR "Rankine cycle*" OR "vapor compression"
  OR "vapour compression" ) AND TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*"
  OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" )
```

## C8 · SP3 primarios, todos los años · B1ht AND B5

```
( TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) OR TITLE-ABS-KEY(
  ( "binary mixture*" OR "multicomponent mixture*"
    OR "multi-component mixture*" OR "ternary mixture*" )
  W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) ) AND ( TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling"
    OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
    OR "condensation heat transfer" OR "condensing heat transfer"
    OR "in-tube condensation" OR "mass transfer resistance" OR "film theory"
    OR ghaly OR shakir OR schlunder OR "Schlünder"
    OR "heat transfer degradation" OR "heat transfer deterioration"
    OR "two-phase pressure drop" OR "frictional pressure drop" )
  OR TITLE( boiling OR condens* OR evaporat* OR "heat transfer"
    OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" ) )
```

## C9 · SP3 primarios desde 2021 (ilustrativo) · C8 AND PUBYEAR > 2020

```
( TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) OR TITLE-ABS-KEY(
  ( "binary mixture*" OR "multicomponent mixture*"
    OR "multi-component mixture*" OR "ternary mixture*" )
  W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) ) AND ( TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling"
    OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
    OR "condensation heat transfer" OR "condensing heat transfer"
    OR "in-tube condensation" OR "mass transfer resistance" OR "film theory"
    OR ghaly OR shakir OR schlunder OR "Schlünder"
    OR "heat transfer degradation" OR "heat transfer deterioration"
    OR "two-phase pressure drop" OR "frictional pressure drop" )
  OR TITLE( boiling OR condens* OR evaporat* OR "heat transfer"
    OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" ) ) AND PUBYEAR > 2020
```

## C10 · SP3 revisiones · B1ht AND B5 AND filtro de revisión

```
( TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) OR TITLE-ABS-KEY(
  ( "binary mixture*" OR "multicomponent mixture*"
    OR "multi-component mixture*" OR "ternary mixture*" )
  W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) ) AND ( TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling"
    OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
    OR "condensation heat transfer" OR "condensing heat transfer"
    OR "in-tube condensation" OR "mass transfer resistance" OR "film theory"
    OR ghaly OR shakir OR schlunder OR "Schlünder"
    OR "heat transfer degradation" OR "heat transfer deterioration"
    OR "two-phase pressure drop" OR "frictional pressure drop" )
  OR TITLE( boiling OR condens* OR evaporat* OR "heat transfer"
    OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" ) ) AND ( DOCTYPE( re )
  OR TITLE( review OR overview OR "state of the art" OR "state-of-the-art"
    OR survey OR "systematic mapping" OR "scoping review" OR "meta-analys*"
    OR bibliometric* OR "research progress" OR "recent progress"
    OR "recent advances" OR "recent developments" )
  OR AUTHKEY( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* )
  OR ABS( "this review" OR "this paper reviews" OR "this article reviews"
    OR "this work reviews" OR "we review" OR "literature review"
    OR "comprehensive review" OR "critical review" OR "systematic review"
    OR "scoping review" ) )
```

## C11 · R-contexto · B1c AND B2 AND filtro de revisión

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary )
         W/3 ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine
             OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia"
         OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water" )
       W/5 ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR R404A OR R407C OR R407F OR R417A OR R422D OR R427A OR R438A
  OR R448A OR R449A OR R452A OR R452B OR R454A OR R454B OR R454C
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A ) AND TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage"
  OR "heat storage" OR "storage of heat" OR "Carnot batter*"
  OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*"
  OR "thermally integrated" OR "storage tank*" OR thermocline*
  OR "packed bed*" OR "molten salt*" OR "phase change material*"
  OR "latent heat storage" OR "sensible heat storage"
  OR "hot water storage" OR "stratified tank*" OR "ice storage"
  OR "thermochemical storage" OR "thermochemical energy storage"
  OR "sorption storage" OR "sorption thermal storage"
  OR "compressed CO2 energy storage" OR CCES ) AND ( DOCTYPE( re )
  OR TITLE( review OR overview OR "state of the art" OR "state-of-the-art"
    OR survey OR "systematic mapping" OR "scoping review" OR "meta-analys*"
    OR bibliometric* OR "research progress" OR "recent progress"
    OR "recent advances" OR "recent developments" )
  OR AUTHKEY( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* )
  OR ABS( "this review" OR "this paper reviews" OR "this article reviews"
    OR "this work reviews" OR "we review" OR "literature review"
    OR "comprehensive review" OR "critical review" OR "systematic review"
    OR "scoping review" ) )
```

## C12 · B5 solo (diagnóstico)

```
( TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling"
    OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
    OR "condensation heat transfer" OR "condensing heat transfer"
    OR "in-tube condensation" OR "mass transfer resistance" OR "film theory"
    OR ghaly OR shakir OR schlunder OR "Schlünder"
    OR "heat transfer degradation" OR "heat transfer deterioration"
    OR "two-phase pressure drop" OR "frictional pressure drop" )
  OR TITLE( boiling OR condens* OR evaporat* OR "heat transfer"
    OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" ) )
```

## Resultados

| Consulta | Qué mide | Resultados | Fecha | Observaciones |
|---|---|---|---|---|
| C1 | B1c · mezcla, versión de ciclos (bloque solo) | 9832 | 2026-12-11 | Primer intento en Scopus AI dio 100 (no válido); repetido en Advanced document search |
| C2 | B1ht · mezcla, versión de transferencia de calor (bloque solo) | 10796 | 2026-12-11 | La rama de transferencia de calor agrega 964 registros a C1 |
| C3 | B2 · almacenamiento térmico (bloque solo) | 186101 | 2026-12-11 | Bloque amplio esperado; solo diagnóstico |
| C4 | SP1 · B1c AND B2 | 285 | 2026-12-11 | Volumen manejable para cribado completo |
| C5 | SP1, variante de precisión · B1c AND B2 AND B3e | 136 | 2026-12-11 | Recorta 149 de 285 (52 %); con C4 manejable, la variante no parece necesaria |
| C6 | SP4 amplia · B1c AND B3 AND B4 | 1483 | 2026-12-11 | Dentro del presupuesto de 6000; no activa la escalera de recorte |
| C7 | SP4 estrecha · B1c AND B3e AND B4e | 953 | 2026-12-11 | Recorta 530 de 1483 (36 %); se elige con el conjunto de control de SP4 |
| C8 | SP3 primarios, todos los años · B1ht AND B5 | 2606 | 2026-12-11 | ≥ 800: se aplica el año de corte por fenómeno (regla del protocolo) |
| C9 | SP3 primarios desde 2021 (ilustrativo) · C8 AND PUBYEAR > 2020 | 684 | 2026-12-11 | Con corte en 2021 queda el 26 % de C8; el corte real se fija en F3 |
| C10 | SP3 revisiones · B1ht AND B5 AND filtro de revisión | 82 | 2026-12-11 | Del orden previsto (decenas) |
| C11 | R-contexto · B1c AND B2 AND filtro de revisión | 16 | 2026-12-11 | Pocas revisiones del cruce, coherente con F0 |
| C12 | B5 solo (diagnóstico) | 450077 | 2026-12-11 | Bloque amplio esperado; solo diagnóstico |

## Comprobación de ESCI en Web of Science

1. En Web of Science, abra la búsqueda de la Core Collection.
2. Junto a *Search in: Web of Science Core Collection* abra el menú *Editions*.
3. Anote qué ediciones aparecen y el rango de años de cada una, en especial ESCI.
4. Si ve un selector de rango de años (por ejemplo *Custom year range*), anote si permite elegir años anteriores a 2021 para ESCI.

**Resultado (verificado por el investigador el 11 de diciembre de 2026).** ESCI disponible desde **2021**: (x) límite de la suscripción  ( ) opción de la pantalla que se puede cambiar.

Ediciones que muestra el menú: SCI-EXPANDED, SSCI y AHCI desde 1975; CPCI-S y CPCI-SSH desde 1990; ESCI desde 2021. El selector de años filtra la búsqueda, pero no amplía lo contratado.
