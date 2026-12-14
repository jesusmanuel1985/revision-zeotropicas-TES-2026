# Conjuntos de control (fase 2)

Estado: **congelados el 14 de diciembre de 2026**, con aprobación del investigador. No se modifican.
Sirven para probar que las ecuaciones recuperan estudios elegibles conocidos (prueba 1 del marco). Se arman antes de escribir las ecuaciones definitivas.

## Archivos

- `conjuntos_control.csv`: los tres conjuntos, con subpregunta, DOI, procedencia, fuente y notas.
- `conjuntos_control_retirados.csv`: dos candidatos de SP1 retirados antes de congelar, con la razón.
- `control_preprints.csv`: preprints fuera de Scopus y Web of Science. Prueban la búsqueda en OpenAlex y los servidores, no las bases.
- `fuentes/`: datos crudos y scripts del barrido en Crossref y de la búsqueda exploratoria en OpenAlex, con su registro de consultas.

## Resumen

| Conjunto | Estudios | Externo | Semi-externo o previas | Propio | Fallos admitidos |
|---|---|---|---|---|---|
| SP1 | 10 | 7 (70 %) | 2 (20 %) | 1 | 0 |
| SP3 | 12 | 8 (67 %) | 3 revisiones de F0 (25 %) | 1 | 1 |
| SP4 | 10 | 8 (80 %) | 0 | 2 | 0 |

Las tres cumplen las reglas del protocolo: al menos dos tercios de procedencia externa y como máximo un tercio de revisiones previas.

## Cómo se armaron

1. **Barrido en Crossref** de los últimos 24 meses (11 dic. 2024 a 11 dic. 2026) de diez revistas: J. Energy Storage, Energy, Energy Convers. Manag., Appl. Therm. Eng., Int. J. Refrig., Applied Energy, Renewable Energy, Int. J. Thermofluids, Case Stud. Therm. Eng. y Energies. Seis consultas por revista. 6717 registros únicos, 164 con términos de mezcla en título o resumen, clasificados por subpregunta según el título.
2. **Búsqueda exploratoria en OpenAlex** con vocabulario distinto al de las ecuaciones (por ejemplo, *mixed working fluid*, *binary working fluid*, *two-component refrigerant*).
3. **Estudios citados por F0-155** en su subsección de mezclas en baterías de Carnot (semi-externo).
4. **Colección inicial** del investigador (propio), con el mínimo necesario para mantener la proporción externa.
5. **Candidatos de la revisión externa del protocolo**, verificados en Crossref.

## Limitaciones de esta etapa

- El barrido en Crossref usó consultas con *zeotropic* y términos afines, que también están en B1. Eso hace más fácil que la ecuación recupere esos estudios. Para compensarlo, cada conjunto incluye estudios que no usan *zeotropic* en el título (por ejemplo, *binary mixtures*, *CO2/R32-based mixture*, *non-fluorinated refrigerant mixtures*, *n-butane/CO2 mixture*).
- La elegibilidad se juzgó por título y, cuando estaba disponible, por resumen. El investigador revisó los títulos. En SP1 dudó de seis estudios cuyo título no dice *zeotropic*: cuatro se confirmaron como mezclas zeotrópicas (composición o descripción en F0-155) y dos se retiraron (Xia 2025, por no poder confirmar mezclas; Sun 2024, por indexación no confirmada).
- El SP3 incluye dos estudios sin término de fenómeno en el título (IJHMT 2026, 129557 y ATE 2022, 119418), como exige el protocolo para probar la restricción de B5 al título.
- El año de corte de SP3 todavía no se conoce. Los estudios primarios del conjunto son de 2021 en adelante.
