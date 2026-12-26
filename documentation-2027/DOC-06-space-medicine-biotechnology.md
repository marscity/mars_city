# MARS CITY — Space Medicine and Space Biotechnology
DOC-06 | Revision 2.0 draft | Public

## 1. Scope and heritage
The program traces its origins to 2010 according to project leadership; software development is documented from 2013. The [Health Monitor architecture](https://github.com/mars-planet/mars_city/blob/master/servers/health_monitor/doc/sad.rst), Mario Tambos, created 18 May 2014 and updated 20 August 2014, describes crew health monitoring, EVA suit telemetry, a Tango data collector, database, overview and detailed GUI, VR visualization and Raspberry Pi-compatible suit simulation. It identifies ECG, EEG, accelerometry and heart rate in its development plan. These are documented design and development records, not evidence of clinical validation.

## Earth–Orbit–Moon–Mars application profiles

![Space health and biotechnology across Earth, Orbit, Moon and Mars](assets/diagrams/DOC-06-four-environments.svg)

*Four complementary application profiles; conceptual illustration. Each profile requires separate requirements, constraints and validation.*

| Environment | Research or collaboration focus |
| --- | --- |
| Earth | Wearables; isolation; approved studies |
| Orbit | Microgravity physiology; cell cultures |
| Moon | Partial-gravity mobility; crew health |
| Mars | Delayed care; long-duration resilience |

**Orbital application and validation:** Distinguish microgravity research from partial-gravity and terrestrial unloading studies. Plan matched ground controls, documented sample handling, ethical review for human research, and partner-specific payload constraints. Clinical decision-making and medical device deployment require independent authorization.

**Shared research output:** Approved protocol · monitoring · analysis · validation.

See the [four-environment program scope](PROGRAM-SCOPE-earth-orbit-moon-mars.md) and [orbital research framework](DOC-25-orbital-space-stations-microgravity-technologies.md).

## 2. Crew health and physiological monitoring
Investigate ECG, heart rate, respiratory metrics, oxygen saturation, temperature, activity, sleep and workload using appropriate validated instruments. Preserve calibration, units, timestamps, quality flags and missing-data indicators. Distinguish simulated from measured signals. Integrate authorized summaries with MOCC and habitat digital twins.

## 3. Space physiology and countermeasures
Study cardiovascular, musculoskeletal, neurovestibular, immune, metabolic and behavioral adaptation, isolation, sleep and circadian rhythms, partial gravity and microgravity. Evaluate exercise, nutrition and other countermeasures under approved research protocols. Terrestrial analogs reproduce selected stressors, not all space conditions.

## 4. Radiation medicine
Coordinate with DOC-09 Space Radiation Protection and Radiobiology: dosimetry, cumulative exposure, biological effects, uncertainty and countermeasure research. Integrate validated shielding and exposure models with digital engineering tools and operational monitoring with MOCC.

## 5. Autonomous healthcare and telemedicine
Investigate delayed communications, remote consultation, clinical decision support, medical logistics and emergency training. Maintain qualified human oversight; no autonomous diagnosis or treatment authority is implied. Clinical deployment requires appropriate validation and regulatory assessment.

## 6. Space biotechnology and biomanufacturing
Investigate cell culture, organoids, tissue engineering, regenerative medicine, protein crystallization, pharmaceutical research, bioreactors and automated laboratory workflows. Record experimental conditions, batch provenance, contamination controls and reproducibility. Integrate resource and environmental models with habitat engineering. These are research objectives, not claims of manufacturing readiness.

## 7. Biomedical digital twins
Explore individualized or population-level physiological models with explicit uncertainty, intended use and validation limits. Separate research models from clinical decisions. Restrict access to identifiable data.

## 8. International analog research
Invite desert, Arctic, Antarctic, underground, underwater, high-altitude and remote mission teams to contribute protocols, mission reports, software and approved datasets through the proposed Global Space Analog Research Network. Use shared metadata, units, instrument descriptions and study limitations. No public upload of identifiable or pseudonymized health data. Require appropriate ethics review, lawful processing, consent where applicable and disclosure-risk review before release. Use controlled-access infrastructure for restricted data.

## 9. Data and interoperability
Evaluate FAIR principles, suitable biomedical standards such as FHIR for authorized clinical interoperability and interoperable research metadata. Use role-based access, encryption, audit logs, retention rules and data minimization. Public repositories contain only approved open material and synthetic or genuinely anonymized datasets. Larger approved datasets may use DOI-enabled repositories.

## 10. Roadmap
MED-01 inventory historical code and devices.
MED-02 define biomedical telemetry contracts and privacy requirements.
MED-03 build synthetic telemetry demonstrator.
MED-04 integrate authorized crew monitoring with MOCC.
MED-05 develop analog research protocols and data templates.
MED-06 evaluate physiological and radiation models.
MED-07 investigate telemedicine and biomedical digital twins.
MED-08 define biotechnology and biomanufacturing experimental workflows.
MED-09 validate under approved research protocols and controlled conditions.

## 11. Attribution and status
Preserve historical copyright, licenses and contributor attribution. New proprietary implementations remain separate. This is a proposed research and engineering baseline, not a medical device specification or clinical validation record.

## Selected scientific heritage

The following entries from the [supplied research register](RESEARCH-HERITAGE.md) are thematically relevant. Bibliographic metadata and full-text results are not independently validated by this revision; inclusion is not a claim of implementation, qualification or endorsement.

- **P26** — Selective Motor Entropy Modulation and Targeted Augmentation for the Identification of Parkinsonian Gait Patterns Using Multimodal Gait Analysis. Y. Benyoucef, J. Harmouch, B. Asadi, I. Melliti, A. Del Mastro et al., Life, Vol. 16, Issue 2.
- **P23** — Wearable Sensors and Artificial Intelligence for the Diagnosis of Parkinson's Disease. Y. Benyoucef, I. Melliti, J. Harmouch, B. Asadi, A. Del Mastro et al., Journal of Clinical Medicine.
- **P11** — Immersive Virtual Reality and Antigravity Treadmill Training for Gait Rehabilitation in Parkinson's Disease. N. Brandín-De la Cruz et al., Rev Neurol, 2020.
- **P08** — Stress and Human Factors From Antarctica to Mars. Alcibiade, Del Mastro, Schlacht, Monaco et al., AHFE 2018.
- **P06** — Moon Gait: Investigating Walk Patterns in Reduced Gravity. Schlacht, Rittweger, Mukadam et al., IAC 2017.
- **P02** — Human Factors for Mars. I. L. Schlacht, A. Del Mastro, AHFE 2016.

## Historical technical evidence

![Historical health monitoring software layers](assets/heritage/Layers.png)

*Historical health monitoring software layers. Source: Mario Tambos (2014), [original archived document](https://github.com/mars-planet/mars_city/blob/master/servers/health_monitor/doc/sad.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/servers/health_monitor/doc/images/Layers.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*
