# Two-Transistor CMOS Voltage Reference: Design and Physical Implementation

**ELEC-E9510 – Analog Integrated Circuit I**
Aalto University | Autumn 2026 | CAD Exercises 3–4

## Overview

Schematic-level design, optimization and physical implementation of a literature-based two-transistor (2T) voltage reference in generic 45 nm CMOS. Two MOSFETs operating in subthreshold produce a temperature-compensated sub-200 mV reference while the branch draws only picoamperes. The same reference structure later forms the core of my [three-transistor LDO final project](../3t-ldo-regulator/).

## Assigned devices and architecture

| Device | PDK cell | W / L | Notes |
|---|---|---|---|
| M1 | Native NMOS (nmos1v_nat) | 5.8 µm / 1.2 µm | Gate at ground, top of the stack |
| M2 | I/O NMOS (nmos2v) | 1 µm / 0.5 µm | Diode-connected, sets VREF |

GPDK045, TT section. Both devices operate in subthreshold (M1: VGS −175 mV against VTH +95 mV at the initial operating point; M2 similarly) — Virtuoso reports the region as "cutoff", which is why the [device characterization exercise](../nmos-iv-characterization/) matters: the current is in the picoampere range but real. The sizing freedom of the native + I/O device pairing is what makes temperature compensation possible at all.

![Two-transistor voltage reference schematic](figures/CAD_3_4_a.png)
*Figure 1. Two-transistor voltage reference schematic.*

## Temperature-compensation strategy

The temperature coefficient is extracted over the full sweep:

$$TC=\frac{V_{\mathrm{REF,max}}-V_{\mathrm{REF,min}}}{V_{\mathrm{REF}}(27^\circ\mathrm{C})\,(T_{\max}-T_{\min})}\times10^6$$

I first found sizings where VREF falls with temperature and where it rises, then closed in from both sides:

| M1 W/L, M2 W/L [µm] | VREF vs temperature | TC at 1 V |
|---|---|---:|
| 1/1, 1/1 | falling | 435.6 ppm/°C |
| 7/1, 0.5/1 | rising | 292.7 ppm/°C |
| **5.8/1.2, 1/0.5** | **optimized** | **51.8 ppm/°C** |

![VREF versus temperature, initial sizing](figures/CAD_3_1_b.png)
*Figure 2. VREF versus temperature, initial sizing.*

![VREF versus temperature, optimized sizing](figures/CAD_3_1_b_opt.png)
*Figure 3. VREF versus temperature, optimized sizing.*

The optimized reference is 184.64 mV at 27 °C and 1 V — an 8.4× TC reduction from sizing alone, with no additional devices.

## Low-supply operation

| Parameter | Result |
|---|---:|
| Selected minimum supply voltage | 0.3 V |
| Reference voltage at 0.3 V, 27 °C | 177.27 mV |
| Reference voltage at 1 V, 27 °C | 184.64 mV |
| TC at 0.3 V | 89.1 ppm/°C (target < 1000: met) |
| Line sensitivity, 0.3–1 V | 5.94 %/V |

![Vref vs Supply sweep, VDD,min marked](figures/CAD_3_2_a.png)
*Figure 4. Vref vs Supply sweep, VDD,min marked.*

![Vref vs temperature at VDD,min](figures/CAD_3_3_a.png)
*Figure 5. Vref vs temperature at VDD,min.*

## Physical implementation

The optimized dimensions were laid out in Virtuoso, verified and extracted:

| Verification step | Result |
|---|---|
| DRC (Cadence PVS) | No violations |
| LVS (Cadence PVS) | Matched |
| Parasitic extraction (Quantus/QRC) | Performed |
| Post-layout simulation | Temperature and supply sweeps |

| Parameter | Schematic | Post-layout |
|---|---:|---:|
| Reference voltage at 0.3 V, 27 °C | 179.59 mV | 179.59 mV |
| TC at 0.3 V | 144.07 ppm/°C | 144.07 ppm/°C |
| Line sensitivity | 5.953 %/V | 5.953 %/V |

![Layout of the 2T reference](figures/CAD4_layout.png)
*Figure 6. Layout of the 2T reference.*

![Post-layout temperature sweep](figures/CAD4_temp_sweep.png)
*Figure 7. Post-layout temperature sweep.*

![Post-layout supply sweep](figures/CAD4_vdd_sweep.png)
*Figure 8. Post-layout supply sweep.*

## Reflection: the baseline lesson

The CAD 3 exercise reported 89.1 ppm/°C at 0.3 V; the CAD 4 layout exercise started from a 144.07 ppm/°C schematic baseline — and since the schematic and extracted values are *identical* in CAD 4, layout parasitics are definitively not the cause. The rebuilt simulation setup changed the baseline between exercises. The lesson I carried into every later comparison, including the [LDO project](../3t-ldo-regulator/): fix one baseline testbench and re-simulate the "before" case with it before crediting or blaming layout.

## Programmatic schematic generation (cdl_gen)

I generated a CDL netlist and the corresponding Cadence schematic from code and checked the result against my hand-built schematic: same devices, same W and L, same connections including body ties — all matched. This exercise validated the netlist-first flow that I then used in [CAD 5](../single-stage-amplifiers/) and as the primary entry point in the [final project](../3t-ldo-regulator/).

| File | Purpose |
|---|---|
| [vref_2t.py](artifacts/vref_2t.py) | Netlist definition: the two devices, sizes, connectivity, supply sources |
| [vref_2t.json](artifacts/vref_2t.json) | Instance placement and wiring of the generated schematic |
| [techmap.json](artifacts/techmap.json) | Generic-device → GPDK045-cell mapping for this exercise |

## Tools and limitations

Cadence Virtuoso (schematic and layout), Spectre, ViVA; Cadence PVS and Quantus/QRC; GPDK045 TT section. Schematic- and layout-level simulations for the assigned device combination, not measured silicon; process spread, mismatch and noise were not characterized in this exercise.

## Reference

M. Seok et al., "A Portable 2-Transistor Picowatt Temperature-Compensated Voltage Reference Operating at 0.5 V," IEEE Journal of Solid-State Circuits, 2012. [DOI: 10.1109/JSSC.2012.2206683](https://doi.org/10.1109/JSSC.2012.2206683)

[Previous: NMOS I–V characterization](../nmos-iv-characterization/) · [Next: single-stage amplifiers](../single-stage-amplifiers/) · [Return to course repository](../)
