#!/usr/bin/env python3
"""Ecuaciones definitivas (con Enmienda 1, 2026-12-15) para Scopus, Web of Science y OpenAlex.
Uso: python3 -I herramientas/ecuaciones_definitivas.py 01_busqueda/F2_ecuaciones
Escribe ecuaciones_definitivas.md y openalex_definitivas.json. No modifica los archivos de pruebas anteriores."""
import json, os, sys

CODES = ("R404A R407A R407C R407F R407H R417A R422D R427A R436A R436B R438A R441A R442A R444A R444B R445A "
         "R446A R447A R447B R448A R449A R450A R451A R451B R452A R452B R453A R454A R454B R454C R455A R456A "
         "R457A R459A R460A R463A R465A R466A R468A R469A R470A R471A R472A R474A").split()
codes_plain = " OR ".join(CODES)
codes_hyph = " OR ".join(f'"R-{c[1:]}"' for c in CODES)

def B1c(near):  # near: 'W' (Scopus) o 'NEAR' (WoS)
    P = lambda n: f"{near}/{n}"
    return f'''( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*"
  OR "temperature gliding" OR "glide match*" OR "gliding temperature" OR "high glide" OR "high-glide"
  OR ( glide {P(3)} ( temperature OR match* OR evaporat* OR condens* OR heat ) )
  OR ZeoPTES OR kalina OR "Lorenz cycle*" OR "Lorentz cycle*"
  OR "refrigerant mixture*" OR "mixture refrigerant*" OR "mixed refrigerant*" OR "refrigerant blend*"
  OR "mixed working fluid*"
  OR ( ( mixture* OR blend* ) {P(3)} ( "working fluid*" OR refrigerant* ) )
  OR ( ( mixture* OR blend* ) {P(3)} ( cycle* OR "heat pump*" OR "Carnot batter*" OR rankine OR orc ) )
  OR ( ( binary OR multicomponent OR "multi-component" OR ternary OR quaternary ) {P(2)} ( "working fluid*" OR refrigerant* ) )
  OR ( ( CO2 OR "carbon dioxide" OR R744 ) {P(3)} ( mixture* OR blend* ) )
  OR ( ( propane OR isobutane OR butane OR pentane OR isopentane OR R290 OR R600a OR R1270 OR siloxane* ) {P(3)} ( mixture* OR blend* ) )
  OR ( composition {P(2)} ( adjust* OR regulat* OR tunab* OR shift* OR control* OR variab* OR separat* ) )
  OR "variable composition"
  OR ( ( ( binary OR multicomponent OR "multi-component" OR ternary ) {P(3)} ( mixture* OR blend* ) )
       AND ( refrigerant* OR "working fluid*" OR "heat pump*" OR rankine OR orc OR compressor* OR expander* OR turbine* ) )
  OR ( ( "ammonia-water" OR "ammonia water" OR "water-ammonia" OR "NH3-H2O" OR "NH3/H2O" OR "ammonia/water"
         OR "aqua-ammonia" OR "aqua ammonia" OR "NH3-water" OR "H2O-NH3" OR "H2O/NH3" OR "water/ammonia" )
       {P(5)} ( cycle* OR "power plant*" OR storage OR "heat pump*" ) )
  OR "compression-resorption" OR "compression resorption" OR "resorption heat pump*"
  OR "absorption-compression heat pump*" OR "hybrid absorption-compression" OR osenbr*
  OR "Goswami cycle*" OR "Uehara cycle*"
  OR {codes_plain}
  OR {codes_hyph} OR "HFC-407C" )'''

def B1ht_extra(near):
    return f'''( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" OR "ternary mixture*" )
  {near}/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) )'''

def B2(near, wos=False):
    extra = ' OR "phase-change material*" OR "thermal-energy storage"' if wos else ''
    return f'''( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat"
  OR ( ( thermal OR heat OR "hot water" OR latent OR sensible OR thermochemical ) {near}/3 storage )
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
  OR "compressed CO2 energy storage" OR CCES{extra} )'''

def B3e(wos=False):
    extra = ' OR "heat-pump*"' if wos else ''
    return f'''( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*" OR rankine OR kalina
  OR "vapor compression" OR "vapour compression" OR "trilateral flash" OR "organic flash"
  OR "heat pump water heater*" OR "water heater*" OR "heat pump dryer*" OR "compression-resorption"
  OR "transcritical cycle*" OR "Lorenz cycle*"{extra} )'''

B4e = '''( experiment* OR "test rig*" OR "test bench*" OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" OR "pilot-scale" OR "pilot scale" OR "demonstration plant"
  OR "field test*" OR "field trial*" OR "field measurement*" OR monitoring OR "test stand*" OR "test loop*"
  OR testbed* OR "test bed*" OR "test apparatus" OR "drop-in test*" )'''

B5_frases = '''( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
  OR "condensation heat transfer" OR "condensing heat transfer" OR "in-tube condensation" OR "flow condensation"
  OR "evaporation heat transfer" OR "condensation pressure drop" OR "evaporation pressure drop"
  OR "mass transfer resistance" OR "diffusion resistance" OR "concentration boundary layer" OR "film theory"
  OR ghaly OR shakir OR schlunder OR "Schlünder" OR Schluender OR "Bennett-Chen" OR "Silver-Bell" OR "Bell-Ghaly"
  OR "heat transfer degradation" OR "heat transfer deterioration" OR "two-phase pressure drop" OR "frictional pressure drop"
  OR "void fraction" OR "flow pattern*" )'''
B5_titulo = '''( boiling OR condens* OR evaporat* OR vapori* OR dryout OR "critical heat flux" OR "heat transfer"
  OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" )'''
REV_tit = '''( review OR overview OR "state of the art" OR "state-of-the-art" OR survey OR "systematic mapping"
    OR "scoping review" OR "meta-analys*" OR bibliometric* OR "research progress" OR "recent progress"
    OR "recent advances" OR "recent developments" OR "advances in" OR "progress in" OR perspective*
    OR "status and prospects" OR "challenges and opportunities" OR roadmap )'''
REV_ak = '( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* )'
REV_ab = '''( "this review" OR "this paper reviews" OR "this article reviews" OR "this work reviews" OR "we review"
    OR "literature review" OR "comprehensive review" OR "critical review" OR "systematic review" OR "scoping review" )'''

S = {"B1c": "TITLE-ABS-KEY" + B1c("W"),
     "B1ht": "( TITLE-ABS-KEY" + B1c("W") + " OR TITLE-ABS-KEY" + B1ht_extra("W") + " )",
     "B2": "TITLE-ABS-KEY" + B2("W"), "B3e": "TITLE-ABS-KEY" + B3e(), "B4e": "TITLE-ABS-KEY" + B4e,
     "B5": "( TITLE-ABS-KEY" + B5_frases + " OR TITLE" + B5_titulo + " )",
     "REV": "( DOCTYPE( re ) OR TITLE" + REV_tit + " OR AUTHKEY" + REV_ak + " OR ABS" + REV_ab + " )"}
SC = [("SP1 (y SP2)", "B1c AND B2"), ("SP3 revisiones (sin límite de año)", "B1ht AND B5 AND REV"),
      ("SP3 primarios", "B1ht AND B5 AND PUBYEAR > [año de corte]"), ("SP4 (variante estrecha)", "B1c AND B3e AND B4e"),
      ("R-contexto", "B1c AND B2 AND REV")]
W = [("#1 B1c", "TS=" + B1c("NEAR")), ("#2 rama de transferencia de calor de B1ht", "TS=" + B1ht_extra("NEAR")),
     ("#3 B2", "TS=" + B2("NEAR", True)), ("#4 B3e", "TS=" + B3e(True)), ("#5 B4e", "TS=" + B4e),
     ("#6 B5, frases en tema", "TS=" + B5_frases),
     ("#7 B5, términos generales en título", "TI=" + B5_titulo),
     ("#8 filtro de revisión", "DT=(Review) OR TI=" + REV_tit + " OR AK=" + REV_ak + " OR AB=" + REV_ab)]
WC = [("#9 SP1 (y SP2)", "#1 AND #3"), ("#10 B1ht", "#1 OR #2"), ("#11 B5", "#6 OR #7"),
      ("#12 SP3 sin límite de año", "#10 AND #11"), ("#13 SP3 revisiones (sin límite de año)", "#12 AND #8"),
      ("#14 SP4 (variante estrecha)", "#1 AND #4 AND #5"), ("#15 R-contexto", "#9 AND #8"),
      ("#16 SP3 primarios con año de corte", "#12 AND PY=([año de corte + 1]-2026)")]
OA = {
 "B1c": '(zeotropic OR zeotrope OR "non-azeotropic" OR nonazeotropic OR "temperature glide" OR "glide matching" OR "gliding temperature" OR "high glide" OR ZeoPTES OR Kalina OR "Lorenz cycle" OR "refrigerant mixture" OR "mixed refrigerant" OR "refrigerant blend" OR "mixed working fluid" OR "mixture working fluid" OR "binary mixture" OR "ternary mixture" OR "multicomponent working fluid" OR "composition adjustment" OR "composition adjustable" OR "variable composition" OR "ammonia-water" OR "water-ammonia" OR "NH3-H2O" OR "aqua-ammonia" OR "compression-resorption" OR "CO2 mixture" OR "hydrocarbon mixture" OR R407C OR R448A OR R449A OR R454B OR R454C OR R455A OR R469A OR R472A)',
 "B2": '("thermal energy storage" OR "thermal storage" OR "heat storage" OR "Carnot battery" OR "pumped thermal" OR "pumped heat" OR PTES OR "thermal battery" OR "thermally integrated" OR "storage tank" OR "buffer tank" OR "heat accumulator" OR thermocline OR "packed bed" OR "molten salt" OR "phase change material" OR "latent heat storage" OR "sensible heat storage" OR "hot water storage" OR "thermochemical storage" OR "sorption storage" OR "electrothermal energy storage")',
 "B3e": '("heat pump" OR "organic Rankine" OR ORC OR "power cycle" OR "Rankine cycle" OR Kalina OR "vapor compression" OR "vapour compression" OR "water heater" OR "trilateral flash")',
 "B4e": '(experiment OR experimental OR "test rig" OR "test bench" OR "test facility" OR prototype OR "pilot plant" OR "field test" OR "field trial" OR monitoring OR testbed)',
 "B5": '("heat transfer coefficient" OR "flow boiling" OR "pool boiling" OR "boiling heat transfer" OR "condensation heat transfer" OR "flow condensation" OR "in-tube condensation" OR "mass transfer resistance" OR "two-phase pressure drop" OR "film theory" OR dryout OR "void fraction")'}
OAQ = {"OA-SP1": f'{OA["B1c"]} AND {OA["B2"]}', "OA-SP3": f'{OA["B1c"]} AND {OA["B5"]}',
       "OA-SP4": f'{OA["B1c"]} AND {OA["B3e"]} AND {OA["B4e"]}'}

def bal(q):
    assert q.count("(") == q.count(")"), q[:60]

def main(out):
    L = ["# Ecuaciones definitivas (fase 2, con Enmienda 1 del 15 de diciembre de 2026)\n",
         "Generado por `herramientas/ecuaciones_definitivas.py`. Reemplaza a las versiones de trabajo de `ecuaciones_wos_openalex.md` y del anexo del protocolo, que quedan como registro de las pruebas.\n",
         "Cambios respecto de la versión probada: ver `../../07_enmiendas.md` (Enmienda 1). Todos son agregados de términos más la corrección de la línea de revisiones de SP3 en Web of Science, de modo que la prueba de recuperación con los conjuntos de control sigue siendo válida.\n",
         "## Scopus · Advanced document search\n"]
    for k, q in S.items():
        bal(q); L += [f"### {k}\n", "```", q, "```\n"]
    L += ["### Combinaciones\n", "| Búsqueda | Combinación |", "|---|---|"] + [f"| {a} | `{b}` |" for a, b in SC]
    L += ["\nPara ejecutar cada combinación se pega el texto completo de los bloques unidos con AND (ver `consultas_ejecucion_scopus.md` cuando se prepare la búsqueda definitiva).\n",
          "## Web of Science Core Collection · Advanced search, línea por línea\n",
          "Índices: SCI-EXPANDED, SSCI, AHCI, CPCI-S, CPCI-SSH, ESCI (este último desde 2021 en la suscripción de la UACh). No aceptar la sugerencia ortográfica *Did you mean?*.\n"]
    for k, q in W:
        bal(q); L += [f"### {k}\n", "```", q, "```\n"]
    L += ["### Combinaciones\n", "| Línea | Combinación |", "|---|---|"] + [f"| {a} | `{b}` |" for a, b in WC]
    L += ["\nAño de corte: `PUBYEAR > X` en Scopus equivale a `PY=(X+1)-2026` en Web of Science. Los registros *Early Access* se tratan por su año de publicación en línea (PY); se declara.\n",
          "## OpenAlex · preprints\n",
          "Filtro `title_and_abstract.search` con `type:preprint`. Sin proximidad ni comodines; las ramas con proximidad se traducen como frases. Se verifica con casos conocidos que los preprints de SSRN y Research Square lleven el tipo preprint.\n"]
    for k, q in OAQ.items():
        bal(q); L += [f"### {k}\n", "```", q, "```\n"]
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "ecuaciones_definitivas.md"), "w").write("\n".join(L) + "\n")
    json.dump(OAQ, open(os.path.join(out, "openalex_definitivas.json"), "w"), indent=1, ensure_ascii=False)
    json.dump({"scopus": S, "scopus_combinaciones": SC}, open(os.path.join(out, "scopus_bloques_definitivos.json"), "w"), indent=1, ensure_ascii=False)
    print("ok", len(CODES), "códigos")

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(sys.argv[1])
