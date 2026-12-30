---
myst:
  html_meta:
    description: "Conceptual habitat thermal and electrical energy balance calculations for conduction, heating and cooling, generation and battery storage, with synthetic examples."
    "property=og:title": "ENG-06 — Thermal and electrical energy balances"
    "property=og:description": "Conceptual habitat thermal and electrical energy balance calculations for conduction, heating and cooling, generation and battery storage, with synthetic examples."
---

# ENG-06 — Thermal and electrical energy balances

**Public engineering reference | Related: DOC-05, DOC-21, DOC-11**

**Research focus.** Conceptual habitat thermal and electrical energy balance calculations for conduction, heating and cooling, generation and battery storage, with synthetic examples.

Related research: [Habitat engineering and digital twins (DOC-05)](../DOC-05-habitat-engineering-monitoring-digital-twins.md); [Habitat resource balances (ENG-01)](ENG-01-resource-balances.md).

## 1. Research connection

Habitat monitoring, mission-planning and architecture studies meet in the energy budget. Estimated conduction loads, environmental control, agriculture and electrical equipment demands inform resource planning and test-bench studies.

![Heat transfer through wall layers, generation and storage connected to equipment loads and monitoring](../assets/diagrams/ENG-06-energy.svg)

## 2. Steady plane-wall conduction

For layers of thickness $t_i$ in m and thermal conductivity $k_i$ in W/(m K), the area-specific conduction resistance and overall conductance of the ideal stack are

```{math}
R''=\sum_i\frac{t_i}{k_i}\quad[\mathrm{m^2 K/W}],\qquad U=\frac{1}{R''}.
```

For common area $A$, inner and outer temperatures $T_i,T_o$, the signed outward heat rate is

```{math}
\dot Q=UA(T_i-T_o)\quad[\mathrm W].
```

This steady one-dimensional model omits surface films, thermal bridges, radiative exchange, heat capacity, vacuum interfaces and solar loading. A real habitat thermal balance needs additional terms and boundary conditions. It is not a space-vacuum heat-loss model.

Ideal steady radial conduction through a homogeneous cylindrical annulus, length $L$, conductivity $k$, radii $r,R$, has total thermal resistance

```{math}
R_{\rm side}=\frac{\ln(R/r)}{2\pi Lk}\quad[\mathrm{K/W}].
```

The inner and outer surface temperatures determine the radial heat flow. Ends and edge effects must be treated separately; do not combine this total resistance directly with area-specific plane-wall resistance.

## 3. Heating and cooling estimation

Using consistent kW units for signed loss $Q_l$ and internal gains $Q_g$, an ideal steady balance is

```{math}
Q_h=\max(0,Q_l-Q_g),\quad Q_c=\max(0,Q_g-Q_l).
```

With specified positive coefficients of performance for heating and cooling,

```{math}
P_{\rm HVAC}=Q_h/COP_h+Q_c/COP_c.
```

It does not model ventilation, moisture, electrical transients or equipment sizing.

## 4. Generation and battery energy

For incident irradiance $G$ (W/m²), array area $A_{PV}$, efficiency $\eta$ and dimensionless derating factor $d$,

```{math}
P_{\rm PV}=\frac{A_{PV}G\eta d}{1000}\quad[\mathrm{kW}].
```

This is instantaneous power, not daily energy. A simple synthetic daylight profile is suitable for testing arithmetic, not predicting lunar or Martian illumination. Actual illumination, orientation, shadows, dust and environment require independent modelling.

For nonnegative charging and discharging powers, conversion efficiencies $\eta_c,\eta_d$ and hours $\Delta t$,

```{math}
E_{k+1}=E_k+(\eta_cP_c-P_d/\eta_d)\Delta t.
```

Storage is bounded by verified energy and power limits; accounting for curtailed generation and unserved demand avoids artificial creation of energy. A conceptual bus balance, with all terms in kW, is

```{math}
P_{\rm PV}+P_{\rm backup}+P_d+P_{\rm unserved}
=P_{\rm load}+P_c+P_{\rm curtailed}.
```

An unserved-load term indicates a shortfall, not real electricity generation. Integration of that term over time gives the energy shortfall.

## 5. Arithmetic check

| Calculation | Synthetic inputs | Result |
| --- | --- | --- |
| Wall conduction | $t=0.12$ m, $k=0.04$ W/(m K), 24 m², 15 K difference | $R''=3$ m² K/W; outward heat 120 W |
| Peak solar power at assigned irradiance | 30 m², 600 W/m², efficiency 0.20, derating 0.90 | 3.24 kW |
| Battery charge | 2 kW, efficiency 0.90, 1 h, initial 10 kWh | 11.80 kWh before capacity limits |
| Battery discharge | 1 kW, efficiency 0.80, 1 h from 11.80 kWh | 10.55 kWh |

None of these input sets describes a particular facility, equipment specification or validated operational scenario.

## 6. Verification

Check zero temperature differences, zero irradiance, battery bounds, conservation and dimensional consistency. Compare model predictions with calibrated metering and instrumented heat-transfer experiments. Where power is insufficient, investigate system-level consequences separately; this bookkeeping model does not automatically alter life-support or biological performance. See [ENG-03](ENG-03-space-agriculture.md) and [ENG-07](ENG-07-model-verification.md).

## References

- Incropera et al., *Fundamentals of Heat and Mass Transfer*, conductive thermal resistance.
- Duffie and Beckman, *Solar Engineering of Thermal Processes*, solar energy balances.
- [DOC-05 — Habitat engineering and digital twins](../DOC-05-habitat-engineering-monitoring-digital-twins.md).
