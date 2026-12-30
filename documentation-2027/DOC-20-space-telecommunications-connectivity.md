---
myst:
  html_meta:
    description: "Explore space telecommunications research, including delay-tolerant networking (DTN), satellite and relay systems, RF and optical links, and remote habitat networks."
    "property=og:title": "MARS CITY — Space Telecommunications and Connectivity"
    "property=og:description": "Explore space telecommunications research, including delay-tolerant networking (DTN), satellite and relay systems, RF and optical links, and remote habitat networks."
---

# MARS CITY — Space Telecommunications and Connectivity
**DOC-20 | Revision 2.1 | Public research framework | 26 December 2026**

**Research focus.** Explore space telecommunications research, including delay-tolerant networking (DTN), satellite and relay systems, RF and optical links, and remote habitat networks.

Related research: [Mission operations control centre (MOCC) (DOC-04)](DOC-04-mission-operations-control-center.md); [Orbital space stations and microgravity (DOC-25)](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 1. Scope and scientific heritage
Expand the research program initiated in 2010 with communication methodologies for terrestrial analogs, near-term lunar exploration and long-term Mars missions. The supplied research register includes Monaco and Del Mastro, Deep Space Learning — Disruption Tolerant Networking (DTN) for Interplanetary Communities of Practices, IAC 2019. This establishes thematic continuity; full-text findings and historical implementation require verification. Preserve historical Italian Mars Society attribution and distinguish new industrial development.

![Communication architecture](assets/diagrams/DOC-20-connectivity-architecture.svg)
*Figure 1 — Original conceptual architecture, not a deployed network.*

## Earth–Orbit–Moon–Mars application profiles

![Connectivity and satellite systems across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-20-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Terrestrial, underground and remote links |
| Orbit | Satellites; station links; ground segments |
| Moon | Surface relays; contact planning |
| Mars | Disruption-tolerant links; local networks |

**Orbital application and validation:** Model orbital connectivity using visibility and contact windows, handovers, link budget, antenna constraints and ground-segment availability. Include satellite relay and station interfaces; test disruption-tolerant delivery with repeatable contact traces.

**Shared research output:** Contact plan · routing · telemetry · security.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 2. Research domains
Deep-space links; DTN; lunar and Martian surface and relay networks; RF and optical communications; underground networks; robotics and UAV connectivity; EVA communications; habitat IoT; cybersecurity and resilience; communication simulation.

## 3. Destination profiles
Model Earth, Orbit, Moon and Mars separately: distance, propagation delay, visibility, terrain, atmosphere, link availability, power and infrastructure. Earth–Moon mean one-way light time is approximately 1.28 s; Earth–Mars varies approximately 3–22 minutes one way. These are propagation estimates, not end-to-end service guarantees. Use relay and contact planning where appropriate; lunar far-side direct Earth visibility is absent.

## 4. Delay and disruption tolerant networking
Evaluate Bundle Protocol v7 (RFC 9171) and BPSec (RFC 9172), contact planning, persistent storage, expiration, priority policy, congestion and integrity. Store-carry-forward can tolerate intermittent contacts but does not guarantee delivery. Evaluate interoperability and security before adoption.

![DTN workflow](assets/diagrams/DOC-20-dtn-workflow.svg)
*Figure 2 — Original conceptual DTN workflow.*

## 5. RF, optical and relay systems
Evaluate link budgets, antenna gain, path loss, receiver sensitivity, modulation, coding, bandwidth, pointing, optical weather constraints, interference and power. Compare direct links and relay architectures. Candidate references include CCSDS standards, ESA Moonlight and NASA LunaNet; verify applicable versions and access. No participation or interoperability is claimed.

## 5.1 Satellite communications and orbital infrastructure
Expand the research scope to Earth-orbiting satellites and constellations (LEO, MEO and GEO), lunar and Martian orbital relay concepts, crewed orbital stations, inter-satellite RF and optical links, ground stations, gateways, contact scheduling, antenna tracking, link budgets, Doppler, handover and network availability. Distinguish telemetry, tracking and command (TT&C) from payload data and crew communications. Evaluate CubeSat and small-satellite communication demonstrators, satellite-to-ground and station-to-ground interfaces, spectrum coordination, cybersecurity and interoperability with MOCC. Orbital dynamics and coverage models must be validated; no satellite deployment, spectrum authorization or flight readiness is implied.

## 6. Underground and remote connectivity
Evaluate wired backhaul, fiber, wireless mesh, repeaters, leaky feeder and suitable low-power sensor networks. Characterize tunnel geometry, rock attenuation, multipath, coverage gaps, throughput and handover. Casnigo and Villa di Serio are candidate test environments subject to permissions, safety and site agreements. No existing network deployment is assumed.

## 7. Robotics, EVA and habitat networks
Support rover, drone, wearable and environmental telemetry, voice and video where feasible. Separate critical command traffic from bulk scientific data; define latency and availability requirements per use case. Local robot and life-support safety must remain independent of remote connectivity. Respect spectrum, aviation, privacy and site rules.

## 8. MOCC integration and data services
Use versioned asset identifiers, timestamps, units, sequence numbers, quality and provenance. Distinguish delayed, stale, simulated and measured data. Evaluate adapters to historical Tango-based systems. Use authorized commands, acknowledgements, expiration and audit logs; do not assume immediate response or safe remote operation.

## 9. Simulation and engineering
Develop configurable link budgets, contact schedules, delay, packet loss, outage, bandwidth, storage and energy models. Evaluate network emulation and digital twin interoperability without publishing proprietary product architecture. Validate against calibrated measurements and distinguish model assumptions from field results.

![Communications engineering and validation](assets/diagrams/DOC-20-communications-validation.svg)
*Figure 3 — Proposed communication engineering and validation cycle.*

## 10. Security and experimental validation
Apply authentication, authorization, encryption where appropriate, key management, replay protection, segmentation and logging. Test outages, congestion, corruption, latency, recovery and local fail-safe behavior in isolated simulation before authorized field trials. Publish approved non-sensitive datasets and benchmarks through the analog research community.

## 11. Roadmap
TEL-01 inventory heritage and requirements; TEL-02 define communication interfaces and destination profiles; TEL-03 link budget and DTN demonstrator; TEL-04 MOCC simulated telemetry; TEL-05 underground propagation survey subject to authorization; TEL-06 controlled mesh and relay experiments; TEL-07 robotics and EVA connectivity tests; TEL-08 evaluate lunar interoperability and industrial collaborations; TEL-09 publish approved reproducible benchmarks.

## 12. References and status
[Research Heritage](RESEARCH-HERITAGE.md); DOC-04 MOCC; DOC-07 Robotics; DOC-14 ISRU; DOC-15 Analog Facilities; DOC-19 Roadmap; DOC-22 EVA; DOC-24 Open Science.
RFC 9171: https://www.rfc-editor.org/rfc/rfc9171
RFC 9172: https://www.rfc-editor.org/rfc/rfc9172
CCSDS: https://ccsds.org/
Public research framework, not a qualified communication system, spectrum authorization or confirmed partnership.

## Underground robotics field context

The [Casnigo field experiment with PoliSpace / RoverTech](missions/Casnigo-Robotics.md) documents a terrestrial environment relevant to future underground communications and teleoperation studies. No communications-performance measurements are included in the photographic record.

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P09**](RESEARCH-HERITAGE.md#p09) — Deep Space Learning — Disruption Tolerant Networking (DTN) for Interplanetary Communities of Practices. Monaco, Del Mastro, IAC 2019. (Record pending review.)
- [**P21**](RESEARCH-HERITAGE.md#p21) — Mangili, P.; Del Mastro, A. Martian Mission Control: A Novel Concept for Manned Interplanetary Missions. IAC 2023, Baku. IAC-23,A5,2,8.

## Historical technical evidence

![Historical operations–telemetry interface](assets/heritage/MOCC_Operations-Telemetry.png)

*Historical operations–telemetry interface. Source: Mario Tambos (2015), [original archived document](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/images/MOCC_Operations-Telemetry.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*
