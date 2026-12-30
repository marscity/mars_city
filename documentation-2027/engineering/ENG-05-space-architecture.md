---
myst:
  html_meta:
    description: "Preliminary space habitat architecture calculations for geometry, material quantities and ideal thin-shell screening, with synthetic benchmarks and explicit limitations."
    "property=og:title": "ENG-05 — Space architecture and structural screening"
    "property=og:description": "Preliminary space habitat architecture calculations for geometry, material quantities and ideal thin-shell screening, with synthetic benchmarks and explicit limitations."
---

# ENG-05 — Space architecture and structural screening

**Public engineering reference | Related: DOC-21, DOC-05, DOC-09**

**Research focus.** Preliminary space habitat architecture calculations for geometry, material quantities and ideal thin-shell screening, with synthetic benchmarks and explicit limitations.

Related research: [Space architecture and habitat design (DOC-21)](../DOC-21-space-architecture-habitat-design.md); [Thermal and energy balances (ENG-06)](ENG-06-thermal-energy.md).

## 1. Research connection

MARS CITY's habitat architecture and monitoring studies address the relationship between geometry, habitable volume, materials, loads, environmental conditions and operations. Quantifying these relationships creates a common basis for comparing concepts and identifying later analysis requirements.

![Idealized rectangular and cylindrical module geometry, curved wall layers and engineering outputs](../assets/diagrams/ENG-05-architecture.svg)

## 2. Geometry and quantitative interfaces

An ideal rectangular volume with dimensions $L,W,H$ has

```{math}
V=LWH,\qquad A=2(LW+LH+WH).
```

An ideal closed cylinder of internal radius $r$ and length $L$ has

```{math}
V=\pi r^2L,\qquad A=2\pi r(L+r).
```

These are bounding-envelope figures; usable volume and floor area exclude actual internal obstructions, service equipment and unavailable spaces. For multiple levels, sum the available floor areas rather than multiplying the outer footprint without checking the layout.

## 3. Material quantities

For thin planar layers, area $A$, thickness $t_i$ and density $\rho_i$,

```{math}
m=A\sum_i\rho_i t_i.
```

A uniform closed concentric cylindrical envelope with inner radius and length $r,L$ and outer radius and length $R,H$ has the geometric material volume

```{math}
\Delta V=\pi(R^2H-r^2L),\qquad m=\rho\Delta V.
```

Use independently defined inner and outer dimensions for each layer, without overlapping or double-counting material. Penetrations and joints require actual solid geometry.

## 4. Ideal thin-shell screening

For an ideal closed, thin cylindrical shell under uniform positive differential internal pressure $\Delta p$, the equilibrium membrane stresses are

```{math}
\sigma_\theta=\frac{\Delta p\,r}{t},\qquad
\sigma_z=\frac{\Delta p\,r}{2t}.
```

Here $t$ is shell thickness; use Pa for pressure and compatible length units. These ideal equations require a thin wall ($t/r\ll1$), smooth geometry, uniform pressure and simple closed ends. They omit joints, openings, stress concentrations, anisotropy, buckling, fatigue, external loads and failure modes. They are **not a pressure-vessel design or sizing method** for a real habitat.

With a known mass $m$, local gravitational acceleration $g$ and an ideal effective support area $A_s$, static weight and mean support pressure are

```{math}
W=mg,\qquad q=\frac{W}{A_s}.
```

Mass remains unchanged across environments. Orbital and surface loads, acceleration, anchoring, ground bearing and dynamics require separate analyses.

## 5. Arithmetic check

| Calculation | Synthetic inputs | Result |
| --- | --- | --- |
| Cylinder volume | $r=1.5$ m, $L=4$ m | 28.27 m³ |
| Cylinder surface area | Same ideal closed cylinder | 51.84 m² |
| Ideal hoop stress | $\Delta p=20$ kPa, $r=1.5$ m, $t=0.02$ m | 1.50 MPa |
| Ideal axial stress | Same mathematical example | 0.75 MPa |

The arbitrary membrane example only demonstrates unit conversion and the 2:1 ideal cylinder stress relationship; there is no material allowable or safety margin, no design approval, and no implication that these dimensions are suitable for any physical habitat.

## 6. Verification and interfaces

Check closed-form geometry against CAD volume and surface estimates; verify units and mass bookkeeping. For physical architectures, use appropriate engineering codes, specialist structural assessment, detailed load cases, finite element analysis and verification tests. Share geometry with [radioprotection](ENG-04-radioprotection.md), [thermal analysis](ENG-06-thermal-energy.md), and [resource balances](ENG-01-resource-balances.md), using their individual model assumptions.

## References

- [DOC-21 — Space architecture and habitat design](../DOC-21-space-architecture-habitat-design.md).
- [DOC-05 — Habitat engineering and digital twins](../DOC-05-habitat-engineering-monitoring-digital-twins.md).
- Young, Budynas and Sadegh, *Roark's Formulas for Stress and Strain* (thin-shell equilibrium relationships).
