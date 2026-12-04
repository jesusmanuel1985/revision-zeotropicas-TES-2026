#!/usr/bin/env python3
"""Genera las tablas LaTeX del diagnóstico F0 desde los CSV de cribado y solapamiento.

Uso (desde la raíz del proyecto de revisión):
    python3 -I herramientas/tabla_solapamiento_F0.py 01_busqueda/F0_exploratoria

Entradas: cribado/cribado_F0.csv · solapamiento/tabla_solapamiento.csv
Salidas:  solapamiento/generado/{tabla_C,tabla_AB,lista_N3,conteos}.tex
"""
import collections
import csv
import os
import sys

csv.field_size_limit(10**9)
PROF = {"subsección": r"\textbf{subsección}", "párrafos": r"\textbf{párrafos}", "mención": "mención",
        "ninguna": "ninguna", "no evaluable": "no evaluable"}


def tex(s):
    rep = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
           "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\^{}"}
    s = "".join(rep.get(c, c) for c in s)
    return s.replace("–", "--").replace("—", "---").replace("CO2", r"CO\textsubscript{2}").replace("NH3", r"NH\textsubscript{3}").replace("H2O", r"H\textsubscript{2}O")


def metodo(r):
    partes = []
    if r["bases_y_consulta"] not in ("no declaradas", "no evaluable"):
        partes.append(r["bases_y_consulta"])
    for k, et in (("ventana", "ventana"), ("corpus", "corpus"), ("fecha_busqueda", "búsqueda")):
        if r[k] not in ("no declarada", "no declarado", "no evaluable"):
            partes.append(f"{et}: {r[k]}")
    return tex("; ".join(partes)) if partes else r"\textit{no declara método}"


def main(base):
    crib = {r["id"]: r for r in csv.DictReader(open(os.path.join(base, "cribado", "cribado_F0.csv")))}
    sol = list(csv.DictReader(open(os.path.join(base, "solapamiento", "tabla_solapamiento.csv"))))
    gen = os.path.join(base, "solapamiento", "generado")
    os.makedirs(gen, exist_ok=True)

    def fila(r, cruce_col=True):
        c = crib[r["id"]]
        fuente = "" if r["fuente_datos"] == "texto completo" else r"$^{\ast}$"
        return (f"{r['id']}{fuente} & \\cite{{{r['id']}}} & {c['anio']} & {tex(r['objetivo'])} & "
                f"{tex(r['tipo'])} & {metodo(r)} & {r['n_referencias']} & "
                f"{PROF[r['profundidad_cruce']]}: {tex(r['cruce'])} \\\\")

    orden = {"subsección": 0, "párrafos": 1, "mención": 2, "ninguna": 3, "no evaluable": 4}
    for nombre, ejes in (("tabla_C", {"C"}), ("tabla_AB", {"A", "B"})):
        filas = sorted([r for r in sol if r["eje"] in ejes],
                       key=lambda r: (r["eje"], orden[r["profundidad_cruce"]], crib[r["id"]]["anio"]))
        macro = {"tabla_C": "FilasC", "tabla_AB": "FilasAB"}[nombre]
        with open(os.path.join(gen, nombre + ".tex"), "w") as f:
            f.write("% Generado por herramientas/tabla_solapamiento_F0.py. No editar a mano.\n")
            f.write("\\newcommand{\\" + macro + "}{%\n")
            prev = None
            for r in filas:
                if len(ejes) > 1 and r["eje"] != prev:
                    prev = r["eje"]
                    f.write(r"\midrule" + "\n" + r"\multicolumn{8}{l}{\textbf{Eje " + prev + "}}" + r" \\" + "\n" + r"\midrule" + "\n")
                f.write(fila(r) + "\n")
            f.write("}\n")

    n3 = sorted([r for r in crib.values() if r["nivel"] == "3"], key=lambda r: (r["ejes"], r["anio"], r["id"]))
    with open(os.path.join(gen, "lista_N3.tex"), "w") as f:
        f.write("% Generado por herramientas/tabla_solapamiento_F0.py. No editar a mano.\n")
        f.write("\\newcommand{\\FilasNTres}{%\n")
        prev = None
        for r in n3:
            if r["ejes"] != prev:
                prev = r["ejes"]
                f.write(r"\midrule" + "\n" + r"\multicolumn{4}{l}{\textbf{Eje " + prev + "}}" + r" \\" + "\n" + r"\midrule" + "\n")
            f.write(f"{r['id']} & \\cite{{{r['id']}}} & {r['anio']} & {tex(r['justificacion'])} \\\\\n")
        f.write("}\n")

    cnt = collections.Counter((r["eje"], r["profundidad_cruce"]) for r in sol)
    disp = sum(r["fuente_datos"] == "texto completo" for r in sol)
    inc = [r for r in crib.values() if r["decision"] == "incluir"]
    with open(os.path.join(gen, "conteos.tex"), "w") as f:
        f.write("% Generado por herramientas/tabla_solapamiento_F0.py. No editar a mano.\n")
        for k, v in {"NIncluidas": len(inc), "NNivelDos": len(sol), "NNivelTres": len(n3), "NTextoCompleto": disp,
                     "NSoloResumen": len(sol) - disp, "NEjeC": sum(r["eje"] == "C" for r in sol),
                     "NCSubseccion": cnt[("C", "subsección")], "NCParrafos": cnt[("C", "párrafos")],
                     "NCMencion": cnt[("C", "mención")], "NCNinguna": cnt[("C", "ninguna")],
                     "NCNoEval": cnt[("C", "no evaluable")],
                     "NABAlmacen": sum(1 for r in sol if r["eje"] in "AB" and r["profundidad_cruce"] == "mención")}.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
    print(f"{len(sol)} filas de nivel 2 · {len(n3)} de nivel 3 · texto completo {disp}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
