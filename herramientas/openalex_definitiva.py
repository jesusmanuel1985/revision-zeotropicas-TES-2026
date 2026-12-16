#!/usr/bin/env python3
"""Búsqueda definitiva en OpenAlex (preprints): conteo, prueba de recuperación y cosecha.

Uso: python3 -I herramientas/openalex_definitiva.py
Lee 01_busqueda/F2_ecuaciones/openalex_definitivas.json y 01_busqueda/F2_control/control_preprints.csv.
Escribe en 01_busqueda/F2_definitiva/crudos/ las respuestas crudas (F2_<consulta>_openalex_ref.json)
y en 01_busqueda/F2_definitiva/openalex_registro.md el registro de la ejecución.
Sin correo ni clave: User-Agent genérico.
"""
import csv
import datetime
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

UA = {"User-Agent": "bib-metadata-client/1.0"}
BASE = "https://api.openalex.org/works?"
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
Q = json.load(open(os.path.join(RAIZ, "01_busqueda/F2_ecuaciones/openalex_definitivas.json")))
CRUDOS = os.path.join(RAIZ, "01_busqueda/F2_definitiva/crudos")


def get(params):
    url = BASE + urllib.parse.urlencode(params)
    for k in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90))
        except urllib.error.HTTPError as e:
            cuerpo = e.read()[:300].decode("utf-8", "replace")
            if e.code == 429 and "budget" in cuerpo.lower():
                raise SystemExit("Cupo diario de OpenAlex agotado: " + cuerpo)
            err = f"HTTP {e.code}: {cuerpo}"
        except Exception as e:  # red
            err = repr(e)
        time.sleep(5 * (k + 1))
    raise SystemExit("Fallo persistente: " + err)


def resumen(inv):
    if not inv:
        return ""
    pos = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in pos)


def main():
    ahora = datetime.datetime.now().astimezone()
    L = [f"# OpenAlex · búsqueda definitiva de preprints\n",
         f"Ejecutada por Claude el {ahora:%Y-%m-%d} a las {ahora:%H:%M} ({ahora:%Z}, UTC{ahora:%z}), con `herramientas/openalex_definitiva.py`.",
         "Filtro: `title_and_abstract.search:<consulta>,type:preprint`. Consultas en `01_busqueda/F2_ecuaciones/openalex_definitivas.json` (Enmienda 1).\n",
         "## Prueba de recuperación\n", "| Control | Consulta | Recuperado |", "|---|---|---|"]
    controles = [(r["doi"], "OA-SP1") for r in csv.DictReader(open(os.path.join(RAIZ, "01_busqueda/F2_control/control_preprints.csv")))]
    controles.append(("10.1016/j.csite.2026.107985", "OA-SP4"))  # control de SP4 no indexado en Scopus
    for doi, c in controles:
        d = get({"filter": f"title_and_abstract.search:{Q[c]},doi:https://doi.org/{doi}", "per-page": "1"})
        n = d["meta"]["count"]
        print(c, doi, n)
        L.append(f"| `{doi}` | {c} | {'sí' if n else '**no**'} |")
        time.sleep(1)
    L += ["\nEl último no es preprint: se prueba sin el filtro de tipo, como verificación de que la consulta de SP4 lo recupera.\n",
          "## Cosecha\n", "| Consulta | Preprints | Archivo |", "|---|---|---|"]
    for c, q in Q.items():
        regs, cursor = [], "*"
        while cursor:
            d = get({"filter": f"title_and_abstract.search:{q},type:preprint", "per-page": "200", "cursor": cursor})
            regs += d["results"]
            cursor = d["meta"].get("next_cursor") if d["results"] else None
            time.sleep(1)
        arch = f"F2_{c.replace('OA-', 'OA')}_openalex_ref.json"
        json.dump({"consulta": q, "fecha": ahora.isoformat(), "meta_count": d["meta"]["count"], "results": regs},
                  open(os.path.join(CRUDOS, arch), "w"), ensure_ascii=False)
        print(c, len(regs))
        L.append(f"| {c} | {len(regs)} | `crudos/{arch}` |")
    open(os.path.join(RAIZ, "01_busqueda/F2_definitiva/openalex_registro.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
