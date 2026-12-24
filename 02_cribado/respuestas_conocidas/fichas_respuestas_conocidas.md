# Respuestas conocidas · fichas para etiquetar

Sirven para detectar cambios de comportamiento de Claude entre lotes del cribado (protocolo, sección de uso de IA).
Se inyectan sin marcar en cada lote, cerca del 2 % de sus registros. La clave queda fuera de la carpeta aislada.

**Qué hacer.**

- **Partes A y B** (15 fichas). Ya traen una respuesta propuesta. Marque `[x]` en *confirmo* o en *corrijo* y, si corrige, escriba su respuesta y su razón.
- **Parte C** (30 fichas al azar). Recórralas en orden. Para cada una que sea **claramente no elegible**, marque `[x]` en *la elijo*, escriba el código y una razón breve. Deténgase al llegar a **10 elegidas**. Las que le generen cualquier duda no se eligen.
- Use solo la ficha. No abra los PDF.

## Cómo decidir (árbol del protocolo v1.3 con los años de corte aprobados)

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

---

# Parte A · Claramente elegibles (conjunto de control)

## A01 · F2-7550

**Título.** Application of zeotropic mixtures in Carnot batteries: Energy, exergy, economic and environmental (4E) analysis

**Año.** 2026 · **Fuente.** Journal of Energy Storage · **Tipo.** Article

**Palabras clave.** Carnot battery; Genetic algorithm; Temperature glide; Waste heat recovery; Zeotropic mixture; Air; Cold working; Economic analysis; Emission control; Heat storage; Praseodymium alloys; Battery energy; Carnot battery; Energy storage technologies; Large-scales; Performance; Pure fluids; Temperature glides; Waste-heat recovery; Working fluid; Zeotropic mixture; Genetic algorithms; Waste heat; Air; Cold working; Economic analysis; Emission control; Heat storage; Praseodymium alloys; Battery energy; Carnot battery; Energy storage technologies; Large-scales; Performance; Pure fluids; Temperature glides; Waste-heat recovery; Working fluid; Zeotropic mixture; Genetic algorithms; Waste heat

**Resumen.** The Carnot battery, an emerging large-scale energy storage technology, has garnered significant attention due to its high compatibility with renewable energy and waste heat source. At present, although there are many studies on Carnot batteries, there are still few studies on the application of zeotropic mixtures in Carnot batteries. Consequently, this study selects three types of Carnot batteries and constructs their models utilizing Aspen HYSYS. The genetic algorithm within MATLAB is used to optimize the performance of the system. The energy, exergy, economic and environmental performance of the system are analyzed to compare the performance gap between pure fluids and zeotropic mixtures in the system. The findings indicate that the PR-PTES system demonstrates superior performance, achieving a maximum round trip efficiency (ηrt) of 84% when the thermal storage temperature is maintained between 85 and 95 °C. The maximum increase of ηrt, energy storage density (ESD) and air emission reduction (AER) are 37.9%, 18.2% and 17.1%, respectively, when the PR-PTES system uses zeotropic mixtures compared with pure fluids. This enhancement is attributed to the temperature glide of the zeotropic mixtures, which facilitates improved temperature matching between the hot and cold fluids within the heat exchanger, consequently boosting the system's performance. Furthermore, the research reveals that the HP subsystem, when employing R1233zd(E)/R290 as the working fluid, exhibits optimal performance. Meanwhile, the ORC subsystem achieves its best performance with R1233zd(E)/R1234ze(E) as the working fluid. © 2026 Elsevier Ltd

**Propuesta.** SP1 · Batería de Carnot con mezclas zeotrópicas; almacenamiento conectado al ciclo con mezcla

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## A02 · F2-7018

**Título.** Benefits of zeotropic mixture for heat pump water heater with phase change material thermal energy storage

**Año.** 2025 · **Fuente.** Applied Thermal Engineering · **Tipo.** Article

**Palabras clave.** Flow rate; Heat pump water heater; Latent heat thermal energy storage; PCM; Zeotropic mixture; Heat pump systems; Latent heat; Liquefied gases; Water heaters; Fluid flow rates; Heat pump water heater; Heat transfer fluids; Latent heat thermal energy storage; Mass-fraction; Phase Change; R1234yf; R1234ze; Refrigerant flow; Zeotropic mixture; Heat pump systems; Latent heat; Liquefied gases; Water heaters; Fluid flow rates; Heat pump water heater; Heat transfer fluids; Latent heat thermal energy storage; Mass-fraction; Phase Change; R1234yf; R1234ze; Refrigerant flow; Zeotropic mixture; Heat pump systems; Latent heat; Liquefied gases; Water heaters; Fluid flow rates; Heat pump water heater; Heat transfer fluids; Latent heat thermal energy storage; Mass-fraction; Phase Change; R1234yf; R1234ze; Refrigerant flow; Zeotropic mixture

**Resumen.** Integrating heat pump water heater (HPWH) into latent heat thermal energy storage (LHTES) with phase change material (PCM) has been recognized as a promising way to mitigate the energy use for heating water in the building sector. This paper uses zeotropic mixture R1234yf/R1234ze(Z) in HPWH and spherical PCM encapsulations in LHTES. The mathematical model is established and validated. Effects of zeotropic mixture composition, working fluid flow rate and heat transfer fluid (HTF) flow rate are discussed to reveal the instantaneous behaviors and overall performance of the integrated system. The results indicate that as the charging process progresses, the condensing pressure of the system steadily increases, leading to a decline in COP. By employing zeotropic mixtures, the system performance can be effectively improved, with the highest COP of 2.68 when the mass fraction of R1234ze(Z) is 70 %, which represents an 18.1 % and 6.8 % improved COP compared to R1234yf and R1234ze(Z), respectively. A smaller refrigerant flow rate or a larger HTF flow rate contributes to a higher COP. For heat storage capacity in LHTES, a higher mass fraction of R1234ze(Z) and a larger refrigerant flow rate are preferable, while a smaller HTF flow rate is beneficial. Finally, a multi-objective optimization is carried out. Results suggest that the best overall performance is achieved with a COP of 2.70 and a heat storage capacity of 629.24MJ, under conditions of the mass fraction of R1234ze(Z) at 70 %, a refrigerant flow rate of 0.28 kg/s, and an HTF flow rate of 0.46 kg/s. © 2024 Elsevier Ltd

**Propuesta.** SP1 · Bomba de calor para agua caliente con mezcla zeotrópica y acumulador de PCM

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## A03 · F2-8049

**Título.** Transcritical high temperature heat pump with zeotropic mixture and thermal energy storage for full-time recovery and part-time upgrading of waste heat

**Año.** 2026 · **Fuente.** Energy · **Tipo.** Article

**Palabras clave.** Carbon emissions; Industrial waste heat recovery; PCM-based thermal energy storage; Transcritical high-temperature heat pump; Zeotropic mixture; Carbon; Gas emissions; Heat pump systems; Heat storage; Industrial emissions; Pumps; Temperature; Thermal energy; Carbon emissions; High temperature heat pump; Industrial waste heat recovery; Outlet temperature; PCM-based thermal energy storage; Thermal energy storage; Transcritical; Transcritical high-temperature heat pump; Waste-heat recovery; Zeotropic mixture; carbon emission; energy storage; high temperature; melting; pump; thermal power; Waste heat; Waste heat utilization; Carbon; Gas emissions; Heat pump systems; Heat storage; Industrial emissions; Pumps; Temperature; Thermal energy; Carbon emissions; High temperature heat pump; Industrial waste heat recovery; Outlet temperature; PCM-based thermal energy storage; Thermal energy storage; Transcritical; Transcritical high-temperature heat pump; Waste-heat recovery; Zeotropic mixture; carbon emission; energy storage; high temperature; melting; pump; thermal power; Waste heat; Waste heat utilization

**Resumen.** Continuous low-grade waste heat and intermittent high-temperature heat demand are often temporally mismatched in industrial parks. This study proposes a transcritical high-temperature heat pump (HTHP) using a zeotropic mixture integrated with two-stage cascade PCM-based thermal energy storage (TES) to realize full-time recovery and part-time upgrading of waste heat to 200°C. A coupled transient model is developed with validations to evaluate the thermodynamic, economic, and carbon-emission performance. The results show that temperature uniformity (TUI) or exergy stored (Estored) alone is insufficient to determine the preferred cascade PCM configuration. Among the investigated cases, a PCM proportion of 5:7 and a melting temperature (Tm) combination of 60/50 achieve a waste heat utilization ratio (ηuse) of 61.9% and a COP of 2.90. Increasing the Tm raises the Estored but reduces the discharged heat under the constrained heat-source temperature and charging duration. Increasing the heat sink outlet temperature (Tsi,out) expands the heat-pump contribution but causes the economic and carbon-emission optima to occur at different conditions. Nevertheless, the proposed system reduced total carbon emissions by 40.4%-41.5% relative to natural-gas-only heating. NSGA-II and TOPSIS identifies that a compromise configuration, which is PCM proportion of 5:7, Tm of 60/50, and Tsi,out of 151.5°C, yields a COP of 2.81, a ηuse of 61.9%, and total carbon emissions of 349.8 kgCO2. These findings demonstrate the necessity of jointly designing the cascade TES configuration and Tsi,out to coordinate ηuse, heat-pump efficiency, and low-carbon process heat supply. © 2026 Published by Elsevier Ltd.

**Propuesta.** SP1 · Bomba de calor de alta temperatura transcrítica con mezcla zeotrópica y almacenamiento térmico

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## A04 · F2-6839

**Título.** Performance enhancement of thermal-integrated Carnot battery through zeotropic mixtures

**Año.** 2024 · **Fuente.** Energy · **Tipo.** Article

**Palabras clave.** Carnot battery; Efficiency improving; Pumped thermal energy storage; R1233zd(E)-based mixture; Waste heat recovery; Battery storage; Thermal efficiency; Carnot battery; Efficiency improving; Power-efficiency; Pumped thermal energy storage; R1233zd(E)-based mixture; Storage temperatures; Thermal; Thermal energy storage; Thermal storage; Waste-heat recovery; cost analysis; energy storage; exergy; fuel cell; optimization; performance assessment; thermal power; waste technology; Storage efficiency

**Resumen.** Pumped Thermal Energy Storage (PTES), known as one of the branches of Carnot battery, is a promising large-scale physical energy storage technology for its cheap cost and potentiality in absorbing fluctuating and intermittent renewable and utilizing waste heat widely distributed in various scenarios. Due to the match between the critical thermodynamic properties and the thermal storage temperature range, R1233zd(E) is regarded as the suitable choice. Besides, appropriate mixture choices are widely known for excellent thermal match processes, which reduce exergy losses and further enhance power-to-power efficiency. Thus, the optimization methods, processes, and results of various Pumped Thermal Energy Storage configurations are discussed in detail. Results show that for the different configurations, R1233zd(E)-based mixtures can maximum achieve improvements in power-to-power efficiency of 31.94 %, 33.16 %, and 43.46 % compared to R1233zd(E) when the high-temperature thermal storage temperature is 120 °C. When the PR-PTES operating temperature is 90–75 °C, the maximum power-to-power efficiency reaches 81.26 % Also, the PR-PTES is regarded as the most suitable configuration. In general, R1233zd(E)/R134a, R1233zd(E)/R152a, and R1233zd(E)/R1234yf are considered to be the better choice for working fluids. © 2024 Elsevier Ltd

**Propuesta.** SP1 · Batería de Carnot térmicamente integrada con mezclas zeotrópicas

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## A05 · F2-6177

**Título.** Experimental evaluation of organic Rankine cycle using zeotropic mixture under different operation conditions

**Año.** 2023 · **Fuente.** Energy · **Tipo.** Article

**Palabras clave.** Cooling conditions; Organic Rankine cycle; Scroll expander; Zeotropic mixture; Cooling water; Efficiency; Exergy; Flow of water; Cooling conditions; Exergy efficiencies; Organic rankine cycle; Organics; Pure fluids; Scroll expander; Thermal exergy; Thermal-efficiency; Thermodynamic performance; Zeotropic mixture; cooling; exergy; thermal expansion; thermodynamics; Rankine cycle

**Resumen.** The zeotropic mixture is a feasible way to improve the thermodynamics performance of organic Rankine cycle (ORC). A small-scale ORC experimental apparatus with a scroll expander was established. Then, the system performance using different zeotropic mixtures (including 0.75R245fa/0.25R141b, 0.5R245fa/0.5R141b and 0.25R245fa/0.75R141b) was tested and compared with the pure fluid of R245fa and R141b to determine whether the mixture fluid can improve the system performance. The experimental results show that the thermal efficiency and exergy efficiency of ORC system gradually increase with the increase of cooling water flow rate and the decrease of expander rotational speed. Under different working conditions, mixture fluids can produce more shaft power and have lower condenser exergy destruction than pure fluids. The zeotropic mixture is not always better than the pure fluid, while it can improve the thermal efficiency and exergy efficiency of the ORC system with an appropriate mass fraction. In the experiment, the best mass fraction of R245fa/R141b is 0.25/0.75, and its thermodynamic performance is significantly higher than that of R141b and R245fa. The maximum thermal efficiency and exergy efficiency of 0.25R245fa/0.75R141b are 5.58% and 23.2% respectively. © 2022 Elsevier Ltd

**Propuesta.** SP4 · ORC con mezcla zeotrópica y datos medidos en banco

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## A06 · F2-6653

**Título.** Experimental investigation of a heat pump tumble dryer with a zeotropic refrigerant mixture

**Año.** 2024 · **Fuente.** International Journal of Refrigeration · **Tipo.** Article

**Palabras clave.** Heat pump tumble dryers; Household appliances; Hydrocarbons; Natural refrigerants; Zeotropic refrigerant mixtures; Air conditioning; Dryers (equipment); Energy utilization; Global warming; Heat pump systems; Hydrocarbons; Pumps; Refrigerants; Refrigeration; Experimental investigations; Global warming potential; Heat pump tumble dryer; Heat pumps; Heat transfer efficiency; Heat-pump systems; Natural refrigerants; Temperature glides; Tumble dryers; Zeotropic refrigerant mixtures; Domestic appliances

**Resumen.** Due to their high global warming potential (GWP), fluorinated refrigerants are being replaced in many heat pump and refrigeration systems. Especially in small systems such as heat pump tumble dryers (HPTD), the replacement of the globally used working fluid in this application, R134a, appears to be manageable. One established alternative is the use of hydrocarbon refrigerants. Within this research project, new zeotropic refrigerant blends of hydrocarbons are theoretically evaluated as retrofit substitutes for R134a in heat pump tumble dryers. The aim is to use the temperature glide inherent to zeotropic mixtures during phase change to increase the heat transfer efficiency and thus, the COP of the system. A mixture of R290 (propane) and RE170 (dimethyl ether) was selected and experimentally investigated in a commercially available HPTD. To assess the new mixture, parameters relevant to the cycle such as pressure, temperature, compressor power, and the dryer moisture extraction rate are compared to those values achieved using the refrigerant R134a. Retaining the heat exchanger and compressor from the R134a system, the system charge with the new mixture was 40 % lower, while the thermal capacity was equal to or higher than that of the R134a system. The increased temperature level supplied by the mixture reduced the drying time and the energy consumption of the HPTD. The investigation showed that the heat exchanger design needed to be adapted to the temperature glide properties of the mixture in order to realize meaningful heat transfer efficiency gains. © 2023 The Author(s)

**Propuesta.** SP4 · Bomba de calor de secado con mezcla zeotrópica, ensayo experimental

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## A07 · F2-6673

**Título.** Experimental Performance Comparison of High-Glide Hydrocarbon and Synthetic Refrigerant Mixtures in a High-Temperature Heat Pump

**Año.** 2024 · **Fuente.** Energies · **Tipo.** Article

**Palabras clave.** glide matching; high-temperature heat pumps; hydrocarbon refrigerants; refrigerant mixtures; Compressors; Drops; Heat pump systems; Heat sinks; Mass transfer; Pilot plants; Pressure drop; Propane; Pumps; Temperature; Compressor performance; Glide matching; Heat pumps; High temperature heat pump; Hydrocarbon refrigerants; Hydrocarbons mixtures; Matchings; Operating condition; Refrigerants mixtures; Temperature differences; Refrigerants; Compressors; Drops; Heat pump systems; Heat sinks; Mass transfer; Pilot plants; Pressure drop; Propane; Pumps; Temperature; Compressor performance; Glide matching; Heat pumps; High temperature heat pump; Hydrocarbon refrigerants; Hydrocarbons mixtures; Matchings; Operating condition; Refrigerants mixtures; Temperature differences; Refrigerants

**Resumen.** Several theoretical studies have predicted that refrigerant mixtures with glides of more than 20 K can yield COP improvements in heat pumps for operating conditions where the temperature difference between the heat source and heat sink is large, but experimental validations and quantifications are scarce. The application of high-glide mixtures (>20 K) in industrial heat pumps in the field is, therefore, still hampered by concerns about the behavior and handling of the mixtures. This study experimentally investigates hydrocarbon (HC) mixtures R-290/600 (propane/butane) and R-290/601 (propane/pentane) and compares them to previously tested mixtures of synthetic refrigerants. Comprehensive evaluations are presented regarding COP, compressor performance, pressure drop, heat transfer, and the possibility of inline composition determination. The mixtures were tested over a range of compositions at a source inlet temperature of 60 °C and a sink outlet temperature of 100 °C, with the heat sink and heat source temperature differences controlled to 35 K. R-290/601 at a mass composition of 70%/30% was found as the best mixture with a COP improvement of 19% over R-600 as the best pure fluid. The overall isentropic compressor efficiency was similar for HC and synthetic refrigerants, given equal suction and discharge pressures. Pressure drops in heat exchangers and connecting lines were equal for synthetic and HC mixtures at equal mass flow rates. This allows higher heating capacities of HC mixtures at a given pressure drop (mass flow rate) due to their wider vapor dome. A previously developed evaporator heat transfer correlation for synthetic refrigerant mixtures was applicable to the HC mixtures. A condenser heat transfer correlation previously fitted for synthetic refrigerants performed significantly worse for HC mixtures. Composition determination during operation and without sampling was possible with a deviation of at most 0.05 mass fraction using simple temperature and pressure measurements and REFPROP for thermodynamic property calculations. Overall, high-glide HC mixtures, just like mixtures of synthetic refrigerants, showed significant COP improvements for specific operating conditions despite a decreased heat transfer coefficient. Potential problems like composition shift or poor compressor performance were not encountered. As a next step, testing high-glide mixtures in pilot-plant installations is recommended. © 2024 by the authors.

**Propuesta.** SP4 · Bomba de calor con mezclas de alto deslizamiento, comparación experimental

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## A08 · F2-7187

**Título.** Experimental Study on Flow Boiling Heat Transfer of Zeotropic Mixture R290/R601a in a Mini-Channel

**Año.** 2025 · **Fuente.** Energies · **Tipo.** Article

**Palabras clave.** correlations; flow boiling heat transfer; mini-channel; R290/R601a; zeotropic mixture; Dynamic response; Electric heating; Low temperature operations; Model structures; Radiant heating; Reconstruction (structural); Structural dynamics; Structural health monitoring; Boiling heat-transfer coefficients; Correlation; Flow boiling heat transfer; Mass-fraction; Mini-channels; On flow; R290/r601a; Saturation pressure; Vapor quality; Zeotropic mixture; Refrigeration; Dynamic response; Electric heating; Low temperature operations; Model structures; Radiant heating; Reconstruction (structural); Structural dynamics; Structural health monitoring; Boiling heat-transfer coefficients; Correlation; Flow boiling heat transfer; Mass-fraction; Mini-channels; On flow; R290/r601a; Saturation pressure; Vapor quality; Zeotropic mixture; Refrigeration

**Resumen.** The flow boiling heat transfer characteristics of zeotropic mixture R290/R601a in a horizontal mini-channel with an inner diameter of 2 mm were experimentally studied. The experiments were conducted at saturation pressure from 1 to 1.5 MPa, mass flux from 100 to 500 kg/(m2·s), heat flux from 20 to 30 kW/m2, and vapor quality from 0 to 1. The effects of mass fraction, mass flux, saturation pressure, heat flux, and vapor quality on the flow boiling heat transfer coefficient in a mini-channel were analyzed. The experimental results show that the boiling heat transfer coefficient initially decreases and then increases with a decrease in the R290 mass fraction. The boiling heat transfer coefficient increases with the increase in mass flux and heat flux and decreases with the increase in saturation pressure. In addition, due to the dry-out phenomenon, the boiling heat transfer coefficient first increases and then decreases with the increase in vapor quality. The experimental data were compared and evaluated with existing correlations. Finally, a new prediction correlation for the boiling heat transfer coefficient is proposed, and the mean absolute relative deviation is 13.7%. This work provides key data for the development of green refrigeration technology, which is helpful in promoting the application of low-GWP natural refrigerants in new refrigeration systems. It also offers experimental guidance for the energy efficiency optimization of the ORC system and the structural design improvement of the compact heat exchanger. © 2025 by the authors.

**Propuesta.** SP3 · Ebullición en flujo de R290/R601a medida en minicanal, 2025 (posterior al corte de ebullición, 2020)

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## A09 · F2-7210

**Título.** Flow boiling heat transfer and pressure drop of R455A in mini-channels with semi-theoretical analysis of ternary mixture mass diffusion

**Año.** 2025 · **Fuente.** Applied Thermal Engineering · **Tipo.** Article

**Palabras clave.** Flow boiling; Heat transfer coefficient; Mass transfer; Mini-channel; Pressure drop; R455A; Commercial refrigeration; Correlation methods; Diffusion in liquids; Drops; Global warming; Heat flux; Refrigerants; Flow boiling; Flow boiling heat transfer; Heat transfer and pressure drop; Heat transfer co-efficients; Mass diffusion; Mass-transfer coefficient; Mini-channels; R455a; Ternary mixtures; Transfer pressure; Heat transfer coefficients; Pressure drop; Commercial refrigeration; Correlation methods; Diffusion in liquids; Drops; Global warming; Heat flux; Refrigerants; Flow boiling; Flow boiling heat transfer; Heat transfer and pressure drop; Heat transfer co-efficients; Mass diffusion; Mass-transfer coefficient; Mini-channels; R455a; Ternary mixtures; Transfer pressure; Heat transfer coefficients; Pressure drop

**Resumen.** The alternative refrigerant R455A, with a low global warming potential of 146, is a long-term replacement for use in commercial refrigeration and heat pump applications. Therefore, heat transfer coefficient and pressure drop data are essential for engineering applications. In this study, an experimental system was developed to measure the heat transfer coefficient and pressure drop of R455A flowing inside mini-channel tubes. Experiments were conducted across a range of mass fluxes, from 100 to 500 kg/m2·s, and heat fluxes, from 6 to 15 kW/m2, using different mini-channel and saturated temperatures. Data analysis was performed using the Pearson correlation coefficient, revealing that both the heat transfer coefficient and pressure drop increased with rising mass flux and vapor quality. In contrast, the influence of heat flux on both parameter was weak. By modifying existing correlations for pure fluids to incorporate mixture effects, the predictive accuracy for the heat transfer coefficient was improved. Furthermore, a semi-theoretical framework based on film theory was developed to analyze mass transfer during the flow evaporation of this ternary mixture. Each component in R455A primarily diffused in by its concentration gradient, and the mass transfer coefficient exhibited a strong analogy to the heat transfer coefficient. The mass transfer coefficient was then fitted to an empirical correlation, which is shown to be able to accurately match the experimental data. Additionally, it is demonstrated that incorporating the fitted mass transfer coefficient into the classical Thome & Shakir model can further enhanced the accuracy of the heat transfer coefficient prediction. © 2025 Elsevier Ltd

**Propuesta.** SP3 · Ebullición en flujo y caída de presión de R455A en minicanales, 2025

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## A10 · F2-7727

**Título.** Experimental study of condensation characteristics of the R487A zeotropic mixture in a 5 mm horizontal micro-fin tube

**Año.** 2026 · **Fuente.** Applied Thermal Engineering · **Tipo.** Article

**Palabras clave.** Condensation heat transfer; Micro-fin tube; R487A; Zeotropic mixtures; Air conditioning; Condensation; Condenser tubes; Drops; Fins (heat exchange); Heat flux; Heat transfer; Refrigerants; Temperature; Two phase flow; Condensation characteristics; Condensation heat transfer; Condensing temperature; Heat transfer co-efficients; Low pressure drop; Microfin tube; Mixture effects; R487a; Vapor quality; Zeotropic mixture; Pressure drop

**Resumen.** This study experimentally investigates the condensation characteristics of the recently designated zeotropic refrigerant R487A (R170/R1270 = 20/80 wt%) in a 5 mm micro-fin tube. Experiments were conducted at condensing temperatures of 35–45 °C, mass fluxes of 90–210 kg/m2·s, heat fluxes of 7.5–15 kW/m2, and mean vapor qualities of approximately 0.10–0.95. New condensation data are reported for R487A in a practical small-diameter enhanced tube, accompanied by refrigerant comparison and correlation assessment. The results show that both the heat transfer coefficient (HTC) and the frictional pressure drop increase with mass flux and mean vapor quality, with the pressure drop being more sensitive to these two parameters. Increasing the condensing temperature generally decreases both the HTC and the pressure drop, whereas the effect of heat flux is limited and condition-dependent within the tested range. Theoretical cycle analysis indicates that R487A has thermodynamic potential as a low-GWP alternative to R32, although its zeotropic-mixture effects may degrade condensation heat transfer. Compared with R1270, R487A shows a lower HTC but a substantially lower pressure drop. Compared with R490A, R487A generally provides a higher HTC with comparable or lower pressure drop. These results indicate that the condensation behavior of R487A is affected by thermophysical properties, zeotropic-mixture effects, and two-phase flow characteristics. The new data provide experimental support for the design and prediction of compact air-conditioning heat exchangers using low-GWP hydrocarbon mixtures. © 2026 Elsevier Ltd.

**Propuesta.** SP3 · Condensación de R487A medida en tubo microaletado, 2026 (posterior al corte de condensación, 2021)

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

# Parte B · Frontera (tomados de los pilotos de criterios)

Ya se usaron para ajustar los criterios, así que su resultado será optimista; se declara.

## B01 · F2-4540

**Título.** Reversible Heat Pump-Organic Rankine Cycle Systems for the Storage of Renewable Electricity

**Año.** 2018 · **Fuente.** ENERGIES · **Tipo.** Article

**Palabras clave.** Organic Rankine Cycle; heat pump; electricity storage; heat storage; efficiency; THERMAL-ENERGY STORAGE; PERFORMANCE ANALYSIS; ZEOTROPIC MIXTURES; SMALL-SCALE; ORC; POWER; CONFIGURATIONS; GERMANY; FLUID

**Resumen.** Storage of electricity from fluctuating renewable energy sources has become one of the predominant challenges in future energy systems. A novel system comprises the combination of a heat pump and an Organic Rankine Cycle (ORC) with a simple hot water storage tank. The heat pump upgrades low temperature heat with excess power. The upgraded heat can drive an Organic Rankine Process using the heat pump in reverse operation mode. This approach allows a comparably efficient storage of excess electricity. Waste heat sources usually do not qualify for electricity production even with ORC processes due to low temperatures. Upgrading the temperature of the waste heat by means of excess electricity makes the use of an ORC feasible in order to recover the electricity input. Thermodynamic cycle simulations with IPSEpro software outline that the process provides power-to-power efficiencies in a range of 50% for small-scale applications based on commercially available heat pump components. The isentropic efficiency of compressors/expanders plays a crucial role on the system performance. Applications of the proposed cycle in the megawatt range with more efficient turbines and dynamic compressors will therefore increase the power-to-power efficiency to above 70%.

**Piloto.** Q08 · **Propuesta.** SP1 · Almacenamiento con bomba de calor y ORC reversible; el resumen no nombra el fluido, así que sigue a la pregunta 4 y se incluye

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## B02 · F2-3965

**Título.** Analysis of a high temperature heat pump using BY-5 as refrigerant

**Año.** 2017 · **Fuente.** Applied Thermal Engineering · **Tipo.** Article

**Palabras clave.** High-temperature heat pump; High-temperature refrigerant; Performance evaluation; System model; Pumps; Refrigerants; Azeotropic mixture; Condensing pressure; Experimental investigations; High temperature; High temperature heat pump; Performance evaluation; Simulated results; System modeling; Heat pump systems

**Resumen.** This paper proposed a new binary near-azeotropic mixture named BY-5 as the refrigerant of the high-temperature heat pump. An experimental investigation of a heat pump using BY-5 was carried out at high temperature level of 70–80 °C on evaporation unit and 110–130 °C on condensing unit. The results demonstrated the feasibility and reliability of BY-5 as a new high-temperature refrigerant. In addition, this study presented a new system model to evaluate the performance of the high-temperature heat pump. A comparison of experimental and simulated results was made to validate the presented model. Considering condensing pressure and COP, the simulated results indicated that the high-temperature heat pump system using BY-5 can product heat at the temperature of 135 °C with good performance. © 2017 Elsevier Ltd

**Piloto.** P05 · **Propuesta.** SP4 · Bomba de calor de alta temperatura con BY-5, nombre comercial no identificable; datos medidos; regla de duda

`[ ]` confirmo · `[x]` corrijo → respuesta: E2 · razón: Al ser una mezcla casi azeotrópica se va a comportar como un fluido puro

---

## B03 · F2-4110

**Título.** Investigation of organic Rankine cycles with zeotropic mixtures as a working fluid: Advantages and issues

**Año.** 2017 · **Fuente.** RENEWABLE & SUSTAINABLE ENERGY REVIEWS · **Tipo.** Review

**Palabras clave.** Organic Rankine cycle; Zeotropic mixture; Power plants; Thermal efficiency; Exergy; BOILING HEAT-TRANSFER; LOW-GRADE HEAT; FILLED MINI TUBES; PERFORMANCE ANALYSIS; PRESSURE-DROP; PARAMETRIC OPTIMIZATION; ALTERNATIVE REFRIGERANTS; PREDICTIVE METHODS; PURE REFRIGERANTS; BACKONE FAMILY; Energy management; Exergy; Fluids; Fossil fuels; Mixtures; Proven reserves; Rankine cycle; Refrigerants; Renewable energy resources; Comprehensive energy; Conceptual phase; Low grade heat; New energy sources; Organic rankine cycle; Organics; Renewable energy source; Thermal-efficiency; Working fluid; Zeotropic mixture; Global warming

**Resumen.** Global warming has been a major concern, and the amount of CO2 released to the atmosphere keeps increasing due to overuse of the earth's fossil fuel reserves. Overpopulation and lack of comprehensive energy management add to the problem. New and renewable energy sources are still expensive or in the conceptual phase. The organic Rankine cycle (ORC) seems to be a viable option to address these issues by reusing waste and low-grade heat that would otherwise be released into the environment. Many ORC power plants are already in commercial use. Since the introduction of the basic ORC (BORC), there have been many revolutionary ideas to optimize the performance of power generators, but they have not been experimentally tested extensively. This study focuses on zeotropic refrigerant mixtures made of two or three refrigerants instead of a single working fluid. The main advantages of this system are increased exergy efficiency and decreased irreversibility in the evaporator and condenser, where the isothermal phase change of pure refrigerant would not match the temperature profile of the heat source and heat sink. Published experimental studies on this topic are extremely rare. This study discusses almost all the articles on this subject, the proposed mixtures, and the conclusions.

**Piloto.** Q01 · **Propuesta.** E1 · Revisión de ORC con mezclas zeotrópicas; no trata transferencia de calor de mezclas como tema ni el cruce con almacenamiento

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## B04 · F2-1925

**Título.** Experimental study of hydrocarbon mixtures to replace HFC-134a in a domestic refrigerator

**Año.** 2005 · **Fuente.** Energy Conversion and Management · **Tipo.** Article

**Palabras clave.** Alternative refrigerant; Butane; Domestic refrigerator; HFC-134a; Hydrocarbon mixture; Isobutane; Propane; Butane; Energy utilization; Fluorocarbons; Mixtures; Propane; Refrigerators; Temperature distribution; Thermal effects; Alternative refrigerant; Domestic refrigerators; HFC-134a; Hydrocarbon mixtures; Isobutane; Hydrocarbons

**Resumen.** This work presents an experimental study on the application of hydrocarbon mixtures to replace HFC-134a in a domestic refrigerator. The hydrocarbons investigated are propane (R290), butane (R600) and isobutane (R600a). A refrigerator designed to work with HFC-134a with a gross capacity of 239 l is used in the experiment. The consumed energy, compressor power and refrigerant temperature and pressure at the inlet and outlet of the compressor are recorded and analysed as well as the distributions of temperature at various positions in the refrigerator. The refrigerant mixtures used are divided into three groups: the mixture of three hydrocarbons, the mixture of two hydrocarbons and the mixture of two hydrocarbons and HFC-134a. The experiments are conducted with the refrigerants under the same no load condition at a surrounding temperature of 25 °C. The results show that propane/butane 60%/40% is the most appropriate alternative refrigerant to HFC-134a. © 2004 Elsevier Ltd. All rights reserved.

**Piloto.** Q07 · **Propuesta.** E6 · Mezclas de hidrocarburos en un refrigerador doméstico; refrigeración sin función de calefacción

`[x]` confirmo · `[ ]` corrijo → respuesta: ______ · razón: ______

---

## B05 · F2-5355

**Título.** Condensation heat and mass transfer characteristics of low GWP zeotropic refrigerant mixture R1234yf/R32 inside a horizontal smooth tube: An experimental study and non-equilibrium film model development

**Año.** 2021 · **Fuente.** International Journal of Thermal Sciences · **Tipo.** Article

**Palabras clave.** Condensation heat transfer; Mass transfer resistance; Non-equilibrium film model; R1234yf/R32; Zeotropic refrigerant mixtures; Deterioration; Heat resistance; Heat transfer; Mass transfer; Mixtures; Refrigerants; Thermodynamic properties; Condensation heat transfer; Film modeling; Heat-transfer characteristics; Mass transfer resistances; Mass-fraction; Non equilibrium; Non-equilibrium film model; R1234yf; R1234yf/r32; Zeotropic refrigerant mixtures; Condensation

**Resumen.** Condensation heat and mass transfer characteristics of low GWP zeotropic refrigerant mixtures R1234yf/R32 (mass fractions of 0.52:0.48 and 0.77:0.23, respectively) inside a horizontal smooth tube (inner diameter 4 mm) were studied experimentally. Moreover, a non-equilibrium film heat and mass transfer model was also developed by considering the mass transfer resistance on the vapor and the liquid side. Effects of mass flux, vapor quality, thermophysical properties and mass fraction on the heat transfer coefficients (HTCs) were analyzed. The heat transfer characteristics, especially the heat transfer deterioration caused by the mass transfer difference of the zeotropic refrigerant mixture, were evaluated. The experiment data show the HTCs of R1234yf/R32 (0.48:0.52) are lower than that of R1234yf at the inlet nearby of the condenser, then that becomes higher gradually than R1234yf due to mass transfer resistance decreasing. The non-equilibrium film model shows good agreement with the experimental results with the mean deviation in HTC of 22.9% at a mass fraction of 0.77:0.23 and 17.8% at a mass fraction of 0.48:0.52. Furthermore, the heat transfer degradation coefficient, interface temperature, diffusion flux of R32 and mass transfer Nusselt number were also reasonably determined with the non-equilibrium film model. © 2021 Elsevier Masson SAS

**Piloto.** P09 · **Propuesta.** E7 · Condensación de R1234yf/R32 medida, publicada en 2021; no es posterior al corte de condensación (2021)

`[ ]` confirmo · `[x]` corrijo → respuesta: SP3 · razón: Considero que al estar sobre el borde del año escogido debería incluirse, además el resumen parce indicar que tiene varias cosas en común

---

# Parte C · Muestra aleatoria del resultado de búsqueda

30 registros sorteados con semilla 20261223 del corpus que se cribará en título y resumen (4000 registros, sin controles ni las fichas de A y B).

## C01 · F2-6685

**Título.** Experimental study on dynamic characteristics of organic Rankine cycle coupled vapor compression refrigeration system with a zeotropic mixture

**Año.** 2024 · **Fuente.** Energy · **Tipo.** Article

**Palabras clave.** Dynamic response; Organic Rankine cycle; Vapor compression refrigeration; Zeotropic mixture; Cooling water; Mass transfer; Refrigeration; Temperature; Waste heat; Combined system; Cooling Capacity; Cooling water temperature; Dynamics characteristic; Organic rankine cycle; Organics; Response characteristic; Vapor compression refrigeration system; Vapour compression refrigerations; Zeotropic mixture; compression; cooling water; coupling; dynamic response; experimental apparatus; experimental study; water temperature; Rankine cycle

**Resumen.** The organic Rankine cycle coupled vapor compression refrigeration system is an attractive refrigeration technology that converts low-grade thermal energy into cooling capacity to improve waste heat utilization efficiency. Due to the inevitable change in ambient temperature and cooling demand, the dynamic characteristics of the combined system are worth studying. In this paper, a small experimental apparatus with a common condenser is designed and developed. The dynamic characteristic experiments under different disturbances are carried out to understand the response characteristics of operating parameters and the variation of system performance. The results show that the maximum response time of the system under different disturbances ranges from 493 s to 694 s. The impact of throttle opening on the response characteristics of refrigeration subsystem parameters is significantly higher than that of the organic Rankine cycle. The mass flow rate of organic Rankine cycle has the fastest response to pump frequency, while the compressor inlet temperature changes rapidly with the cooling water temperature. Under a step cooling water temperature, it is important to control the compressor inlet temperature to avoid liquid droplets in its inlet. In addition, the mass flow rate of organic Rankine cycle should be controlled reasonably to achieve the maximum coefficient of system performance. The cooling capacity of the system is mainly affected by the cooling water temperature and the throttle valve opening. During the experiment, the maximum cooling capacity and performance coefficient of the system are 3.75 kW and 0.275, respectively. This work can provide guidance for the design of the control strategy of the combined system. © 2024 Elsevier Ltd

`[x]` la elijo → código: E6 · razón: Ciclo de refrigeración sin almacenamiento

---

## C02 · F2-6129

**Título.** Effects of residual nonlinearities on the modulational instability of three-component Bose-Einstein condensates

**Año.** 2023 · **Fuente.** Physica Scripta · **Tipo.** Article

**Palabras clave.** higher order residual nonlinearity; linear stability approach; modulational instability; spinor Bose-Einstein condensates; three component Gross-Pitaevskii equations; Bose-Einstein condensation; Control nonlinearities; Statistical mechanics; Bose-Einstein condensates; Gross-Pitaevskii equation; High order residual nonlinearity; High-order; Higher-order; Linear Stability; Linear stability approach; Modulational instability; Spinor bose-einstein condensate; Spinors; Three component gross-pitaevskii equation; Three-component; Stability

**Resumen.** We study the modulation instability in a three-component Bose-Einstein condensate and the impact of higher-order interactions brought on by shape-dependent confinement. Using the modified Gross-Pitaevskii equation that accounts for the higher-order residual nonlinearity and the linear stability method, we analyze the dispersion relations and the gain spectrum for instability. In particular, we investigate the role of higher-order interactions over the MI in miscible and immiscible condensates. The observed MI spectrum shows a new regime for soliton generation in a ternary mixture of Bose-Einstein condensates. Our results show that the residual nonlinearity can effectively control the MI gain profile in both miscible and immiscible condensates. This allows one manipulate the MI in a ternary mixture of Bose-Einstein condensates to control the dynamics. © 2023 IOP Publishing Ltd.

`[x]` la elijo → código: E2 · razón: No es de mezclas zeotrópicas

---

## C03 · F2-5933

**Título.** Rating and performance of plate fin heat exchanger used for cryogenic separation of CO2

**Año.** 2022 · **Fuente.** International Journal of Energy Research · **Tipo.** Article

**Palabras clave.** gas mixture; heat transfer coefficient; pressure drop; viscosity; Carbon dioxide; Cryogenics; Drops; Energy conservation; Fins (heat exchange); Gas mixtures; Capture demands; Cryogenic separation; Cryogenic system; Energy  savings; Energy-savings; Environmental benefits; Gases mixture; Heat transfer co-efficients; Performance; Plate-fin heat exchanger; Pressure drop

**Resumen.** Carbon capture by cryogenic treatment is one of the emerging methods in curbing carbon dioxide (CO2) emissions, because it not only offers energy-saving, but also environmental benefits due to the absence of chemicals as used by other methods. However, the cryogenic system used for CO2 capture demands a high-effectiveness heat exchanger. In this case, a plate-fin heat exchanger (PFHE) is used. In this study, PFHE is analyzed for decreasing the temperature of CO2 and N2 mixture with cold N2 gas. The study consists of three parts that are (i) a comparative study of Aspen EDR with heat exchanger parameter evaluation correlations such as Joshi & Webb, Manglik & Bergles, and Maiti & Sarangi, and (ii) validation of Aspen EDR software with experimental results which is available from open literature. Hence, validation of heat exchanger design is indirectly done with experimental results. (iii) Besides this, the research is aimed at studying the influence of the gas mixture inlet temperature, the concentration of CO2, pressure drop, and the mass flow rate on PFHE's effectiveness. The study results are analyzed and presented in this research article. © 2022 John Wiley & Sons Ltd.

`[x]` la elijo → código: E2 · razón: No es mezcla zeotrópica

---

## C04 · F2-6670

**Título.** Experimental investigation on system performance of an instant heat pump water heater with combined condenser

**Año.** 2024 · **Fuente.** CASE STUDIES IN THERMAL ENGINEERING · **Tipo.** Article

**Palabras clave.** Heat pump water heater; Combined condenser; Integrated condenser; System performance; Non-azeotropic mixture; SIMULATION; EXCHANGER

**Resumen.** To solve the problem of poor heat transfer effect in the subcooled region of integrated condenser, a combined condenser for instant heat pump water heater (IHPWH) was proposed and designed based on the condenser design model, aiming at obtaining an optimal design method of condenser. The off-design performances of heat pump water heater (HPWH) with a combined condenser (HPWHCC) and HPWH with an integrated condenser (HPWHIC) were investigated and compared based on the Mopt IHPWH test unit, aiming at verifying the feasibility of using a combined condenser replacement of an integrated condenser in the IHPWH. The results show that the heat transfer area of combined condenser is only 83.33 % of that of integrated condenser. Compared with the HPWHIC, the HPWHCC achieves basically equivalent COP and heating capacities and slightly higher discharge temperatures under variable heat sink outlet temperature (HSOT) condition and variable heat sink inlet temperature (HSIT) condition. Therefore, the combined condenser has the obvious potential to replace the integrated condenser in the IHPWH. The HSOT has a remarkable influence on the COP of HPWHIC and HPWHCC but a small influence on their heat capacities, while the HSIT has a small influence on their COP and heat capacities.

`[x]` la elijo → código: E2 · razón: Fluidos puros

---

## C05 · F2-1391

**Título.** Phytoplankton community structure and stocks in the East Antarctic marginal ice zone (BROKE survey, January-March 1996) determined by CHEMTAX analysis of HPLC pigment signatures

**Año.** 2000 · **Fuente.** Deep-Sea Research Part II: Topical Studies in Oceanography · **Tipo.** Article

**Palabras clave.** analytical procedures and techniques; Antarctic Ocean; chlorophyll a; community structure; computer program; cyanobacterium; diatom; dinoflagellate; geographic distribution; Parmales; phytoplankton community; water sampling; Antarctica; biomass; community structure; marginal ice zone; phytoplankton; polar region; analytical procedures and techniques; Antarctic Ocean; chlorophyll a; community structure; computer program; cyanobacterium; diatom; dinoflagellate; geographic distribution; Parmales; phytoplankton community; water sampling; Antarctica; biomass; community structure; marginal ice zone; phytoplankton; polar region

**Resumen.** The distribution and abundance of phytoplankton communities off east Antarctica were surveyed using CHEMTAX analysis of HPLC pigment profiles, supplemented by microscopy. Eight north-south transects were surveyed between 80°E and 150°E, from approximately 63°S to the sea-ice, during Jan.-Mar. 1996. Spatial resolution of 1-16 km along the shelf break allowed fine-scale resolution of features associated with the ice edge and the Antarctic Slope Front. The maximum concentration of chlorophyll a (Chl a) was 3.4 μg l-1, although most transects had maxima ≤ 1.0 μg l-1. Five 'low chlorophyll' transects had average integrated abundances of chl a < 38 mg m-2, while three 'high chlorophyll' transects had average abundances > 52 mg m-2. CHEMTAX software was used to estimate the contribution of the different algal classes to total chl a. Eight algal categories were operationally defined by their pigment content: Diatoms, Dinoflagellates, Cryptophytes, Prasinophytes, Chlorophytes, Cyanobacteria, and two categories of haptophytes: Hapto3s (typified by coccolithophorids) and Hapto4s (including Phaeocystis antarctica plus Parmales and other chrysophytes). Regions with melting pack ice typically had an algal bloom that was variable in composition and usually fairly uniform above a deep pycnocline. Significant quantities of detrital matter sank from beneath the melting ice. At each ice edge, there was a local minimum in surface Chl a concentration associated with krill and, in one case, salps. Most algal categories had concentration minima there, but Cryptophytes and often Dinoflagellates and Cyanobacteria had local maxima, perhaps due to selective grazing. North of the ice edge, strong subsurface Chl a maxima were the norm, with concentrations on average 170% of surface values (495% max.) Chlorophyll concentrations were lower in the eastern half of the survey area than the west, although the composition of communities was similar. The composition, concentration and vertical distribution of algal stocks appeared related to the degree of thermal stratification of the mixed layer. Stratified waters had the highest concentrations of Chl a and were associated with high concentrations of Diatoms, whereas well-mixed regions were associated with Hapto4s. Maximum concentrations of most algal groups were principally found on the seasonal pycnocline. However, in stations with well-mixed surface waters, a community dominated by Prasinophytes and Hapto4s was consistently found in the T(min) layer whereas other algal groups were found on the pycnocline. Subduction of communities from the T(min) layer was apparent at the Antarctic Slope Front. Significant local grazing effects were noted, and it is likely that regional differences in dominant zooplankton may be related to differences in algal stocks. (C) 2000 Elsevier Science Ltd.

`[x]` la elijo → código: E2 · razón: totalmente fuera del tema

---

## C06 · F2-6162

**Título.** EXPERIMENTAL AND NUMERICAL INVESTIGATION OF DRIVING POTENTIAL OF BIOMASS-PELLET HOT AIR GENERATOR FOR COUPLING WITH ABSORPTION HEAT PUMP

**Año.** 2023 · **Fuente.** Thermal Science · **Tipo.** Article

**Palabras clave.** ammonia absorption heat pump; biomass; CFD; hot air generator; pellet; Ammonia; Computational fluid dynamics; Efficiency; Heat pump systems; Pelletizing; Temperature; Water absorption; Absorption heat pumps; Ammonia absorption; Ammonia absorption heat pump; Biomass pellets; Desorbers; Experimental investigations; Hot air generators; Numerical and experimental study; Numerical investigations; Pellet; Biomass

**Resumen.** This paper presents a numerical and experimental study of a heating system that consists of hot air generator driven by biomass pellet burner to drive the NH3-water absorption heat pump made by Robur. The aim of this work is to fully test the system of hot air generator for thermal potential, by developing a thermal field, while driving the absorption heat pump of medium capacities for residential purposes, and to make model of predicting the efficiencies of heating comparing to conveyed heat in desorber of absorption heat pump. Numerical simulations of the hot air generator were performed in the commercial software ANSYS FLUENT and CFX. The experimental part was carried out in the laboratory of the Faculty of Mechanical Engineering in Niš, where the temperature and velocity measurements were obtained and compared to numerical results. Results were obtained for mass air-flow through the hot air generator and desorber of 0.17 and 0.2552 kg/s, pellet burner power of 15 kW, 18 kW, 21 kW, 24 kW, 27 kW, and 30 kW, with air inlet temperature in desorber of around 89-140 °C. The heating efficiency of the absorption heat pump goes from 1.01 to 1.37. The heat loss over the surfaces of hot air generator goes from 0.6-0.9 kW depending on ambient air and surface temperatures. The system has the potential to be applied in low temperature heating and the spare heat from combustion products and residual hot air can be used for different purposes. © 2023 Society of Thermal Engineers of Serbia

`[x]` la elijo → código: E2 · razón: No es de mezclas zeotrópicas

---

## C07 · F2-6975

**Título.** A Generalized non-equilibrium film theory heat transfer model for annular flow condensation of binary zeotropic mixtures

**Año.** 2025 · **Fuente.** Proceedings of ASME 2025 Heat Transfer Summer Conference, HT 2025 · **Tipo.** Conference paper

**Palabras clave.** Condensing; Heat and mass transfer; Modelling; Two phase flow and heat transfer; Binary mixtures; Condensation; Heat flux; Heat resistance; Heat transfer; Iterative methods; Mass transfer; Regulatory compliance; Temperature; Thermal modeling; Two phase flow; Annular flows; Condensing; Film theory; Flow and heat transfer; Heat and mass transfer; Modeling; Non equilibrium; Two phase flow and heat transfer; Two phases flow; Zeotropic mixture; Copyrights

**Resumen.** Zeotropic mixtures are widely used alternatives to pure fluids due to their favorable thermodynamic properties, environmental benefits, and regulatory compliance. However, their complex condensation behavior driven by concentration gradients and mass transfer resistance presents challenges for accurate heat transfer characterization. To address this, we developed a heat transfer model for annular flow condensation of binary zeotropic mixtures in horizontal tubes, based on non-equilibrium film theory. The model accounts for axial and radial concentration gradients in the vapor phase and uses iterative corrections for interface temperature and heat flux across the vapor phase, mixture, and condensate layer. The model s performance was validated against an extensive experimental database of 14 binary mixtures from 8 sources, with 92% of predictions falling within ± 30% of experimental data. By evaluating eight annular flow correlations for the condensate side, the model demonstrated adaptability across diverse conditions and provides recommendations for selecting specific correlations for particular binary pairs to enhance accuracy. Additionally, it tracks evolving composition gradients and temperature profiles, offering valuable thermal insights. This versatile model is a critical tool for optimizing condensation heat transfer in zeotropic mixtures, supporting the efficient design and operation of advanced heat transfer systems.  Copyright © 2025 by ASME.

`[ ]` la elijo → código: ______ · razón: ______

---

## C08 · F2-7238

**Título.** High-temperature CO2 capture by doped Li4SiO4 sorbents: Scaling up adsorption and regeneration in a fixed bed reactor

**Año.** 2025 · **Fuente.** Journal of Environmental Chemical Engineering · **Tipo.** Article

**Palabras clave.** Adsorption; CO<sub>2</sub> capture; Fixed bed; High temperature; Lithium orthosilicate; Solid sorbent; Carbon capture; Carbon capture and storage; Carbon sequestration; Gas adsorption; Kyoto Protocol; Packed beds; Pelletizing; Reactor refueling; Adsorption capacities; Breakthrough time; CO 2 concentration; CO2 capture; Fixed bed; Fixed bed reactor; Fixed-bed reactors; Highest temperature; Lithium orthosilicate; Solid sorbents; Carbon capture and utilization

**Resumen.** The urgent need to reduce CO2 emissions has prompted increased interest in carbon capture technologies, particularly for applications in energy-intensive industries using fossil fuels. This study explores the performance of potassium carbonate (K2CO3)-doped lithium orthosilicate (Li4SiO4) sorbents for high-temperature CO2 capture in a fixed bed reactor to simulate a real adsorption process. Li4SiO4 sorbents were produced through a solid-state synthesis, and different amounts of K2CO3 were added as alkali promoter. Cylindrical pellets were fabricated via mechanical compression and tested for CO2 capture in a lab-scale packed bed system at low CO2 concentration. The effect of the adsorption temperature, the gas flow velocity, and the CO2 concentration on the pellets adsorption and regeneration capacities was investigated. The breakthrough profiles evidenced that pellets containing 30 wt% of K2CO3 achieved the highest CO2 adsorption capacity of 205.5 mg/g sorbent and a breakthrough time of approximately 80 min at 515 °C with 4 vol% CO2 concentration thanks to the formation of a molten carbonate mixture that greatly enhanced CO2 diffusivity. Long-term stability tests in the fixed bed reactor demonstrated that the pellets maintained a CO2 removal efficiency above 96 % for over 20 consecutive adsorption/desorption cycles. Additionally, a recycling method was developed, restoring macro-porosity in spent cycled pellets, which led to improved adsorption capacity (244.8 mg CO2/g sorbent) and breakthrough time (up to 120 min). These findings highlight the feasibility of using K2CO3-doped Li4SiO4 pellets in fixed bed applications for high-temperature CO2 capture, indicating their potential for scalable implementation in industrial settings. © 2025 Elsevier Ltd

`[x]` la elijo → código: E2 · razón: totalmente fuera del tema

---

## C09 · F2-1980

**Título.** Solar water splitting to generate hydrogen fuel - A photothermal electrochemical analysis

**Año.** 2005 · **Fuente.** International Journal of Hydrogen Energy · **Tipo.** Article

**Palabras clave.** Hydrogen fuel; Solar energy; Solar hydrogen; Water electrolysis; Water splitting; Charge transfer; Electrochemistry; Electrolysis; Fuel cells; Gas fuels; Heat radiation; Partial pressure; Photosensitizers; Sodium compounds; Solar energy; Thermal effects; Thermodynamics; Hydrogen fuel; Solar hydrogen; Water electrolysis; Water splitting; Hydrogen

**Resumen.** Theory1From a similar paper reprinted with permission from S. Licht, J. Phys. Chem., B 107 (2003) 4253. Copyright 2003 American Chemical Society. and experiment2From a similar paper reprinted with permission from S. Licht, Halperin, L. Kalina, M. Halperin, N. Chem. Commun. 2003, 3006 - Reproduced by permission of The Royal Society of Chemistry. are derived for highly efficient photothermal electrochemical solar water splitting to provide clean, renewable sources of hydrogen fuel. The theory derives semiconductor band-gap-restricted, thermal enhanced, solar water splitting efficiencies, combining photodriven charge transfer, with excess sub-band-gap insolation to lower the water potential. Fundamental water thermodynamics and solar photosensitizer constraints determine solar to hydrogen fuel conversion efficiencies in the 50% range over a wide range of insolation, temperature, pressure and photosensitizer band-gap conditions. Experimentally, a novel physical chemical process within molten NaOH is demonstrated, in which an external single, small band-gap photosentizer, such as Si, can drive the energetics of water cleavage. This is accomplished by tuning (decreasing) the water splitting electrochemical potential, EH2O, rather than tuning the photosensitizer band gap; this diminished potential is due to (i) thermodynamic temperature induced decrease of EH2O with increasing temperature, and (ii) partial recombination of the cleavage products. © 2004 International Association for Hydrogen Energy. Published by Elsevier Ltd. All rights reserved.

`[x]` la elijo → código: E2 · razón: fuera del tema totalmente

---

## C10 · F2-1961

**Título.** Measurement and modelling of urea solubility in supercritical CO 2 and CO2 + ethanol mixtures

**Año.** 2005 · **Fuente.** Fluid Phase Equilibria · **Tipo.** Article

**Palabras clave.** Complex formation; Ethanol; Supercritical CO<sub>2</sub>; Urea solubility; supercritical carbon dioxide; Carbon monoxide; Computer simulation; Ethanol; Solubility; Stoichiometry; Supercritical fluids; Thermal effects; Complex formation; Supercritical CO2; Temperature ranges; Urea solubility; Urea

**Resumen.** The solubility of urea in supercritical CO2 and CO2 + ethanol was measured over the pressure and temperature ranges 100-300 bar and 313-373 K, respectively, and ethanol concentrations of 0-25 mass% (urea free basis). The solubility in CO2 was measured by a once-through packed bed gravimetric method at a laboratory and pilot scale. The solubility in CO2 + ethanol was measured using two different methods: antisolvent precipitation and a gravimetric packed bed method. The solubility of urea in pure CO2 is very low, ranging from 1.1 × 10-6 mol fraction at 100 bar, 333 K to 3.1 × 10-5 at 300 bar, 353 K. The solubility increases exponentially with a linear increase in ethanol content. The highest solubility measured was ∼1 × 10-2 mol fraction at 333 K, 150 bar and 26% ethanol. At high ethanol contents, the solubility was almost independent of pressure at a fixed temperature. The solubility was correlated by the Peng-Robinson equation of state with standard mixing rules for the repulsive and attractive parameters; and mixing rules that incorporated the formation of a complex between urea and ethanol. The solubility of urea in ethanol, and ethanol in CO2 was also modelled to obtain interaction parameters for the model. It was not possible to find pairs of interaction parameters that modelled both the solubility in pure CO2, and CO 2 + ethanol using the standard Peng-Robinson mixing rules. However, the solubility of urea in pure CO2, and CO2 + ethanol, was well modelled using the Peng-Robinson EOS that incorporated complex formation between urea and ethanol. Assuming an ethanol/urea complex stoichiometry of 2:1 gave a good fit between model predictions and experimental results. © 2005 Elsevier B.V. All rights reserved.

`[x]` la elijo → código: E2 · razón: Totalmente fuera del tema

---

## C11 · F2-2249

**Título.** Wickability and transient cooling capacity of binary mixtures

**Año.** 2007 · **Fuente.** 2007 Proceedings of the ASME/JSME Thermal Engineering Summer Heat Transfer Conference - HT 2007 · **Tipo.** Conference paper

**Palabras clave.** Cooling; Heat flux; Phase change materials; Porous materials; Vaporization; Cooling capacity; Non-metallic porous media; Wick-based coldplate; Working fluid; Binary mixtures

**Resumen.** Previously, aerospace and military, high heat-flux, electronics have been cooled with phase-change-modules composed of a metal-matrix saturated with a solid phase-change-material. This method requires the heat to be transferred from the source location, through the metal matrix, to the available phase-change-material. Empirical evaluations indicate that wick-based coldplates including non-metallic porous media, saturated with fluid may be much more effective. This wick-based method allows the capillary action of the wick to passively transport liquid from liquid-rich areas to the point of need; a much more efficient process. The optimization of a wick-based coldplate involves a careful balance between the wickability of the working fluid and its heat of vaporization (i.e. cooling capacity). The wickability and transient cooling capacity of both ethanol-water and methanol-water mixtures were empirically evaluated for the full mass fraction range. Testing procedures and results will be described in detail. Copyright © 2007 by ASME.

`[ ]` la elijo → código: ______ · razón: ______

---

## C12 · F2-3054

**Título.** A study of the end effect area of a rotating packed bed

**Año.** 2013 · **Fuente.** Beijing Huagong Daxue Xuebao (Ziran Kexueban)/Journal of Beijing University of Chemical Technology (Natural Science Edition) · **Tipo.** Article

**Palabras clave.** CO<sub>2</sub> absorption; End effect area; Momentum equation; Rotating packed bed; Visualization

**Resumen.** Based on the assumption that a liquid jet has momentum conservation when flowing through the end effect area of a rotating packed bed, the Navier-Stokes equation was established and simplified in order to calculate the length of the end effect area for different liquid jet velocities and rotor speeds. The calculations showed that the length of the end effect area was directly proportional to the liquid jet velocity and inversely proportional to the rotor speed. Ink marks experiments were carried out for different packing thicknesses in order to observe the capture of the liquid. Comparison of the experimental length of the end effect area with the calculation results showed a maximum deviation of 10%. A gas mixture of CO2 (10%)+N2 (90%) and an aqueous solution of NaOH were employed in the experiments. Plots of rate of decarburization as a function of packing layer number were obtained. The experimental results showed that the rate of decarburization gradually reached a constant value once the thickness of the packing was larger than the length of the end effect area.

`[x]` la elijo → código: E2 · razón: fuera del tema totalmente

---

## C13 · F2-8102

**Título.** Modulation of structure and sodium-storage performance in bamboo-derived hard carbon: Targeted leaching versus molten salt-mediated pre-carbonization

**Año.** 2027 · **Fuente.** Carbon · **Tipo.** Article

**Palabras clave.** Bamboo; Hard carbon; Molten salt-mediated pre-carbonization; Sodium-ion battery; Targeted leaching; Carbonization; Cellulose; Chlorine Compounds; Leaching; Lithium Compounds; Carbon; Carbonization; Cellulose; Chlorine compounds; Leaching; Lithium compounds; Pore size; Potassium compounds; Sodium hydroxide; Sodium-ion batteries; Structural optimization; Zinc chloride; Carbon yield; Closed pore; Hard carbon; Molten salt; Molten salt-mediated pre-carbonization; Pre-carbonization; Precursor composition; Sodium ion batteries; Targeted leaching; ZnCl 2; Bamboo

**Resumen.** Two-step carbonization is widely employed to prepare biomass-derived hard carbon, but it suffers from low carbon yield (∼20%) and limited precursor composition. Here, two complementary strategies are developed to modulate bamboo-derived hard carbon: targeted leaching for precursor composition regulation, and molten salt-mediated pre-carbonization for structural optimization. The results demonstrate that NaOH leaching produces B-HC-NaOH with the highest closed pore volume (0.0389 cm3·g−1), revealing that increased cellulose crystallinity, lignin enrichment, and hemicellulose removal collectively favor closed pore formation. Among three molten salt systems (LiCl/KCl, ZnCl2/KCl, and ZnCl2), ZnCl2-mediated pre-carbonization affords the highest carbon yield (36.72%), abundant defects, enlarged interlayer spacing (d002 = 0.3895 nm), and a high specific surface area (1294.34 m2·g−1). The resulting B-HC-ZnCl2 achieves a reversible capacity of 285.26 mAh·g−1, exceeding that of untreated B-HC-raw (220.49 mAh·g−1). Furthermore, using LiCl/KCl as a model, HCl washing after pre-carbonization outperforms water washing, delivering a significantly higher reversible capacity (266.83 vs. 146.81 mAh·g−1) owing to the removal of residual Li+/K+ species that block sodium-storage sites. This work provides new insights into precursor regulation and carbon evolution for advanced biomass-derived hard carbon anodes. © 2026 Elsevier Ltd.

`[ ]` la elijo → código: ______ · razón: ______

---

## C14 · F2-6146

**Título.** Evaluation of flow boiling heat transfer in horizontal circular trapezoidal-shaped microfin tube

**Año.** 2023 · **Fuente.** Heat and Mass Transfer/Waerme- und Stoffuebertragung · **Tipo.** Article

**Palabras clave.** Evaporation; Fins (heat exchange); Heat transfer coefficients; Quality control; Tubes (components); Change analysis; Evaporation heat transfer; Experimental investigations; Flow boiling heat transfer; Micro fins; Microfin tube; Phase Change; Saturation temperature; Test sections; Vapor quality; Heat flux

**Resumen.** Experimental investigations were conducted to analyze the evaporation heat transfer of R407c inside a horizontal microfin (trapezoidal-shaped) Cu-tube. The experiments were performed in equipment specifically designed and fabricated for phase change analysis, with a test section consisting of a 1m long Cu-tube with an outer diameter of 9.52 mm and a recirculating water heating system. The following test parameters were used: a heat flux of 5-85 kW.m-2, mass flux of 20-350 kg.m-2.s-1, vapor quality range of 0.03-0.667, and saturation temperature of 283.15-313.15 K. The novel aspect of this study is the newly designed microfin tube with helix and apex angles of 22° and 48°, fin height of 0.22 mm, and a total of 60 fins. Following experimental analysis, flow boiling heat transfer coefficients rise with mass flux, vapor quality, lower saturation temperature, hydraulic diameter, and heat flux. The experimental outcomes were also compared with established correlations. The error range for the experimental data was found to be within ± 25 % , which shows that the data are accurate to a high level of 95%. Besides that, correlations of evaporation heat transfer through a 9.52 mm horizontal round microfin tube were established by using the interpolation technique in LINGO software to anticipate the internal evaporator heat transfer coefficient as a consequence of saturation temperature. At saturation temperatures of 283.15 K and 293.15 K, the new correlation can predict most of the previous experimental results within ± 20 % the error margin. © 2023, The Author(s), under exclusive licence to Springer-Verlag GmbH Germany, part of Springer Nature.

`[ ]` la elijo → código: ______ · razón: ______

---

## C15 · F2-6605

**Título.** Enhanced Evaporation of Ternary Mixtures in Porous Medium with Microcolumn Configuration

**Año.** 2024 · **Fuente.** Frontiers in Heat and Mass Transfer · **Tipo.** Article

**Palabras clave.** evaporation; evaporative cooling; numerical simulation; porous medium; Ternary mixtures; Evaporative cooling systems; Heat conduction; Evaporation rate; Evaporative cooling; High surface area; Local overheating; Micro-columns; Porous medium; Pure substances; Species transport models; Ternary mixtures; Volume of fluid model; Pore size

**Resumen.** The high surface area of porous media enhances its efficacy for evaporative cooling, however, the evaporation of pure substances often encounters issues including local overheating and unstable heat transfer. To address these challenges, a volume of fluid (VOF) model integrated with a species transport model was developed to predict the evaporation processes of ternary mixtures (water, glycerol, and 1,2-propylene glycol) in porous ceramics in this study. It reveals that the synergistic effects of thermal conduction and convective heat transfer significantly influence the mixtures evaporation, causing the fluctuations in evaporation rates. The obtained result shows a significant increase in water evaporation rates with decreasing the microcolumn size. At a pore size of 30 μm and aporosity of 30%, an optimal balance between capillary forces and flow resistance yields a peakwater release rate of 96.0%. Furthermore, decreasing the glycerol content from 70% to 60% enhances water release by 10.6%. The findings in this work propose the approaches to optimize evaporative cooling technologies by controlling the evaporation of mixtures in porous media. © 2024 The Authors.

`[ ]` la elijo → código: ______ · razón: ______

---

## C16 · F2-4273

**Título.** A new simple and efficient flash algorithm for T-v specifications

**Año.** 2018 · **Fuente.** Fluid Phase Equilibria · **Tipo.** Article

**Palabras clave.** Equations of state; Flash calculation; Gas condensate; Volume specification; Equations of state; Equations of state of gases; Equations of state of liquids; Fluid mechanics; Fluids; Liquids; Mixtures; Natural gas; Oil tanks; Petroleum reservoir engineering; Petroleum reservoirs; Specifications; Tanks (containers); Effect of temperature; Engineering calculation; Helmholtz energy; Hydrocarbon mixture; Liquid-liquid separation; Multicomponent mixture; Robust algorithm; Successive substitutions; Gas condensates

**Resumen.** Flash calculations have innumerable applications. Fast and robust algorithms for the (T-P) variant have spread since the early 80's, when Michelsen proposed an efficient successive-substitution algorithm for this specification, the most common and important one in practice. Specification of volume instead of pressure, along with temperature (T-v), for a fluid of known composition, can also be very important in many applications, including storage tanks, fluid mechanics and flow where phase equilibrium is important such as in oil reservoir. Some recommendations on how to solve indirectly this problem can be found in the literature, as well as a few studies proposing different formulations and sophisticated methods for minimizing the Helmholtz energy. Nevertheless, there has not been so far an efficient algorithm developed specifically for the T-v specification, that could be considered equivalent to the “Michelsen T-P flash”. In this work, we propose a new algorithm for T-v flash calculations, which is based on results from adapting the classic successive substitution method for a T-P flash, with equivalent simplicity, and therefore making it very attractive for engineering calculations, especially when speed may be important. Complementary aspects like initialization of variables and application to liquid-liquid separation are also discussed. Based on the new developed algorithm and the use of equations of state, the isochoric behaviors of different multicomponent mixtures are analyzed, including a natural gas, a synthetic gas condensate, and a CO2-hydrocarbon mixture, considering both vapor-liquid and liquid-liquid separations. The effect of temperature on storage tanks is illustrated based on isochores, and it is also shown how these calculations can help in the search of convenient conditions for separating the condensable fraction from a natural gas. © 2018

`[ ]` la elijo → código: ______ · razón: ______

---

## C17 · F2-5956

**Título.** Study on condensation flow and heat transfer characteristics of multicomponent mixture in dimple tube

**Año.** 2022 · **Fuente.** Case Studies in Thermal Engineering · **Tipo.** Article

**Palabras clave.** Condensation; Dimple tube; Enhanced heat transfer; Hydrocarbon mixtures; Binary mixtures; Drops; Friction; Heat transfer coefficients; Methane; Pressure drop; Tubes (components); Void fraction; Condensation flow; Dimple tube; Enhanced heat transfer; Flow and heat transfer; Friction pressure drop; Heat transfer co-efficients; Heat-transfer characteristics; Hydrocarbons mixtures; Performance factors; Ternary mixtures; Condensation

**Resumen.** The flow and heat transfer characteristics of methane/propane and methane/ethane/propane have been numerically investigated in the dimple tube. The effect of mass flux, saturation pressure and composition ratio on the characteristics of flow, heat transfer and void fraction are examined. The results indicate that the heat transfer coefficient, friction pressure drop increase with the increase of mass flux and decrease with the pressure drop increased. The heat transfer coefficient of a binary mixture is higher than that of ternary mixture under the same condition. The friction pressure drop of the ternary mixture is greater than that of the binary mixture at high vapor quality. In addition, the influence of geometric parameters is discussed. Higher dimple depth and lower pitch will result in higher heat transfer efficiency. The dimple tube with r = 0.75 mm, p = 5.08 mm, e = 4.33 mm have the best heat transfer performance, and the surface performance factor PFS and the performance factor enhancement PFE are 1.041-1.304 and 0.885, respectively. Besides, the simulation result of void fraction, heat transfer coefficient and friction pressure drop are compared with some general models. Finally, an improved pressure drop model for the enhanced tube is proposed.  © 2022 The Authors.

`[ ]` la elijo → código: ______ · razón: ______

---

## C18 · F2-0633

**Título.** Development of a simulation model for predicting dynamic behaviour of heat pump with nonazeotropic refrigerant mixtures

**Año.** 1992 · **Fuente.** International Journal of Energy Research · **Tipo.** Article

**Palabras clave.** Heat pumps; Nonazeotropic mixtures; Numerical simulation; Refrigerants - Flow; Refrigerants - Thermodynamic Properties; Structural Analysis - Dynamic Response; Nonazeotropic Mixtures; Heat Pump Systems

**Resumen.** A lumped parameter model has been developed to predict the dynamic behaviour of heat pumps with nonazeotropic refrigerant mixtures. The mathematical formulation of this model is based on mass, momentum, and energy balances. Several constitutive relationships are adopted in this model to describe the different phenomena encountered in heat pump operation. In addition, the proposed model includes the consequent effect of different refrigerant flow regimes and slip between two phases. Numerical results indicate that the present model predicts fairly the heat pump dynamic response and that it compares well with experimental data. Copyright © 1992 John Wiley & Sons, Ltd.

`[ ]` la elijo → código: ______ · razón: ______

---

## C19 · F2-6869

**Título.** Recovery of waste heat from proton exchange membrane fuel cells – A review

**Año.** 2024 · **Fuente.** International Journal of Hydrogen Energy · **Tipo.** Article

**Palabras clave.** Metal hydride; Organic rankine cycle; Portable applications; Proton exchange membrane fuel cells (PEMFC); Transportation; Waste heat recovery; Energy utilization; Environmental management; Hydrides; Metal recovery; Molecular biology; Proton exchange membrane fuel cells (PEMFC); Rankine cycle; Thermodynamic properties; Waste heat; Energy; Metal-hydrides; Novel applications; Organic rankine cycle; Organics; Portable applications; Proton exchange membrane fuel cell; Proton-exchange membranes fuel cells; Transport sectors; Waste-heat recovery; Waste heat utilization

**Resumen.** This work discusses the novel application of proton exchange membrane fuel cells (PEMFC) in the transport sector as well as portable applications. This kind of fuel cell produces a considerable quantity of heat while in operation. This quantity of heat is about 45–60% of entire energy composition of the hydrogen that is introduced into the cell. A correctly built cooling system must be used to efficiently eliminate produced heat from the stack to extend the stack's life and preserve its efficiency throughout its entire lifespan. Using appropriate thermal management techniques coupled with exploiting possibilities for fuel cell heat recovery may significantly improve size, cost, etc., while also reducing its total energy consumption. It is possible to collect and utilise the heat produced by PEMFC in other applications. A thorough analysis of heat recovery possibilities in this type of fuel cells is presented in this investigation. Similarly, the study further touched on the need for experimental studies into waste heat recovery from proton exchange membrane fuel cells as most of the recent work being championed are modelling based and does not really present a real life scenario of the system investigated. The need for investigations into the environmental performance of the waste heat recovery unit coupled to the proton exchange fuel cell system is also another important research direction that must be considered in future studies. Finally most of the studies on waste heat recovery from fuel cells have largely employed the use of organic Rankine cycle but other types of thermodynamic cycles like Kalina cycle is however recommended for further investigations due to their range of operation hence making them suitable for low and high temperature proton exchange membrane fuel cells. © 2022 Hydrogen Energy Publications LLC

`[ ]` la elijo → código: ______ · razón: ______

---

## C20 · F2-8091

**Título.** Gliding arc discharge-enhanced atomization, vaporization, and pyrolysis of aviation fuel spray using 3D gas–liquid coupling model

**Año.** 2027 · **Fuente.** Chinese Journal of Aeronautics · **Tipo.** Article

**Palabras clave.** Atomization characteristics; Combustion enhancement; Gliding arc discharge; Three-dimensional phenomenological model; Two-phase flow; Atomization; Electric arcs; Flow of gases; Gases; Ignition; Liquid fuels; Particle size analysis; Residence time distribution; Spray pyrolysis; Aero-engine; Atomization characteristics; Aviation fuel; Combustion enhancement; Fuel sprays; Gas liquids; Gliding arc; Phenomenological models; Three-dimensional phenomenological model; Two phases flow; Particle size; Two phase flow

**Resumen.** Aeroengines often exhibit poor ignition performance under extreme conditions. Gliding Arc Discharge (GAD) improves propane–air mixture ignition, but its impact on liquid fuel combustion remains unclear. In this study, we propose a three-dimensional phenomenological model coupling a rotating gliding arc with gas–liquid two-phase flow to investigate how GAD influences atomization, evaporation, and pyrolysis of an aviation kerosene surrogate (n-decane). Numerical results show that GAD significantly improves atomization, increasing the spray cone angle by 214%, reducing the Sauter mean diameter by 37%, and enhancing the particle size distribution uniformity by 14.8%. The discharge also induces a recirculation zone, with an 83.5% increase in axial length and tenfold radial expansion, leading to a 220% increase in gas-phase diffusion angle and improved fuel–air mixing. Additionally, pyrolysis product distribution can be regulated by adjusting the carrier gas flow rate; at 250 SLM (Standard Liter per Minute), ethylene (C2H4) selectivity rises to 63.59%, whereas acetylene (C2H2) selectivity decreases to 6.91%. This study is the first to reveal the synergistic mechanism of “thermochemical activation–momentum coupling” and propose an active method for controlling pyrolysis pathways via the residence time. The findings provide new insights for optimizing combustion in aeroengines, broadening ignition limits, enhancing stability, and reducing emissions. © 2026 The Author(s)

`[ ]` la elijo → código: ______ · razón: ______

---

## C21 · F2-4987

**Título.** About some automated processes in the production of dairy products

**Año.** 2020 · **Fuente.** IOP Conference Series: Materials Science and Engineering · **Tipo.** Conference paper

**Palabras clave.** (sin palabras clave)

**Resumen.** When processing milk and producing dairy products, the key factor is the control of the quality indicators of milk and manufactured products using automatic control systems of SAK with the use of microprocessors and microcontrollers. When milk is taken, automated plants allow you to determine the composition and quality of milk, including the content of somatic cells, mass fat content and protein fraction. The milk storage tanks are equipped by the local automatic systems. The technological processes of milk normalization are associated with the adjustment of its parameters. The functional diagram of automatization of the milk normalization process in the flow involves the use of a microprocessor controller. The composition of the automated production area of drinking milk includes information sensors on the status of process parameters, digital instruments for monitoring process parameters. The process of producing liquid starter cultures and bacterial concentrates involves the possibility of changing the productivity of the cultivator. Automatization does not include the supply of milk to the process equipment, the transfer of equipment from one technological operation to another and many others. Further automatization of technological processes in dairy production should be based on the extensive use of robotics and flexible robotic lines. © 2020 IOP Publishing Ltd. All rights reserved.

`[ ]` la elijo → código: ______ · razón: ______

---

## C22 · F2-0976

**Título.** Impact of uncertainties on estimations of heat pump cycle performance

**Año.** 1996 · **Fuente.** International Journal of Refrigeration · **Tipo.** Article

**Palabras clave.** Cycle performance estimations; Equation of state comparisons; Heat pump; Non-azeotropic mixtures; Sensitivity analysis; Azeotropes; Equations of state; Heat transfer; Performance; Pressure effects; Sensitivity analysis; Heat pump cycle performance; Nonazeotropic mixtures; Performance estimation; Heat pump systems; Azeotropes; Equations of state; Heat transfer; Performance; Pressure effects; Sensitivity analysis; Heat pump cycle performance; Nonazeotropic mixtures; Performance estimation; Heat pump systems

**Resumen.** Sensitivity analysis is used to show how uncertainties in basic factors, such as heat transfer, pressure drop, compressor efficiency, and thermophysical properties, influence the result of heat pump cycle performance estimations. By comparing the results of this analysis with uncertainty levels of estimations and experimental determinations, it is established to what extent improvements in accuracy are needed. The investigation was carried out for several different applications and, as working fluids, both pure substances and non-azeotropic mixtures were examined. It was found that evaporation heat transfer and compressor efficiency are two areas where improvements are needed. It is also shown that estimates using very accurate, substance-specific, equations of state differ from those using more general types by up to 1% for COP and 2% for capacity.

`[ ]` la elijo → código: ______ · razón: ______

---

## C23 · F2-6583

**Título.** Effect of evaporating temperature on vapor quality and void fraction of R454B in horizontal evaporator

**Año.** 2024 · **Fuente.** AIP Conference Proceedings · **Tipo.** Conference paper

**Palabras clave.** (sin palabras clave)

**Resumen.** Void fraction of refrigerant affects the performance of a refrigeration system in terms of heat transfer and pressure drop. This paper discusses the behavior of vapor quality and void fraction of refrigerant R454B in a h orizontal evaporator. These parameters were investigated along the evaporator pipe from the inlet end to the outlet end at different evaporating temperature from -9°C to 6°C. As the refrigerant travels in the evaporator pipe, the vapor quality increases linearly due to the evaporation of refrigerant. At the evaporator inlet, the vapor quality and void fraction decreases with the increase of evaporating temperature. A linear correlation between vapor quality and evaporating temperature is found in this study. A decrease of vapor fraction by 0.0048 is found for each 1 °C increase of evaporating temperature. Instead of linear, the correlation between the void fraction at the evaporator inlet and evaporating temperature can be best approximated by a second order polynomial. In this study, variation of evaporating temperature from 6 °C to -9°C results in the range of void fraction at the evaporator inlet of 0.921 to 0.966.  © 2024 Author(s).

`[ ]` la elijo → código: ______ · razón: ______

---

## C24 · F2-4557

**Título.** The effect of membrane pores wettability on CO2 removal from CO2/CH4 gaseous mixture using NaOH, MEA and TEA liquid absorbents in hollow fiber membrane contactor

**Año.** 2018 · **Fuente.** CHINESE JOURNAL OF CHEMICAL ENGINEERING · **Tipo.** Article

**Palabras clave.** CO2 removal; Membrane wettability; Numerical simulation; CO2/CH4 gaseous mixture; NaOH; MEA and TEA liquid absorbents; ENERGY STORAGE-SYSTEM; FINITE-ELEMENT-METHOD; PHASE-CHANGE MATERIAL; CARBON-DIOXIDE; NATURAL-GAS; CHEMICAL ABSORPTION; DISCHARGING PROCESS; AQUEOUS-SOLUTIONS; CFD SIMULATION; MASS-TRANSFER; Absorption; Carbon dioxide; Computer simulation; Efficiency; Ethanolamines; Liquids; Mass transfer; Mixtures; Numerical models; Sodium hydroxide; Tea; Triethanolamine; Wetting; CO2 removal; Gaseous mixture; MEA and TEA liquid absorbents; Membrane wettability; NaOH; Gas permeable membranes

**Resumen.** The present paper renders amodeling and a 2D numerical simulation for the removal of CO2 from CO2/CH4 gaseous stream utilizing sodium hydroxide (NaOH), monoethanolamine (MEA) and triethanolamine (TEA) liquid absorbents inside the hollow fiber membrane contactor. Counter-current arrangement of absorbing agents and CO2/CH4 gaseous mixture flows are implemented in the modeling and numerical simulation. Non-wetting and partial wetting modes of operation are considered where in the partial wetting mode, CO2/CH4 gaseous mixture and liquid absorbents fill the membrane pores. The deteriorated removal of CO2 in the partial wetting mode of operation is mainly due to the mass transfer resistance imposed by the liquid in the pores of membrane. The validation of numerical simulation is done based on the comparison of simulation results of CO2 removal using NaOH and experimental data under non-wetting mode of operation. The comparison illustrates a desirable agreement with an average deviation of less than 5%. According to the results, MEA provides higher efficiency for CO2 removal in comparison with the other liquid absorbents. The order for CO2 removal performance is MEA > NaOH > TEA. The influence of non-wetting and partial wetting modes of operation on CO2 removal are evaluated in this article as one of the novelties. Besides, the percentage of CO2 sequestration as a function of gas velocity for various percentages of membrane pores wetting ranging from 0 (non-wetting mode of operation) to 100% (complete wetting mode of operation) is studied in this research paper, which can be proposed as the other novelty. The results indicate that increase in some operational parameters such as module length, membrane porosity and absorbents concentration encourage the removal percentage of CO2 from CO2/CH4 gaseous mixture while increasing in membrane tortuosity, gas velocity and initial CO2 concentration has unfavorable influence on the separation efficiency of CO2. (C) 2018 The Chemical Industry and Engineering Society of China, and Chemical Industry Press. All rights reserved.

`[ ]` la elijo → código: ______ · razón: ______

---

## C25 · F2-5934

**Título.** Recent Advances in Packed-Bed Gasification of Lignocellulosic Biomass

**Año.** 2022 · **Fuente.** Energy, Environment, and Sustainability · **Tipo.** Book chapter

**Palabras clave.** ;

**Resumen.** In this chapter fundamental results from recent studies on packed-bed gasification of ligno-cellulosic biomass are presented. Theory based analysis tools developed to enable interpretation of the experimental results for a wide range of oxidizer combinations (mixtures of O2 –CO2 –steam–N2 ) and different types of biomass (pelletized agro-residues, wood chips, coconut shells etc.) are also included. In spite of being a well developed configuration for gasification reactors, several fundamental results on packed-bed biomass gasification had remained unknown till the completion of the recent studies described in this chapter. One such finding is the role of volatiles stoichiometry on the flame propagation rate, CO2 and net-steam conversion, syngas and char yield and levels of higher hydrocarbons (aka tars) in the syngas. That the transition from gasification to char oxidation regime roughly coincides with the volatiles stoichiometry point is a result of significant practical importance. Other fundamental results of significance include (1) the invariance of H2 yield (around 40 g/kg of biomass) over a wide range of volatiles equivalence ratio (2.5–1.2) under oxy-steam gasification operation, (2) identification of stagnation point flame extinction/transition as the mechanism of transition from gasification to char oxidation regime and (3) elucidation of the role of ratio of ignition to de-volatilization times on the stability of flame propagation. The implications of these results for existing practical systems and possible new technologies for value addition to ligno-cellulosic biomass are outlined. © 2022, The Author(s), under exclusive license to Springer Nature Singapore Pte Ltd.

`[ ]` la elijo → código: ______ · razón: ______

---

## C26 · F2-0842

**Título.** Thermal and structural analysis of the heat receiver for the solar dynamic ground test demonstrator

**Año.** 1994 · **Fuente.** ASME-JSES-JSME International Solar Energy Conference · **Tipo.** Conference paper

**Palabras clave.** Equipment testing; Orbiting solar power plants; Performance; Structural analysis; Thermoanalysis; Cold start requirements; Heat receiver; Phase change materials; Solar dynamic ground test demonstrator; Thermal storage; Solar equipment

**Resumen.** A solar dynamic ground test demonstrator space power system is being developed. The system comprises a complete Brayton engine-a heat receiver, concentrator, radiator, recuperator, heat rejection gas cooler, and turboalternator compressor. All of these components will be operated inside a vacuum tank. the engine is powered by simulated sunlight from an external bank of lights. Successful completion of the testing will indicate the readiness of solar dynamic power for space applications. This paper discusses the thermal and structural analysis of the heat receiver component. The receiver comprises a cylindrical cavity, the walls of which are lined with a series of tubes running the length of the cavity. The engine working fluid, a mixture of xenon and helium, is heated by the simulated sunlight in these tubes. The receiver incorporates integral thermal storage, using a eutectic mixture of lithium fluoride and calcium difluoride as the thermal storage solid-to-liquid phase change material. The phase change material is contained in a series of individual that all components comfortably meet the life and cold start requirements, while maintaining the necessary overall performance.

`[ ]` la elijo → código: ______ · razón: ______

---

## C27 · F2-1530

**Título.** Biogenic sulfide production in continuous systems: Containment strategies targeting microbial metabolism

**Año.** 2002 · **Fuente.** Canadian International Petroleum Conference 2002, CIPC 2002 · **Tipo.** Conference paper

**Palabras clave.** Bacteria; Biological water treatment; Gasoline; Metabolism; Oil fields; Packed beds; Redox reactions; Sulfur compounds; Continuous system; Microbial communities; Microbial metabolism; Packed-bed bioreactors; Redox potentials; Retention time; Saskatchewan , Canada; Sulfate reducing bacteria; Nitrates

**Resumen.** Nitrate- and nitrite-mediated containment of souring was studied in continuous up-flow packed-bed bioreactors. Produced water of the Coleville oil field in Saskatchewan, Canada, was used as an inoculum for establishing biofilms of sulfate-reducing bacteria (SRB). With a medium containing 12 mM sulfate and 25 mM Na-lactate (10-11 mM produced sulfide), 17.5 mM nitrate or 20 mM nitrite were required for complete removal of sulfide at a retention time of 24 h. During nitrate or nitrite addition environmental redox potential increased gradually from -700 mV to -400 mV, with final values still being in the optimum range for SRB activity Prior to addition of nitrate or nitrite microbial communities in the liquid phase were dominated by SRB. Addition of nitrate or nitrite shifted the composition of community to heterotrophic and nitrate-reducing (NRB) bacteria. © 2018 Canadian Institute of Mining Metallurgy and Petroleum. All rights reserved.

`[ ]` la elijo → código: ______ · razón: ______

---

## C28 · F2-7500

**Título.** A catalytic packed bed plasma reactor for the removal of carbon dioxide and carbon monoxide from flue gases

**Año.** 2026 · **Fuente.** Journal of Environmental Chemical Engineering · **Tipo.** Article

**Palabras clave.** CCUS; CO; CO<sub>2</sub>; Mineralization; NTP; Activated carbon; Atmospheric movements; Atmospheric pressure; Carbon monoxide; Cobalt; Flow of gases; Flues; Morphology; Packed beds; Plasma applications; Pollution control; Praseodymium compounds; Surface morphology; CCUS; CO; Continuous-flow; External heating; Flow condition; Mineralisation; NTP; Packed-bed plasma reactors; Packing materials; Performance; Carbon dioxide; Flue gases; Mineralogy

**Resumen.** A novel packed-bed plasma reactor (PBPR) was developed and evaluated for the removal of CO2 and CO from a 20% CO2/N2 mixture and a model flue gas under continuous-flow conditions at atmospheric pressure and without external heating. The performance of the PBPR was evaluated as a function of reactor configuration, dielectric type, packing material, input power, feed gas flow rate, and gas composition. Although activated carbon alone did not enhance CO₂ removal, loading it with Ca(OH)₂ substantially improved the performance, achieving a maximum CO₂ removal of 24.5% with an energy yield of 122 g kWh⁻¹ . Furthermore, non-thermal plasma enabled simultaneous removal of CO and CO2 from a controlled CO-rich model flue gas containing 12% CO2, 10% CO, and 8% O2 in N2. CO removal reached approximately 26%, while total gas-phase carbon removal reached approximately 8%, despite the net formation of CO₂ through CO oxidation. The formation of crystalline CaCO₃, accompanied by changes in the surface morphology and elemental composition of the packing materials, indicated the occurrence of CO₂ mineralization. Furthermore, CO2 removal remained stable over the tested period of several hours under the investigated CO2/N2 conditions. These findings highlight the potential of the PBPR coupled with alkaline-loaded activated carbon for simultaneous CO₂ removal and CO detoxification, as well as for overcoming key limitations associated with conventional carbon mineralization technologies. © 2026 Elsevier Ltd.

`[ ]` la elijo → código: ______ · razón: ______

---

## C29 · F2-5858

**Título.** LIFE CYCLE ASSESSMENT OF INNOVATIVE CONCENTRATED SOLAR POWER PLANTS USING SUPERCRITICAL CARBON DIOXIDE MIXTURES

**Año.** 2022 · **Fuente.** PROCEEDINGS OF ASME TURBO EXPO 2022: TURBOMACHINERY TECHNICAL CONFERENCE AND EXPOSITION, GT2022, VOL 9 · **Tipo.** Proceedings Paper

**Palabras clave.** THERMAL-ENERGY STORAGE; DESIGN; COST

**Resumen.** The SCARABEUS project, funded by the European Commission, is currently investigating the potential gains brought about by the utilization of carbon dioxide mixtures in supercritical power cycles of Concentrated Solar Power plants, in lieu of the common Rankine cycles based on steam turbines or even pure carbon dioxide cycles. The analysis has already confirmed that it is possible to attain thermal efficiencies higher than 51% when ambient temperatures exceed 40 degrees C, which is unheard of when conventional technology or standard CO2 technology is used. Additionally, this extraordinary performance is achieved with simpler cycle layouts, therefore with lower capital costs. The additives considered include organic and inorganic compounds which are added to the raw carbon dioxide in a variable proportion, depending on the composition of the additive and on ambient temperature. Regardless, it is important to assess whether or not there is an additional environmental advantage in terms of carbon dioxide and other potential hazards brought about by the new chemicals in the system. This is presented in this paper where the results obtained so far by the consortium for the carbon footprint from a Life Cycle perspective are discussed. Along with the assumptions and methodology, the results are compared for three reference plants: state-of-the-art CSP plant based on steam turbines, innovative CSP plant using pure supercritical CO2 technology, and the SCARABEUS concept using supercritical CO2 mixtures. The results are promising as they suggest that it is possible to reduce the carbon footprint of a 110 MWe CSP plant to be significantly less than 27kgCO(2)/MWh from the fifth assessment report of the Intergovernmental Panel on Climate Change (IPCC AR5).

`[ ]` la elijo → código: ______ · razón: ______

---

## C30 · F2-7972

**Título.** Simultaneous methanol recovery and CO2 capture in a single rotating packed bed (RPB) reactor

**Año.** 2026 · **Fuente.** Scientific Reports · **Tipo.** Article

**Palabras clave.** Carbon capture; Intensified process; Methanol recovery; Rotating packed bed; VOLATILE ORGANIC-COMPOUNDS; CARBON-DIOXIDE; ALKANOLAMINE SOLUTIONS; VOCS ABSORPTION; GAS; REMOVAL; LIQUID; FLOW; PERFORMANCE; ADSORPTION

**Resumen.** Waste gas streams from methanol production contain recoverable methanol together with a significant amount of CO2. Conventional treatment relies on large multi-stage packed columns. In this study, a process-intensified strategy is experimentally demonstrated for simultaneous methanol recovery and CO2 capture within a single rotating packed bed (RPB) reactor under various operating conditions (gas flow rate, solvent flow rate, and rotational speed). A lab-scale RPB was operated using a synthetic waste gas mixture (air, CO2, and methanol) and 30 wt% aqueous monoethanolamine as the solvent. At a representative operating condition (gas flow rate of 30 L/min, solvent flow rate of 0.3 L/min, and rotational speed of 600 rpm), the RPB achieved approximately 80% CO2 absorption and 93% methanol recovery. To benchmark performance, equivalent separation configurations using conventional fixed packed columns were evaluated through simulation. Accordingly, the RPB provides a volumetric intensification factor of at least 15.2 relative to the conventional configurations. These results demonstrate that a single RPB can simultaneously recover methanol and capture CO2 with a substantially reduced equipment footprint, offering a compact and high-throughput alternative for waste stream valorization. © The Author(s) 2026.

`[ ]` la elijo → código: ______ · razón: ______

---
