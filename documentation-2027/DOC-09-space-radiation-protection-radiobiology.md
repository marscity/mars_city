# MARS CITY — Space Radiation Protection and Radiobiology
DOC-09 | Revision 1.0 draft | Public

## 1. Scope
Develop destination-independent radiation research, engineering and operational capabilities for Earth, Moon and Mars, supporting near-term lunar collaboration and the long-term mars-city.org vision. Mars City Academy Space Radiobiology and Space Radioprotection teaching materials are a proposed knowledge base; their detailed content and reuse permissions require review. Historical radiation-related software remains to be inventoried.

## 2. Radiation environments
Characterize galactic cosmic rays (GCR), solar energetic particles (SEP), trapped radiation where relevant, and secondary particles. Define location, mission phase, solar conditions, atmospheric and surface properties, source spectra and uncertainty. Lunar vacuum and Martian atmospheric transport require different models. Terrestrial analogs reproduce selected experimental conditions, not the full space radiation environment.

## 3. Shielding engineering
Evaluate structural materials, hydrogen-rich materials, water, regolith, multilayer systems, storm shelters and underground habitats. Consider geometry, composition, density, areal density, secondary particle production, mass and structural constraints. Active shielding is a research topic, not a validated operational capability.

## 4. analogs.design integration
Define versioned material libraries, layer stacks, surface habitat geometry, occupancy points, source scenarios and solver adapters. Provide preliminary areal-density calculations separately from validated radiation transport. Report particle spectra, absorbed dose, dose equivalent where justified, uncertainty and model limitations. Do not infer shielding effectiveness from thickness alone. Underground shielding may be evaluated separately with site-specific overburden geometry and composition.

## 5. Computational transport
Evaluate Geant4, FLUKA, PHITS, MCNP, HZETRN, OLTARIS and MULASSIS for relevant particle energies, geometry, access, licensing and validation. No integration is claimed. Use reproducible benchmark cases, versioned physics configurations and cross-code comparisons. A solver result is not automatically a certified protection assessment.

## 6. Radiobiology and medicine
Investigate DNA damage, oxidative stress, cellular responses, tissue effects, carcinogenesis, central nervous system and cardiovascular effects, and interactions with other spaceflight stressors. Distinguish absorbed dose (Gy), dose equivalent (Sv), radiation quality, LET and endpoint-specific RBE. Evaluate biological and operational countermeasures under approved research protocols. No clinical recommendations or individual risk predictions are implied.

## 7. Operational radiation protection and MOCC
Integrate authorized dosimeter telemetry, space-weather observations, quality flags, cumulative exposure records and mission timelines. Evaluate alert workflows, shelter occupancy planning and EVA rescheduling under human supervision. Thresholds require mission-specific approved criteria; no universal safe dose is assumed. Separate measured, forecast and simulated values.

## 8. EVA and electronics
Coordinate with DOC-22 for suit materials, dosimetry and operational exposure research. Evaluate total ionizing dose, displacement damage and single-event effects for electronics, sensors and robotic systems using appropriate component-specific models and tests.

## 9. Experimental validation and collaboration
Evaluate benchmark datasets and potential accelerator collaborations, including NSRL, GSI, HIMAC and CERN where relevant; no partnership is claimed. Use calibrated instruments, documented spectra, uncertainty budgets and independent review. Invite analog teams to share approved environmental measurements, material properties, protocols and reproducible simulation benchmarks. No identifiable or pseudonymized health data in public repositories.

## 10. Roadmap
RAD-01 inventory historical code and teaching references.
RAD-02 define radiation environment and material schemas.
RAD-03 build surface habitat layer-stack and areal-density demonstrator.
RAD-04 select transport solvers and benchmark configurations.
RAD-05 integrate validated transport outputs with analogs.design.
RAD-06 develop simulated dosimetry and MOCC alert workflows.
RAD-07 evaluate radiobiology models and countermeasure research.
RAD-08 evaluate experimental validation and international collaboration.
RAD-09 document uncertainty, limitations and reproducibility.

## 11. Proposed supporting documents
DOC-09-A Radiation Environment and Monitoring.
DOC-09-B Habitat Shielding and Materials.
DOC-09-C Computational Radiation Transport.
DOC-09-D Operational Radiation Protection.
DOC-09-E Experimental Validation and Countermeasures.

## 12. Related documents and status
DOC-04 MOCC; DOC-05 Habitat Engineering; DOC-06 Space Medicine; DOC-13 analogs.design; DOC-14 ISRU; DOC-21 Space Architecture; DOC-22 Space Suits; DOC-24 Open Science.
[Earth Moon Mars program vision](PROGRAM-VISION-earth-moon-mars.md).
[Community hub](community/README.md).
Preserve historical attribution and licensing. This is a proposed research baseline, not a validated radiation protection system or flight qualification record.
