"""Barrido de los últimos 24 meses de revistas seleccionadas vía Crossref (metadatos públicos).
Uso: python3 -I barrido_crossref.py <carpeta_salida>"""
import json, sys, os, time, urllib.request, urllib.parse, re, csv
OUT=sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA={"User-Agent":"bib-metadata-client/1.0"}
J={"Journal of Energy Storage":"2352-152X","Energy":"0360-5442","Energy Conversion and Management":"0196-8904",
   "Applied Thermal Engineering":"1359-4311","International Journal of Refrigeration":"0140-7007",
   "Applied Energy":"0306-2619","Renewable Energy":"0960-1481","International Journal of Thermofluids":"2666-2027",
   "Case Studies in Thermal Engineering":"2214-157X","Energies":"1996-1073"}
QUERIES=["zeotropic","temperature glide","zeotropic mixture heat pump","zeotropic mixture organic Rankine","non-azeotropic mixture","refrigerant mixture"]
DESDE="2024-12-11"; HASTA="2026-12-11"
seen={}; log=[]
def get(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60) as r: return json.load(r)
        except Exception as e:
            time.sleep(3*(k+1))
    return None
for jn,issn in J.items():
    for q in QUERIES:
        cursor="*"; n=0
        while True:
            params={"filter":f"issn:{issn},from-pub-date:{DESDE},until-pub-date:{HASTA}","query.bibliographic":q,
                    "rows":"200","cursor":cursor,"select":"DOI,title,issued,container-title,abstract,type"}
            d=get("https://api.crossref.org/works?"+urllib.parse.urlencode(params))
            if not d: break
            items=d["message"]["items"]
            for it in items:
                doi=it.get("DOI","").lower(); t=" ".join(it.get("title") or [])
                ab=re.sub(r"<[^>]+>"," ",it.get("abstract") or "")
                seen.setdefault(doi,{"doi":doi,"titulo":t,"revista":jn,"anio":(it.get("issued",{}).get("date-parts") or [[None]])[0][0],"resumen":ab,"consultas":set()})["consultas"].add(q)
            n+=len(items)
            # query.bibliographic devuelve todo ordenado por relevancia: solo las primeras 400 por consulta
            if not items or n>=400: break
            cursor=d["message"].get("next-cursor"); time.sleep(0.5)
        log.append({"revista":jn,"issn":issn,"consulta":q,"recuperados":n})
        time.sleep(0.5)
rx=re.compile(r"zeotrop|non-?azeotrop|temperature glide|gliding temperature|glide match|(binary|ternary|multi-?component|hydrocarbon|refrigerant|zeotropic)\s+(mixture|blend)s?|mixtures? of\b|\b(mixture|blend)s?\b.*(working fluid|refrigerant)|R4\d\dA?\b|kalina|ammonia[- /]water",re.I)
rows=[]
for v in seen.values():
    txt=v["titulo"]+" "+v["resumen"]
    v["coincide"]=bool(rx.search(txt)); v["consultas"]=";".join(sorted(v["consultas"])); rows.append(v)
with open(os.path.join(OUT,"barrido_crossref_crudo.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["doi","anio","revista","titulo","coincide","consultas","resumen"]); w.writeheader(); w.writerows(rows)
with open(os.path.join(OUT,"barrido_crossref_log.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["revista","issn","consulta","recuperados"]); w.writeheader(); w.writerows(log)
print(len(rows),"únicos;",sum(r["coincide"] for r in rows),"con términos de mezcla en título o resumen")
