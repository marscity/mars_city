---
myst:
  html_meta:
    description: "Explore habitat engineering and digital twin research for Earth, orbit, Moon and Mars, linking environmental monitoring, engineering models, alarms and mission operations."
    "property=og:title": "MARS CITY — Habitat Engineering, Monitoring and Digital Twins"
    "property=og:description": "Explore habitat engineering and digital twin research for Earth, orbit, Moon and Mars, linking environmental monitoring, engineering models, alarms and mission operations."
---

# MARS CITY — Habitat Engineering, Monitoring and Digital Twins

**DOC-05 | Revision 2.1 | Public research framework | 26 December 2026 | References: DOC-01 to DOC-04**

**Research focus.** Explore habitat engineering and digital twin research for Earth, orbit, Moon and Mars, linking environmental monitoring, engineering models, alarms and mission operations.

Related research: [Habitat resource balances (ENG-01)](engineering/ENG-01-resource-balances.md); [Thermal and energy balances (ENG-06)](engineering/ENG-06-thermal-energy.md).

## 1. Purpose
Define the proposed integrated habitat engineering and monitoring architecture connecting physical analog facilities, simulation, digital engineering tools and mission operations. The program traces its origins to 2010 according to project leadership; software development is documented from 2013.

## Earth–Orbit–Moon–Mars application profiles

![Habitat digital twins across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-05-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Testbed instrumentation; digital models |
| Orbit | Module and rack state; maintenance |
| Moon | Habitat envelopes; surface logistics |
| Mars | Resource budgets; remote maintenance |

**Orbital application and validation:** For orbital modules, the digital state should capture rack interfaces, cabin/resource allocations, configuration history and equipment status. Correlate with permitted telemetry and test ground-to-orbit model consistency before any operational use.

**Shared research output:** Asset registry · observations · validated model state.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 2. Historical foundation
The Software Architecture Document for the Habitat Monitoring and Alarming Interface (Ambar Mehrotra, 25 May 2015) specifies centralized monitoring, sensor data retrieval, alarm retrieval, adding Tango devices by address and detailed device views. It envisages a Python 2, Ubuntu, PyQt and PyTango implementation, using PANIC for alarm information, with a health monitoring sub-GUI for EVA biosensors. These are documented design requirements, not evidence of complete implementation.

## 3. Target architecture
Physical and simulated assets connect via device adapters to telemetry services. A versioned asset registry associates devices with habitat modules and engineering models. A digital twin core maintains geometry, configuration, observations and model state. Digital engineering tools supply engineering and simulation interfaces; the MOCC supplies operational planning, supervision and authorized command workflows. Dashboards and immersive interfaces present data according to user roles.

## 4. Habitat typologies
Surface lunar and Martian habitats, underground facilities, modular and inflatable structures, terrestrial analog stations, underwater habitats and pool-based training environments. Environmental assumptions shall be explicit; terrestrial analogs do not reproduce all extraterrestrial conditions.

## 5. Engineering domains
Space architecture and parametric design; structural and thermal engineering; radiation shielding and multilayer materials; environmental control and life support; energy and resource budgets; crew health; space agriculture; biotechnology and biomanufacturing; ISRU and industrial processes; telecommunications; robotics; space suits and EVA. Models shall expose assumptions, units, validity limits and uncertainty. Safety-critical engineering requires independent verification.

## 6. Digital asset model
Each asset shall have a stable identifier, parent habitat/module, geometry reference, configuration version, capabilities, telemetry schema, units, source, timestamp, quality and operational state. Separate measured, simulated and predicted values. Record calibration and model provenance. A static 3D model is not by itself a validated digital twin.

## 7. Monitoring and alarms
Preserve historical use cases: retrieve sensor history, retrieve alarms, register devices and inspect detailed data. Add live telemetry, historical replay, trend visualization, stale-data indicators, alarm severity, acknowledgement and audit history. Define alarm thresholds per validated experiment; avoid treating missing data as normal. Protect biomedical data through role-based access and data minimization.

## 8. Digital engineering integration
Support parametric exterior and interior design, floor plans, terrain, walkthroughs and import of compatible 3D assets. Associate equipment and sensor points with geometry. Exchange versioned scenario definitions, engineering model outputs and resource budgets. Candidate simulation modules include radiation transport, thermal analysis, structural analysis, life support, agriculture and ISRU. Solver selection and validation remain future work.

## 9. MOCC integration
Expose authorized telemetry and asset state to the five MOCC subsystems. Link mission steps to assets and expected outcomes. Support simulated mission execution, anomaly detection and replay. Physical commands require separate authorization, local safeguards and independent safety interlocks. NASA Open MCT is a candidate visualization interface.

## 10. Experimental validation
Use simulation-only scenarios first, then controlled sensor testbeds and authorized terrestrial analog facilities. Test schema compatibility, unit conversions, sensor loss, alarm behavior, synchronization, model accuracy, data access and reproducibility. Underground experiments depend on site availability and authorization. No spaceflight qualification or operational readiness is claimed.

## 11. Development roadmap
HAB-01: inventory historical habitat monitoring code and dependencies.
HAB-02: define habitat and asset data model.
HAB-03: implement simulated habitat telemetry and alarm demonstrator.
HAB-04: bind telemetry to 3D geometry in digital engineering tools.
HAB-05: integrate MOCC dashboards and mission replay.
HAB-06: integrate validated engineering models, including radiation protection.
HAB-07: evaluate immersive walkthrough and equipment inspection.
HAB-08: validate physical sensor adapters in controlled experiments.
HAB-09: evaluate integrated analog facility demonstrator.

## 12. References and attribution
- [Historical Habitat Monitoring Architecture](https://github.com/mars-planet/mars_city/blob/master/servers/habitat_monitor/doc/sad.rst), Ambar Mehrotra, 2015-05-25.
- [Historical MOCC Design](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst), Mario Tambos, 2015-06-16.
- [DOC-04 MOCC](DOC-04-mission-operations-control-center.md).

Preserve historical documents, copyright, licenses and contributor attribution. New proprietary implementations shall be managed separately. This document is a proposed design baseline.

## Virtual habitat demonstration

[Mars Station in VR on Steam](https://www.youtube.com/watch?v=FwyS0zksYo0) illustrates virtual Mars habitat visualization and interaction. See [DOC-08](DOC-08-virtual-reality-extended-reality-human-interfaces.md) for additional immersive applications.

## Engineering calculations and digital-twin research

[ENG-01](engineering/ENG-01-resource-balances.md) develops resource inventory models; [ENG-06](engineering/ENG-06-thermal-energy.md) covers thermal and electrical balances. [ENG-02](engineering/ENG-02-mission-control.md) relates predicted, synthetic and measured quantities to monitoring and Tango-compatible research instrumentation. These models provide a scientific basis for further experiments.

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P05**](RESEARCH-HERITAGE.md#p05) — Moon-Mars Habitability and Safety Requirements and Virtual Reality as a Test System. A. Del Mastro, I. L. Schlacht, IAASS 2017. (Record pending review.)
- [**P10**](RESEARCH-HERITAGE.md#p10) — Bruno, F.; Ceriani, A.; Zhan, Z.; Caruso, G.; Del Mastro, A. Virtual Reality to Simulate an Inflatable Modular Hydroponics Greenhouse on Mars. *ASME IDETC/CIE*, vol. 9, V009T09A068 (2020).
- [**P12**](RESEARCH-HERITAGE.md#p12) — Del Mastro, A.; Monaco, F.; Benyoucef, Y. A Multi-User Virtual Reality Experience for Space Missions. *Journal of Space Safety Engineering*, 8(2), 134–137 (2021).
- [**P21**](RESEARCH-HERITAGE.md#p21) — Mangili, P.; Del Mastro, A. Martian Mission Control: A Novel Concept for Manned Interplanetary Missions. IAC 2023, Baku. IAC-23,A5,2,8.

## Historical technical evidence

![Historical habitat monitoring concept](assets/heritage/habitat_monitoring.png)

*Historical habitat monitoring concept. Source: Ambar Mehrotra (2015), [original archived document](https://github.com/mars-planet/mars_city/blob/master/servers/habitat_monitor/doc/sad.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/servers/habitat_monitor/doc/images/habitat_monitoring.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*

![Historical interface mockup, not current software](assets/heritage/Mockup1.png)

*Historical interface mockup, not current software. Source: Ambar Mehrotra (2015), [original archived document](https://github.com/mars-planet/mars_city/blob/master/servers/habitat_monitor/doc/sad.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/servers/habitat_monitor/doc/images/Mockup1.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*
