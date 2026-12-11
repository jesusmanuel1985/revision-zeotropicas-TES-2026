import json,sys,urllib.request,urllib.parse,time,csv,os
OUT=sys.argv[1]
UA={"User-Agent":"bib-metadata-client/1.0"}
Q={"SP1":["mixed working fluid Carnot battery","binary working fluid pumped thermal electricity storage","non-isothermal phase change working fluid electricity storage","heat pump organic Rankine cycle hot water storage mixture","two-component working fluid power-to-heat-to-power"],
   "SP3":["two-component refrigerant condensation heat transfer measurement tube","binary mixture evaporation heat transfer coefficient experiment","mixed refrigerant flow boiling heat transfer data"],
   "SP4":["blend refrigerant test rig high temperature heat pump","mixture working fluid organic Rankine cycle test bench","two-component refrigerant heat pump measured coefficient of performance"]}
rows=[];log=[]
for sp,qs in Q.items():
    for q in qs:
        url="https://api.openalex.org/works?"+urllib.parse.urlencode({"search":q,"per-page":"40","select":"doi,title,publication_year,type,primary_location,cited_by_count"})
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60))
        except Exception as e:
            log.append({"sp":sp,"consulta":q,"recuperados":"error "+str(e)[:40]}); continue
        res=d.get("results",[]); log.append({"sp":sp,"consulta":q,"recuperados":len(res),"total":d.get("meta",{}).get("count")})
        for it in res:
            src=((it.get("primary_location") or {}).get("source") or {}).get("display_name")
            rows.append({"sp":sp,"consulta":q,"doi":(it.get("doi") or "").replace("https://doi.org/","").lower(),"anio":it.get("publication_year"),"tipo":it.get("type"),"fuente":src,"citas":it.get("cited_by_count"),"titulo":it.get("title")})
        time.sleep(0.4)
with open(os.path.join(OUT,"openalex_exploratoria_crudo.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["sp","consulta","doi","anio","tipo","fuente","citas","titulo"]); w.writeheader(); w.writerows(rows)
with open(os.path.join(OUT,"openalex_exploratoria_log.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["sp","consulta","recuperados","total"]); w.writeheader(); w.writerows(log)
print(len(rows))
