#!/usr/bin/env python3
"""Bloques de búsqueda de Scopus (versión de trabajo) y generador de consultas de prueba de recuperación.
Uso (desde la raíz del proyecto):
    python3 -I herramientas/bloques_busqueda.py 01_busqueda/F2_control
Lee conjuntos_control.csv y escribe prueba_recuperacion_scopus.md en esa carpeta.
Historial de términos: ver 01_busqueda/F2_control/cosecha_terminos.md."""
import csv, os, sys

B1c = '''TITLE-ABS-KEY( zeotrop* OR "non-azeotrop*" OR nonazeotrop*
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
  OR R455A OR R457A OR R459A OR R463A OR R465A OR R468A )'''
B1ht = '( ' + B1c + ''' OR TITLE-ABS-KEY(
  ( "binary mixture*" OR "multicomponent mixture*"
    OR "multi-component mixture*" OR "ternary mixture*" )
  W/5 ( boiling OR condens* OR evaporat* OR "heat transfer" ) ) )'''
B2 = '''TITLE-ABS-KEY( "thermal energy storage" OR "thermal storage"
  OR "heat storage" OR "storage of heat" OR "Carnot batter*"
  OR "pumped thermal" OR PTES OR ZeoPTES OR "thermal batter*"
  OR "thermally integrated" OR "storage tank*" OR thermocline*
  OR "packed bed*" OR "molten salt*" OR "phase change material*"
  OR "latent heat storage" OR "sensible heat storage"
  OR "hot water storage" OR "stratified tank*" OR "ice storage"
  OR "thermochemical storage" OR "thermochemical energy storage"
  OR "sorption storage" OR "sorption thermal storage"
  OR "compressed CO2 energy storage" OR CCES )'''
B3 = '''TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc
  OR "power cycle*" OR "Rankine cycle*" OR "vapor compression"
  OR "vapour compression" OR compressor* OR expander* OR turbine* )'''
B3e = '''TITLE-ABS-KEY( "heat pump*" OR "organic Rankine" OR orc
  OR "power cycle*" OR "Rankine cycle*" OR "vapor compression"
  OR "vapour compression" )'''
B4 = '''TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*"
  OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" OR measured OR laboratory )'''
B4e = '''TITLE-ABS-KEY( experiment* OR "test rig*" OR "test bench*"
  OR "test facility" OR "experimental setup" OR "experimental set-up"
  OR prototype* OR "pilot plant" )'''
B5 = '''( TITLE-ABS-KEY( "heat transfer coefficient*" OR "flow boiling"
    OR "convective boiling" OR "boiling heat transfer" OR "pool boiling"
    OR "condensation heat transfer" OR "condensing heat transfer"
    OR "in-tube condensation" OR "mass transfer resistance" OR "film theory"
    OR ghaly OR shakir OR schlunder OR "Schlünder"
    OR "heat transfer degradation" OR "heat transfer deterioration"
    OR "two-phase pressure drop" OR "frictional pressure drop" )
  OR TITLE( boiling OR condens* OR evaporat* OR "heat transfer"
    OR "pressure drop" OR "phase change" OR "phase-change" OR "two-phase" ) )'''
REV = '''( DOCTYPE( re )
  OR TITLE( review OR overview OR "state of the art" OR "state-of-the-art"
    OR survey OR "systematic mapping" OR "scoping review" OR "meta-analys*"
    OR bibliometric* OR "research progress" OR "recent progress"
    OR "recent advances" OR "recent developments" )
  OR AUTHKEY( review* OR "state of the art" OR "state-of-the-art" OR bibliometric* )
  OR ABS( "this review" OR "this paper reviews" OR "this article reviews"
    OR "this work reviews" OR "we review" OR "literature review"
    OR "comprehensive review" OR "critical review" OR "systematic review"
    OR "scoping review" ) )'''

def dois(lst):
    return "( " + " OR ".join(f"DOI({d})" for d in lst) + " )"

def main(carpeta):
    rows = list(csv.DictReader(open(os.path.join(carpeta, "conjuntos_control.csv"))))
    sp = {k: [r["doi"] for r in rows if r["subpregunta"] == k] for k in ("SP1", "SP3", "SP4")}
    rev = [r["doi"] for r in rows if r["subpregunta"] == "SP3" and r["procedencia"] == "previas"]
    Q = [("P1a", "SP1: estudios de control presentes en Scopus", dois(sp["SP1"])),
         ("P1b", "SP1: recuperados por B1c AND B2", f"{B1c} AND {B2} AND {dois(sp['SP1'])}"),
         ("P3a", "SP3: estudios de control presentes en Scopus", dois(sp["SP3"])),
         ("P3b", "SP3: recuperados por B1ht AND B5", f"{B1ht} AND {B5} AND {dois(sp['SP3'])}"),
         ("P3c", "SP3: revisiones recuperadas por B1ht AND B5 AND filtro de revisión (de 3)", f"{B1ht} AND {B5} AND {REV} AND {dois(rev)}"),
         ("P4a", "SP4: estudios de control presentes en Scopus", dois(sp["SP4"])),
         ("P4b", "SP4: recuperados por la variante amplia B1c AND B3 AND B4", f"{B1c} AND {B3} AND {B4} AND {dois(sp['SP4'])}"),
         ("P4c", "SP4: recuperados por la variante estrecha B1c AND B3e AND B4e", f"{B1c} AND {B3e} AND {B4e} AND {dois(sp['SP4'])}")]
    L = ["# Prueba de recuperación en Scopus (fase 2)\n",
         "**Para qué.** Comprobar que las ecuaciones encuentran los estudios de los conjuntos de control congelados.",
         "Para cada subpregunta, la consulta *a* cuenta cuántos estudios de control están en Scopus, y la *b* cuántos de esos encuentra la ecuación. Si *b* es igual a *a*, la ecuación pasa.\n",
         "**Cómo.** Igual que los conteos: *Advanced document search*, pegar el bloque gris completo, ejecutar y anotar el número de *documents found*.",
         "Si un número de *b* es menor que el de *a*, no hace falta nada más: con el número yo identifico cuál falta.\n"]
    for c, t, q in Q:
        bal = q.count("(") - q.count(")")
        assert bal == 0, c
        L += [f"## {c} · {t}\n", "```", q, "```\n"]
    L += ["## Resultados\n", "| Consulta | Qué mide | Resultado | Fecha |", "|---|---|---|---|"]
    L += [f"| {c} | {t} |  |  |" for c, t, q in Q]
    open(os.path.join(carpeta, "prueba_recuperacion_scopus.md"), "w").write("\n".join(L) + "\n")
    print({k: len(v) for k, v in sp.items()}, "revisiones:", len(rev))

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(sys.argv[1])
