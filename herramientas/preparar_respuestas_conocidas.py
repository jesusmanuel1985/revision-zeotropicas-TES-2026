#!/usr/bin/env python3
"""Arma el documento para que el investigador etiquete las 25 respuestas conocidas.

Uso, desde la raíz del repositorio:
    python3 -I herramientas/preparar_respuestas_conocidas.py

Crea 02_cribado/respuestas_conocidas/fichas_respuestas_conocidas.md y muestra_no_elegibles.csv.
No sobrescribe un documento existente.
"""
import csv
import random
from pathlib import Path

SEMILLA = 20261223
N_MUESTRA = 30
REPO = Path.cwd()
UNIF = REPO / "01_busqueda/F2_definitiva/unificado/registros_unificados.csv"
CTRL = REPO / "01_busqueda/F2_control/conjuntos_control.csv"
SAL = REPO / "02_cribado/respuestas_conocidas"

ELEGIBLES = [  # id, propuesta, razón propuesta
    ("F2-7550", "SP1", "Batería de Carnot con mezclas zeotrópicas; almacenamiento conectado al ciclo con mezcla"),
    ("F2-7018", "SP1", "Bomba de calor para agua caliente con mezcla zeotrópica y acumulador de PCM"),
    ("F2-8049", "SP1", "Bomba de calor de alta temperatura transcrítica con mezcla zeotrópica y almacenamiento térmico"),
    ("F2-6839", "SP1", "Batería de Carnot térmicamente integrada con mezclas zeotrópicas"),
    ("F2-6177", "SP4", "ORC con mezcla zeotrópica y datos medidos en banco"),
    ("F2-6653", "SP4", "Bomba de calor de secado con mezcla zeotrópica, ensayo experimental"),
    ("F2-6673", "SP4", "Bomba de calor con mezclas de alto deslizamiento, comparación experimental"),
    ("F2-7187", "SP3", "Ebullición en flujo de R290/R601a medida en minicanal, 2025 (posterior al corte de ebullición, 2020)"),
    ("F2-7210", "SP3", "Ebullición en flujo y caída de presión de R455A en minicanales, 2025"),
    ("F2-7727", "SP3", "Condensación de R487A medida en tubo microaletado, 2026 (posterior al corte de condensación, 2021)"),
]
FRONTERA = [  # id, piloto, propuesta, razón propuesta
    ("F2-4540", "Q08", "SP1", "Almacenamiento con bomba de calor y ORC reversible; el resumen no nombra el fluido, así que sigue a la pregunta 4 y se incluye"),
    ("F2-3965", "P05", "SP4", "Bomba de calor de alta temperatura con BY-5, nombre comercial no identificable; datos medidos; regla de duda"),
    ("F2-4110", "Q01", "E1", "Revisión de ORC con mezclas zeotrópicas; no trata transferencia de calor de mezclas como tema ni el cruce con almacenamiento"),
    ("F2-1925", "Q07", "E6", "Mezclas de hidrocarburos en un refrigerador doméstico; refrigeración sin función de calefacción"),
    ("F2-5355", "P09", "E7", "Condensación de R1234yf/R32 medida, publicada en 2021; no es posterior al corte de condensación (2021)"),
]

ARBOL = """## Cómo decidir (árbol del protocolo v1.3 con los años de corte aprobados)

Responda las preguntas **en orden** y **deténgase en la primera que decide**.

| # | Pregunta | Si la respuesta es… | Resultado |
|---|---|---|---|
| 1 | ¿Es una **revisión** de literatura? | Sí, sobre mezclas zeotrópicas y almacenamiento térmico, baterías de Carnot o PTES | **R-contexto** |
|   |   | Sí, y trata transferencia de calor o caída de presión en cambio de fase de mezclas | **Incluir · SP3** |
|   |   | Sí, de otro tema | **Excluir · E1** |
|   |   | No | pase a la 2 |
| 2 | ¿Es un estudio primario de **transferencia de calor** o caída de presión en cambio de fase de mezclas zeotrópicas? | Sí, de ebullición publicado desde 2021, o de condensación desde 2022 | **Incluir · SP3** |
|   |   | Sí, pero anterior a esos años | **Excluir · E7** |
|   |   | No | pase a la 3 |
| 3 | ¿Al menos un caso usa una **mezcla zeotrópica** como fluido de trabajo de un ciclo? | No (solo puros, azeotrópicos o pares de absorción) | **Excluir · E2** |
|   |   | Sí, o el resumen no nombra el fluido | pase a la 4 |
| 4 | ¿Hay **almacenamiento térmico** conectado al ciclo con mezcla? | Sí (si es criogénico, LAES, **E6**) | **Incluir · SP1** |
|   |   | No | pase a la 5 |
| 5 | ¿Es una **bomba de calor u ORC con datos medidos** en banco o instalación? | Sí, de calefacción, agua caliente, calor de proceso o potencia | **Incluir · SP4** |
|   |   | Refrigerador, congelador o aire acondicionado sin calefacción | **Excluir · E6** |
|   |   | No (simulado, teórico u otro equipo) | **Excluir · E4** |

Otros códigos: **E8** si el título y el resumen no están en inglés.
Para reconocer el fluido: un compuesto solo es puro; dos o más con barra o fracciones son mezcla; la serie R4xx es zeotrópica y la R5xx azeotrópica; un nombre comercial no identificable se incluye por duda.
"""


def ficha(r, n):
    kw = "; ".join(x for x in (r["kw_autor"], r["kw_indice"]) if x).strip() or "(sin palabras clave)"
    res = r["resumen"].strip() or "(sin resumen)"
    return (f"## {n} · {r['id']}\n\n**Título.** {r['titulo']}\n\n**Año.** {r['anio']} · **Fuente.** {r['revista']} · "
            f"**Tipo.** {r['tipo_doc']}\n\n**Palabras clave.** {kw}\n\n**Resumen.** {res}\n")


def main():
    regs = list(csv.DictReader(open(UNIF, encoding="utf-8")))
    por = {r["id"]: r for r in regs}
    doc = SAL / "fichas_respuestas_conocidas.md"
    if doc.exists():
        raise SystemExit(f"Ya existe {doc}; no se sobrescribe.")

    # Marco muestral: corpus que se cribará en título y resumen.
    tags = lambda x: {t.split(":")[1] for t in x["fuentes"].split(" | ") if ":" in t}
    pleno = {"SP1", "SP4", "Rctx", "OASP1", "OASP4"}
    ctrl_doi = {c["doi"].lower() for c in csv.DictReader(open(CTRL, encoding="utf-8"))}
    usados = {i for i, *_ in ELEGIBLES} | {i for i, *_ in FRONTERA}
    marco = []
    for x in regs:
        t = tags(x)
        a = int(x["anio"] or 0)
        en = bool(t & pleno) or (bool(t & {"SP3", "SP3rev", "OASP3"}) and a > 2020)
        if en and x["id"] not in usados and x["doi"].lower() not in ctrl_doi:
            marco.append(x)
    muestra = random.Random(SEMILLA).sample(marco, N_MUESTRA)

    out = ["# Respuestas conocidas · fichas para etiquetar", "",
           "Sirven para detectar cambios de comportamiento de Claude entre lotes del cribado (protocolo, sección de uso de IA).",
           "Se inyectan sin marcar en cada lote, cerca del 2 % de sus registros. La clave queda fuera de la carpeta aislada.", "",
           "**Qué hacer.**", "",
           "- **Partes A y B** (15 fichas). Ya traen una respuesta propuesta. Marque `[x]` en *confirmo* o en *corrijo* y, si corrige, escriba su respuesta y su razón.",
           "- **Parte C** (30 fichas al azar). Recórralas en orden. Para cada una que sea **claramente no elegible**, marque `[x]` en *la elijo*, escriba el código y una razón breve. "
           "Deténgase al llegar a **10 elegidas**. Las que le generen cualquier duda no se eligen.",
           "- Use solo la ficha. No abra los PDF.", "", ARBOL, "---", "",
           "# Parte A · Claramente elegibles (conjunto de control)", ""]
    n = 0
    for i, prop, raz in ELEGIBLES:
        n += 1
        out += [ficha(por[i], f"A{n:02d}"), f"**Propuesta.** {prop} · {raz}", "",
                "`[ ]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______", "", "---", ""]
    out += ["# Parte B · Frontera (tomados de los pilotos de criterios)", "",
            "Ya se usaron para ajustar los criterios, así que su resultado será optimista; se declara.", ""]
    n = 0
    for i, pil, prop, raz in FRONTERA:
        n += 1
        out += [ficha(por[i], f"B{n:02d}"), f"**Piloto.** {pil} · **Propuesta.** {prop} · {raz}", "",
                "`[ ]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______", "", "---", ""]
    out += ["# Parte C · Muestra aleatoria del resultado de búsqueda", "",
            f"{N_MUESTRA} registros sorteados con semilla {SEMILLA} del corpus que se cribará en título y resumen "
            f"({len(marco)} registros, sin controles ni las fichas de A y B).", ""]
    for k, x in enumerate(muestra, 1):
        out += [ficha(x, f"C{k:02d}"), "`[ ]` la elijo → código: ______ · razón: ______", "", "---", ""]
    SAL.mkdir(parents=True, exist_ok=True)
    doc.write_text("\n".join(out), encoding="utf-8")
    with open(SAL / "muestra_no_elegibles.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["orden", "id", "semilla", "tam_marco"])
        for k, x in enumerate(muestra, 1):
            w.writerow([f"C{k:02d}", x["id"], SEMILLA, len(marco)])
    print(f"Marco muestral: {len(marco)}. Documento: {doc}")


if __name__ == "__main__":
    main()
