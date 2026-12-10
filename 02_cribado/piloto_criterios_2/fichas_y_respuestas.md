# Piloto de criterios 2 · fichas y respuestas

Diez estudios de la colección inicial, distintos de los del primer piloto, sorteados por estratos (semilla 20261210) y en orden aleatorio.
Use solo la ficha. No abra los PDF. No abra `respuestas_claude_NO_ABRIR.csv` ni `clave_piloto.csv` hasta terminar.

**Cómo marcar.** En cada ficha, escriba una `x` dentro de los corchetes de su respuesta, así: `[x]`. Responda solo hasta la pregunta que decide; deje en blanco las siguientes.

## Cómo decidir (léalo una vez; se repite abreviado en cada ficha)

Responda las preguntas **en orden** y **deténgase en la primera que decide**.

| # | Pregunta | Si la respuesta es… | Resultado |
|---|---|---|---|
| 1 | ¿Es una **revisión** de literatura? | Sí, y trata transferencia de calor o caída de presión de mezclas | **Incluir · SP3** |
|   |   | Sí, pero trata otro tema | **Excluir · E1** |
|   |   | No | pase a la 2 |
| 2 | ¿Es un estudio primario de **transferencia de calor** o caída de presión de mezclas zeotrópicas (mediciones o modelo de coeficiente)? | Sí, publicado **desde 2021** | **Incluir · SP3** |
|   |   | Sí, publicado **hasta 2020** | **Excluir · E4** |
|   |   | No | pase a la 3 |
| 3 | ¿Al menos un caso usa una **mezcla zeotrópica** como fluido de trabajo? | No (solo fluidos puros o azeotrópicos) | **Excluir · E2** |
|   |   | Sí, o el resumen no dice el fluido | pase a la 4 |
| 4 | ¿Hay **almacenamiento térmico** conectado al ciclo? | Sí | **Incluir · SP1** |
|   |   | No | pase a la 5 |
| 5 | ¿Es una **bomba de calor u ORC con datos medidos** en banco o instalación? | Sí | **Incluir · SP4** |
|   |   | No (simulado, teórico, u otro equipo) | **Excluir · E4** |

**Año de corte.** En este piloto se usa un año provisional: entran los estudios de transferencia de calor publicados desde 2021. El año definitivo se fija en la fase 3.

**Cómo reconocer el fluido.**
- Un compuesto solo (buteno, n-pentano, R1233zd(E), R245fa) es **puro**.
- Dos o más con barra o fracciones (R245fa/R123, 0,7/0,3) forman una **mezcla**.
- Serie R4xx (R407C, R454C) = mezcla zeotrópica. Serie R5xx = azeotrópica.
- Nombre comercial no identificable (BY-5, HG-1) o resumen sin fluido = **siga a la pregunta 4** (regla de duda).

**Regla de duda.** Si no puede decidir con seguridad, incluya y marque "tuve duda".


---

## Q01

**Título.** Investigation of organic Rankine cycles with zeotropic mixtures as a working fluid: Advantages and issues

**Año.** 2017 · **Fuente.** Renewable and Sustainable Energy Reviews

**Palabras clave.** Organic Rankine cycle; Zeotropic mixture; Power plants; Thermal eﬃciency; Exergy

**Resumen.** Global warming has been a major concern, and the amount of CO2 released to the atmosphere keeps increasing due to overuse of the earth's fossil fuel reserves. Overpopulation and lack of comprehensive energy management add to the problem. New and renewable energy sources are still expensive or in the conceptual phase. The organic Rankine cycle (ORC) seems to be a viable option to address these issues by reusing waste and low-grade heat that would otherwise be released into the environment. Many ORC power plants are already in commercial use. Since the introduction of the basic ORC (BORC), there have been many revolutionary ideas to optimize the performance of power generators, but they have not been experimentally tested extensively. This study focuses on zeotropic refrigerant mixtures made of two or three refrigerants instead of a single working fluid. The main advantages of this system are increased exergy eﬃciency and decreased irreversibility in the evaporator and condenser, where the isothermal phase change of pure refrigerant would not match the temperature profile of the heat source and heat sink. Published experimental studies on this topic are extremely rare. This study discusses almost all the articles on this subject, the proposed mixtures, and the conclusions.

### Respuestas Q01

1. ¿Revisión? `[]` no → 2 · `[]` sí, de transferencia de calor → **SP3** · `[x]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[x]` no → 3 · `[ ]` sí, desde 2021 → **SP3** · `[ ]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[x]` sí → 4 · `[ ]` el resumen no lo dice → 4 · `[ ]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[ ]` sí → **SP1** · `[x]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[ ]` sí → **SP4** · `[x]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[ ]` no · `[x]` sí
- **Comentario:** 
No dice formalmente que es una revisión pero sí dice que discute todos los artículos en el tema, eso me genera duda

---

## Q02

**Título.** Exergy efficiency potential of dual-phase expansion trilateral and partial evaporation ORC with zeotropic mixtures

**Año.** 2023 · **Fuente.** Energy

**Palabras clave.** ORC; Exergy efficiency; Dual-phase expansion; Partial evaporation; Trilateral; Flash; TFC; Zeotropic; Zeotropic mixture; Optimization

**Resumen.** The exergy efficiency improvement potential of dual-phase expansion (trilateral and partial evaporation) Organic Rankine Cycles (ORC) with zeotropic mixtures of R1233zd(E), R1234ze(E) and R1234yf as well as isobutane and propane for waste heat temperatures from 80 ◦ C to 200 ◦ C is investigated. For each fluid pair, standard ORCs are compared to trilateral and partial evaporation cycles (T-ORC and P-ORC) of mixtures (T-Z and PE-Z) and pure fluids. For isobutane-propane and R1233zd(E)-R1234ze(E), PE-Z and T-Z cycles result in the highest exergy efficiency for most temperatures. For R1233zd(E)-R1234yf, PE-Z and T-Z cycles are superior below 140 ◦ C. For R1234ze(E)-R1234yf, PE-ORCs and standard ORCs with R1234ze(E) are most efficient at temperatures below and above 140 ◦ C, respectively. PE-Z cycles of R1233zd(E)-R1234ze(E) exhibit the highest efficiency at all temperatures except for 100 ◦ C, at which T-Z cycles are superior. Generally, PE-Z cycles have slightly higher exergy efficiency compared to PE-ORCs with pure fluids of high critical temperature. Given the technical challenges of zeotropic cycles, the latter could be more appealing. For expansion isentropic efficiencies around 60%, dual-phase expansion cycles remain competitive against saturated vapor zeotropic (S-Z) and saturated ORCs at lower temperatures. However, isentropic efficiencies above 50% are necessary for them to be competitive against S-Z cycles.

### Respuestas Q02

1. ¿Revisión? `[x]` no → 2 · `[ ]` sí, de transferencia de calor → **SP3** · `[ ]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[x]` no → 3 · `[ ]` sí, desde 2021 → **SP3** · `[ ]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[x]` sí → 4 · `[ ]` el resumen no lo dice → 4 · `[ ]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[ ]` sí → **SP1** · `[x]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[ ]` sí → **SP4** · `[x]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[x]` no · `[ ]` sí
- **Comentario:** 


---

## Q03

**Título.** Thermodynamic analysis and optimization of the TI-PTES based on ORC/OFC with zeotropic mixture working fluids

**Año.** 2024 · **Fuente.** Journal of Energy Storage

**Palabras clave.** Pumped thermal energy storage; Organic flash cycle; Energy storage density; Power-to-power efficiency; Zeotropic mixture working fluid

**Resumen.** Thermal Integrated Pumped Thermal Energy Storage (TI-PTES) is a promising technology for large-scale energy storage attributed to the advantages of geographical independence, high efficiency, low cost, and easy coupling with other systems. Little research has been dedicated to TI-PTES based on the organic flash cycle (OFC). This study established thermodynamic analysis of the TI-PTES based on the organic Rankine cycle (ORC) and OFC. The effects of system configurations and key parameters are explored. A multi-objective optimization is intro duced to optimize the ORC-TI-PTES, and the P2P efficiency of 57.18 %, exergy efficiency of 37.47 %, and ESD of 4.4 kWh/m3 are achieved. The potential application of zeotropic mixture working fluids in the OFC-TI-PTES is investigated. The DOFC-TI-PTES with [R365mfc(60 wt%) + R1234ze(Z)] shows the best performance among the four OFC configurations. The achieved P2P efficiency and exergy efficiency are 46.66 % and 29.18 %, lower than the ORC-TI-PTES. However, the DOFC-TI-PTES provides an ESD of 11.487 kWh/m3 , which is significantly higher than that of the ORC-TI-PTES. ORC-TI-PTES is suitable for energy storage applications that prioritize high thermal and exergy efficiencies, whereas OFC-TI-PTES is suitable for scenarios requiring high ESD.

### Respuestas Q03

1. ¿Revisión? `[x]` no → 2 · `[ ]` sí, de transferencia de calor → **SP3** · `[ ]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[x]` no → 3 · `[ ]` sí, desde 2021 → **SP3** · `[ ]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[x]` sí → 4 · `[ ]` el resumen no lo dice → 4 · `[ ]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[x]` sí → **SP1** · `[ ]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[ ]` sí → **SP4** · `[ ]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[ ]` no · `[ ]` sí
- **Comentario:** 


---

## Q04

**Título.** An experimental and modelling study of a 1 kW organic Rankine cycle unit with mixture working fluid

**Año.** 2015 · **Fuente.** Energy

**Palabras clave.** Organic Rankine cycle; Working ﬂuid; Zeotropic mixture; Waste heat recovery

**Resumen.** The ORC (organic Rankine cycle) technology is appropriate for conversion of low-grade industrial waste heat to electrical power due to its utilization of volatile organic fluids as working fluids. It has been proposed that zeotropic fluid mixtures can improve the ORC performance compared to pure fluids. The purpose of this paper was to demonstrate the feasibility of using a zeotropic mixture as working fluid through an experimental study with a lab-scale ORC (organic Rankine cycle) test rig. In this study, a zeotropic mixture of R245fa and R365mfc (48.5%/51.5% on a mole basis) was examined by focusing on its dynamic behavior in the system until reaching steady state and the performance in a scroll expander, a finned-tube heat extractor, an evaporator and a condenser. The test rig used the exhaust gas from a 30 kW Capstone™ Gas Turbine as its heat source. Computer simulation was conducted at system level with steady state conditions and the results were compared to experimental data.

### Respuestas Q04

1. ¿Revisión? `[x]` no → 2 · `[ ]` sí, de transferencia de calor → **SP3** · `[ ]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[x]` no → 3 · `[ ]` sí, desde 2021 → **SP3** · `[ ]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[x]` sí → 4 · `[ ]` el resumen no lo dice → 4 · `[ ]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[ ]` sí → **SP1** · `[x]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[x]` sí → **SP4** · `[ ]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[x]` no · `[ ]` sí
- **Comentario:** 


---

## Q05

**Título.** Experimental evaluation of organic Rankine cycle using zeotropic mixture under different operation conditions

**Año.** 2023 · **Fuente.** Energy

**Palabras clave.** Organic Rankine cycle; Zeotropic mixture; Scroll expander; Cooling conditions

**Resumen.** The zeotropic mixture is a feasible way to improve the thermodynamics performance of organic Rankine cycle (ORC). A small-scale ORC experimental apparatus with a scroll expander was established. Then, the system performance using different zeotropic mixtures (including 0.75R245fa/0.25R141b, 0.5R245fa/0.5R141b and 0.25R245fa/0.75R141b) was tested and compared with the pure fluid of R245fa and R141b to determine whether the mixture fluid can improve the system performance. The experimental results show that the thermal efficiency and exergy efficiency of ORC system gradually increase with the increase of cooling water flow rate and the decrease of expander rotational speed. Under different working conditions, mixture fluids can produce more shaft power and have lower condenser exergy destruction than pure fluids. The zeotropic mixture is not always better than the pure fluid, while it can improve the thermal efficiency and exergy efficiency of the ORC system with an appropriate mass fraction. In the experiment, the best mass fraction of R245fa/R141b is 0.25/ 0.75, and its thermodynamic performance is significantly higher than that of R141b and R245fa. The maximum thermal efficiency and exergy efficiency of 0.25R245fa/0.75R141b are 5.58% and 23.2% respectively.

### Respuestas Q05

1. ¿Revisión? `[x]` no → 2 · `[ ]` sí, de transferencia de calor → **SP3** · `[ ]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[x]` no → 3 · `[ ]` sí, desde 2021 → **SP3** · `[ ]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[x]` sí → 4 · `[ ]` el resumen no lo dice → 4 · `[ ]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[ ]` sí → **SP1** · `[x]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[x]` sí → **SP4** · `[ ]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[x]` no · `[ ]` sí
- **Comentario:** 


---

## Q06

**Título.** Experimental study on flow boiling heat transfer of a new azeotropic mixture of R1234ze(E)/R600a in a horizontal tube

**Año.** 2018 · **Fuente.** International Journal of Refrigeration

**Palabras clave.** R1234ze(E)/R600a; Azeotropic mixture; Flow boiling; New correlation; Heat transfer

**Resumen.** Recently, considerable attention has been given to new environment-friendly refrigerant mixtures for applications such as heat pumps and air conditioners. This study presents flow boiling heat transfer characteristics of environment-friendly refrigerant mixture of R1234ze(E)/R600a (0.148/0.852, 0.194/0.806, 0.371/0.629, 0.623/0.377 and 0.797/0.203 by mole fraction) in a smooth horizontal tube with an inner diameter of 6 mm. The experiments were conducted at saturation pressures from 0.215 to 0.415 MPa, mass fluxes from 67 to 194 kg m−2 s−1 and heat fluxes from 10.6 to 74.8 kW m−2 . The influences of concentration, saturation pressure, mass flux and heat flux on heat transfer were analyzed and discussed. Furthermore, the experimental data were also compared with nine well-known flow boiling heat transfer correlations. The results indicated that correlation of Liu and Winterton (1991), which is the correlation for pure fluids, gives the best fit to the experimental data with a mean relative deviation of 18.2%. Finally, a new heat transfer correlation based on power-additive model was proposed and two suppression factors Smix and Fmix were introduced into the new correlation by taking account of mass transfer resistance. The new correlation makes great progress in the prediction accuracy with a mean relative deviation of 6.4%.

### Respuestas Q06

1. ¿Revisión? `[x]` no → 2 · `[ ]` sí, de transferencia de calor → **SP3** · `[ ]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[ ]` no → 3 · `[ ]` sí, desde 2021 → **SP3** · `[x]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[ ]` sí → 4 · `[ ]` el resumen no lo dice → 4 · `[ ]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[ ]` sí → **SP1** · `[ ]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[ ]` sí → **SP4** · `[ ]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[x]` no · `[ ]` sí
- **Comentario:** 


---

## Q07

**Título.** Experimental study of hydrocarbon mixtures to replace HFC-134a in a domestic refrigerator

**Año.** 2005 · **Fuente.** Energy Conversion and Management

**Palabras clave.** Domestic refrigerator; HFC-134a; Alternative refrigerant; Propane; Butane; Isobutane; Hydrocarbon; mixture

**Resumen.** This work presents an experimental study on the application of hydrocarbon mixtures to replace HFC134a in a domestic refrigerator. The hydrocarbons investigated are propane (R290), butane (R600) and isobutane (R600a). A refrigerator designed to work with HFC-134a with a gross capacity of 239 l is used in the experiment. The consumed energy, compressor power and refrigerant temperature and pressure at the inlet and outlet of the compressor are recorded and analysed as well as the distributions of temperature at various positions in the refrigerator. The refrigerant mixtures used are divided into three groups: the mixture of three hydrocarbons, the mixture of two hydrocarbons and the mixture of two hydrocarbons and HFC-134a. The experiments are conducted with the refrigerants under the same no load condition at a surrounding temperature of 25 C. The results show that propane/butane 60%/40% is the most appropriate alternative refrigerant to HFC-134a.

### Respuestas Q07

1. ¿Revisión? `[x]` no → 2 · `[ ]` sí, de transferencia de calor → **SP3** · `[ ]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[x]` no → 3 · `[ ]` sí, desde 2021 → **SP3** · `[ ]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[ ]` sí → 4 · `[x]` el resumen no lo dice → 4 · `[ ]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[ ]` sí → **SP1** · `[x]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[ ]` sí → **SP4** · `[x]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[ ]` no · `[x]` sí
- **Comentario:** 
no sé si esa mezcla de refrigerantes da como resultado una mezcla zeotrópica

---

## Q08

**Título.** Reversible Heat Pump–Organic Rankine Cycle Systems for the Storage of Renewable Electricity

**Año.** 2018 · **Fuente.** Energies

**Palabras clave.** Organic Rankine Cycle; heat pump; electricity storage; heat storage; efficiency

**Resumen.** Storage of electricity from fluctuating renewable energy sources has become one of the predominant challenges in future energy systems. A novel system comprises the combination of a heat pump and an Organic Rankine Cycle (ORC) with a simple hot water storage tank. The heat pump upgrades low temperature heat with excess power. The upgraded heat can drive an Organic Rankine Process using the heat pump in reverse operation mode. This approach allows a comparably efficient storage of excess electricity. Waste heat sources usually do not qualify for electricity production even with ORC processes due to low temperatures. Upgrading the temperature of the waste heat by means of excess electricity makes the use of an ORC feasible in order to recover the electricity input. Thermodynamic cycle simulations with IPSEpro software outline that the process provides power-to-power efficiencies in a range of 50% for small-scale applications based on commercially available heat pump components. The isentropic efficiency of compressors/expanders plays a crucial role on the system performance. Applications of the proposed cycle in the megawatt range with more efficient turbines and dynamic compressors will therefore increase the power-to-power efficiency to above 70%.

### Respuestas Q08

1. ¿Revisión? `[x]` no → 2 · `[ ]` sí, de transferencia de calor → **SP3** · `[ ]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[x]` no → 3 · `[ ]` sí, desde 2021 → **SP3** · `[ ]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[ ]` sí → 4 · `[ ]` el resumen no lo dice → 4 · `[x]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[]` sí → **SP1** · `[ ]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[ ]` sí → **SP4** · `[]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[x]` no · `[ ]` sí
- **Comentario:** 


---

## Q09

**Título.** Mapping of performance of pumped thermal energy storage (Carnot battery) using waste heat recovery

**Año.** 2020 · **Fuente.** Energy

**Palabras clave.** (no indicadas)

**Resumen.** The growth of renewable energy requires flexible, low-cost and efficient electrical storage to balance the mismatch between energy supply and demand. Pumped thermal energy storage (PTES) converts electric energy to thermal energy with a heat pump when electricity production is greater than demand; when electricity demand outstrips production the PTES generates power from two thermal storage reservoirs (RC mode). Classical PTES architectures do not achieve more than 60% roundtrip electric efficiency. However, innovative architectures, using waste heat recovery (thermally integrated PTES) are able to reach electrical power production of the power cycle larger than the electrical power consumption of the heat pump, increasing the value of the technology. In this paper, a general model is developed to draw mappings of performance depending on the two main inputs (waste heat and ambient air temperatures). Whatever the storage configurations, the best performances are reached when the waste heat temperature is high, the air temperature is low, and the lift of the heat pump is low. Finally, the thermally integrated PTES technology is compared with other technologies of energy storages and is theoretically promising due to its high roundtrip efficiency, its low specific price and no specific geographical conditions.

### Respuestas Q09

1. ¿Revisión? `[x]` no → 2 · `[ ]` sí, de transferencia de calor → **SP3** · `[ ]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[x]` no → 3 · `[ ]` sí, desde 2021 → **SP3** · `[ ]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[ ]` sí → 4 · `[x]` el resumen no lo dice → 4 · `[]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[x]` sí → **SP1** · `[ ]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[ ]` sí → **SP4** · `[ ]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[ ]` no · `[x]` sí
- **Comentario:** 
no estoy seguro de que sea una mezcla zeotrópica

---

## Q10

**Título.** Liquid-adjustment evaporator with zeotropic mixtures: Principle, design and statistical analysis

**Año.** 2025 · **Fuente.** Energy

**Palabras clave.** Zeotropic mixture; Liquid-adjustment; Heat transfer coefficient; Irreversible losses; Statistical analysis

**Resumen.** Zeotropic mixture has advantages of environmentally-friendly, safe and flexible thermal properties, its featured temperature glide during phase change can match the temperature variations of heat sources, enhancing the system thermodynamic performance. It has been considered as a promising alternative candidate. However, the heat transfer coefficient of zeotropic mixture generally worse than that of its pure composition, and its nonlinear temperature-enthalpy relationship also leads to extra irreversible losses. To overcome these issues, liquidadjustment is implemented to improve heat transfer capacity and reduce irreversible losses. Firstly, the principles of liquid-adjustment for zeotropic mixture is introduced and illustrated. Secondly, a conceptual design of liquid-adjustment evaporator with counter flow for zeotropic mixture and water is proposed. Thirdly, the optimized scheme is selected and compared to the conventional evaporator. The liquid-adjustment evaporator has a 9.72 % increased heat transfer capacity and a 22.4 % reduced total exergy resistance. Meanwhile, its local heat transfer coefficients can be significantly increased by 111 % and exergy resistance decreased by 52.5 % after the first separation. Finally, statistical analysis is carried out to reveal the interactions and insights of the parameters. It is found that the vapor quality is the main influential factor in both heat transfer coefficient and local slope of T-Q curve.

### Respuestas Q10

1. ¿Revisión? `[x]` no → 2 · `[ ]` sí, de transferencia de calor → **SP3** · `[ ]` sí, de otro tema → **E1**
2. ¿Estudio de transferencia de calor de mezclas? `[ ]` no → 3 · `[x]` sí, desde 2021 → **SP3** · `[ ]` sí, hasta 2020 → **E4**
3. ¿Mezcla zeotrópica de trabajo? `[ ]` sí → 4 · `[ ]` el resumen no lo dice → 4 · `[ ]` no → **E2**
4. ¿Almacenamiento térmico conectado? `[ ]` sí → **SP1** · `[ ]` no → 5
5. ¿Bomba de calor u ORC con datos medidos? `[ ]` sí → **SP4** · `[ ]` no → **E4**

- **Resultado:** 
- **¿Tuvo duda?** `[x]` no · `[ ]` sí
- **Comentario:** 
