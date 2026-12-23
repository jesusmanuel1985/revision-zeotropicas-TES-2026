# Manifiesto de exportaciones crudas

Scopus exportado el 2026-12-15 entre 10:17 y 10:25 (hora de Chile), según la marca UTC del nombre original. Archivos sin modificar; solo renombrados.

| Búsqueda | Archivo | Nombre original | Registros | SHA-256 |
|---|---|---|---|---|
| S1 | `F2_SP1_scopus_a_ref.csv` | `S1 export_1d62e858-fbe7-459f-a478-2b7e02aaa047_2026-12-15T131702.127256021.csv` | 1041 | `6c4d118668ce05a1…` |
| S2 | `F2_SP1prec_scopus_a_ref.csv` | `S2 export_5bc09c96-16d1-49d4-bd67-3ed6db420d5b_2026-12-15T131851.803742433.csv` | 235 | `81f714c2031d0862…` |
| S3 | `F2_SP3_scopus_a_ref.csv` | `S3 export_9e80381b-53dd-47fa-9555-8eeb03e8ba2a_2026-12-15T132033.764841517.csv` | 4252 | `f1602776657b7592…` |
| S4 | `F2_SP3rev_scopus_a_ref.csv` | `S4 export_419fe5eb-0399-486f-8c0b-3a9e1c373c18_2026-12-15T132240.382643321.csv` | 147 | `19b66bff0a27e97d…` |
| S5 | `F2_SP4_scopus_a_ref.csv` | `S5 export_42931efd-5678-428a-be5d-5d147b7cecd2_2026-12-15T132343.565820354.csv` | 1316 | `07e2d4ad0063dc38…` |
| S6 | `F2_SP4dif_scopus_a_ref.csv` | `S6 export_188cc050-5109-47ba-9df4-c26c9844b064_2026-12-15T132446.975384689.csv` | 913 | `5f5082a56259099d…` |
| S7 | `F2_Rctx_scopus_a_ref.csv` | `S7 export_1069cba2-17ab-4a28-b734-6b18a8fca614_2026-12-15T132544.883754256.csv` | 61 | `364250ef3799f354…` |

## Web of Science

Exportado el 2026-12-15 entre 11:05 y 11:33 (hora local de los archivos). Plain text, Full Record and Cited References, tandas de 500. Archivos sin modificar.

| Archivo | Registros | SHA-256 |
|---|---|---|
| `F2_Rctx_wos_0001-0057_ref.txt` | 57 | `dc70cd5cb49a580f…` |
| `F2_SP1_wos_0001-0500_ref.txt` | 500 | `c2661947273762ed…` |
| `F2_SP1_wos_0501-0867_ref.txt` | 367 | `9105350be335e6fc…` |
| `F2_SP3_wos_0001-0500_ref.txt` | 500 | `bc75dc1415f7bd8c…` |
| `F2_SP3_wos_0501-1000_ref.txt` | 500 | `f04804a4556985db…` |
| `F2_SP3_wos_1001-1500_ref.txt` | 500 | `218dc9f4faca3655…` |
| `F2_SP3_wos_1501-2000_ref.txt` | 500 | `39ff99e558c0ce47…` |
| `F2_SP3_wos_2001-2500_ref.txt` | 500 | `918ad218f8204ff9…` |
| `F2_SP3_wos_2501-3000_ref.txt` | 500 | `d43757f4c4ecb2bd…` |
| `F2_SP3_wos_3001-3424_ref.txt` | 424 | `95207a486eec0187…` |
| `F2_SP3rev_wos_0001-0130_ref.txt` | 130 | `1e3646251930d0bd…` |
| `F2_SP4_wos_0001-0500_ref.txt` | 500 | `014b802666699584…` |
| `F2_SP4_wos_0501-1000_ref.txt` | 500 | `668680bb5b5b684b…` |
| `F2_SP4_wos_1001-1179_ref.txt` | 179 | `0b776c6d9e2aa54f…` |
| `F2_SP4dif_wos_0001-0500_ref.txt` | 500 | `6c3d0726265c4c02…` |
| `F2_SP4dif_wos_0501-0752_ref.txt` | 252 | `06149e5500822ef6…` |

Nota sobre #18: la primera exportación (841 registros, commit 3f2d87f) se hizo con un texto desarrollado de la línea en que el bloque B1c venía alterado ("zeohtes" en vez de ZeoPTES y lista de códigos R4xx sin guion cambiada). Se descartó. #18 se reejecutó el mismo día a las 11:32 como `(#1 AND (#4 OR #16) AND (#5 OR #17)) NOT #14`: 752 registros, sin solapamiento con #14. Las demás líneas usaron el texto del archivo de instrucciones y no se ven afectadas.


## OpenAlex

Ejecutado por Claude el 2026-12-16 (registro en `openalex_registro.md`). Respuesta JSON cruda de la API, sin modificar.

| Archivo | Registros | SHA-256 |
|---|---|---|
| `F2_OASP1_openalex_ref.json` | 23 | `222d08c77b09e290…` |
| `F2_OASP3_openalex_ref.json` | 16 | `c71af6655e3930d5…` |
| `F2_OASP4_openalex_ref.json` | 13 | `54eaaba7d05f8b05…` |

## Servidores de preprints (búsqueda manual)

Copiados por el investigador el 2026-12-23 desde las páginas de resultados. Sin modificar.

| Archivo | SHA-256 |
|---|---|
| `F2_preprints_researchsquare.txt` | `0bcc8b6fab33f7a5…` |
| `F2_preprints_ssrn.txt` | `5d404bbdba61d87f…` |
| `F2_preprints_techrxiv.txt` | `a48aa07d79a0c404…` |
