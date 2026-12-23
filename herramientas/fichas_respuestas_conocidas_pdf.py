#!/usr/bin/env python3
"""Genera una versión imprimible (LaTeX y PDF) de las fichas de respuestas conocidas.

Uso, desde la raíz del repositorio:
    python3 -I herramientas/fichas_respuestas_conocidas_pdf.py

Lee las mismas fuentes que preparar_respuestas_conocidas.py y escribe
02_cribado/respuestas_conocidas/imprimible/fichas_respuestas_conocidas.{tex,pdf}.
"""
import csv
import importlib.util
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

REPO = Path.cwd()
spec = importlib.util.spec_from_file_location("prc", REPO / "herramientas/preparar_respuestas_conocidas.py")
prc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prc)

UNIF = REPO / "01_busqueda/F2_definitiva/unificado/registros_unificados.csv"
D = REPO / "02_cribado/respuestas_conocidas"
SAL = D / "imprimible"

ESC = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
       "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}


def tx(s):
    s = "".join(ESC.get(c, c) for c in s.replace("\xa0", " "))
    return re.sub(r"\s+", " ", s).strip()


PREAMBULO = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[spanish,es-noshorthands]{babel}
\usepackage{fontspec}
\directlua{luaotfload.add_fallback("resp",{"DejaVu Serif:mode=harf;"})}
\setmainfont{Linux Libertine O}[RawFeature={fallback=resp}]
\setsansfont{Linux Biolinum O}
\usepackage[margin=1.4cm,top=1.6cm,bottom=1.5cm,headsep=0.4cm]{geometry}
\usepackage{multicol}\setlength{\columnsep}{0.7cm}\setlength{\columnseprule}{0.2pt}
\usepackage{tabularx,booktabs,array,needspace,fancyhdr,amssymb,xcolor,enumitem}
\setlist[itemize]{label=--}
\usepackage[hidelinks]{hyperref}
\definecolor{gris}{gray}{0.45}
\definecolor{fondo}{gray}{0.93}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\pagestyle{fancy}\fancyhf{}
\lhead{\small\sffamily Respuestas conocidas · fichas para etiquetar}
\rhead{\small\sffamily\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\newcommand{\caja}{$\square$}
\newcommand{\linea}[1]{\rule{#1}{0.4pt}}
\newcommand{\ficha}[6]{%
  \Needspace{8\baselineskip}%
  \colorbox{fondo}{\parbox{\dimexpr\linewidth-2\fboxsep}{\sffamily\bfseries #1\hfill\mdseries\small #2}}\par
  {\large\bfseries #3}\par
  {\small\color{gris} #4}\par
  {\small\textit{Palabras clave (originales).} #5}\par
  {\small #6}\par}
\begin{document}
"""

ARBOL_TEX = r"""
\section*{Cómo decidir}
Árbol del protocolo v1.3 con los años de corte aprobados. Responda en orden y deténgase en la primera pregunta que decide.

\begin{center}\small
\renewcommand{\arraystretch}{1.25}
\begin{tabularx}{\linewidth}{@{}>{\bfseries}c>{\raggedright\arraybackslash}p{4.4cm}>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{2.6cm}@{}}
\toprule
\# & Pregunta & Si la respuesta es… & Resultado \\
\midrule
1 & ¿Es una \textbf{revisión} de literatura? & Sí, sobre mezclas zeotrópicas y almacenamiento térmico, baterías de Carnot o PTES & \textbf{R-contexto} \\
  & & Sí, y trata transferencia de calor o caída de presión en cambio de fase de mezclas & \textbf{Incluir · SP3} \\
  & & Sí, de otro tema & \textbf{Excluir · E1} \\
  & & No & pase a la 2 \\
\midrule
2 & ¿Es un estudio primario de \textbf{transferencia de calor} o caída de presión en cambio de fase de mezclas zeotrópicas? & Sí, de ebullición publicado desde 2021, o de condensación desde 2022 & \textbf{Incluir · SP3} \\
  & & Sí, pero anterior a esos años & \textbf{Excluir · E7} \\
  & & No & pase a la 3 \\
\midrule
3 & ¿Al menos un caso usa una \textbf{mezcla zeotrópica} como fluido de trabajo de un ciclo? & No (solo puros, azeotrópicos o pares de absorción) & \textbf{Excluir · E2} \\
  & & Sí, o el resumen no nombra el fluido & pase a la 4 \\
\midrule
4 & ¿Hay \textbf{almacenamiento térmico} conectado al ciclo con mezcla? & Sí (si es criogénico, LAES: \textbf{E6}) & \textbf{Incluir · SP1} \\
  & & No & pase a la 5 \\
\midrule
5 & ¿Es una \textbf{bomba de calor u ORC con datos medidos} en banco o instalación? & Sí, de calefacción, agua caliente, calor de proceso o potencia & \textbf{Incluir · SP4} \\
  & & Refrigerador, congelador o aire acondicionado sin calefacción & \textbf{Excluir · E6} \\
  & & No (simulado, teórico u otro equipo) & \textbf{Excluir · E4} \\
\bottomrule
\end{tabularx}
\end{center}

\begin{itemize}[leftmargin=1.2em,itemsep=1pt]
\item \textbf{E8} si el título y el resumen no están en inglés.
\item \textbf{Fluido.} Un compuesto solo es puro. Dos o más con barra o fracciones son mezcla. La serie R4xx es zeotrópica y la R5xx azeotrópica. Un nombre comercial no identificable se incluye por duda.
\end{itemize}
"""


def meta(r):
    return tx(f"{r['anio']} · {r['revista']} · {r['tipo_doc']}")


def kw(r):
    vistos, lista = set(), []
    for x in re.split(r"\s*;\s*", f"{r['kw_autor']};{r['kw_indice']}"):
        k = x.strip().lower()
        if k and k not in vistos:
            vistos.add(k)
            lista.append(x.strip())
    return tx("; ".join(lista) or "(sin palabras clave)")


TRAD = {}


def ficha(cod, r):
    res = r["resumen"].strip() or "(sin resumen)"
    tit, m = r["titulo"], meta(r)
    if r["id"] in TRAD:
        tit, res = TRAD[r["id"]]["t"], TRAD[r["id"]]["r"]
        m = r"\textit{Título original.} " + tx(r["titulo"]) + r"\par " + m
    return f"\\ficha{{{cod}}}{{{r['id']}}}{{{tx(tit)}}}{{{m}}}{{{kw(r)}}}{{{tx(res)}}}\n"


RESP_AB = (r"\vspace{2pt}\textbf{Propuesta.} \textbf{%s} · %s\par"
           r"\vspace{4pt}\caja\ confirmo \quad \caja\ corrijo $\rightarrow$ respuesta: \linea{1.6cm}\par"
           r"\vspace{8pt}razón: \linea{0.85\linewidth}\par\vspace{8pt}\linea{\linewidth}\par\bigskip" "\n")
RESP_C = (r"\vspace{4pt}\caja\ \textbf{la elijo} $\rightarrow$ código: \linea{2cm}\par"
          r"\vspace{8pt}razón: \linea{0.85\linewidth}\par\bigskip" "\n")


def main():
    por = {r["id"]: r for r in csv.DictReader(open(UNIF, encoding="utf-8"))}
    ft = SAL / "traducciones_es.json"
    if ft.exists():
        import json
        TRAD.update(json.load(open(ft, encoding="utf-8")))
    muestra = list(csv.DictReader(open(D / "muestra_no_elegibles.csv", encoding="utf-8")))
    t = [PREAMBULO,
         r"\begin{center}{\LARGE\sffamily\bfseries Respuestas conocidas}\\[2pt]{\large\sffamily Fichas para etiquetar · cribado F3}\\[2pt]"
         r"{\small\color{gris} Revisión de alcance sobre mezclas zeotrópicas en almacenamiento térmico · 23 de diciembre de 2026}\end{center}",
         r"\section*{Qué hacer}",
         r"\begin{itemize}[leftmargin=1.2em,itemsep=2pt]",
         r"\item \textbf{Partes A y B} (15 fichas). Traen una respuesta propuesta. Marque \emph{confirmo} o \emph{corrijo}; si corrige, escriba su respuesta y su razón.",
         r"\item \textbf{Parte C} (30 fichas al azar). Recórralas en orden. Marque \emph{la elijo} solo en las \textbf{claramente no elegibles}, con su código y una razón breve. Deténgase al llegar a \textbf{10 elegidas}. Las que generen cualquier duda no se eligen.",
         r"\item Use solo la ficha. No abra los PDF.",
         r"\item \textbf{Traducción.} Títulos y resúmenes traducidos al español por Claude (Anthropic), de forma literal, solo para esta ficha. Bajo cada título va el original en inglés. Las palabras clave quedan en el idioma original. Ante cualquier ambigüedad, coteje el resumen original en \texttt{fichas\_respuestas\_conocidas.md}.",
         r"\end{itemize}",
         ARBOL_TEX,
         r"\newpage\section*{Parte A · Claramente elegibles (conjunto de control)}", r"\begin{multicols}{2}"]
    for k, (i, prop, raz) in enumerate(prc.ELEGIBLES, 1):
        t += [ficha(f"A{k:02d}", por[i]), RESP_AB % (prop, tx(raz))]
    t += [r"\end{multicols}\newpage\section*{Parte B · Frontera (tomados de los pilotos de criterios)}",
          r"Ya se usaron para ajustar los criterios, así que su resultado será optimista; se declara.\par\medskip", r"\begin{multicols}{2}"]
    for k, (i, pil, prop, raz) in enumerate(prc.FRONTERA, 1):
        t += [ficha(f"B{k:02d}", por[i]), RESP_AB % (prop, tx(f"(piloto {pil}) {raz}"))]
    t += [r"\end{multicols}\newpage\section*{Parte C · Muestra aleatoria del resultado de búsqueda}",
          tx(f"30 registros sorteados con semilla {muestra[0]['semilla']} del corpus que se cribará en título y resumen "
             f"({muestra[0]['tam_marco']} registros, sin controles ni las fichas de A y B).") + r"\par\medskip", r"\begin{multicols}{2}"]
    for m in muestra:
        t += [ficha(m["orden"], por[m["id"]]), RESP_C]
    t.append(r"\end{multicols}\end{document}")
    tex = "\n".join(t)

    SAL.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "fichas_respuestas_conocidas.tex"
        f.write_text(tex, encoding="utf-8")
        for _ in range(2):
            p = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", f.name],
                               cwd=tmp, capture_output=True, text=True)
            if p.returncode:
                print(p.stdout[-3000:])
                raise SystemExit("Falló lualatex")
        for ext in ("tex", "pdf"):
            shutil.copy2(f.with_suffix("." + ext), SAL / f"fichas_respuestas_conocidas.{ext}")
        log = f.with_suffix(".log").read_text(errors="ignore")
        falt = sorted(set(re.findall(r"Missing character: There is no (\S+)", log)))
        print("Caracteres sin glifo:", falt or "ninguno")
    print(f"PDF: {SAL / 'fichas_respuestas_conocidas.pdf'}")


if __name__ == "__main__":
    main()
