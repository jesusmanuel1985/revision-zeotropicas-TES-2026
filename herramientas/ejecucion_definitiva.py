#!/usr/bin/env python3
"""Genera las instrucciones de la búsqueda definitiva (fase 2) a partir de las ecuaciones de la Enmienda 1.

Uso: python3 -I herramientas/ejecucion_definitiva.py 01_busqueda/F2_definitiva
"""
import importlib.util
import os
import sys

aqui = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ed", os.path.join(aqui, "ecuaciones_definitivas.py"))
ed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ed)
S, W, bal = ed.S, ed.W, ed.bal

# Variantes amplias de SP4 (solo para la prueba de sensibilidad de la Enmienda 1)
B3_extra = "( compressor* OR expander* OR turbine* )"
B4_extra = "( measured OR laboratory )"
B3w = "TITLE-ABS-KEY" + ed.B3e()[:-2] + " OR compressor* OR expander* OR turbine* )"
B4w = "TITLE-ABS-KEY" + ed.B4e[:-2] + " OR measured OR laboratory )"

def y(*partes):
    return " AND ".join(partes)

SC = [
    ("S1", "SP1 y SP2", "B1c AND B2", y(S["B1c"], S["B2"]),
     "Exportar. Antes de exportar, ordenar por **Relevance**."),
    ("S2", "SP1, variante de precisión", "B1c AND B2 AND B3e", y(S["B1c"], S["B2"], S["B3e"]),
     "Solo anotar el conteo. No exportar."),
    ("S3", "SP3, todos los años", "B1ht AND B5", y(S["B1ht"], S["B5"]),
     "Exportar. El año de corte se aplica después, sobre esta exportación."),
    ("S4", "SP3, revisiones", "B1ht AND B5 AND REV", y(S["B1ht"], S["B5"], S["REV"]),
     "Exportar."),
    ("S5", "SP4, variante estrecha", "B1c AND B3e AND B4e", y(S["B1c"], S["B3e"], S["B4e"]),
     "Exportar."),
    ("S6", "SP4, diferencia amplia menos estrecha", "B1c AND B3 AND B4 AND NOT (B3e AND B4e)",
     y(S["B1c"], B3w, B4w) + " AND NOT ( " + y(S["B3e"], S["B4e"]) + " )",
     "Exportar. De aquí sale la muestra de 100 registros de la prueba de sensibilidad."),
    ("S7", "R-contexto", "B1c AND B2 AND REV", y(S["B1c"], S["B2"], S["REV"]), "Exportar."),
]

WC = [
    ("#9", "SP1 y SP2", "#1 AND #3", "Exportar."),
    ("#10", "B1ht", "#1 OR #2", "No exportar."),
    ("#11", "B5", "#6 OR #7", "No exportar."),
    ("#12", "SP3, todos los años", "#10 AND #11", "Exportar. El año de corte se aplica después."),
    ("#13", "SP3, revisiones", "#12 AND #8", "Exportar."),
    ("#14", "SP4, variante estrecha", "#1 AND #4 AND #5", "Exportar."),
    ("#15", "R-contexto", "#9 AND #8", "Exportar."),
    ("#16", "términos extra de B3 amplio", "TS=" + B3_extra, "No exportar."),
    ("#17", "términos extra de B4 amplio", "TS=" + B4_extra, "No exportar."),
    ("#18", "SP4, diferencia amplia menos estrecha", "(#1 AND (#4 OR #16) AND (#5 OR #17)) NOT #14", "Exportar."),
    ("#19", "SP1, variante de precisión", "#9 AND #4", "Solo anotar el conteo."),
]

IDS = {"S1": "SP1", "S3": "SP3", "S4": "SP3rev", "S5": "SP4", "S6": "SP4dif", "S7": "Rctx"}

EXPORTA_S = [c for c in SC if c[4].startswith("Exportar")]
EXPORTA_W = [c for c in WC if c[3].startswith("Exportar")]


def main(out):
    os.makedirs(out, exist_ok=True)
    for _, _, _, q, _ in SC:
        bal(q)
    L = []
    a = L.append
    a("# Búsqueda definitiva · instrucciones de ejecución\n")
    a("Generado por `herramientas/ejecucion_definitiva.py` a partir de `herramientas/ecuaciones_definitivas.py` (Enmienda 1). No editar a mano.\n")
    a("## Antes de empezar\n")
    a("1. Hacer Scopus y Web of Science el **mismo día**, en una sola sesión si es posible. OpenAlex lo ejecuta Claude ese mismo día.")
    a("2. Sin límites ni filtros de ningún tipo: ni años, ni idioma, ni tipo de documento, ni área temática. El protocolo exige enmienda para agregarlos.")
    a("3. Guardar los archivos tal como salen de la base, sin abrirlos en Excel ni modificarlos, en `01_busqueda/F2_definitiva/crudos/`.")
    a("4. Anotar en la tabla del final la fecha, el conteo de cada búsqueda y los datos de cobertura. Basta con enviármelos y yo los registro.\n")
    a("### Nombres de archivo\n")
    a("`F2_<búsqueda>_<base>_<tanda>_ref.<ext>`. Ejemplos: `F2_SP1_scopus_a_ref.csv`, `F2_SP3_wos_0001-1000_ref.txt`. Si una búsqueda sale en un solo archivo, la tanda es `a`.\n")
    a("## Scopus · Advanced document search\n")
    a("Copiar cada consulta completa (el bloque entero) en *Advanced document search* y pulsar *Search*. No usar Scopus AI.")
    a("Trabajar en la pestaña *Documents*. No exportar *Secondary documents* ni *Patents*.\n")
    a("**Exportación.** Seleccionar todos los resultados, *Export* → *CSV*, marcar **todos** los campos de información (incluidos *Abstract*, *Author keywords*, *Index keywords*, *Document type* y *References*).")
    a("Si Scopus no deja exportar todos los registros con todos los campos de una vez, dividir por años agregando al final de la consulta `AND PUBYEAR < 2016` (tanda `a`) y `AND PUBYEAR > 2015` (tanda `b`). Comprobar que las tandas suman el total; si alguna sigue siendo demasiado grande, partirla de nuevo y anotar los cortes usados.\n")
    for cid, nom, comb, q, acc in SC:
        a(f"### {cid} · {nom}\n")
        a(f"Combinación: `{comb}`. {acc} Archivo: `F2_{IDS[cid]}_scopus_a_ref.csv`." if acc.startswith("Exportar") else f"Combinación: `{comb}`. {acc}")
        a("")
        a("```")
        a(q)
        a("```\n")
    a("## Web of Science Core Collection · Advanced search\n")
    a("Ejecutar las líneas en este orden, una por una, para que la numeración del historial coincida. Si alguna línea queda con otro número, avisar antes de seguir.")
    a("Rechazar siempre la sugerencia *Did you mean?*. Ediciones: todas las disponibles en la suscripción. Período: todos los años.")
    a("Antes de empezar, abrir el selector de ediciones y anotar exactamente qué índices y qué años aparecen.\n")
    a("**Exportación.** Desde el historial, pulsar el número de resultados de la línea, luego *Export* → *Plain text file*, contenido **Full Record and Cited References**.")
    a("La ventana fija un máximo de registros por tanda. Exportar en tandas consecutivas (1–1000, 1001–2000, …, o del tamaño que permita), sin huecos, y nombrar cada archivo con su rango: `F2_SP3_wos_0001-1000_ref.txt`.\n")
    a("### Líneas #1 a #8 (bloques)\n")
    for k, q in W:
        a(f"#### {k}\n")
        a("```")
        a(q)
        a("```\n")
    a("### Líneas #9 a #19 (combinaciones)\n")
    a("| Línea | Búsqueda | Texto a pegar | Acción | Archivo |")
    a("|---|---|---|---|---|")
    idw = {"#9": "SP1", "#12": "SP3", "#13": "SP3rev", "#14": "SP4", "#15": "Rctx", "#18": "SP4dif"}
    for lin, nom, t, acc in WC:
        arch = f"`F2_{idw[lin]}_wos_<rango>_ref.txt`" if lin in idw else "—"
        a(f"| {lin} | {nom} | `{t}` | {acc} | {arch} |")
    a("")
    a("La línea de año de corte de SP3 (`#12 AND PY=…`, Enmienda 1) no se ejecuta en esta sesión: el año de corte se fija después de cribar las revisiones de SP3 y se aplica sobre la exportación de #12, con el campo de año de publicación (PY). El resultado es el mismo y la búsqueda queda hecha en una sola fecha.\n")
    a("## Tabla para enviar\n")
    a("| Dato | Valor |")
    a("|---|---|")
    for d in ["Fecha y hora de Scopus", "Fecha y hora de Web of Science", "Ediciones e índices de WoS con sus años",
              "Institución por la que se accede"]:
        a(f"| {d} | |")
    for cid, nom, *_ in SC:
        a(f"| Scopus {cid} ({nom}) | |")
    for lin, nom, *_ in WC:
        a(f"| WoS {lin} ({nom}) | |")
    for k, _ in W:
        a(f"| WoS {k} | |")
    a("| Tandas usadas en Scopus o WoS (si hubo) | |")
    a("| Algo raro (mensajes de error, sugerencias, consultas rechazadas) | |")
    texto = "\n".join(L) + "\n"
    with open(os.path.join(out, "instrucciones_busqueda_definitiva.md"), "w") as f:
        f.write(texto)
    print("ok", len(texto), "caracteres;", "consulta Scopus más larga:", max(len(c[3]) for c in SC))


if __name__ == "__main__":
    main(sys.argv[1])
