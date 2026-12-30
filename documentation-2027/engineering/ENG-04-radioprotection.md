---
myst:
  html_meta:
    description: "Introductory space radiation shielding calculations for material areal density and exposure accounting; distinguish arithmetic examples from validated radiation transport."
    "property=og:title": "ENG-04 — Space radioprotection: materials and exposure accounting"
    "property=og:description": "Introductory space radiation shielding calculations for material areal density and exposure accounting; distinguish arithmetic examples from validated radiation transport."
---

# ENG-04 — Space radioprotection: materials and exposure accounting

**Public engineering reference | Related: DOC-09, DOC-21**

**Research focus.** Introductory space radiation shielding calculations for material areal density and exposure accounting; distinguish arithmetic examples from validated radiation transport.

Related research: [Space radiation protection and radiobiology (DOC-09)](../DOC-09-space-radiation-protection-radiobiology.md); [Habitat structural screening (ENG-05)](ENG-05-space-architecture.md).

## 1. Research connection

The MARS CITY research programme identifies radiation among the central challenges for space habitation. Architecture, materials and exposure studies therefore require a consistent account of shielding geometry, the radiation environment and independently determined radiation quantities. These relationships support comparative research, not occupational or clinical decisions.

![Shielding geometry and radiation environment fed to an independent transport calculation, then scenario exposure accounting](../assets/diagrams/ENG-04-radiation.svg)

## 2. Areal density and material mass

For planar layers, thickness $t_i$ in m and density $\rho_i$ in kg/m³:

```{math}
\Sigma_m=\sum_i\rho_i t_i\quad[\mathrm{kg/m^2}],\qquad
\Sigma_{\rm g/cm^2}=\frac{\Sigma_m}{10}.
```

For a constant covered area $A$ in m², $m=A\Sigma_m$ kg. Curved shells or local shields need their actual volumes and ray-path geometry.

## 3. External transport analysis

Areal density is a material-inventory descriptor, not a dose predictor. Radiation transport requires source spectra and angular distributions (including galactic cosmic rays and possible solar particle events), geometry, composition, secondary particle production and a defined scoring target. Lunar and Martian surface conditions are distinct. OLTARIS and Geant4 are examples of independent transport tools for specialist analyses. Record their version, assumptions, particle/energy distributions, scoring location, quantity, units and uncertainty. No specific transport solver or attenuation law is asserted here.

## 4. Consistent exposure accounting

Given an externally established scenario-average background dose rate $\dot D$ and an independently determined added event dose $D_{\rm event}$, both referring to the **same quantity, unit, geometry and scoring target**, the bookkeeping relationship is

```{math}
D_{\rm total}=\dot D\,\Delta t+D_{\rm event}.
```

Avoid double counting any background already included in the event term. If two comparable transport runs supply $D_{\rm shield}$ and $D_{\rm ref}>0$, a relative difference can be expressed as

```{math}
\delta_D=100\left(1-\frac{D_{\rm shield}}{D_{\rm ref}}\right)\%.
```

A negative result represents an increase. Do not mix absorbed dose (e.g. mGy) with equivalent or effective dose (e.g. mSv), or compare nonmatching conditions.

## 5. Arithmetic check

Two hypothetical layers have $(\rho_1,t_1)=(1000\,\mathrm{kg/m^3},0.02\,\mathrm m)$ and $(\rho_2,t_2)=(1500\,\mathrm{kg/m^3},0.03\,\mathrm m)$. Areal mass is $20+45=65$ kg/m², or 6.5 g/cm². Covering a flat 4 m² patch would imply 260 kg of material.

An unrelated bookkeeping example uses arbitrary assumed absorbed-dose inputs solely to check units: 0.2 mGy/day for 20 days plus an added 1.5 mGy event gives 5.5 mGy. These are invented numerical inputs, not computed radiation levels or design targets. No shielding benefit can be inferred from them.

## 6. Verification and limitations

Check mass, geometry and unit conversions. Compare transport runs with compatible source conditions; investigate uncertainty and, where possible, independent calculations or experimental benchmarks. No dose limits, protective design recommendations, personal exposure predictions or qualification claims are made here. The connection to radiobiology requires separate specialist models and evidence.

## References

- [NASA OLTARIS — Online Tool for the Assessment of Radiation in Space](https://oltaris.nasa.gov/).
- [Geant4 — particle transport toolkit](https://geant4.web.cern.ch/about/).
- [DOC-09 — Space radiation protection and radiobiology](../DOC-09-space-radiation-protection-radiobiology.md).
- [ENG-05 — Geometry and material screening](ENG-05-space-architecture.md).
