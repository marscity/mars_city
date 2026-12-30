---
myst:
  html_meta:
    description: "Explore environmental control and life support systems (ECLSS), including air, water, waste, resource balances, bioregenerative loops and habitat monitoring research."
    "property=og:title": "MARS CITY — Environmental Control and Life Support Systems (ECLSS)"
    "property=og:description": "Explore environmental control and life support systems (ECLSS), including air, water, waste, resource balances, bioregenerative loops and habitat monitoring research."
---

# MARS CITY — Environmental Control and Life Support Systems (ECLSS)
**DOC-11 | Revision 2.1 | Public research framework | 26 December 2026**

**Research focus.** Explore environmental control and life support systems (ECLSS), including air, water, waste, resource balances, bioregenerative loops and habitat monitoring research.

Related research: [Habitat resource balances (ENG-01)](engineering/ENG-01-resource-balances.md); [Thermal and energy balances (ENG-06)](engineering/ENG-06-thermal-energy.md).

## 1. Scope
Develop destination-independent habitat life-support engineering for terrestrial analogs, near-term lunar collaboration and the long-term Mars settlement vision at mars-city.org. Historical ECLSS-specific software and experimental records require inventory. This document defines a proposed research baseline, not a qualified life-support system.

## Earth–Orbit–Moon–Mars application profiles

![Life support and environmental control across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-11-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Closed-loop test rigs; analog budgets |
| Orbit | Air/water loops; station interfaces |
| Moon | Surface habitat; dust exclusion |
| Mars | Long-duration recycling; limited resupply |

**Orbital application and validation:** For orbital stations identify external interfaces, air and water budgets, heat rejection, consumables and resupply. Test resource accounting and failure transitions in software first; make no intervention in operational station systems without provider approval.

**Shared research output:** Mass/energy balances · sensors · fault response.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 2. Functional architecture
Atmosphere composition, oxygen supply and generation, carbon dioxide removal, trace contaminant control, ventilation, pressure and leakage management, humidity and thermal control, water storage and recovery, sanitation, waste management, food supply, fire detection, emergency reserves and environmental monitoring. Energy, agriculture and ISRU are interfacing subsystems.

## 3. Earth, Orbit, Moon and Mars
Configure gravity, external pressure, atmospheric composition, thermal boundaries, dust, radiation, resource availability, logistics and communications. Terrestrial analogs validate selected functions only. Lunar and Martian resource extraction and processing must not be assumed available without evidence. Lunar collaborations may proceed independently of Mars settlement milestones.

## 4. Physicochemical systems
Evaluate oxygen generation by electrolysis, CO2 removal by sorbents, optional Sabatier processing, water purification and recovery, air filtration and contaminant monitoring. Model consumables, maintenance, byproducts, energy demand and failure modes. Assess technology maturity and compatibility per mission.

## 5. Bioregenerative systems
Coordinate with DOC-10 for crop production, photobioreactors, microbial processing and nutrient cycling. Track carbon, oxygen, water and nutrient flows, biomass, contamination and variability. Maintain independent backup capabilities; biological closure is not assumed.

## 6. Resource and dynamic models
For each resource inventory use dM/dt = inputs + generation - consumption - losses - outputs, with consistent system boundaries and units. Avoid double counting internal transfers. Model crew schedules, equipment duty cycles, recovery efficiencies, storage capacity, leakage, startup, degradation and resupply. Track energy and heat separately. Distinguish steady-state budgets from transient simulation and uncertainty.

## 7. Digital engineering integration
Define habitat volumes, compartments, crew occupancy, equipment, resource tanks, distribution networks, thermal boundaries and greenhouse interfaces. Provide configurable mission scenarios, mass and energy budgets, time-series plots and sensitivity analysis. Evaluate SIMOC and other candidate modeling approaches for interoperability, licenses and validation. No integration is claimed.

## 8. MOCC integration
Expose versioned telemetry for pressure, oxygen partial pressure, CO2, temperature, humidity, flow, tank inventory, power and equipment status. Include units, timestamps, quality, calibration and measured/simulated distinction. Support authorized mission planning, trend monitoring, alarms and maintenance. Local safety interlocks must remain independent of remote control.

## 9. Reliability and safety
Investigate FMEA, fault trees, redundancy, isolation, reserve sizing, sensor faults, loss of power, leakage, contamination and fire scenarios. Use mission-specific approved acceptance criteria and human oversight. No generic safe operating thresholds or crew survival predictions are implied. Simulation must be isolated from physical commands.

## 10. Experimental validation and collaboration
Start with component models and synthetic telemetry, then calibrated terrestrial testbeds. Verify mass conservation, energy balances, transient responses, sensor uncertainty and failure scenarios. Consider ISS ECLSS, ESA MELiSSA and SIMOC as references for further review, not existing partnerships. Share approved protocols, environmental datasets and benchmark models through the Global Space Analog Research Network. Exclude sensitive personal data and confidential facility information.

## 11. Roadmap
ECL-01 inventory historical software and reference systems.
ECL-02 define resource, equipment and telemetry schemas.
ECL-03 build crew consumables and water balance demonstrator.
ECL-04 develop atmosphere, pressure and thermal models.
ECL-05 integrate habitat geometry and equipment in digital engineering tools.
ECL-06 couple agriculture, energy and ISRU models.
ECL-07 integrate simulated MOCC monitoring and fault scenarios.
ECL-08 evaluate SIMOC interoperability and controlled testbeds.
ECL-09 validate models and publish approved benchmarks.

## 12. Related documents and status
DOC-04 MOCC; DOC-05 Habitat Engineering; DOC-06 Space Medicine; DOC-09 Radiation Protection; DOC-10 Space Biology; DOC-14 ISRU; DOC-21 Space Architecture; DOC-24 Open Science.
[Earth–Orbit–Moon–Mars program vision](PROGRAM-VISION-earth-moon-mars.md).
[Community hub](community/README.md).
Preserve historical attribution and licensing. Engineering models require verification and independent validation before any safety-critical use.

## Quantitative resource models

[ENG-01 — Habitat resource balances](engineering/ENG-01-resource-balances.md) examines the conservation of consumables, oxygen, carbon dioxide, water and optional plant regeneration. The reference includes an exchange diagram, worked synthetic examples and comparison context with the independent SIMOC project.

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P10**](RESEARCH-HERITAGE.md#p10) — Bruno, F.; Ceriani, A.; Zhan, Z.; Caruso, G.; Del Mastro, A. Virtual Reality to Simulate an Inflatable Modular Hydroponics Greenhouse on Mars. *ASME IDETC/CIE*, vol. 9, V009T09A068 (2020).
- [**P05**](RESEARCH-HERITAGE.md#p05) — Moon-Mars Habitability and Safety Requirements and Virtual Reality as a Test System. A. Del Mastro, I. L. Schlacht, IAASS 2017. (Record pending review.)
- [**P17**](RESEARCH-HERITAGE.md#p17) — Del Mastro, A.; Salotti, J. M.; Garofalo, G. A Method for Analog Space Missions Risk Analysis. *Journal of Space Safety Engineering*, 9(2), 132–144 (2022).
