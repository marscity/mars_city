# MARS CITY — Habitat Engineering, Monitoring and Digital Twins

DOC-05 | Revision 1.0 draft | Public | References: DOC-01 to DOC-04

## 1. Purpose
Define the proposed integrated habitat engineering and monitoring architecture connecting physical analog facilities, simulation, analogs.design and mission operations. The program traces its origins to 2010 according to project leadership; software development is documented from 2013.

## 2. Historical foundation
The Software Architecture Document for the Habitat Monitoring and Alarming Interface (Ambar Mehrotra, 25 May 2015) specifies centralized monitoring, sensor data retrieval, alarm retrieval, adding Tango devices by address and detailed device views. It envisages a Python 2, Ubuntu, PyQt and PyTango implementation, using PANIC for alarm information, with a health monitoring sub-GUI for EVA biosensors. These are documented design requirements, not evidence of complete implementation.

## 3. Target architecture
Physical and simulated assets connect via device adapters to telemetry services. A versioned asset registry associates devices with habitat modules and engineering models. A digital twin core maintains geometry, configuration, observations and model state. analogs.design supplies engineering and simulation interfaces; the MOCC supplies operational planning, supervision and authorized command workflows. Dashboards and immersive interfaces present data according to user roles.

## 4. Habitat typologies
Surface lunar and Martian habitats, underground facilities, modular and inflatable structures, terrestrial analog stations, underwater habitats and pool-based training environments. Environmental assumptions shall be explicit; terrestrial analogs do not reproduce all extraterrestrial conditions.

## 5. Engineering domains
Space architecture and parametric design; structural and thermal engineering; radiation shielding and multilayer materials; environmental control and life support; energy and resource budgets; crew health; space agriculture; biotechnology and biomanufacturing; ISRU and industrial processes; telecommunications; robotics; space suits and EVA. Models shall expose assumptions, units, validity limits and uncertainty. Safety-critical engineering requires independent verification.

## 6. Digital asset model
Each asset shall have a stable identifier, parent habitat/module, geometry reference, configuration version, capabilities, telemetry schema, units, source, timestamp, quality and operational state. Separate measured, simulated and predicted values. Record calibration and model provenance. A static 3D model is not by itself a validated digital twin.

## 7. Monitoring and alarms
Preserve historical use cases: retrieve sensor history, retrieve alarms, register devices and inspect detailed data. Add live telemetry, historical replay, trend visualization, stale-data indicators, alarm severity, acknowledgement and audit history. Define alarm thresholds per validated experiment; avoid treating missing data as normal. Protect biomedical data through role-based access and data minimization.

## 8. analogs.design integration
Support parametric exterior and interior design, floor plans, terrain, walkthroughs and import of compatible 3D assets. Associate equipment and sensor points with geometry. Exchange versioned scenario definitions, engineering model outputs and resource budgets. Candidate simulation modules include radiation transport, thermal analysis, structural analysis, life support, agriculture and ISRU. Solver selection and validation remain future work.

## 9. MOCC integration
Expose authorized telemetry and asset state to the five MOCC subsystems. Link mission steps to assets and expected outcomes. Support simulated mission execution, anomaly detection and replay. Physical commands require separate authorization, local safeguards and independent safety interlocks. NASA Open MCT is a candidate visualization interface.

## 10. Experimental validation
Use simulation-only scenarios first, then controlled sensor testbeds and authorized terrestrial analog facilities. Test schema compatibility, unit conversions, sensor loss, alarm behavior, synchronization, model accuracy, data access and reproducibility. Underground experiments depend on site availability and authorization. No spaceflight qualification or operational readiness is claimed.

## 11. Development roadmap
HAB-01: inventory historical habitat monitoring code and dependencies.
HAB-02: define habitat and asset data model.
HAB-03: implement simulated habitat telemetry and alarm demonstrator.
HAB-04: bind telemetry to 3D geometry in analogs.design.
HAB-05: integrate MOCC dashboards and mission replay.
HAB-06: integrate validated engineering models, including radiation protection.
HAB-07: evaluate immersive walkthrough and equipment inspection.
HAB-08: validate physical sensor adapters in controlled experiments.
HAB-09: evaluate integrated analog facility demonstrator.

## 12. References and attribution
- [Historical Habitat Monitoring Architecture](../servers/habitat_monitor/doc/sad.rst), Ambar Mehrotra, 2015-05-25.
- [Historical MOCC Design](../MOCC/docs/MOCC_design.rst), Mario Tambos, 2015-06-16.
- [DOC-04 MOCC](DOC-04-mission-operations-control-center.md).

Preserve historical documents, copyright, licenses and contributor attribution. New proprietary implementations shall be managed separately. This document is a proposed design baseline.
