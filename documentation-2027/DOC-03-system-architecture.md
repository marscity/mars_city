# MARS CITY — DOC-03 System Architecture

Revision 2.0 — Public draft. Proposed architecture, not a deployed system.

## Heritage
The program traces its origins to 2010 according to project leadership; software development is documented from 2013. The historical MOCC architecture defines Planning, Operations, Resources, Telemetry and Commands.

## Earth–Orbit–Moon–Mars application profiles

![Interoperable system architecture across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-03-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Field sensors; local networks |
| Orbit | Station interfaces; payload isolation |
| Moon | Surface nodes; relay links |
| Mars | Local autonomy; intermittent Earth links |

**Orbital application and validation:** Define station-specific power, mechanical, thermal, data and command boundaries through provider interface documents. Separate payload networks from operational command paths; qualify adapters through approved emulators and fault-injection tests.

**Shared research output:** Versioned interfaces · telemetry · controlled simulation.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## Target architecture
1. Physical systems: habitats, suits, sensors, robots and industrial equipment.
2. Connectivity: device adapters, Tango interoperability, messaging, delay-tolerant links.
3. Data services: device registry, telemetry, time-series storage, provenance and access control.
4. Engineering and simulation: digital engineering tools, architecture, radiation, life support, biology, medicine, ISRU and industrial processes.
5. Mission operations: planning, execution supervision, resources, telemetry and commands.
6. Human interfaces: dashboards, XR, digital twins and scientific interfaces.

## Integration contracts
Version interfaces; specify units, timestamps, quality flags and simulation provenance. Separate simulated and physical commands. Require authorization and human oversight for safety-critical operations. Restrict medical data access. Use modular adapters.

## Validation roadmap
Inventory legacy components, define interface contracts, implement simulated telemetry, connect mission operations and engineering models, then validate physical adapters under controlled conditions. Assess cybersecurity, failure modes and reproducibility before deployment.

## Sources
- [Historical MOCC design](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst)
- [Historical MOCC implementation](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_implementation.rst)

Preserve original copyright, licenses and attribution. New proprietary implementations belong in separate private repositories.

## Selected scientific heritage

The following entries from the [supplied research register](RESEARCH-HERITAGE.md) are thematically relevant. Bibliographic metadata and full-text results are not independently validated by this revision; inclusion is not a claim of implementation, qualification or endorsement.

- **P21** — Martian Mission Control: A Novel Concept for Manned Interplanetary Mission. P. Mangili, A. Del Mastro, IAC 2023, Baku.
- **P09** — Deep Space Learning — Disruption Tolerant Networking (DTN) for Interplanetary Communities of Practices. Monaco, Del Mastro, IAC 2019.
- **P12** — A Multi-User Virtual Reality Experience for Space Missions. Journal of Space Safety Engineering, 2019.
- **P17** — A Method for Analog Space Missions Risk Analysis. A. Del Mastro, J. M. Salotti, G. Garofalo, Journal of Space Safety Engineering, Feb. 2022.

## Historical technical evidence

![Historical ROS, Gazebo and Tango integration design](assets/heritage/implementation_view.jpg)

*Historical ROS, Gazebo and Tango integration design. Source: Kunal Tyagi, [original archived document](https://github.com/mars-planet/mars_city/blob/master/servers/gazebo/doc/sad.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/servers/gazebo/doc/implementation_view.jpg). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*
