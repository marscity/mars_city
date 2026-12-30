---
myst:
  html_meta:
    description: "Explore mission operations control centre (MOCC) research for space analogs and planetary missions: planning, operations, resources, telemetry, commands and verification."
    "property=og:title": "MARS CITY — Mission Operations Control Center (MOCC)"
    "property=og:description": "Explore mission operations control centre (MOCC) research for space analogs and planetary missions: planning, operations, resources, telemetry, commands and verification."
---

# MARS CITY — Mission Operations Control Center (MOCC)

**DOC-04 | Revision 2.1 | Public research framework | 26 December 2026 | References: DOC-01, DOC-02, DOC-03**

**Research focus.** Explore mission operations control centre (MOCC) research for space analogs and planetary missions: planning, operations, resources, telemetry, commands and verification.

Related research: [Mission control, telemetry and Tango Controls (ENG-02)](engineering/ENG-02-mission-control.md); [Space telecommunications and connectivity (DOC-20)](DOC-20-space-telecommunications-connectivity.md).

## 1. Purpose and scope
The MOCC is the proposed operational coordination framework for MARS CITY, connecting human and robotic missions, physical analog facilities, engineering simulations and scientific experiments. It has developed through successive software and design studies documented from 2013. The program traces its origins to 2010 according to project leadership.

## Earth–Orbit–Moon–Mars application profiles

![Mission operations across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-04-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Exercise planning; live field telemetry |
| Orbit | Payload schedules; station coordination |
| Moon | Surface EVA; rover coordination |
| Mars | Asynchronous planning; local authority |

**Orbital application and validation:** For orbital missions, coordinate payload task windows, crew time, consumables, planned and unplanned events with the station operator. Ground systems should support time correlation, command approval and accountability without implying access to station controls.

**Shared research output:** Plan → monitor → assess → authorize.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 2. Historical foundation
The High Level Design (Mario Tambos, 16 June 2015) and Implementation Documentation (Mario Tambos, 22 June 2015) define a modular architecture emphasizing extensibility, separation of concerns and fault tolerance. They describe design requirements, not proof that every component was implemented or validated.

The historical model distinguishes actors, observers, analysts and users, as well as composite entities such as astronauts and rovers. Interfaces connect external entities, subsystems, components and users.

## 3. Five core subsystems
### 3.1 Planning
Define mission scope, steps, parameters and expected outcomes. Support serial and parallel activities, recurring and one-off plans, reusable templates and fully parameterized instances. Planning assistants evaluate feasibility, constraints, duration and resource requirements. The proposed modernization will use versioned plans, explicit dependencies and resource constraints.

### 3.2 Operations
Execute approved plans, monitor progress, compare expected outcomes with telemetry and identify deviations. Historical design separates Execution and Control and envisages telemetry and corrective assistants. The proposed system shall support operator-approved corrective procedures, pause and abort states, audit trails and clear responsibility boundaries. Safety-critical actions require independent safeguards and appropriate authorization.

### 3.3 Resources
Maintain device capabilities, command signatures, telemetry schemas, crew competencies and reusable macros. A macro encapsulates a sequence of actions with an overall expected outcome. Modernization shall introduce a versioned asset registry, availability and maintenance state, resource allocation and restricted access to personal information.

### 3.4 Telemetry
Acquire, store and deliver live and historical observations through internal and external adapters. Proposed telemetry contracts include source ID, timestamp, units, quality, provenance and simulated/physical mode. Support replay, aggregation, data gaps and stale-data indicators.

### 3.5 Commands
Acquire approved command requests, record them and deliver them to the intended recipient. Proposed lifecycle: requested, authorized, dispatched, acknowledged, completed, failed or expired. Use correlation IDs, command validation, duplicate handling, timeouts and explicit simulation isolation. Local safety interlocks must not depend on remote connectivity.

## 4. Historical implementation and modernization
The 2015 implementation document specifies Tango Controls for internal communications, EUROPA and NDDL for planning, and recommends PANIC for alarms. It also describes hierarchical UI widgets with aggregation capabilities and external-service proxies. Evaluate current Tango compatibility, modern planning engines, event messaging, time-series storage and browser-based interfaces. These are candidates, not final technology selections.

## 5. Proposed integration architecture
Physical and simulated assets connect through adapters to telemetry and command services. The resource registry and planning engine supply operational context. The operations engine coordinates execution and anomaly handling. Dashboards, digital twins and scientific interfaces consume authorized data. NASA Open MCT is a candidate visualization framework, not a replacement for planning, execution or safety services. Evaluate its APIs, license and integration feasibility before adoption.

## 6. Scientific and industrial domains
- Space architecture and habitat engineering: habitat configuration and operational status.
- Space medicine: crew monitoring and restricted biomedical data; no autonomous clinical decisions.
- Space suits and EVA: suit telemetry, communications and approved procedures.
- Space telecommunications: link status, delay and disruption simulation, store-and-forward evaluation.
- Robotics: asset status, supervised tasks and remote operations.
- ISRU and space mining: process telemetry, resource accounting and experimental workflows.
- Radiation protection: environmental observations and exposure model outputs with uncertainty.
- Space biology and biomanufacturing: experiment status, environmental conditions and batch records.
- Life support: atmospheric, thermal, water and energy monitoring.
- Virtual reality and digital twins: operational visualization and replay.

## 7. Digital engineering integration
Use versioned asset identifiers and model interfaces to associate engineering models with operational telemetry. Exchange scenario definitions, simulated observations, resource budgets and mission events. Preserve the distinction between predicted and measured data. Proposed workflow: design habitat, configure scenario, plan mission, simulate, review results, validate in controlled experiments and update models.

## 8. AI and autonomy
Historical planning and corrective assistants provide the conceptual foundation. Proposed assistants may summarize telemetry, identify deviations, assess schedules and recommend corrective procedures. Record inputs, model versions, uncertainty and operator decisions. Do not grant unrestricted command authority to AI. Validate recommendations against deterministic constraints and approved procedures.

## 9. Safety, cybersecurity and data governance
Use least privilege, authentication, authorization, encrypted transport where appropriate, audit logs, network segmentation and backup/recovery. Separate simulated and physical environments. Protect biomedical data through purpose limitation and access controls. Define degraded modes, communication-loss behavior and local emergency controls. Perform hazard analysis and security assessment before physical deployment.

## 10. Verification and validation
The historical implementation document leaves verification and validation to be defined. Proposed tests cover schema conformance, telemetry replay, scheduling constraints, alarm detection, command authorization, duplicate commands, link loss, subsystem failure, simulated/physical isolation and operator workflows. Acceptance criteria shall be defined per experiment. No operational readiness is claimed.

## 11. Development roadmap
MOCC-01: inventory historical components and dependencies.
MOCC-02: define telemetry, resource and command contracts.
MOCC-03: implement a simulation-only telemetry demonstrator.
MOCC-04: evaluate Open MCT visualization integration.
MOCC-05: implement planning and execution demonstrators.
MOCC-06: integrate engineering simulation scenarios and digital twins.
MOCC-07: validate supervised robotics, suit and habitat adapters.
MOCC-08: evaluate underground communications and ISRU experimental workflows subject to site authorization.
MOCC-09: validate safety, cybersecurity and reproducibility.

## 12. Historical references
- [High Level Design Documentation](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst), Mario Tambos, 2015-06-16.
- [Implementation Documentation](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_implementation.rst), Mario Tambos, 2015-06-22.
- [Historical architecture diagrams](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/images/).

This document describes a public research design baseline, not a certification or deployment record.

## Virtual reality demonstration

[Demo of our Mission Control Room in Virtual Reality](https://www.youtube.com/watch?v=NmrGW4DNg9k) illustrates the programme’s virtual mission control room. The video is a demonstration of the immersive environment, not verification of the full MOCC operational architecture.

## Quantitative operational models and Tango interoperability

The [ENG-02 technical reference](engineering/ENG-02-mission-control.md) develops the five MOCC subsystems into a conceptual relationship with resource predictions, synthetic and experimental telemetry, and supervised instrument access. It also examines where Tango Controls could remain useful in habitat and agricultural facilities, controlled radiation and structural experiments, and robotics in analog mines.

![MOCC five-subsystem development](assets/diagrams/ENG-02-mocc.svg)

*Functional evolution of the 2015 MOCC architecture. Commands to physical systems remain subject to authorization and independent local safeguards.*

![Candidate Tango Controls instrumentation architecture](assets/diagrams/ENG-02-tango.svg)

*Proposed interoperability path; device middleware and dashboards are distinct from safety control. See [ENG-02](engineering/ENG-02-mission-control.md) for boundaries and verification.*

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P21**](RESEARCH-HERITAGE.md#p21) — Mangili, P.; Del Mastro, A. Martian Mission Control: A Novel Concept for Manned Interplanetary Missions. IAC 2023, Baku. IAC-23,A5,2,8.
- [**P17**](RESEARCH-HERITAGE.md#p17) — Del Mastro, A.; Salotti, J. M.; Garofalo, G. A Method for Analog Space Missions Risk Analysis. *Journal of Space Safety Engineering*, 9(2), 132–144 (2022).
- [**P18**](RESEARCH-HERITAGE.md#p18) — Managing an Intuitive Risk Assessment Tool for Future Space Missions: The Risk Cube Concept. A. Del Mastro, G. Garofalo, IAC 2022, Paris. (Record pending review.)
- [**P09**](RESEARCH-HERITAGE.md#p09) — Deep Space Learning — Disruption Tolerant Networking (DTN) for Interplanetary Communities of Practices. Monaco, Del Mastro, IAC 2019. (Record pending review.)

## Historical technical evidence

![Historical MOCC architecture](assets/heritage/MOCC_Subsystems.png)

*Historical MOCC architecture. Source: Mario Tambos (2015), [original archived document](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/images/MOCC_Subsystems.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*

![Historical telemetry subsystem](assets/heritage/MOCC_Telemetry.png)

*Historical telemetry subsystem. Source: Mario Tambos (2015), [original archived document](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/images/MOCC_Telemetry.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*

## Mission photographs and operational records

[SMOPS 2022 — Space Medicine Operations](missions/SMOPS-2022.md): original photographs from the MDRS analog mission and links to the official Crew 245 mission documentation.
