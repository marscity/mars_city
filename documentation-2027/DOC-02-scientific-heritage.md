---
myst:
  html_meta:
    description: "Trace MARS CITY's documented scientific and software heritage, including crew health monitoring, habitat telemetry, mission control architecture and historical design records."
    "property=og:title": "Scientific and Technological Heritage"
    "property=og:description": "Trace MARS CITY's documented scientific and software heritage, including crew health monitoring, habitat telemetry, mission control architecture and historical design records."
---

# Scientific and Technological Heritage

**DOC-02 | Revision 2.1 | Public research framework | 26 December 2026**

**Research focus.** Trace MARS CITY's documented scientific and software heritage, including crew health monitoring, habitat telemetry, mission control architecture and historical design records.

Related research: [Space systems engineering architecture (DOC-03)](DOC-03-system-architecture.md); [Mission operations control centre (MOCC) (DOC-04)](DOC-04-mission-operations-control-center.md).

The historical archive documents software development from 2013 and includes health monitoring architecture (2014), mission operations and habitat monitoring architecture (2015). The program's origins date to 2010 according to project leadership. The initial development phase was interrupted in 2014 according to that account; the archive also contains subsequent documentation from 2015–2017. This chronology is distinct from the expanding scientific and industrial research portfolio.

## Documented architectural heritage
The MOCC design identifies Planning, Operations, Resources, Telemetry and Commands. Planning assistants and anomaly detection were envisaged. Distributed device integration uses Tango Controls in the historical architecture. Health monitoring documentation describes biomedical collection, suit simulation, Raspberry Pi and immersive visualization. Habitat monitoring describes centralized instrumentation and alarms.

## Earth–Orbit–Moon–Mars application profiles

![Evidence and continuity across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-02-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Analog experiments and field reports |
| Orbit | Ground-to-flight heritage and payload records |
| Moon | Reduced-gravity and lunar analog studies |
| Mars | Long-duration operations and habitat studies |

**Orbital application and validation:** For orbital work distinguish published ground experiment, payload concept, accepted payload, integrated hardware and completed flight experiment. Register each as a separate evidence class with its source and review status.

**Shared research output:** Attributed archive · evidence review · reuse decisions.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## Expansion and assessment
Robotics, radiation monitoring, space suit development and historical habitat studies require further inventory and technical assessment. Space telecommunications, space medicine and biomanufacturing, ISRU, industrial technologies, architecture, agriculture and life support are domains of the new development roadmap. Integration with digital engineering tools is planned.

## Heritage assessment categories
- A: directly reusable after technical and licensing review.
- B: modernization required.
- C: conceptual heritage.
- D: historical archive.

Preserve Git history, original documents, attribution and licenses. Distinguish documented concepts from implemented and validated capabilities.

## Historical sources
- [MOCC design](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst)
- [MOCC implementation](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_implementation.rst)
- [Health monitor architecture](https://github.com/mars-planet/mars_city/blob/master/servers/health_monitor/doc/sad.rst)
- [Habitat monitor architecture](https://github.com/mars-planet/mars_city/blob/master/servers/habitat_monitor/doc/sad.rst)

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P25**](RESEARCH-HERITAGE.md#p25) — Initiatives of Mars Planet Technologies in Italy. Del Mastro, Monaco, Garofalo, European Mars Conference, Paris, 28–29 November 2025.
- [**P17**](RESEARCH-HERITAGE.md#p17) — Del Mastro, A.; Salotti, J. M.; Garofalo, G. A Method for Analog Space Missions Risk Analysis. *Journal of Space Safety Engineering*, 9(2), 132–144 (2022).
- [**P08**](RESEARCH-HERITAGE.md#p08) — Alcibiade, A.; Del Mastro, A.; Schlacht, I. L.; Monaco, F.; et al. Stress and Human Factors From Antarctica to Mars. AHFE 2018 proceedings, *Advances in Intelligent Systems and Computing*, 786, 183–194 (2019).
- [**P05**](RESEARCH-HERITAGE.md#p05) — Moon-Mars Habitability and Safety Requirements and Virtual Reality as a Test System. A. Del Mastro, I. L. Schlacht, IAASS 2017. (Record pending review.)
- [**P04**](RESEARCH-HERITAGE.md#p04) — The Kupol Mine: A Possible Analog of a Mars or Moon Outpost on Earth. A. Del Mastro, I. L. Schlacht, F. Monaco et al. (programme-supplied authorship), IAC 2017. IAC-17.A3.IP.1.
- [**P06**](RESEARCH-HERITAGE.md#p06) — Moon Gait: Investigating Walk Patterns in Reduced Gravity. Schlacht, Rittweger, Mukadam et al., IAC 2017.
- [**P21**](RESEARCH-HERITAGE.md#p21) — Mangili, P.; Del Mastro, A. Martian Mission Control: A Novel Concept for Manned Interplanetary Missions. IAC 2023, Baku. IAC-23,A5,2,8.

## Historical technical evidence

![Historical mission planning architecture](assets/heritage/MOCC_Planning.png)

*Historical mission planning architecture. Source: Mario Tambos (2015), [original archived document](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/images/MOCC_Planning.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*
