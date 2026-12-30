---
myst:
  html_meta:
    description: "Explore artificial intelligence research for space systems: mission planning, engineering decision support, robotics, scientific agents, edge AI and verification."
    "property=og:title": "MARS CITY — Artificial Intelligence and Autonomous Systems"
    "property=og:description": "Explore artificial intelligence research for space systems: mission planning, engineering decision support, robotics, scientific agents, edge AI and verification."
---

# MARS CITY — Artificial Intelligence and Autonomous Systems
**DOC-12 | Revision 2.1 | Public research framework | 26 December 2026**

**Research focus.** Explore artificial intelligence research for space systems: mission planning, engineering decision support, robotics, scientific agents, edge AI and verification.

Related research: [Mission operations control centre (MOCC) (DOC-04)](DOC-04-mission-operations-control-center.md); [Space robotics and autonomous systems (DOC-07)](DOC-07-robotics-autonomous-unmanned-systems.md).

## 1. Scope and heritage
Develop destination-independent AI capabilities for terrestrial analog research, near-term lunar collaboration and the long-term Mars settlement vision at mars-city.org. The historical MOCC design (Mario Tambos, 2015) proposed AI assistants for planning feasibility, resource assessment, anomaly detection and corrective actions. Historical implementation status requires verification. The proposed MARS CITY Intelligence Framework extends these concepts across scientific and engineering domains.

## Earth–Orbit–Moon–Mars application profiles

![AI and autonomy across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-12-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Offline replay; supervised field tests |
| Orbit | Edge inference; payload monitoring |
| Moon | Local planning; intermittent relays |
| Mars | Delayed supervision; constrained autonomy |

**Orbital application and validation:** Orbital AI should start with advisory or isolated payload inference; protect command authority and use approved runtime limits. Test domain shift, missing data, radiation-induced faults and degraded communications in representative simulation.

**Shared research output:** Verified models · human authority · assurance.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 2. Architecture
Separate knowledge retrieval, scientific solvers, prediction, planning, optimization, agent orchestration, policy enforcement and execution. Use versioned interfaces, explicit units, provenance, uncertainty and audit trails. AI-generated claims are not substitutes for verified scientific calculations. Agents have bounded permissions and no unrestricted physical command access.

## 3. Engineering intelligence
Integrate digital engineering tools with constrained generative design, parametric optimization, trade studies and solver adapters for structures, thermal control, radiation shielding, ECLSS, agriculture and ISRU. Evaluate competing objectives such as mass, energy, reliability, cost and habitability. Require engineering verification and independent validation of proposed designs.

## 4. Mission intelligence
Support MOCC resource scheduling, constraint checking, mission planning, anomaly detection, predictive maintenance and corrective-action proposals. Compare deterministic planners and optimization methods with learned approaches. Maintain command authorization, operator review, local interlocks and safe fallback. Separate simulated and physical execution.

## 5. Scientific and biomedical agents
Evaluate specialized assistants for medicine, radiobiology, agriculture, biotechnology, radiation protection and scientific literature. Retrieve attributable evidence, report uncertainty, and invoke validated tools where available. Medical decisions remain with qualified personnel. Protect biomedical data and prohibit public release of identifiable or pseudonymized records.

## 6. Robotics and industrial autonomy
Coordinate DOC-07 and DOC-14 for supervised rover, drone, underground robotics, manipulation and ISRU research. Evaluate perception, task allocation, navigation, fault recovery and communications constraints in simulation before controlled field trials. Use platform-specific safety requirements and authorized operational boundaries.

## 7. Edge AI and Earth–Orbit–Moon–Mars
Evaluate local inference, offline knowledge stores, resource-aware computing, model compression, delayed synchronization and fault tolerance. Configure mission-specific latency, bandwidth, power, thermal and radiation constraints. Lunar applications can proceed independently of Mars milestones. Terrestrial analogs reproduce selected constraints only.

## 8. Knowledge and data architecture
Develop a curated knowledge base with source attribution, versioning, access control, retrieval-augmented generation and structured scientific data. Treat retrieved documents as untrusted data rather than executable instructions. Separate public research, restricted operational data and proprietary models. Evaluate local and hosted models according to privacy, licensing and operational requirements.

## 9. Assurance and cybersecurity
Use least privilege, allowlisted tools, validated inputs, sandboxing, human approval for consequential actions, independent safety controls and immutable or tamper-evident audit records where appropriate. Evaluate hallucinations, prompt injection, data poisoning, model drift, out-of-distribution inputs and adversarial conditions. Do not rely on language models as sole safety controllers. Define rollback, degraded operation and incident response.

## 10. Verification and international collaboration
Benchmark accuracy, uncertainty calibration, planning feasibility, resource use, latency, robustness, false alarms and human workload. Use reproducible scenarios and independent review. Invite analog teams to contribute approved datasets, scenarios, benchmarks and adapters through the Global Space Analog Research Network. Preserve licenses and provenance; no external partnership is claimed.

## 11. Roadmap
AI-01 inventory historical AI and planning concepts and implementations.
AI-02 define shared agent, tool and knowledge interfaces.
AI-03 build read-only scientific knowledge assistant demonstrator.
AI-04 integrate deterministic mission planning and simulated telemetry analysis.
AI-05 evaluate engineering optimization with engineering solvers.
AI-06 develop simulated ECLSS, agriculture and radiation advisory agents.
AI-07 evaluate supervised robotics and ISRU autonomy in simulation.
AI-08 benchmark offline inference and communications disruption.
AI-09 validate safety, cybersecurity, human factors and reproducibility.

## 12. References and status
[Historical MOCC design](https://github.com/mars-planet/mars_city/blob/master/MOCC/docs/MOCC_design.rst), Mario Tambos, 2015.
[DOC-04 MOCC](DOC-04-mission-operations-control-center.md).
[Earth–Orbit–Moon–Mars program vision](PROGRAM-VISION-earth-moon-mars.md).
[Community hub](community/README.md).
Related: DOC-05 through DOC-11, DOC-14, DOC-20, DOC-24.
Preserve historical attribution and licensing. This is a proposed research baseline, not a deployed or safety-qualified AI system.

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P23**](RESEARCH-HERITAGE.md#p23) — Benyoucef, Y.; Melliti, I.; Harmouch, J.; Asadi, B.; Del Mastro, A.; et al. Wearable Sensors and Artificial Intelligence for the Diagnosis of Parkinson's Disease. *Journal of Clinical Medicine*, 14(12), 4207 (2025).
- [**P26**](RESEARCH-HERITAGE.md#p26) — Benyoucef, Y.; Harmouch, J.; Asadi, B.; Melliti, I.; Del Mastro, A.; et al. Selective Motor Entropy Modulation and Targeted Augmentation for the Identification of Parkinsonian Gait Patterns Using Multimodal Gait Analysis. *Life*, 16(2), 193 (2026).
- [**P21**](RESEARCH-HERITAGE.md#p21) — Mangili, P.; Del Mastro, A. Martian Mission Control: A Novel Concept for Manned Interplanetary Missions. IAC 2023, Baku. IAC-23,A5,2,8.
- [**P17**](RESEARCH-HERITAGE.md#p17) — Del Mastro, A.; Salotti, J. M.; Garofalo, G. A Method for Analog Space Missions Risk Analysis. *Journal of Space Safety Engineering*, 9(2), 132–144 (2022).

## Historical technical evidence

![Historical neural-network training design for solar storm forecasting](assets/heritage/NeuralTrainingDesign.png)

*Historical neural-network training design for solar storm forecasting. Source: Simar Preet Singh (2013), [original archived document](https://github.com/mars-planet/mars_city/blob/master/servers/solarstorm/doc/swds.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/servers/solarstorm/doc/images/NeuralTrainingDesign.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*
