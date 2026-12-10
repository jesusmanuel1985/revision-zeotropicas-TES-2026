# Insumo · revisión externa del protocolo v1.0 por otro LLM (10 de diciembre de 2026)

El investigador sometió el protocolo v1.0 y el diagnóstico F0 a otro modelo de lenguaje. Este archivo registra la evaluación de Claude de esos comentarios, punto por punto, para decidir qué se adopta antes del registro en OSF.
El texto original del otro modelo no se guarda completo. Aquí solo queda lo necesario para trazar cada decisión.

## Verificación de los hallazgos externos

| Referencia citada | Verificación (Crossref y F0) | Consecuencia |
|---|---|---|
| Sefidgar et al. 2025, *Heat pumps using zeotropic mixtures…: A literature review*, Appl. Therm. Eng., 10.1016/j.applthermaleng.2025.126794 | Existe. **Ya está en F0** como F0-166 (eje A, nivel 2, menciona almacenamiento de paso) | No es un hallazgo nuevo. Sí es útil para SP4 (ver decisión 13) |
| Li, Wang, Xu, Wang y Markides 2025, *An intensive review of ORC-based pumped thermal energy storage*, Energy, 10.1016/j.energy.2025.136792 | Existe. **Es F0-155**, la revisión más cercana al cruce, leída a texto completo | El otro modelo afirma que es posterior a F0-155 y que obliga a reescribir la novedad. Es un error: es la misma revisión |
| Preprint TechRxiv, *Modelling strategy for efficiency optimization of Carnot batteries with sensible storages and zeotropic mixtures* | Existe. DOI completo 10.36227/techrxiv.176344281.11557880/v1 (el citado estaba truncado) | Candidato al conjunto de control. Argumento real para incluir servidores de preprints |
| Preprint SSRN 5431418, Li et al. 2025, *Application of zeotropic mixtures in Carnot batteries: 4E analysis* | Existe (10.2139/ssrn.5431418) | Ídem |
| Brendel et al. 2024, Energies 17(8):1981, mezclas de alto deslizamiento en bomba de calor de alta temperatura | Existe (10.3390/en17081981) | Candidato al conjunto de control para SP4 |
| Xia et al. 2025, Energy 341:138975, modos de acople entre almacenamiento y tipo de fluido en baterías de Carnot | Existe | Candidato al conjunto de control para SP1 y C3 |
| Huang et al. 2025, J. Guangdong Univ. Technol., 10.12052/gdutxb.250028 | No verificable en Crossref (los DOI chinos no responden ahí, igual que en F0) | Plausible. Ilustra el problema de cobertura de revistas chinas |
| TechRxiv adicional encontrado al verificar: *Experimental investigation of a heat pump coupled to a thermal storage for charging a Carnot battery* (10.36227/techrxiv.176478421.10869135) | Existe | Candidato al conjunto de control para SP1 |

Errores del otro modelo a no copiar: Thome y Shakir es de 1987 (no 1973) y Silver es de 1947 (no 1976). Lu et al. 2023 no refuta P3 tal como está redactada: P3 se refiere a bancos de baterías de Carnot con ciclos de carga y descarga, y Lu 2023 es un ORC solo. Sí la matiza.

## Evaluación de las recomendaciones

**A** = adoptar antes del registro. **F2** = adoptar como parte de la fase 2, sin cambiar el protocolo más que en una frase. **D** = decisión del investigador. **N** = no adoptar, con razón.

| # | Recomendación | Evaluación | Propuesta |
|---|---|---|---|
| 1 | Revisiones del cruce mezclas y almacenamiento no deben excluirse con E1 | Correcto. Hoy una revisión dedicada al cruce saldría excluida | A: rama nueva en la pregunta 1, clase `R-contexto` |
| 2 | Separar E4 en códigos distintos: E6 aplicación fuera de alcance, E7 anterior al año de corte | Correcto. Mejora el diagrama de flujo | A |
| 3 | Asignación multietiqueta (etiqueta primaria y secundarias) | Correcto. Un banco experimental de batería de Carnot es SP1 y SP4 | A |
| 4 | Simetrizar la regla de mezclas llamadas azeotrópicas o zeotrópicas; códigos R4xx sin la palabra mezcla | Correcto y barato | A |
| 5 | Financiación, patrocinio, rol del financiador y conflictos de interés (PRISMA-P 5a–5c) | Correcto. Falta. Importa porque P1–P5 vienen de la propuesta Fondecyt | A, con datos del investigador |
| 6 | Correo y dirección del autor responsable (PRISMA-P 3a) | Requisito formal | D: el investigador decide qué dato de contacto publicar |
| 7 | Sección de reporte del uso de IA: modelo, fechas, prompts depositados, cita textual que justifique cada decisión, prueba de estabilidad | Correcto en lo esencial. La temperatura y otros parámetros no se controlan en la interfaz usada; se declara | A, versión simplificada |
| 8 | Auditoría de falsos negativos: 100 exclusiones al azar revisadas a ciegas, con regla de 3 % | Correcto. La IA es la única que criba en primera pasada; el error que importa es excluir de más | A. Costo para el investigador: 1 a 2 horas |
| 9 | Kappa ≥ 0,80 para la decisión binaria | Razonable para una cribadora automática. El marco permite calibrar a priori con justificación | A |
| 10 | Verificación humana del 100 % de las inclusiones a texto completo | Útil pero costoso si el corpus es grande | D. Alternativa: 100 % de SP1 (núcleo, pequeño) y 20 % de SP3 y SP4 |
| 11 | Plan de verificación de la extracción (20 % de estudios, campos clave, umbral 90 %) | Correcto. El protocolo no lo fija | A |
| 12 | Cambiar "mejor caso con mezcla" por el caso óptimo que designan los autores | Correcto. Evita sesgo de selección de la revisión | A |
| 13 | SP4 redundante con F0-166 | Parcial. F0-166 cubre bombas de calor con mezclas, no ORC, y no es solo experimental | D: usar F0-166 como fuente de los estudios experimentales de bombas de calor anteriores a su fecha de búsqueda, igual que SP3 (reduce carga) |
| 14 | Preprints (TechRxiv, SSRN, Research Square, arXiv) | Correcto. Hay al menos tres preprints del núcleo verificados | D. Recomendación: incluir con marca de tipo documental |
| 15 | Almacenamiento criogénico (LAES) y termoquímico | Ambigüedad real | D. Recomendación: termoquímico dentro (agregar a B2, C3 ya lo admite); LAES fuera con E6 |
| 16 | Búsqueda en CNKI o Wanfang | Costosa y probablemente sin acceso | D. Recomendación: no buscar; declarar la limitación con una estimación de la proporción de estudios de instituciones chinas en el corpus |
| 17 | Precisión de B1 × B2: sales binarias, eutécticos y nanofluidos | Correcto | F2: exigir contexto de fluido de trabajo en la rama genérica de mezclas binarias; regla de precisión del 20 % en los primeros 200 registros |
| 18 | Términos faltantes (ZeoPTES, R4xx, NH3-H2O, thermocline, packed bed, latent heat storage, apellidos sueltos Ghaly, Shakir, Schlunder) | Correcto | F2, en la cosecha de términos |
| 19 | Ecuación de WoS y filtro de revisión de F0 dentro del protocolo | Correcto (PRISMA-S) | A: anexo con el filtro de F0. F2: ecuación de WoS |
| 20 | Tabla de conteos por bloque y prueba de volumen antes de registrar | Muy útil: convierte la prueba de acotamiento en números | A. Requiere que el investigador ejecute búsquedas de conteo en Scopus (unos 30 minutos) |
| 21 | Gobernanza de cambios de términos: solo agregar sin enmienda | Correcto. La frase actual es demasiado amplia | A |
| 22 | Criterio de falsación para P1–P5 | Correcto. Evita que el vacío se construya a priori | A |
| 23 | Análisis de sensibilidad (actas, traducción automática, deslizamiento calculado); declarar no evaluación de metasesgos y de GRADE | Correcto y barato | A |
| 24 | Comprometer PRISMA-S; diagrama de flujo por subpregunta | Correcto | A |
| 25 | Unidad de síntesis (trabajo vs. artículo); mínimos para F4 y F6 (≥ 10 estudios) | Correcto | A |
| 26 | Subir F5 a ≥ 100 estudios | Opinable. El marco fija 50 con contraste obligatorio | N: se mantiene el default del marco |
| 27 | Línea base con fluidos puros como contexto citado, fuera de figuras V3 y V4 | Correcto | A |
| 28 | Regla operacional para "la bandera pondera la síntesis" | Correcto | A: conteos de F1–F6 también restringidos a banderas 1 y 2 |
| 29 | Procedimiento pre-especificado del cálculo de deslizamiento | Correcto | A: presión de referencia, base de composición, software, pares no disponibles |
| 30 | Escalera de recorte de SP4 pre-especificada | Correcto | A |
| 31 | Procedimiento reproducible para las actas revisadas a mano (ediciones, años, campos) | Correcto (PRISMA-S) | A |
| 32 | Conjunto de control por subpregunta y de 25–40 estudios | Separar por subpregunta, sí. El tamaño excede el default del marco (8–15) | A: por subpregunta, 8–15 cada uno |
| 33 | Piloto de confirmación de 20–30 registros | El investigador ya decidió no hacer un tercer piloto | N: se mantiene la decisión |
| 34 | Verificar humanamente la extracción de F0 | El investigador ya decidió no hacerlo | N: se mantiene. La revisión que el otro modelo cree nueva es F0-155, ya leída |
| 35 | Búsqueda de términos chinos en las dos revisiones de F0 en chino | Barato y cierra una limitación declarada | A: lo hace Claude |
| 36 | Verificar si ESCI desde 2021 es límite de suscripción o de interfaz | Barato | D: el investigador lo revisa en WoS |
| 37 | ASReview en lugar del flujo propio | No necesario si se producen registros equivalentes (punto 7) | N |
