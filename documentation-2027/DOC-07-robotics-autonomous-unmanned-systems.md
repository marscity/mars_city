# MARS CITY — Robotics, Autonomous and Unmanned Systems
DOC-07 | Revision 1.0 draft | Public

## 1. Scope and heritage
Develop a civil scientific and industrial robotics research framework for planetary exploration and terrestrial analog missions. The historical MOCC design (2015) identifies rovers as composite actors and observers and defines resources, telemetry, commands and mission planning. Historical robotics implementations require further inventory and verification. The program traces its origins to 2010 according to project leadership; software development is documented from 2013.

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

## 5. analogs.design integration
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
ROB-05 integrate analogs.design terrain and robot models.
ROB-06 evaluate GNSS-denied navigation and underground communications.
ROB-07 evaluate cooperative ground-air missions.
ROB-08 develop supervised ISRU and manipulation experiments.
ROB-09 validate authorized field trials and publish approved benchmarks.

## 11. References and attribution
- [Historical MOCC design](../MOCC/docs/MOCC_design.rst), Mario Tambos, 2015.
- [DOC-04 MOCC](DOC-04-mission-operations-control-center.md).
- [DOC-05 Habitat Engineering](DOC-05-habitat-engineering-monitoring-digital-twins.md).
- [Community hub](community/README.md).

Preserve historical copyright, licenses and contributor attribution. New proprietary implementations remain separate. This is a proposed research baseline, not a deployment record.
