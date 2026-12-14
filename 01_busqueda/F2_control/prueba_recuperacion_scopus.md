# Prueba de recuperación en Scopus (fase 2)

**Para qué.** Comprobar que las ecuaciones encuentran los estudios de los conjuntos de control congelados.
Para cada subpregunta, la consulta *a* cuenta cuántos estudios de control están en Scopus, y la *b* cuántos de esos encuentra la ecuación. Si *b* es igual a *a*, la ecuación pasa.

**Cómo.** Igual que los conteos: *Advanced document search*, pegar el bloque gris completo, ejecutar y anotar el número de *documents found*.
Si un número de *b* es menor que el de *a*, no hace falta nada más: con el número yo identifico cuál falta.

## P1a · SP1: estudios de control presentes en Scopus

```
( DOI(10.1016/j.est.2026.120631) OR DOI(10.1016/j.energy.2025.138972) OR DOI(10.1016/j.enconman.2025.121009) OR DOI(10.1016/j.applthermaleng.2024.124652) OR DOI(10.1016/j.energy.2026.142356) OR DOI(10.1002/ente.202502620) OR DOI(10.1016/j.energy.2026.142944) OR DOI(10.1016/j.energy.2024.133328) OR DOI(10.1016/j.apenergy.2024.123693) OR DOI(10.1016/j.enconman.2022.116117) )
```

## P1b · SP1: recuperados por B1c AND B2

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR "high glide" OR "high-glide"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) W/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( composition W/2 ( adjust* OR regulat* OR tunab* OR shift* ) )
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
  OR "compressed CO2 energy storage" OR CCES ) AND ( DOI(10.1016/j.est.2026.120631) OR DOI(10.1016/j.energy.2025.138972) OR DOI(10.1016/j.enconman.2025.121009) OR DOI(10.1016/j.applthermaleng.2024.124652) OR DOI(10.1016/j.energy.2026.142356) OR DOI(10.1002/ente.202502620) OR DOI(10.1016/j.energy.2026.142944) OR DOI(10.1016/j.energy.2024.133328) OR DOI(10.1016/j.apenergy.2024.123693) OR DOI(10.1016/j.enconman.2022.116117) )
```

## P3a · SP3: estudios de control presentes en Scopus

```
( DOI(10.1016/j.ijheatmasstransfer.2020.120570) OR DOI(10.3390/en15062241) OR DOI(10.3390/en16041951) OR DOI(10.1016/j.enconman.2025.120562) OR DOI(10.1016/j.applthermaleng.2026.130711) OR DOI(10.3390/en18082074) OR DOI(10.1016/j.applthermaleng.2026.132164) OR DOI(10.1016/j.ijrefrig.2025.11.025) OR DOI(10.1016/j.applthermaleng.2025.128465) OR DOI(10.1016/j.ijheatmasstransfer.2026.129557) OR DOI(10.1016/j.applthermaleng.2022.119418) OR DOI(10.1016/j.ijthermalsci.2021.107090) )
```

## P3b · SP3: recuperados por B1ht AND B5

```
( TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR "high glide" OR "high-glide"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) W/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( composition W/2 ( adjust* OR regulat* OR tunab* OR shift* ) )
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
    OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" ) ) AND ( DOI(10.1016/j.ijheatmasstransfer.2020.120570) OR DOI(10.3390/en15062241) OR DOI(10.3390/en16041951) OR DOI(10.1016/j.enconman.2025.120562) OR DOI(10.1016/j.applthermaleng.2026.130711) OR DOI(10.3390/en18082074) OR DOI(10.1016/j.applthermaleng.2026.132164) OR DOI(10.1016/j.ijrefrig.2025.11.025) OR DOI(10.1016/j.applthermaleng.2025.128465) OR DOI(10.1016/j.ijheatmasstransfer.2026.129557) OR DOI(10.1016/j.applthermaleng.2022.119418) OR DOI(10.1016/j.ijthermalsci.2021.107090) )
```

## P3c · SP3: revisiones recuperadas por B1ht AND B5 AND filtro de revisión (de 3)

```
( TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR "high glide" OR "high-glide"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) W/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( composition W/2 ( adjust* OR regulat* OR tunab* OR shift* ) )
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
    OR "scoping review" ) ) AND ( DOI(10.1016/j.ijheatmasstransfer.2020.120570) OR DOI(10.3390/en15062241) OR DOI(10.3390/en16041951) )
```

## P4a · SP4: estudios de control presentes en Scopus

```
( DOI(10.1016/j.energy.2026.140352) OR DOI(10.1016/j.energy.2025.137333) OR DOI(10.1016/j.applthermaleng.2026.130721) OR DOI(10.1016/j.ijrefrig.2024.11.034) OR DOI(10.1016/j.ijrefrig.2025.01.008) OR DOI(10.1016/j.csite.2026.107985) OR DOI(10.1016/j.ijrefrig.2023.11.018) OR DOI(10.3390/en17081981) OR DOI(10.1016/j.enconman.2023.117540) OR DOI(10.1016/j.energy.2022.126188) )
```

## P4b · SP4: recuperados por la variante amplia B1c AND B3 AND B4

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR "high glide" OR "high-glide"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) W/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( composition W/2 ( adjust* OR regulat* OR tunab* OR shift* ) )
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
  OR prototype* OR "pilot plant" OR measured OR laboratory ) AND ( DOI(10.1016/j.energy.2026.140352) OR DOI(10.1016/j.energy.2025.137333) OR DOI(10.1016/j.applthermaleng.2026.130721) OR DOI(10.1016/j.ijrefrig.2024.11.034) OR DOI(10.1016/j.ijrefrig.2025.01.008) OR DOI(10.1016/j.csite.2026.107985) OR DOI(10.1016/j.ijrefrig.2023.11.018) OR DOI(10.3390/en17081981) OR DOI(10.1016/j.enconman.2023.117540) OR DOI(10.1016/j.energy.2022.126188) )
```

## P4c · SP4: recuperados por la variante estrecha B1c AND B3e AND B4e

```
TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
  OR "temperature glide*" OR "glide match*" OR "gliding temperature"
  OR "high glide" OR "high-glide"
  OR ZeoPTES OR kalina OR "refrigerant mixture*" OR "mixture refrigerant*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) W/3 ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) W/3 ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( composition W/2 ( adjust* OR regulat* OR tunab* OR shift* ) )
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
  OR prototype* OR "pilot plant" ) AND ( DOI(10.1016/j.energy.2026.140352) OR DOI(10.1016/j.energy.2025.137333) OR DOI(10.1016/j.applthermaleng.2026.130721) OR DOI(10.1016/j.ijrefrig.2024.11.034) OR DOI(10.1016/j.ijrefrig.2025.01.008) OR DOI(10.1016/j.csite.2026.107985) OR DOI(10.1016/j.ijrefrig.2023.11.018) OR DOI(10.3390/en17081981) OR DOI(10.1016/j.enconman.2023.117540) OR DOI(10.1016/j.energy.2022.126188) )
```

## Resultados

| Consulta | Qué mide | Resultado | Fecha |
|---|---|---|---|
| P1a | SP1: estudios de control presentes en Scopus | 10 | 2026-12-14 |
| P1b | SP1: recuperados por B1c AND B2 | 10 | 2026-12-14 |
| P3a | SP3: estudios de control presentes en Scopus | 12 | 2026-12-14 |
| P3b | SP3: recuperados por B1ht AND B5 | 12 | 2026-12-14 |
| P3c | SP3: revisiones recuperadas por B1ht AND B5 AND filtro de revisión (de 3) | 3 | 2026-12-14 |
| P4a | SP4: estudios de control presentes en Scopus | 9 | 2026-12-14 |
| P4b | SP4: recuperados por la variante amplia B1c AND B3 AND B4 | 9 | 2026-12-14 |
| P4c | SP4: recuperados por la variante estrecha B1c AND B3e AND B4e | 9 | 2026-12-14 |

**Nota P4a (2026-12-14).** Falta en Scopus 10.1016/j.csite.2026.107985 (Case Studies in Thermal Engineering, 2026, ORC con mezcla zeotrópica fuera de diseño), probablemente aún no indexado. No es un fallo de la ecuación. El denominador de SP4 en Scopus es 9; ese estudio se verifica en Web of Science y en OpenAlex.

## Conclusión (2026-12-14)

- SP1: 10/10. Pasa.
- SP3: 12/12, y las 3 revisiones con el filtro de revisión. Pasa. Los dos estudios sin término de fenómeno en el título se recuperan: la restricción de B5 al título se mantiene.
- SP4: 9/9 en ambas variantes (un estudio de 2026 no indexado en Scopus). Pasa. Por la regla del protocolo se usa la **variante estrecha** (B1c AND B3e AND B4e).
