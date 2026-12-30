---
myst:
  html_meta:
    description: "First-order space agriculture calculations for photosynthetic lighting, biomass productivity, gas exchange, energy and water, with a synthetic arithmetic example."
    "property=og:title": "ENG-03 — Space agriculture and controlled-environment systems"
    "property=og:description": "First-order space agriculture calculations for photosynthetic lighting, biomass productivity, gas exchange, energy and water, with a synthetic arithmetic example."
---

# ENG-03 — Space agriculture and controlled-environment systems

**Public engineering reference | Related: DOC-10, DOC-11**

**Research focus.** First-order space agriculture calculations for photosynthetic lighting, biomass productivity, gas exchange, energy and water, with a synthetic arithmetic example.

Related research: [Space biology and agriculture (DOC-10)](../DOC-10-space-biology-agriculture.md); [Habitat resource balances (ENG-01)](ENG-01-resource-balances.md).

## 1. Research connection

The MARS CITY programme studies biological production in controlled environments and the relationships between crop systems, habitat consumables and energy. The programme's virtual greenhouse demonstrations provide an environment for studying layouts and interactions; the following quantitative relationships provide a complementary first-order engineering basis.

![Controlled environment greenhouse linking light, biomass, gas exchange, water and energy](../assets/diagrams/ENG-03-agriculture.svg)

## 2. Photosynthetic light

For constant photosynthetic photon flux density (PPFD, $I$ in µmol m⁻² s⁻¹) during $h$ hours of lighting per day, the daily light integral (DLI) is

```{math}
DLI=0.0036\,Ih\quad[\mathrm{mol\,m^{-2}\,day^{-1}}].
```

For variable intensity integrate the photon flux over time, converting µmol to mol. DLI alone does not predict crop response.

## 3. First-order productivity and gas exchange

Let $A$ be cultivation area in m², $p_d$ an assumed dry-mass productivity in g m⁻² day⁻¹, and $DLI_{\rm ref}$ a positive reference light integral. A bounded linear productivity proxy is

```{math}
m_d=\frac{A p_d}{1000}\min\left(1,\frac{DLI}{DLI_{\rm ref}}\right).
```

The result is kg of dry biomass per day. With an edible dry-mass fraction $f_e$ and dry-matter fraction $f_d>0$ of edible fresh product,

```{math}
m_{\rm edible,fresh}=\frac{f_e m_d}{f_d}.
```

For an idealized glucose-equivalent balance only, the net photosynthetic relationship is

```{math}
6CO_2+6H_2O\longrightarrow C_6H_{12}O_6+6O_2.
```

Using rounded molar masses, each 180 g glucose corresponds to 264 g CO₂ consumed, 108 g water chemically consumed and 192 g oxygen released. For a dry-mass glucose-equivalent proxy:

```{math}
m_{O_2}=\frac{192}{180}m_d,\quad m_{CO_2}=\frac{264}{180}m_d,\quad m_{H_2O}=\frac{108}{180}m_d.
```

This stoichiometry is not a measured net photosynthesis rate. Actual crops have respiration, non-glucose biomass composition, different nutrient demands and changing canopy properties.

## 4. Lighting energy and water

For fixture efficacy $\epsilon$ in µmol/J and delivered-photon fraction $\eta$ between zero and one, electrical LED power is

```{math}
P_{\rm LED}=\frac{AI}{1000\epsilon\eta}\quad[\mathrm{kW}].
```

For constant auxiliary demand $P_a$ in kW,

```{math}
E_{\rm day}=hP_{\rm LED}+24P_a\quad[\mathrm{kWh/day}].
```

With a scenario evapotranspiration estimate $e$ in L m⁻² day⁻¹, recovered fraction $\eta_r$, and water approximated as 1 kg/L,

```{math}
Q_{\rm fresh}=Ae(1-\eta_r)+0.6m_d\quad[\mathrm{L/day}].
```

Avoid counting chemically incorporated water twice if it is already represented in an experimentally measured water budget.

## 5. Arithmetic check

| Assumption | Illustrative value |
| --- | --- |
| Area, PPFD, photoperiod | 12 m², 200 µmol m⁻² s⁻¹, 14 h |
| Assumed productivity, reference DLI | 10 g m⁻² day⁻¹, 12 mol m⁻² day⁻¹ |
| Fixture efficacy, delivery fraction | 2.4 µmol/J, 0.8 |
| Constant auxiliary demand | 0.10 kW |

DLI = 10.08 mol m⁻² day⁻¹; estimated dry mass = 0.1008 kg/day. The idealized oxygen and CO₂ terms are approximately 0.1075 and 0.1478 kg/day respectively. LED power = 1.25 kW; lighting energy = 17.5 kWh/day; auxiliary energy = 2.4 kWh/day; total = 19.9 kWh/day. These inputs are arithmetic examples, not recommendations for a crop or a growth chamber.

## 6. Verification

Measure PPFD over the cultivation plane, photoperiod, crop mass, environmental conditions, electrical consumption and water recovery. Distinguish gross and net plant gas exchange and report uncertainty; no crop physiology, nutrient dynamics, pollination, disease, or space-gravity response is predicted by the simple proxy. Use [ENG-01](ENG-01-resource-balances.md) for resource accounting and [ENG-06](ENG-06-thermal-energy.md) for energy balances.

## References and demonstrations

- [DOC-10 — Space biology and agriculture](../DOC-10-space-biology-agriculture.md).
- [A Mars Greenhouse in VR — programme demonstration](https://www.youtube.com/watch?v=Zc_yroEN9n4).
- Taiz et al., *Plant Physiology and Development*, photosynthesis and plant growth.
- [NASA — Life support subsystems](https://www.nasa.gov/reference/jsc-life-support-subsystems/).
