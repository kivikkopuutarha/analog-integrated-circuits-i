# Nanoampere Three-Transistor CMOS LDO Regulator

**ELEC-E9510 – Analog Integrated Circuit I**
Aalto University | Autumn 2026 | Final CAD project

## Overview

Final project: design, simulate and physically implement a literature-based three-transistor (3T) low-dropout regulator that delivers a nominal 1 nA load at 150–250 mV output, with a temperature coefficient below 1000 ppm/°C and a stable feedback loop — while the internal reference branch draws only hundreds of picoamperes.

I implemented the design twice:

- **GPDK045 (generic 45 nm CMOS)** — the primary implementation, carried through layout, DRC/LVS, parasitic extraction and post-layout verification.
- **A 16 nm FinFET PDK (schematic-level)** — the same architecture under much tighter device constraints, to see how the trade-offs shift.

Both implementations meet the numerical targets, but for different reasons and with different weaknesses; the comparison turned out to be the most instructive part of the project. The cell was built also directly from PDK primitives through a Python/JSON netlist-first flow (`cdl_gen`), so sizing, CDL netlist and Cadence schematic are generated from a single source of truth — see [Artifacts](artifacts/).

## Specifications and achieved performance (GPDK045)

Targets apply at the minimum input voltage of 520 mV and 27 °C with a 1 pF load; the temperature coefficient is evaluated from −40 to 120 °C.

| Parameter | Target | Schematic | Post-layout |
|---|---:|---:|---:|
| Load current | 1 nA ± 10% | 0.9992 nA | 0.99916 nA |
| Output voltage | 150–250 mV | 157.86 mV | 157.86 mV |
| M1–M2 reference-branch current | > 100 pA | 177.82 pA | 177.84 pA |
| Temperature coefficient | < 1000 ppm/°C | 999.5 ppm/°C | 999.5 ppm/°C |
| DC loop gain | > 10 dB | 23.14 dB | 23.14 dB |
| Phase margin (STB) | > 70° | 74.85° | 75.03° |
| Dropout voltage at VIN,min | — | 362.1 mV | 362.1 mV |
| Line regulation | — | 19.4 %/V | 19.4 %/V |
| PSR at 100 Hz | — | −29.33 dB | −29.33 dB |

All targets are met in the post-layout simulations. Two caveats: the temperature coefficient passes with only 0.5 ppm/°C of margin — this is a working point at the boundary, not a robust design — and the dropout voltage (362 mV) is large relative to the 158 mV output, so calling this an "LDO" at this operating point is generous.

## Circuit

Three transistors and one compensation capacitor:

- **M1**, a diode-connected PMOS from VIN, biases the internal node VX.
- **M2**, an NMOS whose gate senses the feedback node VFB, forms the two-transistor voltage reference with M1 and drives the gate of the pass device. This is the same reference structure I designed and laid out in the [preceding exercise](../2t-voltage-reference/).
- **M3**, the PMOS pass transistor, delivers the load current from VIN to VOUT.
- A **MOS capacitor on VX** stabilizes the loop (GPDK045 only — see the technology comparison below).

Closing VFB to the output completes the negative-feedback loop. The external load is a 158 MΩ resistor (152 MΩ in the 16 nm implementation).

| Device | PDK cell (techmap) | L | W per finger | Fingers | Role |
|---|---|---:|---:|---:|---|
| M1 | pmos1v_lvt | 1 µm | 5 µm | 1 | Diode-connected PMOS bias device |
| M2 | nmos2v | 10 µm | 2.5 µm | 1 | Error device, senses VFB |
| M3 | pmos1v_lvt | 250 nm | 6 µm | 1 | Pass transistor |
| MOSCAP | nmos2v | 6.5 µm | 10 µm | 1 | Loop compensation on VX (Cgg ≈ 236.4 pF) |


![3T LDO schematic, GPDK045](figures/schematic_045.png)
*Figure 1. 3T LDO schematic, GPDK045.*

![3T LDO schematic, 16 nm PDK](figures/schematic_016.png)
*Figure 1. 3T LDO schematic, 16 nm PDK.*


## Netlist-first design flow (cdl_gen)

Instead of drawing the schematic by hand and hoping the netlist matches, the final cell was generated from code:

1. A **techmap** (`techmap.json`) maps generic device names to GPDK045 PDK cells and their CDF parameter names — one place where the process is defined.
2. **`3T_LDO.py`** declares the four devices, their sizes and connectivity, then writes the CDL netlist and generates the Cadence schematic (symbol, wiring and placement from `3T_LDO.json`) automatically.
3. Layout and physical verification were then run on the generated cell.

A sizing change therefore propagates to the netlist and the schematic together, with no transcription step to get wrong. I first validated this flow in the 2T reference exercise against a hand-drawn schematic; here it was the primary entry point. The framework itself is course-provided (template by K. Kim, Aalto University); my work is the LDO netlist definition, sizing and placement. The three files are included in [artifacts/](artifacts/).

## Verification methodology

Electrical, repeated at schematic and post-layout level:

- Output voltage versus temperature, −40 to 120 °C (temperature-coefficient extraction).
- Output voltage versus input supply, to establish VIN,min = 520 mV (dropout, line regulation).
- Loop gain and phase margin via Spectre STB analysis.
- Power-supply rejection versus frequency.
- Start-up: VIN and VOUT versus time under a supply ramp.

Physical (GPDK045):

| Verification step | Result |
|---|---|
| DRC (Cadence PVS) | No errors |
| LVS (Cadence PVS) | Matched |
| Parasitic extraction (Quantus/QRC) | Performed |
| Post-layout re-simulation | All electrical analyses repeated |

<!-- Export from E9510_project.pdf, p. 9, Fig. 13 (layout) and p. 10, Figs. 14–15 (DRC/LVS evidence):
![Layout of the 3T LDO](figures/layout.png)
![DRC and LVS results](figures/verification.png)
-->

<!-- Export from E9510_project.pdf, p. 11, Figs. 16–17 (temperature and supply sweeps, schematic vs post-layout):
![Temperature and supply sweeps, schematic vs post-layout](figures/temp-supply-postlayout.png)
-->

<!-- Export from E9510_project.pdf, p. 12, Figs. 18–19 (loop gain and PSR, schematic vs post-layout):
![Loop gain and PSR, schematic vs post-layout](figures/loop-psr-postlayout.png)
-->

<!-- Export from E9510_project.pdf, p. 13, Fig. 20 (start-up, schematic vs post-layout):
![Start-up response, schematic vs post-layout](figures/startup-postlayout.png)
-->

The extracted layout reproduces the schematic-level results almost exactly across all reported metrics — at picoampere currents and sub-MHz loop bandwidths, the parasitics simply do not matter much here. That is a statement about these operating conditions, not a general exemption.

## Two implementations, two sets of trade-offs

The same architecture, targets and test methodology were then applied to a 16 nm FinFET PDK (identified here only by node and device class; foundry-identifying details are deliberately omitted).

| Metric | GPDK045, post-layout | 16 nm FinFET, schematic |
|---|---:|---:|
| Load current | 0.99916 nA | 0.9919 nA |
| Reference-branch current | 177.84 pA | 666 pA |
| Current efficiency | ≈ 85% | ≈ 60% |
| Output voltage | 157.86 mV | 150.40 mV |
| Temperature coefficient | 999.5 ppm/°C | 958.98 ppm/°C |
| Minimum input voltage | 520 mV | 820 mV |
| Dropout voltage | 362.1 mV | 669.6 mV |
| Line regulation | 19.4 %/V | 25.2 %/V |
| DC loop gain | 23.14 dB | 24.22 dB |
| Phase margin | 75.03° (with 236 pF MOSCAP) | 86.85° (**no compensation capacitor**) |
| PSR at 100 Hz | −29.33 dB | −28.25 dB |

What I take from the comparison:

- **The older, more permissive PDK wins on everything related to current and supply.** GPDK045 achieves better current efficiency, dropout, line regulation and PSR, because its relaxed device geometries let me shrink the reference-branch current to 178 pA. In the 16 nm PDK, geometry restrictions on the devices (and the restricted ratios available for M3 in particular) made it very hard to push the branch current below 666 pA — hence 60% efficiency.
- **The 16 nm implementation wins on frequency-domain behavior — without any compensation capacitor.** The 86.85° phase margin with CC = 0 suggests much better separation between the dominant and the non-dominant poles. It would also save the MOS capacitor's layout area, though since I did not lay out that version, this remains an informed guess.
- **Device constraints forced a different methodology, not just different numbers.** The 16 nm PDK pairs a 0.8 V core PMOS with a 1.8 V I/O NMOS; the maximum input voltage is set by what M1's 0.8 V core device can tolerate, and the interplay of that stress limit with the restricted M3 ratios made the output-voltage target genuinely hard to hit.
- **"More advanced" is not "better" for analog.** For ultra-low current consumption, high current efficiency and low supply voltage, the 45 nm planar process was the better fit; for temperature stability and loop dynamics, the FinFET node was. This mirrors what we discussed in the course: the right question is which characteristics you need, not which node number is smaller.
- **PDK documentation shapes what is achievable.** The thin documentation of the 16 nm PDK meant the geometry restrictions had to be found by brute force rather than read from a manual. If industrial PDKs really arrive like that, analog design is constrained by commercial secrecy in ways digital design is not — which is an argument for open-source PDKs that can actually be implemented in silicon.

<!-- Export from E9510_project.pdf, p. 3, Fig. 2 (16 nm schematic), p. 4, Fig. 4 and p. 5, Fig. 6 (temperature and supply sweeps), p. 6, Figs. 9–10 (loop gain, PSR), p. 8, Fig. 12 (start-up):
![16 nm FinFET implementation results](figures/tsmc16-comparison.png)
-->

## Next steps if I extended the design

- Buy back temperature-coefficient margin (999.5 of 1000 ppm/°C leaves nothing for process spread; corners and Monte Carlo mismatch were not part of the assignment).
- Reduce the dropout voltage relative to the output, and improve line regulation — both point toward more loop gain at low frequency.
- Re-verify in the 16 nm PDK whether dropping the compensation capacitor survives layout and extraction.

## Artifacts

The files submitted with the report are included in [artifacts/](artifacts/):

| File | Purpose |
|---|---|
| [techmap.json](artifacts/techmap.json) | Generic-device → PDK-cell mapping and CDF parameter names |
| [3T_LDO.py](artifacts/3T_LDO.py) | Netlist definition: devices, sizes, connectivity; drives netlist and schematic generation |
| [3T_LDO.json](artifacts/3T_LDO.json) | Instance placement and wiring for the generated schematic |

## Tools and scope

- Cadence Virtuoso (schematic and layout), Spectre (DC, AC, transient, STB), ADE Explorer, ViVA
- Cadence PVS (DRC, LVS), Quantus/QRC (parasitic extraction)
- `cdl_gen` Python/JSON netlist-first flow (course-provided framework)
- GPDK045 generic 45 nm PDK; second implementation in a 16 nm FinFET PDK (anonymized)

This is simulation-based academic coursework: nothing was fabricated or measured, and the verification set does not include process corners or mismatch. The regulator topology is from the literature (below); my contribution is the sizing, implementation, physical design and analysis.

## Reference

G. Chowdary et al., "A 99% Current Efficient Three-Transistor Regulator With Built-In 80 ppm/°C Reference, for 0–10 mA Loads," IEEE Solid-State Circuits Letters, 2018. [DOI: 10.1109/LSSC.2018.2809578](https://doi.org/10.1109/LSSC.2018.2809578)

[Preceding exercise: two-transistor voltage reference](../2t-voltage-reference/) · [Return to course repository](../)
