#!/usr/bin/env python3
"""Inventario de la colección inicial de PDFs (Marco ESR-Ingeniería v1.3, insumo de F0 y F2-P1).

Uso (desde la raíz del proyecto de revisión):
    python3 -I herramientas/inventario_coleccion.py "<carpeta de PDFs>" 01_busqueda/coleccion_inicial

Entradas
    <carpeta de PDFs>                      PDFs reunidos antes del protocolo
    <salida>/clasificacion_manual.csv      clasificación hecha a mano (editable)
    <salida>/crossref/<archivo>.json       caché de Crossref (se descarga si falta)

Salidas (todas regenerables; no editar a mano)
    <salida>/inventario.csv
    <salida>/coleccion_inicial.bib
    <salida>/generado/tabla_inventario.tex
    <salida>/generado/resumen_conteos.tex

Requiere pdftotext (poppler). Solo consulta Crossref para DOIs sin caché.
"""
import csv
import html
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.parse
import urllib.request
from collections import Counter, OrderedDict

UA = {"User-Agent": "bib-metadata-client/1.0"}
DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+")

ETIQ = {
    "rol": OrderedDict([
        ("F0-previa", "Revisión previa (insumo de F0)"),
        ("nucleo", "Núcleo: mezclas zeotrópicas en almacenamiento"),
        ("componente", "Componente: mezclas en bomba de calor u ORC"),
        ("fenomeno", "Fenómeno: transferencia de calor y deslizamiento"),
        ("contexto-almac", "Contexto: almacenamiento sin mezclas"),
        ("periferico", "Periférico"),
    ]),
    "sistema": OrderedDict([
        ("PTES", "Batería de Carnot o PTES"),
        ("ORC", "Ciclo Rankine orgánico (ORC)"),
        ("BC", "Bomba de calor"),
        ("REF", "Refrigeración y aire acondicionado"),
        ("TC", "Transferencia de calor e intercambiadores"),
        ("TES", "Almacenamiento térmico sin ciclo"),
        ("GEN", "Refrigerantes en general"),
        ("SEG", "Seguridad"),
        ("PROP", "Propiedades y software"),
    ]),
    "metodo": OrderedDict([
        ("experimental", "Experimental"),
        ("exp+sim", "Experimental y simulación"),
        ("simulacion", "Simulación"),
        ("conceptual", "Conceptual"),
        ("revision", "Revisión"),
        ("n.a.", "No aplica"),
    ]),
    "mezcla": OrderedDict([
        ("evaluada", "Evaluada"),
        ("mencionada", "Solo mencionada"),
        ("azeotropica", "Azeotrópica"),
        ("no", "No"),
        ("n.a.", "No aplica"),
    ]),
}
ABREV_METODO = {"experimental": "Exp", "exp+sim": "Exp+Sim", "simulacion": "Sim",
                "conceptual": "Conc", "revision": "Rev", "n.a.": "--"}
ABREV_MEZCLA = {"evaluada": "Eval", "mencionada": "Menc", "azeotropica": "Azeo",
                "no": "No", "n.a.": "--"}
ABREV_ROL = {"F0-previa": "F0", "nucleo": "Núcleo", "componente": "Comp",
             "fenomeno": "Fen", "contexto-almac": "Ctx", "periferico": "Perif"}
PERIODOS = [(0, 2010, "hasta 2010"), (2011, 2015, "2011--2015"),
            (2016, 2020, "2016--2020"), (2021, 2025, "2021--2025"), (2026, 9999, "desde 2026")]


def doi_desde_pdf(ruta):
    txt = subprocess.run(["pdftotext", "-l", "2", ruta, "-"], capture_output=True,
                         text=True, errors="ignore").stdout
    m = DOI_RE.search(txt)
    return m.group(0).rstrip(".") if m else ""


def crossref(doi, cache):
    if os.path.exists(cache):
        with open(cache) as f:
            return json.load(f)["message"]
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        data = json.load(r)
    with open(cache, "w") as f:
        json.dump(data, f)
    return data["message"]


def limpio(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s or ""))
    return " ".join(s.split())


def tex(s):
    rep = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
           "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\^{}"}
    s = "".join(rep.get(c, c) for c in s)
    return s.replace("–", "--").replace("—", "---").replace("℃", r"\,°C")


def ascii_(s):
    return re.sub(r"[^A-Za-z]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode())


VACIAS = {"a", "an", "the", "on", "of", "in", "and", "for", "is", "with", "using"}


def clave(m, usadas):
    a = m.get("author") or [{}]
    fam = ascii_(a[0].get("family", "anon")) or "anon"
    anio = str(anio_de(m))
    palabra = next((ascii_(w) for w in limpio((m.get("title") or [""])[0]).split()
                    if ascii_(w) and ascii_(w).lower() not in VACIAS), "x")
    k = f"{fam}{anio}{palabra.capitalize()}"
    base, i = k, 0
    while k in usadas:
        i += 1
        k = base + "abcdefghij"[i - 1]
    usadas.add(k)
    return k


def anio_de(m):
    for campo in ("published-print", "published", "issued", "published-online"):
        dp = (m.get(campo) or {}).get("date-parts", [[None]])[0]
        if dp and dp[0]:
            return dp[0]
    return ""


def bibtex(k, m, fila):
    autores = " and ".join(
        f"{a.get('family', '')}, {a.get('given', '')}".strip(", ") if a.get("family") else a.get("name", "")
        for a in m.get("author", []))
    campos = OrderedDict([
        ("author", autores),
        ("title", "{" + tex(limpio((m.get("title") or [""])[0])) + "}"),
        ("journal", tex(limpio((m.get("container-title") or [""])[0]))),
        ("year", str(anio_de(m))),
        ("volume", m.get("volume", "")),
        ("number", m.get("issue", "")),
        ("pages", (m.get("page") or m.get("article-number") or "").replace("-", "--")),
        ("doi", m.get("DOI", "")),
        ("file", fila["archivo"]),
    ])
    if fila["version"] != "publicada":
        campos["addendum"] = f"PDF local: versión {fila['version']}"
    tipo = "article" if m.get("type") == "journal-article" else "misc"
    cuerpo = ",\n".join(f"  {c} = {{{v}}}" for c, v in campos.items() if v)
    return f"@{tipo}{{{k},\n{cuerpo}\n}}\n"


def tabla_conteo(titulo, filas, encabezado=("Categoría", "$n$")):
    out = [r"\begin{tabular}{lr}", r"\toprule", f"{encabezado[0]} & {encabezado[1]} \\\\", r"\midrule"]
    out += [f"{tex(a)} & {b} \\\\" for a, b in filas]
    out += [r"\midrule", f"Total & {sum(b for _, b in filas)} \\\\", r"\bottomrule", r"\end{tabular}"]
    return f"% {titulo}\n" + "\n".join(out)


def cruzada(filas_reg, eje_f, eje_c):
    cols = [c for c in ETIQ[eje_c] if any(r[eje_c] == c for r in filas_reg)]
    out = [r"\begin{tabular}{l" + "r" * len(cols) + "r}", r"\toprule",
           " & ".join([""] + [{"metodo": ABREV_METODO, "mezcla": ABREV_MEZCLA}.get(eje_c, {}).get(c, tex(ETIQ[eje_c][c])) for c in cols] + ["Total"]) + r" \\",
           r"\midrule"]
    for f in ETIQ[eje_f]:
        sub = [r for r in filas_reg if r[eje_f] == f]
        if not sub:
            continue
        cnt = Counter(r[eje_c] for r in sub)
        out.append(" & ".join([tex(ETIQ[eje_f][f])] + [str(cnt.get(c, 0) or "") for c in cols] + [str(len(sub))]) + r" \\")
    out += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(out)


def main(pdfs, salida):
    os.makedirs(os.path.join(salida, "crossref"), exist_ok=True)
    os.makedirs(os.path.join(salida, "generado"), exist_ok=True)
    with open(os.path.join(salida, "clasificacion_manual.csv"), newline="") as f:
        clasif = list(csv.DictReader(f))
    en_disco = sorted(x for x in os.listdir(pdfs) if x.lower().endswith(".pdf"))
    faltan = set(en_disco) - {c["archivo"] for c in clasif}
    if faltan:
        sys.exit("PDFs sin clasificar en clasificacion_manual.csv: " + ", ".join(sorted(faltan)))

    usadas, filas, bib = set(), [], []
    for c in clasif:
        ruta = os.path.join(pdfs, c["archivo"])
        if not os.path.exists(ruta):
            print("AVISO: falta el PDF", c["archivo"], file=sys.stderr)
        doi = c["doi_manual"] or (doi_desde_pdf(ruta) if os.path.exists(ruta) else "")
        if not doi:
            sys.exit("Sin DOI y sin doi_manual: " + c["archivo"])
        m = crossref(doi, os.path.join(salida, "crossref", c["archivo"][:-4] + ".json"))
        k = clave(m, usadas)
        a = m.get("author") or [{}]
        fila = OrderedDict(n=c["n"], clave=k, archivo=c["archivo"], doi=m.get("DOI", doi),
                           anio=anio_de(m), autor1=a[0].get("family", ""), n_autores=len(m.get("author", [])),
                           titulo=limpio((m.get("title") or [""])[0]),
                           revista=limpio((m.get("container-title") or [""])[0]),
                           version=c["version"], tipo=c["tipo"], metodo=c["metodo"], sistema=c["sistema"],
                           mezcla=c["mezcla"], rol=c["rol"], notas=c["notas"])
        filas.append(fila)
        bib.append(bibtex(k, m, fila))

    with open(os.path.join(salida, "inventario.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    with open(os.path.join(salida, "coleccion_inicial.bib"), "w") as f:
        f.write("% Generado por herramientas/inventario_coleccion.py. No editar a mano.\n\n" + "\n".join(bib))

    # Tabla larga
    orden_rol = list(ETIQ["rol"])
    filas_ord = sorted(filas, key=lambda r: (orden_rol.index(r["rol"]), r["sistema"], r["anio"], r["autor1"]))
    lt = []
    actual = None
    for r in filas_ord:
        if r["rol"] != actual:
            actual = r["rol"]
            lt.append(r"\midrule" + "\n" + r"\multicolumn{6}{l}{\textbf{" + tex(ETIQ["rol"][actual]) + r"}} \\" + "\n" + r"\midrule")
        nota = r"$^{\dagger}$" if r["version"] != "publicada" else ""
        lt.append(f"{r['n']} & {tex(r['autor1'])} ({r['anio']}) \\cite{{{r['clave']}}}{nota} & {tex(r['titulo'])} & "
                  f"{r['sistema']} & {ABREV_METODO[r['metodo']]} & {ABREV_MEZCLA[r['mezcla']]} \\\\")
    with open(os.path.join(salida, "generado", "tabla_inventario.tex"), "w") as f:
        f.write("% Generado por herramientas/inventario_coleccion.py. No editar a mano.\n"
                "\\newcommand{\\FilasInventario}{%\n" + "\n".join(lt) + "\n}\n")

    # Conteos
    def conteo(eje):
        cnt = Counter(r[eje] for r in filas)
        return [(ETIQ[eje][k], cnt[k]) for k in ETIQ[eje] if cnt[k]]
    per = Counter()
    for r in filas:
        for a, b, et in PERIODOS:
            if a <= int(r["anio"]) <= b:
                per[et] += 1
    partes = [
        r"\newcommand{\NColeccion}{" + str(len(filas)) + "}",
        r"\newcommand{\NPrevias}{" + str(sum(r['rol'] == 'F0-previa' for r in filas)) + "}",
        r"\newcommand{\NNucleo}{" + str(sum(r['rol'] == 'nucleo' for r in filas)) + "}",
        r"\newcommand{\NNoPublicada}{" + str(sum(r['version'] != 'publicada' for r in filas)) + "}",
        r"\newcommand{\NExperimental}{" + str(sum(r['metodo'] in ('experimental', 'exp+sim') for r in filas)) + "}",
        r"\newcommand{\NConMezcla}{" + str(sum(r['mezcla'] == 'evaluada' for r in filas)) + "}",
        r"\newcommand{\AnioMin}{" + str(min(int(r['anio']) for r in filas)) + "}",
        r"\newcommand{\AnioMax}{" + str(max(int(r['anio']) for r in filas)) + "}",
        r"\newcommand{\TablaRol}{" + tabla_conteo("rol", conteo("rol"), ("Rol preliminar", "$n$")) + "}",
        r"\newcommand{\TablaPeriodo}{" + tabla_conteo("periodo", [(e, per[e]) for _, _, e in PERIODOS if per[e]], ("Período", "$n$")) + "}",
        r"\newcommand{\TablaSistemaMetodo}{" + cruzada(filas, "sistema", "metodo") + "}",
        r"\newcommand{\TablaSistemaMezcla}{" + cruzada(filas, "sistema", "mezcla") + "}",
        r"\newcommand{\ListaPrevias}{\cite{" + ",".join(r["clave"] for r in filas if r["rol"] == "F0-previa") + "}}",
        r"\newcommand{\ListaNucleo}{\cite{" + ",".join(r["clave"] for r in filas if r["rol"] == "nucleo") + "}}",
    ]
    with open(os.path.join(salida, "generado", "resumen_conteos.tex"), "w") as f:
        f.write("% Generado por herramientas/inventario_coleccion.py. No editar a mano.\n" + "\n".join(partes) + "\n")
    print(f"{len(filas)} registros · {len(set(r['doi'] for r in filas))} DOIs únicos")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
