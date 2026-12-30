---
myst:
  html_meta:
    description: "Public space engineering calculation references and synthetic benchmarks for habitat resources, mission control, agriculture, radiation, structures, thermal energy and model verification."
    "property=og:title": "Engineering models and calculation benchmarks"
    "property=og:description": "Public space engineering calculation references and synthetic benchmarks for habitat resources, mission control, agriculture, radiation, structures, thermal energy and model verification."
---

# Engineering models and calculation benchmarks

**MARS CITY | Engineering reference series | Public research methods**

The programme's systems-engineering work has developed along complementary lines: mission planning and control, habitat monitoring, robotics, human factors, life support and environmental research. The five-subsystem MOCC design documented in 2015 and the subsequent Martian Mission Control concept (IAC 2023) provide an operational foundation for extending these activities into quantitative habitat engineering and experimental verification.

![Evolution of the engineering and mission operations framework into multidisciplinary model and telemetry studies](../assets/diagrams/ENG-00-framework.svg)

*Figure 1. Continuity of the research programme: the 2015 functional decomposition and subsequent mission-control studies inform a common framework for engineering calculations, simulation and experimental observation. The arrows indicate research relationships, not deployed integrations.*

## Engineering reference series

| Reference | Scope | Programme connection |
| --- | --- | --- |
| [ENG-01 — Habitat resource balances](ENG-01-resource-balances.md) | Oxygen, carbon dioxide, water, inventories and bioregeneration | [ECLSS](../DOC-11-environmental-control-life-support-systems.md) |
| [ENG-02 — Mission control and telemetry](ENG-02-mission-control.md) | Planning context, synthetic telemetry, discrepancy analysis and Tango Controls | [MOCC](../DOC-04-mission-operations-control-center.md) |
| [ENG-03 — Space agriculture](ENG-03-space-agriculture.md) | Lighting, biomass, gas exchange, energy and water | [Space biology](../DOC-10-space-biology-agriculture.md) |
| [ENG-04 — Space radioprotection](ENG-04-radioprotection.md) | Areal mass, external transport results and exposure arithmetic | [Radioprotection and radiobiology](../DOC-09-space-radiation-protection-radiobiology.md) |
| [ENG-05 — Space architecture and structural screening](ENG-05-space-architecture.md) | Geometry, material inventory, loads and idealized membrane stress | [Habitat design](../DOC-21-space-architecture-habitat-design.md) |
| [ENG-06 — Thermal and energy balances](ENG-06-thermal-energy.md) | Conduction, HVAC, solar power and energy storage | [Habitat engineering](../DOC-05-habitat-engineering-monitoring-digital-twins.md) |
| [ENG-07 — Model integration and verification](ENG-07-model-verification.md) | Cross-domain interfaces, conservation checks and experimental workflow | [System architecture](../DOC-03-system-architecture.md) |

## Scope and reproducibility

Each reference identifies the governing relationships, variables, units, assumptions, a worked calculation and the limitations of the approach. Numerical inputs are deliberately synthetic teaching and arithmetic-check examples; they are not crew requirements, validated operating limits, flight specifications or actual test results. The equations are first-order engineering methods suitable for conceptual comparisons and for developing verification cases. The models do not constitute a validated, fully coupled habitat simulator. Independent requirements, specialist review and experimental verification are necessary before applying them to physical systems.

The series makes the scientific basis accessible to researchers and collaborators. Its stable identifiers allow references to be cited in future experimental protocols and engineering documents. Published examples are independent of any specific implementation.

## Education and knowledge transfer

These references complement the specialist educational activities of [Mars City Academy](https://marscity.academy/), the programme's educational platform. They may serve as study material for technical courses, workshops, interdisciplinary exercises and industrial training initiatives, subject to the scope and limitations of each model. See [scientific and industrial collaboration](../DOC-17-scientific-industrial-collaborations.md).

## Programme references

- [MOCC High Level Design, Mario Tambos, 16 June 2015](https://github.com/marscity/mars_city/blob/master/MOCC/docs/MOCC_design.rst).
- [MOCC Implementation Documentation, Mario Tambos, 22 June 2015](https://github.com/marscity/mars_city/blob/master/MOCC/docs/MOCC_implementation.rst).
- Mangili, P.; Del Mastro, A., *Martian Mission Control: A Novel Concept for Manned Interplanetary Missions*, IAC 2023, Baku, IAC-23,A5,2,8. [Publication record P21](../RESEARCH-HERITAGE.md#p21).
- [Related scientific publications and research records](../RESEARCH-HERITAGE.md).
