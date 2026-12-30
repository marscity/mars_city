---
myst:
  html_meta:
    description: "Explore virtual reality and extended reality (XR) for space habitat design, scientific experiments, human factors, partial-gravity research and mission training."
    "property=og:title": "MARS CITY — Virtual Reality, Extended Reality and Human Interfaces"
    "property=og:description": "Explore virtual reality and extended reality (XR) for space habitat design, scientific experiments, human factors, partial-gravity research and mission training."
---

# MARS CITY — Virtual Reality, Extended Reality and Human Interfaces
**DOC-08 | Revision 2.2 | Public research framework | 27 December 2026**

**Research focus.** Explore virtual reality and extended reality (XR) for space habitat design, scientific experiments, human factors, partial-gravity research and mission training.

Related research: [Space architecture and habitat design (DOC-21)](DOC-21-space-architecture-habitat-design.md); [Space medicine and biotechnology (DOC-06)](DOC-06-space-medicine-biotechnology.md).

## 1. Scope and heritage
Develop immersive research, engineering, training and operational interfaces for MARS CITY. The program traces its origins to 2010 according to project leadership; software development is documented from 2013. The historical Health Monitor architecture (Mario Tambos, 2014) explicitly envisages biomedical visualization inside virtual environments. The Mars Virtual Systems application portfolio is an additional heritage area to inventory and verify, including legacy Oculus applications.

## Earth–Orbit–Moon–Mars application profiles

![XR and human interfaces across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-08-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Training; virtual analog missions |
| Orbit | Station procedures; payload rehearsal |
| Moon | Lunar EVA and interior mockups |
| Mars | Delayed support; habitat walkthroughs |

**Orbital application and validation:** Evaluate training representations against provider-approved station procedures and ergonomic constraints, including orientation cues and restraint use. Compare task time and error rates under documented conditions rather than assuming immersive realism establishes operational validity.

**Shared research output:** Human task model · interactive rehearsal · evaluation.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 2. Research domains
Virtual reality, augmented reality, mixed reality, human-machine interfaces, scientific visualization, collaborative simulation, astronaut training, robotic teleoperation, space medicine, industrial and mining simulation, education and digital twins.

## 3. Habitat engineering
Integrate digital engineering models of exteriors and interiors, floor plans, terrain and immersive walkthroughs. Evaluate compatible 3D asset import, physically based materials, lighting, scale, collision handling and accessible navigation. Support surface, underground, underwater, inflatable and modular habitats. Separate visual realism from validated engineering accuracy.

### Lunar Gravity: immersive lunar greenhouse application

Lunar Gravity is a virtual reality application developed by the programme, featuring an interactive lunar greenhouse. The supplied application images show a virtual cultivation module with layered plant racks, a lunar landscape and an interactive harvesting scene. The environment is suitable as a research and training representation for crop-handling tasks, layout evaluation, human interfaces and procedure rehearsal.

```{figure} assets/technology/immersive-research/lunar-gravity-greenhouse.webp
:alt: Virtual lunar greenhouse with stacked plant-growth racks and Earth visible through the simulated module
:width: 88%
:align: center

**Lunar Gravity.** Original application screenshot: simulated greenhouse interior and lunar environment. Source: Mars Planet Technologies / Mars Virtual Systems project archive.
```

```{figure} assets/technology/immersive-research/lunar-gravity-harvest.webp
:alt: Virtual hand holding a strawberry among simulated plant-growth racks
:width: 88%
:align: center

**Lunar Gravity.** Original application screenshot: interactive crop-handling scene, illustrating human-machine interaction in a virtual cultivation environment.
```

These images document the software representation, not a physical greenhouse, experimentally validated plant growth or actual lunar gravity. The related [2020 hydroponic greenhouse VR research](RESEARCH-HERITAGE.md#p10) provides scientific context; it was a Mars-oriented publication and is not asserted to describe this lunar application. See [DOC-10 Space Biology and Agriculture](DOC-10-space-biology-agriculture.md).

## 4. Mission operations
Integrate authorized MOCC telemetry, mission timelines, alarms and equipment status with spatial interfaces. Distinguish live, replayed and simulated data. Physical commands require authorization, independent safeguards and clear operator feedback. Immersive interfaces must not replace local emergency controls.

## 5. Robotics and unmanned systems
Evaluate simulated rover, UAV and underwater vehicle interfaces, camera views, spatial mapping and supervised teleoperation. Address latency, loss of communications, situational awareness and safe fallback. Begin with simulation-only environments.

## 6. Space medicine and human factors
Investigate workload, spatial orientation, cognitive performance, usability and physiological responses under approved research protocols. Address cybersickness, fatigue, accessibility and privacy. Do not publish identifiable or pseudonymized biomedical data in public repositories.

### Luna VR Experience: immersive partial-gravity research concept

Mars Virtual Systems' Luna VR Experience combines an immersive lunar scene with a tilted terrestrial support platform in a concept for exploring perception, posture and physiological responses relevant to lunar research. The following material consists of a supplied explanatory graphic and an original photograph of the demonstrator in use. The graphic labels potential physiological effects for investigation; it is not a measurement, a validated simulation of lunar gravity or a protocol for human testing. Actual gravitational acceleration remains terrestrial; posture and visual cues are distinct from physical reduced gravity.

```{figure} assets/technology/immersive-research/luna-vr-experience.webp
:alt: Mars Virtual Systems Luna VR Experience concept graphic showing a tilted support platform and virtual reality headset
:width: 84%
:align: center

**Luna VR Experience.** Original explanatory graphic supplied by Mars Planet Technologies; labelled physiological responses are research topics, not measured outcomes.
```

```{figure} assets/technology/immersive-research/luna-vr-demonstration.webp
:alt: Demonstration participant wearing a VR headset on an inclined support platform
:width: 65%
:align: center

Original photograph of the Luna VR demonstrator. Source: Mars Planet Technologies / Mars Virtual Systems project archive. Participant identity and quantitative test data are not supplied.
```

Human studies require appropriate oversight, calibrated measurements, consent and documented exposure conditions. See the [space medicine framework](DOC-06-space-medicine-biotechnology.md).

### Motigravity: immersive gait and rehabilitation research

```{figure} assets/technology/immersive-research/motigravity-design.webp
:alt: Rendering of the Motigravity design
:width: 100%
:align: center

Motigravity design representation supplied by the programme; not the exact study apparatus.
```

Motigravity research links VR and body-weight support to gait-assessment research. The 2020 pilot, 2025 sensor/AI study and 2026 gait-pattern study are discussed, with their limitations and publication links, in [DOC-06 Space Medicine and Biotechnology](DOC-06-space-medicine-biotechnology.md). See also [P03](RESEARCH-HERITAGE.md#p03).

## 7. Training and education
Develop reusable scenarios for habitat operations, EVA procedures, equipment inspection, scientific experiments and emergency training. Integrate selected educational scenarios with Mars City Academy. Define learning objectives, assessment criteria and limitations.

## 8. Technology strategy
Evaluate Unity, OpenXR, WebXR and compatible PC VR and standalone headsets. Inventory legacy Oculus SDK applications, dependencies, licenses and source availability. Test Meta Quest 1 separately as legacy hardware; compatibility with current runtimes is not assumed. Evaluate newer Quest devices and browser-based access. Maintain portable asset formats and versioned interfaces.

## 9. International collaboration
Enable distributed analog mission teams to share approved scenarios, 3D assets, training protocols, simulation benchmarks and software adapters through the Global Space Analog Research Network. Preserve licenses, attribution and provenance. Exclude confidential data and sensitive site information.

## 10. Verification
Test frame performance, tracking, interaction accuracy, scale, accessibility, usability, latency, telemetry synchronization and simulated/physical isolation. Define acceptance criteria per use case. No clinical, flight or operational qualification is claimed.

## 11. Roadmap
XR-01 inventory historical VR applications and Mars Virtual Systems assets.
XR-02 assess legacy Oculus and current OpenXR compatibility.
XR-03 define shared asset and telemetry interfaces.
XR-04 implement habitat walkthrough demonstrator.
XR-05 integrate simulated MOCC dashboards.
XR-06 evaluate robot and drone teleoperation in simulation.
XR-07 develop training and biomedical research scenarios.
XR-08 evaluate multi-user analog mission collaboration.
XR-09 validate performance, human factors and interoperability.

## 12. References and attribution
- [Historical Health Monitor architecture](https://github.com/mars-planet/mars_city/blob/master/servers/health_monitor/doc/sad.rst), Mario Tambos, 2014.
- [DOC-04 MOCC](DOC-04-mission-operations-control-center.md).
- [DOC-05 Habitat Engineering](DOC-05-habitat-engineering-monitoring-digital-twins.md).
- [DOC-07 Robotics](DOC-07-robotics-autonomous-unmanned-systems.md).
- [Community hub](community/README.md).

Preserve historical copyright, licenses and contributor attribution. Keep proprietary implementations separate. This is a proposed research baseline, not a deployment record.

## Demonstration videos

- [A Mars Greenhouse in VR](https://www.youtube.com/watch?v=Zc_yroEN9n4) — virtual Martian greenhouse environment, distinct from the Lunar Gravity lunar greenhouse application shown above.
- [Demo of our Mission Control Room in Virtual Reality](https://www.youtube.com/watch?v=NmrGW4DNg9k) — immersive mission control room demonstration.
- [Mars Station in VR on Steam](https://www.youtube.com/watch?v=FwyS0zksYo0) — virtual Mars station application demonstration.
- [Motigravity](https://www.youtube.com/watch?v=0YQ-6MM572M) — Motigravity system demonstration; see DOC-06 for the scientific studies.

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P12**](RESEARCH-HERITAGE.md#p12) — Del Mastro, A.; Monaco, F.; Benyoucef, Y. A Multi-User Virtual Reality Experience for Space Missions. *Journal of Space Safety Engineering*, 8(2), 134–137 (2021).
- [**P10**](RESEARCH-HERITAGE.md#p10) — Bruno, F.; Ceriani, A.; Zhan, Z.; Caruso, G.; Del Mastro, A. Virtual Reality to Simulate an Inflatable Modular Hydroponics Greenhouse on Mars. *ASME IDETC/CIE*, vol. 9, V009T09A068 (2020).
- [**P07**](RESEARCH-HERITAGE.md#p07) — Virtual Reality for Multi-User Experience in Space Missions. Del Mastro, Schlacht, Alcibiade, Monaco et al., IAC 2018.
- [**P05**](RESEARCH-HERITAGE.md#p05) — Moon-Mars Habitability and Safety Requirements and Virtual Reality as a Test System. A. Del Mastro, I. L. Schlacht, IAASS 2017. (Record pending review.)
- [**P03**](RESEARCH-HERITAGE.md#p03) — Del Mastro, A.; Schlacht, I. L.; Benyoucef, Y.; Groemer, G.; Nazir, S. Motigravity: A New VR System to Increase Performance and Safety in Space Operations Simulation and Rehabilitation Medicine. AHFE 2017 proceedings, *Advances in Intelligent Systems and Computing*, 604.
- [**P01**](RESEARCH-HERITAGE.md#p01) — Schlacht, I. L.; Del Mastro, A.; Nazir, S. Virtual Reality for Safety, Entertainment or Education: The Mars Mission Test. AHFE 2016 proceedings, *Advances in Intelligent Systems and Computing*, 481.

## Historical technical evidence

![Historical full-body tracking system design](assets/heritage/SkeletalTrackerArchitecture.png)

*Historical full-body tracking system design. Source: Vito Gentile (2015), [original archived document](https://github.com/mars-planet/mars_city/blob/master/servers/body_tracker/doc/sad.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/servers/body_tracker/doc/images/SkeletalTrackerArchitecture.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*
