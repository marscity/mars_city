# MARS CITY — Space Suits and EVA Systems Development
**DOC-22 | Revision 2.1 | Public research framework | 26 December 2026**

## 1. Scope and heritage
Expand the multidisciplinary research program initiated in 2010 through analog suit development, wearable systems and future EVA research for Earth, Orbit, Moon and Mars. BG-Suit provides an analog technology heritage, not evidence of a flight-qualified pressure suit. The supplied research register records OeWF analog mission participation in 2015 and AMADEE participation in 2018, SMOPS organization in 2022, Wearable Prototype for Space and Industrial Applications (Sintec Summer School, June 2022), and BG-Suit zero-G flight testing with University of Houston and Aurelia in 2024. Verify original test records, roles, configurations and results; do not assume BG-Suit was used in every mission. Preserve contributor attribution and applicable rights.

![Integrated EVA systems](assets/diagrams/DOC-22-integrated-eva-systems.svg)

*Figure 1 — Original conceptual research framework.*

## Earth–Orbit–Moon–Mars application profiles

![Suits and EVA systems across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-22-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Analog garments; wearable test rigs |
| Orbit | EVA interfaces; restraint and mobility studies |
| Moon | Dust, reduced gravity; surface EVA |
| Mars | Dust and thermal cycles; remote care |

**Orbital application and validation:** For orbital EVA research, evaluate interface concepts, restraint and mobility, telemetry, human factors and training in approved test conditions; distinguish external vacuum services and station operator procedures from surface EVA. No analog garment is presented as a pressure suit.

**Shared research output:** Mobility · ergonomics · telemetry · controlled tests.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 2. Research domains
Analog suits; mobility and ergonomics; textiles and protective materials; wearable biomedical sensors; thermal management; helmet vision and displays; communications and localization; human-robot cooperation; dust mitigation; future pressure garment and portable life-support research. Distinguish analog equipment, industrial wearables and flight-system research.

## 3. Human factors and mobility
Evaluate range of motion, task performance, fatigue, fit, donning and doffing, glove dexterity, visibility, anthropometry and workload. Reduced-gravity experiments reproduce selected conditions only. Relevant supplied papers include Moon Gait (2017), Human Factors for Mars (2016), and Moon-Mars Habitability and Safety Requirements (2017). Verify findings before quantitative claims.

## 4. Materials and protective systems
Evaluate textile layers, abrasion, dust ingress, thermal properties, flexibility, durability and cleaning. Future pressure integrity, oxygen compatibility, fire behavior, impact protection and radiation protection require specialist design and qualification. Do not infer radiation or vacuum protection from analog suit materials.

## 5. Biomedical monitoring
Evaluate heart rate, oxygen saturation, skin temperature, motion, respiratory and workload indicators as appropriate to validated devices and protocols. Research references include supplied wearable sensor and AI studies on Parkinsonian gait. These do not establish EVA clinical validity. Obtain consent, protect health data and maintain qualified human oversight.

## 6. Thermal and life-support research
Study heat and moisture management, ventilation, energy use and human thermal balance. Future PLSS, pressure garments, oxygen supply and carbon dioxide removal are distinct safety-critical research topics, not existing BG-Suit capabilities. No human exposure to hazardous pressure or atmosphere without qualified facilities and approved procedures.

## 7. Communications, localization and MOCC
Evaluate voice, telemetry, wearable gateways, local and delayed networks, GNSS-denied localization, data quality, timestamps and link status. Use authorized interfaces and local independent safety. Historical health-monitor and suit simulator documentation provides a thematic software heritage; verify implementation and compatibility.

![EVA telemetry](assets/diagrams/DOC-22-eva-telemetry.svg)

*Figure 2 — Proposed telemetry and supervision architecture.*

## 8. Digital twins, XR and human-robot cooperation
Evaluate suit geometry, kinematic models, task simulation, immersive training, helmet displays, navigation assistance and supervised AI. Study cooperative EVA with rovers and robots, tool handling and mission procedures. Keep proprietary designs and pre-launch platform details restricted.

## 9. Destination-specific requirements
Earth analogs: safe mobility, instrumentation and environmental constraints. Moon: vacuum, dust, thermal extremes, reduced gravity and radiation. Mars: low atmospheric pressure, dust, thermal cycles, reduced gravity and communication delays. Define requirements separately; no analog test establishes flight readiness.

## 10. Experimental validation
![EVA development and validation](assets/diagrams/DOC-22-eva-validation-workflow.svg)
*Figure 3 — Proposed iterative development and validation cycle.*
Use risk assessment, ethics approval where applicable, calibrated instruments, emergency procedures, documented uncertainty and independent safety review. Publish only approved non-sensitive results.

## 11. Roadmap
EVA-01 consolidate BG-Suit evidence and requirements; EVA-02 define wearable and telemetry interfaces; EVA-03 evaluate materials and mobility; EVA-04 instrumented analog demonstrator; EVA-05 MOCC simulated telemetry and XR training; EVA-06 controlled human factors and thermal studies; EVA-07 supervised robot cooperation and localization; EVA-08 authorized analog trials and industrial collaborations; EVA-09 reviewed research benchmarks and future flight-system feasibility studies.

## 12. References and status
[Research Heritage](RESEARCH-HERITAGE.md); DOC-04 MOCC; DOC-06 Medicine; DOC-07 Robotics; DOC-08 XR; DOC-09 Radiation; DOC-15 Analog Facilities; DOC-19 Roadmap; DOC-20 Telecommunications; DOC-21 Architecture. Public research framework. No flight qualification, medical certification, confirmed new partnerships or proprietary design disclosure is implied.

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P06**](RESEARCH-HERITAGE.md#p06) — Moon Gait: Investigating Walk Patterns in Reduced Gravity. Schlacht, Rittweger, Mukadam et al., IAC 2017.
- [**P05**](RESEARCH-HERITAGE.md#p05) — Moon-Mars Habitability and Safety Requirements and Virtual Reality as a Test System. A. Del Mastro, I. L. Schlacht, IAASS 2017. (Record pending review.)
- [**P02**](RESEARCH-HERITAGE.md#p02) — Human Factors for Mars. I. L. Schlacht, A. Del Mastro, AHFE 2016. (Record pending review.)
- [**P08**](RESEARCH-HERITAGE.md#p08) — Alcibiade, A.; Del Mastro, A.; Schlacht, I. L.; Monaco, F.; et al. Stress and Human Factors From Antarctica to Mars. AHFE 2018 proceedings, *Advances in Intelligent Systems and Computing*, 786, 183–194 (2019).

## Historical technical evidence

![Historical software interface to a third-party analog suit; not ownership of suit hardware](assets/heritage/Sequence_data_update.png)

*Historical software interface to a third-party analog suit; not ownership of suit hardware. Source: Mario Tambos (2015), [original archived document](https://github.com/mars-planet/mars_city/blob/master/servers/aouda/AoudaOBDHJava/doc/sad.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/servers/aouda/AoudaOBDHJava/doc/images/Sequence_data_update.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*

## Mission photographs and operational records

[SMOPS 2022 — Space Medicine Operations](missions/SMOPS-2022.md): original photographs from the MDRS analog mission and links to the official Crew 245 mission documentation.
