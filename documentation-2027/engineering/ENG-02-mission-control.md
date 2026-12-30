---
myst:
  html_meta:
    description: "Engineering reference for mission control and telemetry: time-series comparison, synthetic observations, Tango Controls and model verification workflows."
    "property=og:title": "ENG-02 — Mission control, telemetry and Tango Controls"
    "property=og:description": "Engineering reference for mission control and telemetry: time-series comparison, synthetic observations, Tango Controls and model verification workflows."
---

# ENG-02 — Mission control, telemetry and Tango Controls

**Public engineering reference | Related: DOC-03, DOC-04, DOC-05**

**Research focus.** Engineering reference for mission control and telemetry: time-series comparison, synthetic observations, Tango Controls and model verification workflows.

Related research: [Mission operations control centre (MOCC) (DOC-04)](../DOC-04-mission-operations-control-center.md); [Multidisciplinary model verification (ENG-07)](ENG-07-model-verification.md).

## 1. From functional architecture to operational research

The 2015 MARS CITY High Level Design separates Planning, Operations, Resources, Telemetry and Commands. The 2023 Martian Mission Control study continues the investigation of mission operations in interplanetary environments. Engineering estimates, synthetic signals and experimental instrumentation can now be studied using that functional decomposition without changing the responsibility of each subsystem.

![Five MOCC subsystems, engineering models and supervised experimental infrastructure](../assets/diagrams/ENG-02-mocc.svg)

*Figure 1. Functional development of the five-subsystem MOCC design. Engineering models provide predicted resource use; telemetry provides measured or simulated observations. Commands to physical equipment require a separate authorized path. Conceptual architecture.*

| MOCC function | Engineering and experimental role |
| --- | --- |
| Planning | Define tasks, intervals, dependencies and expected resource requirements. |
| Resources | Associate assets, capabilities, consumables and model versions with tasks. |
| Operations | Compare planned outcomes and observations; assess deviations and decisions. |
| Telemetry | Collect, label, correlate, replay and aggregate observations. |
| Commands | Validate, authorize, dispatch and record permitted actions. |

## 2. Synthetic observations and digital twins

Synthetic telemetry separates software verification from experimental instrumentation. A simple test signal is

```{math}
x(t)=x_0+A\sin(2\pi t/T+\phi)+f(t),
```

where $x_0$ is a baseline, $A$ is amplitude in the same units as $x$, $T$ is period, $\phi$ is phase, and $f(t)$ is a deliberately defined perturbation. For example, a bench power signal $x_0=100$ W, $A=10$ W, $T=60$ s, $\phi=0$ and $f=0$ yields 110 W at 15 s and 90 W at 45 s. A step perturbation can test detection and replay. This arbitrary signal is not a physiological or equipment response model.

## 3. Time-series calculations

For piecewise constant sampled power, with $P$ in kW and $\Delta t$ in hours,

```{math}
E\simeq\sum_k P_k\Delta t_k\quad[\mathrm{kWh}].
```

For paired predicted and observed values on aligned time intervals, a useful additional verification metric is

```{math}
r_k=y_{\rm model,k}-y_{\rm obs,k},\qquad
\mathrm{RMSE}=\sqrt{\frac{1}{N}\sum_{k=1}^{N}r_k^2}.
```

A paired difference does not establish causality; calibration, uncertainty and time alignment matter. Missing values must not silently become zero.

Common metadata for interoperable research observations consists of asset identity, parameter and unit, source and timestamp (including time reference), quality, measurement or simulation status, and model or calibration version. These are conceptual information categories, not an interface specification. A twin may display engineering predictions and telemetry together, but it does not automatically represent a validated physical twin.

## 4. Where Tango Controls remains relevant

The 2015 implementation documentation selects Tango for internal communications. Its device-oriented model is still a relevant candidate for distributed terrestrial research instrumentation, especially when diverse equipment needs a unified supervisory interface. Tango device servers expose attributes (observations or parameters), commands (device-level actions) and events (updates). A device registry and appropriate adapters can connect them to the MOCC resource and telemetry services.

![Tango device servers as a candidate interface between bench instruments and MOCC](../assets/diagrams/ENG-02-tango.svg)

*Figure 2. The device-control layer remains distinct from the engineering simulation and mission data layers. Dashed supervisory command paths are conditional on authorization and independent local safeguards.*

| Research situation | Possible Tango role | Integration boundary |
| --- | --- | --- |
| Analog habitat and ECLSS test bench | Environmental sensors, pumps, meters, status and supervised non-safety setpoints | PLC or local controllers enforce process and safety logic. |
| Controlled-environment agriculture | Light, temperature, humidity, environmental and power instrumentation | Retain local equipment protections and calibrated experiment logging. |
| Radiation experiments | Read dosimeters, beamline test instrumentation and acquisition status, where supported | Tango is not a dosimetry or transport model; facility restrictions and local protection govern. |
| Casnigo mine and analog robotics | Aggregate rover status, communications test instruments, environmental observations and test-bench interfaces | ROS 2 or native controllers retain robot movement control; intermittent links require local autonomy and buffering. |
| Structural and materials testing | Instrument strain, displacement, temperature and test machine data | Stand-alone certified limits and test procedures govern hazardous equipment. |
| Remote scientific facilities and educational simulators | Distributed observations and replay; mock devices for bench integration | Simulated device namespaces and networks stay isolated from physical commands. |

For a purely numerical design calculation, Tango is usually unnecessary. For long-delay space communications it is not a substitute for delay-tolerant networking, an onboard controller or autonomous safety. A candidate gateway may expose selected telemetry to dashboards such as NASA Open MCT; Open MCT provides mission-data visualization, not the complete MOCC command or planning logic. The research framework does not claim that these interfaces are currently deployed.

## 5. Integration and validation path

1. Inventory available device interfaces; evaluate protocol, driver, supported software versions and maintenance.
2. Begin with simulated and read-only devices; compare labelled telemetry, timestamp quality and availability.
3. Evaluate one non-hazardous bench instrument under an isolated, supervised test configuration.
4. Verify response to disconnects, stale data, duplicate or expired requests, and restart/recovery.
5. For any write path, implement explicit authorization, audit, independent local interlocks and a fail-safe design validated by the responsible facility. Evaluate security controls outside the device middleware, including segmented networks, secure gateways and appropriate identity management. Tango Access Control alone does not provide encrypted communication or strong authentication.
6. Extend to additional equipment only after documented acceptance.

## References

- [MOCC design, 2015](https://github.com/marscity/mars_city/blob/master/MOCC/docs/MOCC_design.rst) and [implementation documentation](https://github.com/marscity/mars_city/blob/master/MOCC/docs/MOCC_implementation.rst).
- [DOC-04 — MOCC](../DOC-04-mission-operations-control-center.md), including the 2015 subsystem and telemetry diagrams.
- [Tango Controls — core servers and access control](https://www.tango-controls.org/developers/coreservers/).
- [Tango Controls project](https://www.tango-controls.org/).
- [NASA — Open Mission Control Technologies](https://ammos.nasa.gov/openmct/).
- [DOC-14 — ISRU and space mining](../DOC-14-isru-space-mining-industrial-technologies.md) and [DOC-20 — Telecommunications](../DOC-20-space-telecommunications-connectivity.md).
