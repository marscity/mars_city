---
myst:
  html_meta:
    description: "Explore space medicine and biotechnology research: crew health monitoring, space physiology, radiation, telemedicine, countermeasures and biomedical digital twins."
    "property=og:title": "MARS CITY — Space Medicine and Space Biotechnology"
    "property=og:description": "Explore space medicine and biotechnology research: crew health monitoring, space physiology, radiation, telemedicine, countermeasures and biomedical digital twins."
---

# MARS CITY — Space Medicine and Space Biotechnology
**DOC-06 | Revision 2.2 | Public research framework | 27 December 2026**

**Research focus.** Explore space medicine and biotechnology research: crew health monitoring, space physiology, radiation, telemedicine, countermeasures and biomedical digital twins.

Related research: [Space radiation protection and radiobiology (DOC-09)](DOC-09-space-radiation-protection-radiobiology.md); [Orbital space stations and microgravity (DOC-25)](DOC-25-orbital-space-stations-microgravity-technologies.md).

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

Human studies require appropriate oversight, calibrated measurements, consent and documented exposure conditions. See the [VR and human interfaces framework](DOC-08-virtual-reality-extended-reality-human-interfaces.md).

### Motigravity: from space-simulation research to gait research

The Motigravity research line illustrates the transfer of space-simulation technology to terrestrial biomedical research. The platform is documented in the 2017 AHFE contribution [P03](RESEARCH-HERITAGE.md#p03); the 2026 study identifies Aldebran Srl as the system developer. The supplied rendering shows a Motigravity design representation; it is not a photograph of the exact equipment configuration used in the studies.

```{figure} assets/technology/immersive-research/motigravity-design.webp
:alt: Original design rendering of Motigravity equipment with base, upright structure and support rails
:width: 100%
:align: center

**Motigravity.** Original design rendering supplied by the programme. Experimental configurations and equipment details are documented separately in the papers.
```

#### Published research and limitations

- **2020 - Pilot feasibility study (P11).** Brandín-De la Cruz, N.; Secorro, N.; Calvo, S.; Benyoucef, Y.; Herrero, P.; Bellosta-López, P. *Immersive virtual reality and antigravity treadmill training for gait rehabilitation in Parkinson's disease: a pilot and feasibility study*. Revista de Neurología, 71(12), 447-454. [DOI: 10.33588/rn.7112.2020352](https://doi.org/10.33588/rn.7112.2020352). Twelve participants enrolled and nine completed the pre-post intervention; the authors reported preliminary changes in gait, balance and quality of life. The uncontrolled small pilot cannot establish comparative efficacy. The paper acknowledges Aldebran for providing equipment and Cross4Health for project support.
- **2025 - Wearable sensors and AI (P23).** Benyoucef, Y.; Melliti, I.; Harmouch, J.; Asadi, B.; Del Mastro, A.; Lapuente-Hernández, D.; Herrero, P. *Wearable Sensors and Artificial Intelligence for the Diagnosis of Parkinson's Disease*. Journal of Clinical Medicine, 14(12), 4207. [DOI: 10.3390/jcm14124207](https://doi.org/10.3390/jcm14124207). The nine-person dataset (eight with Parkinson's disease and one healthy control) was used to investigate internally reproducible movement classification with inertial sensors and AI; it did not demonstrate generalization to unseen subjects.
- **2026 - Selective motor entropy modulation (P26).** Benyoucef, Y.; Harmouch, J.; Asadi, B.; Melliti, I.; Del Mastro, A.; Herrero, P.; Carcasona-Otal, A.; Lapuente-Hernández, D. *Selective Motor Entropy Modulation and Targeted Augmentation for the Identification of Parkinsonian Gait Patterns Using Multimodal Gait Analysis*. Life, 16(2), 193. [DOI: 10.3390/life16020193](https://doi.org/10.3390/life16020193). The study used eight participants with Parkinsonian gait and 48 healthy controls with inertial sensors on Motigravity. Selective augmentation of pathological recordings achieved 94.1% classification accuracy and AUC 0.97 within the study's evaluation. The authors explicitly call for disease-control cohorts and subject-independent validation; this is methodological proof of concept, not a validated diagnostic test.

This research is relevant to future human-movement assessment, rehabilitation research and space-medicine countermeasure studies, while keeping terrestrial clinical research separate from astronaut health or spaceflight validation. No individual patient data are published here. The original journal PDF of the 2020 paper was reviewed for bibliographic and acknowledgement details; the DOI is provided rather than redistributing the copyrighted journal file.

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

## Motigravity demonstration video

[Motigravity](https://www.youtube.com/watch?v=0YQ-6MM572M) shows the system as a demonstration. For experimental configurations, study populations and findings, refer to the publications cited above.

## Selected scientific heritage

These references connect the research area to the programme’s scientific literature. The [research register](RESEARCH-HERITAGE.md) records the source and bibliographic status of each entry. Relevance does not establish implementation, qualification or endorsement.

- [**P26**](RESEARCH-HERITAGE.md#p26) — Benyoucef, Y.; Harmouch, J.; Asadi, B.; Melliti, I.; Del Mastro, A.; et al. Selective Motor Entropy Modulation and Targeted Augmentation for the Identification of Parkinsonian Gait Patterns Using Multimodal Gait Analysis. *Life*, 16(2), 193 (2026).
- [**P23**](RESEARCH-HERITAGE.md#p23) — Benyoucef, Y.; Melliti, I.; Harmouch, J.; Asadi, B.; Del Mastro, A.; et al. Wearable Sensors and Artificial Intelligence for the Diagnosis of Parkinson's Disease. *Journal of Clinical Medicine*, 14(12), 4207 (2025).
- [**P11**](RESEARCH-HERITAGE.md#p11) — Brandín-De la Cruz, N.; et al. Immersive Virtual Reality and Antigravity Treadmill Training for Gait Rehabilitation in Parkinson's Disease: A Pilot and Feasibility Study. *Revista de Neurología*, 71(12), 447–454 (2020). Related research reference.
- [**P08**](RESEARCH-HERITAGE.md#p08) — Alcibiade, A.; Del Mastro, A.; Schlacht, I. L.; Monaco, F.; et al. Stress and Human Factors From Antarctica to Mars. AHFE 2018 proceedings, *Advances in Intelligent Systems and Computing*, 786, 183–194 (2019).
- [**P06**](RESEARCH-HERITAGE.md#p06) — Moon Gait: Investigating Walk Patterns in Reduced Gravity. Schlacht, Rittweger, Mukadam et al., IAC 2017.
- [**P02**](RESEARCH-HERITAGE.md#p02) — Human Factors for Mars. I. L. Schlacht, A. Del Mastro, AHFE 2016. (Record pending review.)

## Historical technical evidence

![Historical health monitoring software layers](assets/heritage/Layers.png)

*Historical health monitoring software layers. Source: Mario Tambos (2014), [original archived document](https://github.com/mars-planet/mars_city/blob/master/servers/health_monitor/doc/sad.rst), [original figure](https://github.com/mars-planet/mars_city/blob/master/servers/health_monitor/doc/images/Layers.png). Reproduced unchanged from the historical public archive; original attribution and applicable rights retained. The figure documents the historical design, not present-day operational or flight readiness.*

## Mission photographs and operational records

[SMOPS 2022 — Space Medicine Operations](missions/SMOPS-2022.md): original photographs from the MDRS analog mission and links to the official Crew 245 mission documentation.

[BG-Suit — Canada glacier field test, 2025](missions/BG-Suit-Canada-2025.md): original photographs from field testing with analog astronaut Nadia Maarouf in a Canadian glacier environment.
