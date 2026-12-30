---
myst:
  html_meta:
    description: "A public engineering reference for multidisciplinary habitat model integration, conservation checks, data exchange, verification cases and experimental testing."
    "property=og:title": "ENG-07 — Multidisciplinary model integration and verification"
    "property=og:description": "A public engineering reference for multidisciplinary habitat model integration, conservation checks, data exchange, verification cases and experimental testing."
---

# ENG-07 — Multidisciplinary model integration and verification

**Public engineering reference | Related: DOC-03, DOC-04, DOC-05, DOC-15**

**Research focus.** A public engineering reference for multidisciplinary habitat model integration, conservation checks, data exchange, verification cases and experimental testing.

Related research: [Space systems engineering architecture (DOC-03)](../DOC-03-system-architecture.md); [Terrestrial space analog facilities (DOC-15)](../DOC-15-terrestrial-analog-facilities-experimental-validation.md).

## 1. Integrating the disciplines

The original MOCC functional decomposition and the habitat monitoring studies provide a programme-wide basis for exchanging engineering and experimental information. The calculation series defines a proposed common scientific vocabulary. Individual models can be verified separately before their interactions are investigated in controlled experiments.

![Geometry informs material, thermal and resource models; test observations inform mission assessment and model revision](../assets/diagrams/ENG-07-verification.svg)

## 2. Conceptual exchange quantities

| From | To | Example exchanged quantity |
| --- | --- | --- |
| Geometry | ECLSS; thermal; materials; radiation assessment | Volume, area, layer dimensions and material properties |
| Agriculture | ECLSS | Estimated net oxygen generation, CO₂ uptake and water make-up |
| Agriculture and ECLSS | Energy bookkeeping | Electrical demand and duty cycle |
| Thermal model | Energy bookkeeping | Heating/cooling energy demand |
| Energy model | Mission planning | Energy inventory and predicted unserved demand |
| External radiation analysis | Mission planning | Compatible dose quantity and its uncertainty |
| Experiment or synthetic telemetry | MOCC Operations | Time-aligned observations and quality metadata |
| MOCC Operations | Engineering review | Discrepancies, test anomalies and revised assumptions |

These are conceptual interfaces, not an implemented coupling contract. Temporal scales differ: a daily biomass balance cannot resolve second-by-second atmosphere or electrical transients. Convert rates and time intervals explicitly. Independent simple models do not establish closed-loop dynamics or predict system-wide safety.

## 3. Conservation and verification cases

For a generic extensive quantity $S$ and input/output flows expressed in consistent units, the balance residual is

```{math}
\varepsilon_S=S_{k+1}-S_k-(S_{\rm in}-S_{\rm out}).
```

Here the in/out quantities are integrated over the interval, including all accounted sources and sinks. For example, synthetic energy bookkeeping with initial stored energy 10 kWh, net addition 1.8 kWh and net removal 1.25 kWh predicts 10.55 kWh. Substituting these into the expression yields a zero arithmetic residual. For an experimental measurement, a nonzero residual may indicate uncertainty, model simplification or an unaccounted path, not necessarily a failure.

| Case | Expected mathematical property |
| --- | --- |
| Zero rate or duration | No change of the affected inventory |
| Recovery | No credit exceeding the accounted recoverable stream |
| Geometry | Known closed-form volume and surface area |
| Radiation | Matching quantity and units before adding or comparing results |
| Heat transfer | Zero wall conduction at zero temperature difference |
| Electrical balance | Energy conservation with losses and curtailment explicitly represented |
| Telemetry | Timestamp, source and simulated/physical mode remain identifiable on replay |

## 4. From calculation to experiment

Define the question and model assumptions, confirm dimensions and numerical checks, compare against independent methods, define measurable outcomes, and then perform an approved, supervised experiment. Retain the baseline, test configuration, measurements, uncertainty and review decisions. Historical and ongoing mission records help identify representative use cases; a documented activity does not by itself validate a quantitative model.

Tango Controls may be evaluated for instrumentation access when the experiment involves distributed physical devices. A numerical benchmark needs no physical control middleware. Read-only observation and synthetic replay are appropriate first steps. See [ENG-02 — mission control and Tango Controls](ENG-02-mission-control.md).

## References

- [DOC-03 — System architecture](../DOC-03-system-architecture.md).
- [DOC-04 — Mission operations control center](../DOC-04-mission-operations-control-center.md).
- [DOC-15 — Terrestrial analog facilities and experimental validation](../DOC-15-terrestrial-analog-facilities-experimental-validation.md).
- [Engineering reference series](README.md).
