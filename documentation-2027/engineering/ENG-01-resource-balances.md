---
myst:
  html_meta:
    description: "First-order habitat resource balance calculations for oxygen, carbon dioxide, water and bioregenerative life support, with synthetic examples and verification limits."
    "property=og:title": "ENG-01 — Habitat resource balances and bioregenerative life support"
    "property=og:description": "First-order habitat resource balance calculations for oxygen, carbon dioxide, water and bioregenerative life support, with synthetic examples and verification limits."
---

# ENG-01 — Habitat resource balances and bioregenerative life support

**Public engineering reference | Related: DOC-11, DOC-05, DOC-04**

**Research focus.** First-order habitat resource balance calculations for oxygen, carbon dioxide, water and bioregenerative life support, with synthetic examples and verification limits.

Related research: [Environmental control and life support (ECLSS) (DOC-11)](../DOC-11-environmental-control-life-support-systems.md); [Space agriculture calculations (ENG-03)](ENG-03-space-agriculture.md).

## 1. Research connection

The habitat monitoring and MOCC resource-management studies define the need to associate available resources, measurements and mission activities. A quantitative resource balance extends that work from observation towards scenario assessment. This also provides a framework for investigating exchanges between mechanical ECLSS, consumables, crew activities and plant systems. SIMOC is an independent example of habitat resource-exchange modelling, useful for comparative research; no software integration or equivalence of validation is implied.

![Resource exchanges between habitat inventory, crew, mechanical recovery and agriculture](../assets/diagrams/ENG-01-balances.svg)

## 2. Conservation of a resource

For a well-defined inventory of species or material, over a discrete interval:

```{math}
M_{k+1}=M_k+(q_{\rm in}+q_{\rm gen}-q_{\rm cons}-q_{\rm loss}-q_{\rm out})\Delta t.
```

| Symbol | Definition | Unit |
| --- | --- | --- |
| $M_k$ | Tracked inventory at step $k$ | kg |
| $q_{\rm in},q_{\rm gen}$ | External supply and generation | kg/day |
| $q_{\rm cons},q_{\rm loss},q_{\rm out}$ | Consumption, leakage and export | kg/day |
| $\Delta t$ | Calculation interval | day |

Treat each substance separately. A negative candidate inventory identifies an unmet demand rather than a physical negative mass. Keep recovery and fresh supply separate; limit recovery credits to the available stream and its verified capacity.

## 3. Oxygen and water

Let $n$ represent model occupants; $r_{O_2}$ their assumed daily oxygen demand; $P_{O_2}$ the estimated plant oxygen production; and $f$ a dimensionless credit factor between zero and one. A simplified external oxygen requirement is

```{math}
q_{O_2,\rm external}=\max(0,nr_{O_2}-fP_{O_2}).
```

A first-pass fresh water make-up estimate, when $r_w$ is expressed per occupant in L/day, $\eta_w$ is the effective recovery fraction and $Q_{\rm plants}$ is **net** additional make-up in L/day, is

```{math}
Q_{w,\rm makeup}=nr_w(1-\eta_w)+Q_{\rm plants}.
```

Water must be accounted for as either mass or volume consistently.

## 4. Carbon dioxide and mixed volume

A simplified model credits plant uptake up to the assumed crew production, and estimates excess CO₂ after mechanical scrubbing:

```{math}
q_{CO_2,\rm excess}=nr_{CO_2}-\min(nr_{CO_2},fP_{CO_2})-q_{\rm scrub}.
```

For an excess accumulation $\Delta m$ in a uniformly mixed volume $V$ at approximately constant absolute pressure $p$ and temperature $T$, the ideal gas estimate is

```{math}
\Delta C_{\rm ppmv}=10^6\frac{\Delta m}{M_{CO_2}}\frac{RT}{pV}.
```

Use $M_{CO_2}=0.04401$ kg/mol, $R=8.31446$ J/(mol K), $T$ in K, $p$ in Pa and $V$ in m³. This is a small-concentration increment above a specified initial composition, not a model of changing total pressure, oxygen partial pressure or flow distribution. An excess-only model can bound accumulated excess at zero; it does not predict concentrations below the initial reference.

## 5. Arithmetic check

The input rates below are arbitrary illustrative values, not physiological or operational design requirements.

| Calculation | Assumed inputs | Result |
| --- | --- | --- |
| Oxygen requirement | Three model occupants × 0.70 kg/day; credited generation 0.35 kg/day | 1.75 kg/day |
| Oxygen inventory after 2 days | Initial 10 kg; no further supply | 6.50 kg |
| Fresh water | Three × 6 L/day, 75% recovery, 2 L/day net plants | 6.50 L/day |
| CO₂ increment | Extra 0.020 kg, 50 m³, 293 K, 100 kPa | About 221 ppmv above reference |

For the CO₂ example the initial concentration is unspecified, so the result is an increment, not a total.

## 6. Verification and limitations

Check dimension consistency, zero-occupant and zero-recovery cases, inventory depletion and mass conservation. Compare estimates with controlled measurements, with appropriate uncertainty and calibration. Real ECLSS must account for pressure control, trace contaminants, humidity, ventilation, water quality, equipment reliability and qualified safety systems. Plant credit is a simplified estimate, not guaranteed life support. See [space agriculture](ENG-03-space-agriculture.md), [energy budgets](ENG-06-thermal-energy.md) and [monitoring](ENG-02-mission-control.md).

## References

- [NASA — Environmental Control and Life Support Systems](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss/).
- [SIMOC — habitat simulation and resource exchange](https://simoc.space/simoc/).
- [DOC-11 — Environmental control and life support](../DOC-11-environmental-control-life-support-systems.md).
- [DOC-05 — Habitat engineering and monitoring](../DOC-05-habitat-engineering-monitoring-digital-twins.md).
