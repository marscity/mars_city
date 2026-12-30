---
myst:
  html_meta:
    description: "Explore space robotics and autonomous unmanned systems for analog missions, underground experiments and planetary exploration, including rovers, drones and mission telemetry."
    "property=og:title": "MARS CITY — Robotics, Autonomous and Unmanned Systems"
    "property=og:description": "Explore space robotics and autonomous unmanned systems for analog missions, underground experiments and planetary exploration, including rovers, drones and mission telemetry."
---

# MARS CITY — Robotics, Autonomous and Unmanned Systems
**DOC-07 | Revision 2.1 | Public research framework | 26 December 2026**

**Research focus.** Explore space robotics and autonomous unmanned systems for analog missions, underground experiments and planetary exploration, including rovers, drones and mission telemetry.

Related research: [Space mining and in-situ resource utilization (ISRU) (DOC-14)](DOC-14-isru-space-mining-industrial-technologies.md); [Terrestrial space analog facilities (DOC-15)](DOC-15-terrestrial-analog-facilities-experimental-validation.md).

## 1. Scope and heritage
Develop a civil scientific and industrial robotics research framework for planetary exploration and terrestrial analog missions. The historical MOCC design (2015) identifies rovers as composite actors and observers and defines resources, telemetry, commands and mission planning. Historical robotics implementations require further inventory and verification. The program traces its origins to 2010 according to project leadership; software development is documented from 2013.

## Earth–Orbit–Moon–Mars application profiles

![Robotics & unmanned systems across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-07-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Drones; mine inspection; testbeds |
| Orbit | Free-flyers; manipulators; inspection |
| Moon | Rovers; dust-tolerant surface autonomy |
| Mars | Rovers; terrain and delay constraints |

**Orbital application and validation:** For orbital free-flyers and manipulators, define collision envelopes, containment, relative navigation and station-defined control permissions. Use simulation and constrained ground mockups; do not infer weightlessness validation from terrestrial drone trials.

**Shared research output:** Simulate · supervise · test · assess.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 2. System families
- UGV and planetary rovers: mobility, sampling, transport and inspection.
- UAV and drones: aerial surveying, environmental monitoring and infrastructure inspection.
- Underground robotics: wheeled, tracked and legged systems for mines and caves.
- AUV and ROV: underwater exploration and analog habitat inspection.
- Robotic manipulators: scientific experiments, maintenance and assembly.
- ISRU robotics: excavation, material handling and supervised processing.
- Planetary aerial systems: atmosphere-specific flight feasibility research; conventional aerodynamic drones cannot fly in lunar vacuum.
- Cooperative multi-robot systems: shared mapping, task allocation and communications.

## 3. Enabling technologies
Evaluate ROS 2, Gazebo and interoperable adapters; SLAM, GNSS-denied localization, computer vision, LiDAR, terrain mapping, energy management and supervised autonomy. Technology choices remain subject to compatibility, licensing and validation. Evaluate communications loss, localization uncertainty and degraded operation.

## 4. MOCC integration
Register robot capabilities, status and telemetry schemas. Link mission tasks to resources and expected outcomes. Provide authorized command workflows, audit logs, mission replay and operator supervision. Local safety functions must remain independent of remote connectivity. Separate simulated and physical commands.

## 5. Digital engineering integration
Import compatible robot models and define terrain, habitat geometry, obstacles and simulated sensor observations. Evaluate mobility, communications coverage, energy budgets and human-robot workflows. Distinguish model predictions from measured performance.

## 6. Drones and unmanned systems
Investigate aerial mapping, underground inspection, cooperative ground-air surveys, environmental sensing and remote infrastructure monitoring. Select platforms based on atmosphere, terrain, payload, endurance and operational constraints. Require appropriate aviation permissions, site access, risk assessment and trained operators for physical trials. No assumption of permission for autonomous flight or beyond-visual-line-of-sight operation.

## 7. Underground and ISRU experimental program
Evaluate authorized terrestrial mines and caves as test environments for navigation, mapping, communications, robotic inspection and resource-handling experiments. Potential sites include Casnigo and Villa di Serio, subject to availability, permissions and site-specific safety assessment. Coordinate with DOC-14 and DOC-20 and the robotsforspace.space initiative. No operational facility status is claimed.

## 8. International community
Invite analog mission teams and industrial partners to share approved maps, benchmark datasets, simulation models, software adapters, test protocols and mission reports through the Global Space Analog Research Network. Preserve provenance, licenses and limitations; exclude confidential or sensitive site information and personal data from public repositories.

## 9. Verification and safety
Use simulation first, then controlled testbeds and authorized field trials. Assess localization error, mission completion, communications availability, energy use, obstacle avoidance, safe stopping and recovery. Define acceptance criteria per platform and experiment. Maintain human oversight and independent safeguards. No flight or space qualification is claimed.

## 10. Roadmap
ROB-01 inventory historical robotics software.
ROB-02 define robot and unmanned asset interfaces.
ROB-03 build simulated rover and UAV demonstrators.
ROB-04 integrate MOCC telemetry and mission supervision.
ROB-05 integrate terrain and robot models.
ROB-06 evaluate GNSS-denied navigation and underground communications.
ROB-07 evaluate cooperative ground-air missions.
ROB-08 develop supervised ISRU and manipulation experiments.
ROB-09 validate authorized field trials and publish approved benchmarks.

## 11. References and attribution
- [Historical MOCC design](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst), Mario Tambos, 2015.
- [DOC-04 MOCC](DOC-04-mission-operations-control-center.md).
- [DOC-05 Habitat Engineering](DOC-05-habitat-engineering-monitoring-digital-twins.md).
- [Community hub](community/README.md).

Preserve historical copyright, licenses and contributor attribution. New proprietary implementations remain separate. This is a proposed research baseline, not a deployment record.

## Casnigo mine: field robotics

The Robots for Space programme has conducted field activities at Casnigo with the student group [PoliSpace / RoverTech](https://polispace.it/rovertech-project/), Politecnico di Milano. The [photographic record and field context](missions/Casnigo-Robotics.md) document the rover outside and inside the mine.

```{figure} assets/missions/casnigo-robotics/rover-underground.webp
:alt: PoliSpace RoverTech rover on the floor of a rocky mine gallery
:width: 100%
:align: center

RoverTech inside the Casnigo mine during the Robots for Space activity. Source: Mars Planet Technologies; rover credit: PoliSpace / RoverTech.
```

A separate quadruped exploration activity is described in the [SISEI field-test report and video reference](https://sisei.space/simulation-test-inside-the-casnigo-mine/).

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P04**](RESEARCH-HERITAGE.md#p04) — The Kupol Mine: A Possible Analog of a Mars or Moon Outpost on Earth. A. Del Mastro, I. L. Schlacht, F. Monaco et al. (programme-supplied authorship), IAC 2017. IAC-17.A3.IP.1.
- [**P21**](RESEARCH-HERITAGE.md#p21) — Mangili, P.; Del Mastro, A. Martian Mission Control: A Novel Concept for Manned Interplanetary Missions. IAC 2023, Baku. IAC-23,A5,2,8.
- [**P17**](RESEARCH-HERITAGE.md#p17) — Del Mastro, A.; Salotti, J. M.; Garofalo, G. A Method for Analog Space Missions Risk Analysis. *Journal of Space Safety Engineering*, 9(2), 132–144 (2022).

## Historical technical evidence

![Historical telerobotics architecture](assets/heritage/arch1.png)

*Historical telerobotics architecture. Source: Siddhant Shrivastava (2015), [original archived document](https://github.com/mars-planet/mars_city/blob/master/servers/telerobotics/doc/sad.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/servers/telerobotics/doc/arch1.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*

## Mission photographs and operational records

[SMOPS 2022 — Space Medicine Operations](missions/SMOPS-2022.md): original photographs from the MDRS analog mission and links to the official Crew 245 mission documentation.
