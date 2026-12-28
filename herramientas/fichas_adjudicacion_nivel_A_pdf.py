#!/usr/bin/env python3
"""Genera los PDF imprimibles de la adjudicación del segundo modelo y del nivel A.

Uso, desde la raíz del repositorio:
    python3 -I herramientas/fichas_adjudicacion_nivel_A_pdf.py

Salidas:
  02_cribado/F3_segundo_modelo/imprimible/ficha_adjudicacion.{tex,pdf}
  02_cribado/F3_nivel_A/imprimible/ficha_nivel_A.{tex,pdf}
Las traducciones al español (hechas por Claude, solo para estas fichas) están en
traducciones_es.json de cada carpeta imprimible.
"""
import csv
import importlib.util
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

REPO = Path.cwd()
spec = importlib.util.spec_from_file_location("frc", REPO / "herramientas/fichas_respuestas_conocidas_pdf.py")
frc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(frc)
tx, kw, meta = frc.tx, frc.kw, frc.meta

UNIF = REPO / "01_busqueda/F2_definitiva/unificado/registros_unificados.csv"
SM = REPO / "02_cribado/F3_segundo_modelo"
NA = REPO / "02_cribado/F3_nivel_A"
GEN = REPO / "02_cribado/F3_cribado_general"

ARBOL = r"""
\section*{Cómo decidir}
Árbol del protocolo v1.3 con los cortes aprobados y las aclaraciones de las instrucciones v3. Responda en orden y deténgase en la primera pregunta que decide.

\begin{center}\small
\renewcommand{\arraystretch}{1.22}
\begin{tabularx}{\linewidth}{@{}>{\bfseries}c>{\raggedright\arraybackslash}p{4.4cm}>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{2.6cm}@{}}
\toprule
\# & Pregunta & Si la respuesta es… & Resultado \\
\midrule
0 & ¿Es un \textbf{volumen de actas} (portada o índice)? & Sí & \textbf{Excluir · E1} \\
\midrule
1 & ¿Es una \textbf{revisión} de literatura? & Sí, sobre mezclas zeotrópicas y almacenamiento térmico, baterías de Carnot o PTES & \textbf{Incluir · R-contexto} \\
  & & Sí, y la transferencia de calor o caída de presión en cambio de fase de mezclas es tema declarado & \textbf{Incluir · SP3} \\
  & & Sí, de otro tema & \textbf{Excluir · E1} \\
\midrule
2 & ¿Es un estudio primario de \textbf{transferencia de calor} o caída de presión en cambio de fase de mezclas zeotrópicas? & Sí, de ebullición desde 2021, o de condensación desde 2022 & \textbf{Incluir · SP3} \\
  & & Sí, pero anterior a esos años & \textbf{Excluir · E7} \\
  & & Transferencia de calor supercrítica, sin cambio de fase & \textbf{Excluir · E4} \\
\midrule
3 & ¿Al menos un caso usa una \textbf{mezcla zeotrópica} como fluido de trabajo de un ciclo? & No (solo puros, azeotrópicos, pares de absorción o fluido secundario) & \textbf{Excluir · E2} \\
  & & Sí, o el resumen no nombra el fluido & pase a la 4 \\
\midrule
4 & ¿Hay \textbf{almacenamiento térmico} conectado al ciclo con mezcla? & Sí (si es criogénico, LAES: \textbf{E6}) & \textbf{Incluir · SP1} \\
  & & Solo materiales o componentes de almacenamiento (PCM, sales), sin ciclo & \textbf{Excluir · E4} \\
\midrule
5 & ¿Es una \textbf{bomba de calor u ORC con datos medidos}? & Sí, de calefacción, agua caliente, calor de proceso o potencia & \textbf{Incluir · SP4} \\
  & & Refrigerador, congelador o aire acondicionado sin calefacción, medido o simulado & \textbf{Excluir · E6} \\
  & & Bomba de calor u ORC solo simulado, u otro equipo & \textbf{Excluir · E4} \\
\bottomrule
\end{tabularx}
\end{center}

\begin{itemize}[leftmargin=1.2em,itemsep=1pt]
\item \textbf{Fluido.} Un compuesto solo es puro. Dos o más con barra o fracciones son mezcla. La serie R4xx cuenta como zeotrópica (también las casi azeotrópicas) y la R5xx como azeotrópica. Un nombre comercial no identificable se incluye por duda. Amoníaco-agua en ciclos de potencia es mezcla zeotrópica.
\item \textbf{Aceite.} No cuenta para decidir si hay mezcla: un refrigerante puro con aceite es \textbf{E2}; una mezcla zeotrópica con aceite sigue el árbol.
\item \textbf{Gases.} Una mezcla de gases sin cambio de fase (por ejemplo, helio-xenón en Brayton) es \textbf{E2}.
\item \textbf{Duda.} Ante duda, incluir. \textbf{E8} si título y resumen no están en inglés.
\end{itemize}
"""


def preambulo(cabecera):
    return frc.PREAMBULO.replace("Respuestas conocidas · fichas para etiquetar", cabecera)


def ficha(cod, r, trad):
    t = trad.get(r["id"], {})
    tit = t.get("t") or r["titulo"]
    res = t.get("r") or r["resumen"].strip()
    if not res or "no abstract available" in res.lower():
        res = "(sin resumen)"
    m = r"\textit{Título original.} " + tx(r["titulo"]) + r"\par " + meta(r)
    return f"\\ficha{{{cod}}}{{{r['id']}}}{{{tx(tit)}}}{{{m}}}{{{kw(r)}}}{{{tx(res)}}}\n"


def compilar(tex, destino, nombre):
    destino.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / f"{nombre}.tex"
        f.write_text(tex, encoding="utf-8")
        for _ in range(2):
            p = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", f.name],
                               cwd=tmp, capture_output=True, text=True)
            if p.returncode:
                print(p.stdout[-3000:])
                raise SystemExit("Falló lualatex")
        for ext in ("tex", "pdf"):
            shutil.copy2(f.with_suffix("." + ext), destino / f"{nombre}.{ext}")
        log = f.with_suffix(".log").read_text(errors="ignore")
        falt = sorted(set(re.findall(r"Missing character: There is no (\S+)", log)))
        pags = re.search(r"Output written on .*?\((\d+) pages?", log)
        print(f"{nombre}: {pags.group(1) if pags else '?'} páginas; caracteres sin glifo:", falt or "ninguno")


def decision_claude(lote, i):
    for x in csv.DictReader(open(GEN / "salida" / lote / "decisiones.csv", encoding="utf-8")):
        if x["id"] == i:
            return x
    raise KeyError(i)


def bloque_modelo(nombre, d):
    s = rf"\textbf{{{nombre}:}} \textbf{{{d['decision']} · {d['etiqueta']}}}"
    if d.get("etiquetas_extra", "").strip():
        s += " (extra " + tx(d["etiquetas_extra"]) + ")"
    if d.get("duda", "").strip() == "si":
        s += " · con duda"
    s += r"\par{\footnotesize\textit{Cita.} " + tx(d.get("cita", "")) + "}"
    if d.get("nota", "").strip():
        s += r"\par{\footnotesize\textit{Nota.} " + tx(d["nota"]) + "}"
    return s + r"\par"


RESP_ADJ = (r"\vspace{3pt}\textbf{Adjudicación.} \caja\ Claude \quad \caja\ Gemini \quad \caja\ otra $\rightarrow$ \linea{1.8cm}\par"
            r"\vspace{8pt}razón: \linea{0.85\linewidth}\par\vspace{8pt}\linea{\linewidth}\par\bigskip" "\n")
RESP_A = (r"\vspace{3pt}\caja\ \textbf{incluir} $\rightarrow$ subpregunta: \linea{1.6cm}\hfill\caja\ con duda\par"
          r"\vspace{6pt}\caja\ \textbf{excluir} $\rightarrow$ código: \linea{1.6cm}\par"
          r"\vspace{8pt}razón: \linea{0.85\linewidth}\par\bigskip" "\n")


def adjudicacion(por):
    trad = json.load(open(SM / "imprimible/traducciones_es.json", encoding="utf-8"))
    clave = {c["id"]: c for c in csv.DictReader(open(SM / "clave_muestra_segundo_modelo.csv", encoding="utf-8"))}
    gem = {}
    for f in sorted((SM / "respuestas").glob("M*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            gem[r["id"].strip()] = r
    des = [d["id"] for d in csv.DictReader(open(SM / "desacuerdos.csv", encoding="utf-8"))]
    subp = [i for i, c in clave.items() if c["decision_claude"] == "incluir" and i in gem
            and gem[i]["decision"] == "incluir" and gem[i]["etiqueta"] != c["etiqueta_claude"]]
    t = [preambulo("Segundo modelo · ficha de adjudicación"),
         r"\begin{center}{\LARGE\sffamily\bfseries Adjudicación de desacuerdos}\\[2pt]{\large\sffamily Claude y Gemini en la muestra de 200 registros · cribado F3}\\[2pt]"
         r"{\small\color{gris} Revisión de alcance sobre mezclas zeotrópicas en almacenamiento térmico · 28 de diciembre de 2026}\end{center}",
         r"\section*{Qué hacer}",
         r"\begin{itemize}[leftmargin=1.2em,itemsep=2pt]",
         tx(f"\\item **Parte D** ({len(des)} fichas). Claude y Gemini tomaron decisiones opuestas (incluir frente a excluir).").replace("**Parte D**", r"\textbf{Parte D}").replace(r"\textbackslash{}item", r"\item"),
         rf"\item \textbf{{Parte S}} ({len(subp)} fichas). Ambos incluyen, pero con distinta subpregunta principal.",
         r"\item En cada ficha marque qué decisión prevalece (\emph{Claude}, \emph{Gemini} u \emph{otra}, con su código) y escriba su razón. Prevalece su decisión, según el protocolo.",
         r"\item Las citas de cada modelo van en inglés, tal como las copiaron del resumen original.",
         r"\item Use solo la ficha. No abra los PDF de los artículos.",
         r"\item \textbf{Traducción.} Títulos y resúmenes traducidos al español por Claude (Anthropic), de forma literal, solo para esta ficha. Bajo cada título va el original en inglés. Las palabras clave quedan en el idioma original.",
         r"\item Al final hay dos \textbf{preguntas transversales} que afectan a muchos registros del corpus.",
         r"\end{itemize}",
         ARBOL,
         r"\newpage\section*{Parte D · Desacuerdos de decisión}", r"\begin{multicols}{2}"]
    for k, i in enumerate(des, 1):
        c = clave[i]
        t += [ficha(f"D{k:02d}", por[i], trad),
              r"\vspace{2pt}" + bloque_modelo("Claude", decision_claude(c["lote_claude"], i)),
              r"\vspace{2pt}" + bloque_modelo("Gemini", gem[i]), RESP_ADJ]
    t += [r"\end{multicols}\newpage\section*{Parte S · Desacuerdos de subpregunta}", r"\begin{multicols}{2}"]
    for k, i in enumerate(subp, 1):
        c = clave[i]
        t += [ficha(f"S{k:02d}", por[i], trad),
              r"\vspace{2pt}" + bloque_modelo("Claude", decision_claude(c["lote_claude"], i)),
              r"\vspace{2pt}" + bloque_modelo("Gemini", gem[i]), RESP_ADJ]
    t += [r"\end{multicols}",
          r"\section*{Preguntas transversales}",
          r"Estas decisiones se aplicarían a todo el corpus. Si cambian una regla, se registran como aclaración de criterios.\par\medskip",
          r"\textbf{T1. Datos medidos en SP4.} En varios desacuerdos los datos medidos son de un fluido puro y la mezcla solo se simula, o no queda claro si hay datos propios. ¿SP4 exige datos medidos con la mezcla misma?\par",
          r"\caja\ Sí, con la mezcla misma; si la mezcla solo se simula, \textbf{E4} \quad \caja\ No; basta un banco con datos medidos y alguna mezcla estudiada\par",
          r"\caja\ Otra: \linea{0.7\linewidth}\par\bigskip",
          r"\textbf{T2. Acumulador de agua caliente.} En F2-3397 y F2-4772 hay una bomba de calor con un acumulador o depósito de agua caliente sanitaria. ¿Cuenta como almacenamiento térmico para SP1?\par",
          r"\caja\ Sí, siempre que esté conectado al ciclo \quad \caja\ No; SP1 exige un almacenamiento que sea objeto del estudio (carga y descarga analizadas)\par",
          r"\caja\ Otra: \linea{0.7\linewidth}\par\bigskip",
          r"\end{document}"]
    compilar("\n".join(t), SM / "imprimible", "ficha_adjudicacion")
    return len(des), len(subp)


def nivel_a(por):
    trad = json.load(open(NA / "imprimible/traducciones_es.json", encoding="utf-8"))
    orden = list(csv.DictReader(open(NA / "orden_nivel_A.csv", encoding="utf-8")))
    t = [preambulo("Nivel A · evaluación a ciegas"),
         r"\begin{center}{\LARGE\sffamily\bfseries Nivel A de supervisión humana}\\[2pt]{\large\sffamily Evaluación a ciegas de 40 registros · cribado F3}\\[2pt]"
         r"{\small\color{gris} Revisión de alcance sobre mezclas zeotrópicas en almacenamiento térmico · 28 de diciembre de 2026}\end{center}",
         r"\section*{Qué hacer}",
         r"\begin{itemize}[leftmargin=1.2em,itemsep=2pt]",
         r"\item Decida cada ficha con el árbol: \emph{incluir} con su subpregunta (SP1, SP3, SP4 o R-contexto) o \emph{excluir} con su código (E1 a E8). Escriba una razón breve y marque \emph{con duda} si corresponde.",
         r"\item Las fichas vienen en orden aleatorio. No se muestra la decisión de ningún modelo, para que la evaluación sea a ciegas.",
         r"\item No abra \texttt{clave\_nivel\_A.csv} ni las salidas del cribado hasta terminar.",
         r"\item Use solo la ficha. No abra los PDF de los artículos.",
         r"\item \textbf{Traducción.} Títulos y resúmenes traducidos al español por Claude (Anthropic), de forma literal, solo para esta ficha. Bajo cada título va el original en inglés. Las palabras clave quedan en el idioma original.",
         r"\end{itemize}",
         ARBOL,
         r"\newpage\section*{Fichas}", r"\begin{multicols}{2}"]
    for o in orden:
        t += [ficha(o["codigo"], por[o["id"]], trad), RESP_A]
    t += [r"\end{multicols}\end{document}"]
    compilar("\n".join(t), NA / "imprimible", "ficha_nivel_A")
    return len(orden)


def main():
    por = {r["id"]: r for r in csv.DictReader(open(UNIF, encoding="utf-8"))}
    nd, ns = adjudicacion(por)
    na = nivel_a(por)
    print(f"Adjudicación: {nd} desacuerdos de decisión y {ns} de subpregunta. Nivel A: {na} fichas.")


if __name__ == "__main__":
    main()
