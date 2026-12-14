#!/usr/bin/env python3
"""Traducción de los bloques de Scopus a Web of Science (línea por línea) y a OpenAlex.
Uso: python3 -I herramientas/ecuaciones_wos_openalex.py 01_busqueda/F2_control 01_busqueda/F2_ecuaciones"""
import csv, os, sys
W = {}
W["#1 B1c"] = '''TS=( zeotrop* OR "non-azeotrop*" OR nonazeotrop* OR "temperature glide*"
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
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A )'''
W["#2 rama de transferencia de calor de B1ht"] = '''TS=( ( "binary mixture*" OR "multicomponent mixture*" OR "multi-component mixture*" OR "ternary mixture*" )
  NEAR/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) )'''
W["#3 B2"] = '''TS=( "thermal energy storage" OR "thermal storage" OR "heat storage" OR "storage of heat"
  OR "Carnot batter*" OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*"
  OR "thermally integrated" OR "storage tank*" OR thermocline* OR "packed bed*"
  OR "molten salt*" OR "phase change material*" OR "latent heat storage"
  OR "sensible heat storage" OR "hot water storage" OR "stratified tank*" OR "ice storage"
  OR "thermochemical storage" OR "thermochemical energy storage" OR "sorption storage"
  OR "sorption thermal storage" OR "compressed CO2 energy storage" OR CCES )'''
W["#4 B3e"] = '''TS=( "heat pump*" OR "organic Rankine" OR orc OR "power cycle*" OR "Rankine cycle*"
  OR "vapor compression" OR "vapour compression" )'''
W["#5 B4e"] = '''TS=( experiment* OR "test rig*" OR "test bench*" OR "test facility"
  OR "experimental setup" OR "experimental set-up" OR prototype* OR "pilot plant" )'''
W["#6 B5, frases en tema"] = '''TS=( "heat transfer coefficient*" OR "flow boiling" OR "convective boiling"
  OR "boiling heat transfer" OR "pool boiling" OR "condensation heat transfer"
  OR "condensing heat transfer" OR "in-tube condensation" OR "mass transfer resistance"
  OR "film theory" OR ghaly OR shakir OR schlunder OR "Schlünder"
  OR "heat transfer degradation" OR "heat transfer deterioration"
  OR "two-phase pressure drop" OR "frictional pressure drop" )'''
W["#7 B5, términos generales en título"] = '''TI=( boiling OR condens* OR evaporat* OR "heat transfer" OR "pressure drop"
  OR "phase change" OR "phase-change" OR "two-phase" )'''
W["#8 filtro de revisión"] = '''DT=(Review) OR TI=( review OR overview OR "state of the art" OR "state-of-the-art"
  OR survey OR "systematic mapping" OR "scoping review" OR "meta-analys*" OR bibliometric*
  OR "research progress" OR "recent progress" OR "recent advances" OR "recent developments" )
  OR AK=( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* )
  OR AB=( "this review" OR "this paper reviews" OR "this article reviews" OR "this work reviews"
  OR "we review" OR "literature review" OR "comprehensive review" OR "critical review"
  OR "systematic review" OR "scoping review" )'''
COMB = [("#9 SP1 (y SP2)", "#1 AND #3"), ("#10 B1ht", "#1 OR #2"), ("#11 B5", "#6 OR #7"),
        ("#12 SP3 primarios (agregar el límite de año de corte)", "#10 AND #11"),
        ("#13 SP3 revisiones", "#12 AND #8"), ("#14 SP4 (variante estrecha)", "#1 AND #4 AND #5"),
        ("#15 R-contexto", "#9 AND #8")]
# OpenAlex: búsqueda booleana en título y resumen; sin proximidad ni comodines (usa lematización).
OA = {
 "B1c": '(zeotropic OR "non-azeotropic" OR nonazeotropic OR "temperature glide" OR "glide matching" OR "gliding temperature" OR "high glide" OR ZeoPTES OR Kalina OR "refrigerant mixture" OR "mixed working fluid" OR "mixture working fluid" OR "binary mixture" OR "ternary mixture" OR "composition adjustment" OR "composition adjustable" OR "ammonia-water" OR R407C OR R448A OR R449A OR R454B OR R454C OR R455A)',
 "B2": '("thermal energy storage" OR "thermal storage" OR "heat storage" OR "Carnot battery" OR "pumped thermal" OR PTES OR "thermal battery" OR "thermally integrated" OR "storage tank" OR thermocline OR "packed bed" OR "molten salt" OR "phase change material" OR "latent heat storage" OR "sensible heat storage" OR "hot water storage" OR "thermochemical storage" OR "sorption storage")',
 "B3e": '("heat pump" OR "organic Rankine" OR ORC OR "power cycle" OR "Rankine cycle" OR "vapor compression" OR "vapour compression")',
 "B4e": '(experiment OR experimental OR "test rig" OR "test bench" OR "test facility" OR prototype OR "pilot plant")',
 "B5": '("heat transfer coefficient" OR "flow boiling" OR "pool boiling" OR "boiling heat transfer" OR "condensation heat transfer" OR "in-tube condensation" OR "mass transfer resistance" OR "two-phase pressure drop" OR "film theory")'}
OAQ = [("OA-SP1", f'{OA["B1c"]} AND {OA["B2"]}'), ("OA-SP3", f'{OA["B1c"]} AND {OA["B5"]}'),
       ("OA-SP4", f'{OA["B1c"]} AND {OA["B3e"]} AND {OA["B4e"]}')]

def dos(lst): return "DO=(" + " OR ".join(lst) + ")"

def main(ctrl, out):
    os.makedirs(out, exist_ok=True)
    rows = list(csv.DictReader(open(os.path.join(ctrl, "conjuntos_control.csv"))))
    sp = {k: [r["doi"] for r in rows if r["subpregunta"] == k] for k in ("SP1", "SP3", "SP4")}
    L = ["# Ecuaciones de Web of Science y OpenAlex (fase 2)\n",
         "Traducción de los bloques de Scopus validados con los conjuntos de control (`../F2_control/`). Generado por `herramientas/ecuaciones_wos_openalex.py`.\n",
         "## Web of Science Core Collection · búsqueda avanzada, línea por línea\n",
         "Pegar cada línea por separado en *Advanced search*. Web of Science numera las líneas en el historial (#1, #2, ...). Si la numeración del historial no coincide con la de abajo, usar la del historial al combinar.\n"]
    for k, q in W.items():
        assert q.count("(") == q.count(")"), k
        L += [f"### {k}\n", "```", q, "```\n"]
    L += ["### Combinaciones\n", "| Línea | Combinación |", "|---|---|"] + [f"| {k} | `{c}` |" for k, c in COMB]
    L += ["\n## Prueba de recuperación en Web of Science\n",
          "Igual que en Scopus: *a* cuenta los estudios de control presentes; *b* los que encuentra la combinación. Ejecutar después de las líneas #1 a #15.\n"]
    T = [("W1a", "SP1 presentes", dos(sp["SP1"])), ("W1b", "SP1 recuperados", "#9 AND " + dos(sp["SP1"])),
         ("W3a", "SP3 presentes", dos(sp["SP3"])), ("W3b", "SP3 recuperados", "#12 AND " + dos(sp["SP3"])),
         ("W4a", "SP4 presentes", dos(sp["SP4"])), ("W4b", "SP4 recuperados", "#14 AND " + dos(sp["SP4"]))]
    for c, t, q in T: L += [f"### {c} · {t}\n", "```", q, "```\n"]
    L += ["| Consulta | Qué mide | Resultado | Fecha |", "|---|---|---|---|"] + [f"| {c} | {t} |  |  |" for c, t, q in T]
    L += ["\n## OpenAlex · preprints\n",
          "Búsqueda booleana en título y resumen (`title_and_abstract.search`), con filtro `type:preprint`. OpenAlex no admite proximidad ni comodines y aplica lematización, por lo que las ramas con proximidad de Scopus se traducen como frases o se omiten. La ejecuta Claude y registra fecha y conteos.\n"]
    for c, q in OAQ: L += [f"### {c}\n", "```", q, "```\n"]
    open(os.path.join(out, "ecuaciones_wos_openalex.md"), "w").write("\n".join(L) + "\n")
    import json; json.dump(dict(OAQ), open(os.path.join(out, "openalex_consultas.json"), "w"), indent=1)
    print("ok")

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
