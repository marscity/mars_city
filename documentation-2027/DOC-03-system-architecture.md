# MARS CITY — DOC-03 System Architecture

Revision 0.1 — Public draft. Proposed architecture, not a deployed system.

## Heritage
The program traces its origins to 2010 according to project leadership; software development is documented from 2013. The historical MOCC architecture defines Planning, Operations, Resources, Telemetry and Commands.

## Target architecture
1. Physical systems: habitats, suits, sensors, robots and industrial equipment.
2. Connectivity: device adapters, Tango interoperability, messaging, delay-tolerant links.
3. Data services: device registry, telemetry, time-series storage, provenance and access control.
4. Engineering and simulation: analogs.design, architecture, radiation, life support, biology, medicine, ISRU and industrial processes.
5. Mission operations: planning, execution supervision, resources, telemetry and commands.
6. Human interfaces: dashboards, XR, digital twins and scientific interfaces.

## Integration contracts
Version interfaces; specify units, timestamps, quality flags and simulation provenance. Separate simulated and physical commands. Require authorization and human oversight for safety-critical operations. Restrict medical data access. Use modular adapters.

## Validation roadmap
Inventory legacy components, define interface contracts, implement simulated telemetry, connect mission operations and engineering models, then validate physical adapters under controlled conditions. Assess cybersecurity, failure modes and reproducibility before deployment.

## Sources
- [Historical MOCC design](../MOCC/docs/MOCC_design.rst)
- [Historical MOCC implementation](../MOCC/docs/MOCC_implementation.rst)

Preserve original copyright, licenses and attribution. New proprietary implementations belong in separate private repositories.
