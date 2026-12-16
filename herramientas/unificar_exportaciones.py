#!/usr/bin/env python3
"""Unifica y deduplica exportaciones de Scopus (CSV) y Web of Science (Plain text).

Uso:
    python3 -I herramientas/unificar_exportaciones.py <carpeta_exportaciones> <carpeta_salida> [prefijo]

Lee los archivos *_ref.csv (Scopus), *_ref.txt (WoS) y *_ref.json (OpenAlex) cuyo nombre empieza con el prefijo
(por defecto "F0_"). El id de ecuación y la base se toman del nombre: F0_E1_scopus_..._ref.csv.

Reglas de deduplicación (en este orden):
  1. DOI igual (minúsculas, sin prefijo https://doi.org/).
  2. Sin DOI en alguno: título normalizado igual y año a ±1.
Verificación (en bloques de títulos con las mismas 3 primeras o 3 últimas palabras): se listan para revisión manual
  - pares unidos por DOI cuyo título difiere (similitud < 0.85),
  - pares NO unidos con títulos muy parecidos (similitud >= 0.90).

Salidas:
  registros_unificados.csv   un registro por publicación única
  dedup_informe.md           conteos y pares para verificación manual
"""
import csv
import difflib
import glob
import os
import re
import sys
from collections import OrderedDict

csv.field_size_limit(10**9)


def norm_doi(d):
    d = (d or "").strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d if d.startswith("10.") else ""  # WoS a veces trae números de artículo (artn, unsp) en vez de DOI


def norm_titulo(t):
    t = (t or "").split("; [")[0]          # Scopus agrega el título original entre corchetes
    t = re.sub(r"<[^>]+>", "", t).lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def leer_scopus(ruta, eq):
    out = []
    for r in csv.DictReader(open(ruta, encoding="utf-8-sig")):
        out.append(dict(base="Scopus", ecuacion=eq, id_base=r["EID"], doi=norm_doi(r["DOI"]),
                        titulo=r["Title"].split("; [")[0].strip(), anio=r["Year"],
                        autores=r["Authors"], revista=r["Source title"], tipo_doc=r["Document Type"],
                        resumen=r["Abstract"], kw_autor=r["Author Keywords"],
                        kw_indice=r["Index Keywords"], n_refs=len([x for x in r.get("References", "").split("; ") if x.strip()])))
    return out


def campo(rec, tag, sep=" "):
    m = re.search(rf"^{tag} (.*(?:\n   .*)*)", rec, re.M)
    return re.sub(r"\n   ", sep, m.group(1)).strip() if m else ""


def leer_wos(ruta, eq):
    t = open(ruta, encoding="utf-8-sig", errors="replace").read()
    out = []
    for rec in re.split(r"\nER\s*\n", t):
        if not re.search(r"^PT ", rec, re.M):
            continue
        out.append(dict(base="WoS", ecuacion=eq, id_base=campo(rec, "UT"), doi=norm_doi(campo(rec, "DI")),
                        titulo=campo(rec, "TI"), anio=campo(rec, "PY") or campo(rec, "EA")[-4:],
                        autores=campo(rec, "AU", "; "), revista=campo(rec, "SO"), tipo_doc=campo(rec, "DT"),
                        resumen=campo(rec, "AB"), kw_autor=campo(rec, "DE"), kw_indice=campo(rec, "ID"),
                        n_refs=len(campo(rec, "CR", "\n").splitlines())))
    return out


def leer_openalex(ruta, eq):
    import json
    d = json.load(open(ruta))
    out = []
    for w in d["results"]:
        inv = w.get("abstract_inverted_index") or {}
        resumen = " ".join(t for _, t in sorted((p, t) for t, ps in inv.items() for p in ps))
        loc = (w.get("primary_location") or {}).get("source") or {}
        out.append(dict(base="OpenAlex", ecuacion=eq, id_base=w["id"], doi=norm_doi(w.get("doi")),
                        titulo=w.get("title") or "", anio=str(w.get("publication_year") or ""),
                        autores="; ".join(a["author"]["display_name"] for a in w.get("authorships", [])),
                        revista=loc.get("display_name") or "", tipo_doc=w.get("type") or "",
                        resumen=resumen, kw_autor="; ".join(k.get("display_name", "") for k in w.get("keywords", [])),
                        kw_indice="", n_refs=len(w.get("referenced_works", []))))
    return out


def main(carpeta, salida, prefijo="F0_"):
    regs = []
    for ruta in sorted(glob.glob(os.path.join(carpeta, prefijo + "*_ref.*"))):
        m = re.match(rf"{prefijo}([A-Za-z0-9]+)_(scopus|wos|openalex)_", os.path.basename(ruta))
        if not m:
            continue
        eq, base = m.groups()
        regs += {"scopus": leer_scopus, "wos": leer_wos, "openalex": leer_openalex}[base](ruta, eq)

    unicos, por_doi, por_tit = [], {}, {}  # por_tit: título normalizado -> [(año, registro)]
    for r in regs:
        nt = norm_titulo(r["titulo"])
        destino = por_doi.get(r["doi"]) if r["doi"] else None
        if destino is None:
            for a, u in por_tit.get(nt, []):
                if r["anio"] and a and abs(int(r["anio"]) - int(a)) <= 1 and (not r["doi"] or not u["doi"]):
                    destino = u
                    break
        if destino is None:
            destino = OrderedDict(id="", doi=r["doi"], titulo=r["titulo"], anio=r["anio"], autores=r["autores"],
                                  revista=r["revista"], tipo_doc=r["tipo_doc"], resumen=r["resumen"],
                                  kw_autor=r["kw_autor"], kw_indice=r["kw_indice"], n_refs=r["n_refs"],
                                  fuentes=set(), ids_base=set(), titulos_vistos=set())
            unicos.append(destino)
        else:  # completar campos vacíos con la otra base
            for k in ("doi", "resumen", "kw_autor", "kw_indice", "revista", "anio"):
                if not destino[k] and r[k]:
                    destino[k] = r[k]
            destino["n_refs"] = max(destino["n_refs"], r["n_refs"])
            destino["kw_indice"] = destino["kw_indice"] if r["base"] == "WoS" else destino["kw_indice"] + "; " + r["kw_indice"]
        destino["fuentes"].add(f"{r['base']}:{r['ecuacion']}")
        destino["ids_base"].add(r["id_base"])
        destino["titulos_vistos"].add(r["titulo"])
        if destino["doi"]:
            por_doi[destino["doi"]] = destino
        if all(u is not destino for _, u in por_tit.get(nt, [])):
            por_tit.setdefault(nt, []).append((r["anio"], destino))

    unicos.sort(key=lambda u: (u["anio"], norm_titulo(u["titulo"])))
    for i, u in enumerate(unicos, 1):
        u["id"] = f"{prefijo.rstrip('_')}-{i:04d}" if len(unicos) > 999 else f"{prefijo.rstrip('_')}-{i:03d}"

    # Verificación
    dudosos_unidos = []
    for u in unicos:
        tv = sorted(u["titulos_vistos"])
        if len(tv) > 1:
            s = difflib.SequenceMatcher(None, norm_titulo(tv[0]), norm_titulo(tv[1])).ratio()
            if s < 0.85:
                dudosos_unidos.append((u["id"], round(s, 2), tv))
    dudosos_separados = []
    # Comparación por bloques (mismas 3 primeras o 3 últimas palabras del título) para que escale a miles de registros
    bloques = {}
    for u in unicos:
        w = norm_titulo(u["titulo"]).split()
        for k in {("i",) + tuple(w[:3]), ("f",) + tuple(w[-3:])}:
            bloques.setdefault(k, []).append(u)
    vistos = set()
    for grupo in bloques.values():
        for i in range(len(grupo)):
            for j in range(i + 1, len(grupo)):
                a, b = grupo[i], grupo[j]
                par = tuple(sorted((a["id"], b["id"])))
                if par in vistos:
                    continue
                vistos.add(par)
                s = difflib.SequenceMatcher(None, norm_titulo(a["titulo"]), norm_titulo(b["titulo"])).ratio()
                if s >= 0.90:
                    dudosos_separados.append((par[0], par[1], round(s, 2), a["titulo"], b["titulo"]))
    dudosos_separados.sort()

    cols = ["id", "doi", "titulo", "anio", "autores", "revista", "tipo_doc", "fuentes", "ids_base", "n_refs",
            "kw_autor", "kw_indice", "resumen"]
    with open(os.path.join(salida, "registros_unificados.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for u in unicos:
            w.writerow([" | ".join(sorted(u[c])) if isinstance(u[c], set) else u[c] for c in cols])

    from collections import Counter
    por_fuente = Counter()
    for r in regs:
        por_fuente[(r["base"], r["ecuacion"])] += 1
    solo = Counter()
    for u in unicos:
        bases = {x.split(":")[0] for x in u["fuentes"]}
        solo[" + ".join(sorted(bases))] += 1
    with open(os.path.join(salida, "dedup_informe.md"), "w") as f:
        f.write("# Informe de deduplicación\n\nGenerado por `herramientas/unificar_exportaciones.py`.\n\n")
        f.write("## Registros leídos\n\n| Base | Ecuación | n |\n|---|---|---|\n")
        for (b, e), n in sorted(por_fuente.items()):
            f.write(f"| {b} | {e} | {n} |\n")
        f.write(f"| **Total** | | **{len(regs)}** |\n\n")
        f.write(f"## Resultado\n\n- Registros únicos: **{len(unicos)}**\n- Duplicados eliminados: {len(regs) - len(unicos)}\n")
        f.write("- Por combinación de bases: " + " · ".join(f"{k}: {v}" for k, v in sorted(solo.items())) + "\n")
        f.write(f"- Sin DOI: {sum(1 for u in unicos if not u['doi'])}\n\n")
        f.write("## Verificación A · unidos por DOI con títulos distintos (similitud < 0.85)\n\n")
        if not dudosos_unidos:
            f.write("Ninguno.\n\n")
        for i, s, tv in dudosos_unidos:
            f.write(f"- {i} (sim {s}): " + " ‖ ".join(tv) + "\n")
        f.write("\n## Verificación B · no unidos con títulos muy parecidos (similitud ≥ 0.90)\n\n")
        if not dudosos_separados:
            f.write("Ninguno.\n")
        for a, b, s, ta, tb in dudosos_separados:
            f.write(f"- {a} / {b} (sim {s}): {ta} ‖ {tb}\n")
    print(f"{len(regs)} leídos · {len(unicos)} únicos · A={len(dudosos_unidos)} · B={len(dudosos_separados)}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:4])
