# Analog Integrated Circuits I

**ELEC-E9510 – Aalto University**
Autumn 2026 | Stergios Tsiormpatzis

## Overview

Coursework progression from a single transistor to a nanoampere regulator: NMOS I–V characterization, a weak-inversion two-transistor voltage reference (designed, laid out and verified), 1 µA single-stage amplifiers, and a final project — a three-transistor LDO regulator delivering a 1 nA load.

Two threads run through the whole course:

- **Two PDKs.** From CAD 5 onward, designs were implemented in generic 45 nm planar CMOS (GPDK045) *and* a 16 nm FinFET PDK (anonymized throughout this repository), so every comparison comes from circuits I built twice, not from datasheets.
- **Netlist-first design.** From CAD 3 onward, schematics were generated from Python/JSON netlist definitions via the course-provided `cdl_gen` flow — sizing as code, with the CDL netlist and the schematic kept consistent by construction. The submitted netlist files are included as artifacts in each case study.

Tools: Cadence Virtuoso (schematic and layout), Spectre (DC, AC, transient, STB), ViVA, Cadence PVS (DRC/LVS), Quantus/QRC (extraction), MATLAB where noted.

## Case studies

| Exercise | Case study | Focus |
|---|---|---|
| CAD 2 | [NMOS I–V characterization](nmos-iv-characterization/) | Operating regions, VDS,sat vs overdrive, ro/λ extraction, subthreshold behavior |
| CAD 3–4 | [Two-transistor voltage reference](2t-voltage-reference/) | Weak-inversion design, TC optimization by sizing, layout and post-layout verification |
| CAD 5 | [Single-stage amplifiers](single-stage-amplifiers/) | CS and SF stages at 1 µA in two PDKs; layout-induced bandwidth loss |
| Final project | [Three-transistor LDO regulator](3t-ldo-regulator/) | Nanoampere regulation, dual-PDK implementation, full physical verification |

## Featured project: three-transistor LDO regulator

<!-- Export from E9510_project.pdf, p. 9, Fig. 13 (layout) as the hero image:
![Layout of the 3T LDO regulator](3t-ldo-regulator/figures/layout.png)
-->

A literature-based three-transistor LDO delivering 1 nA at 158 mV, with an internal reference branch at 178 pA — designed, laid out and verified in GPDK045, then re-implemented in the 16 nm FinFET PDK. Sizing, netlist and schematic are generated from code.

| Metric | Target | Post-layout (GPDK045) |
|---|---:|---:|
| Load current | 1 nA ± 10% | 0.99916 nA |
| Output voltage | 150–250 mV | 157.86 mV |
| Temperature coefficient | < 1000 ppm/°C | 999.5 ppm/°C |
| DC loop gain / phase margin | > 10 dB / > 70° | 23.14 dB / 75.03° |

The most interesting result is the [technology comparison](3t-ldo-regulator/#two-implementations-two-sets-of-trade-offs): the 45 nm planar PDK reached ≈ 85% current efficiency, while the 16 nm FinFET version settled for ≈ 60% due to geometry restrictions — but achieved 86.85° of phase margin with no compensation capacitor at all.

## Skills demonstrated

- Ultra-low-current CMOS design: weak-inversion biasing, picoampere references, nanoampere regulation
- Device-level characterization: region identification, VDS,sat/overdrive deviation, output-resistance and λ extraction
- Temperature compensation and sensitivity analysis (TC, line regulation, supply sweeps)
- Feedback-loop stability (Spectre STB), power-supply rejection and start-up verification
- Physical design: layout, DRC/LVS (PVS), QRC extraction, post-layout re-simulation and comparison
- Netlist-first schematic automation with Python/JSON (`cdl_gen`): sizing as code, single-source-of-truth netlists
- Comparative technology assessment: the same circuits built in a 45 nm planar PDK and a 16 nm FinFET PDK

## Scope and attribution

Simulation-based academic coursework: nothing here was fabricated or measured, and process corners and mismatch were outside the verification scope of the assignments. The circuit topologies are literature-based or course-provided; the `cdl_gen` framework is course-provided (template by K. Kim, Aalto University). My contributions are the sizing, netlists, placement, layouts, verification and analysis. The 16 nm implementations are anonymized to node and device class to respect foundry confidentiality. Course materials, PDK files and design kits are not redistributed; only original summaries and results that may be shared are published.
