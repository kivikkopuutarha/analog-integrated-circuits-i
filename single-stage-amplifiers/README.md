# Common-Source and Source-Follower Amplifiers: Two PDKs and Post-Layout Effects

**ELEC-E9510 – Analog Integrated Circuit I**
Aalto University | Autumn 2026 | CAD Exercise 5

## Overview

Design of a common-source (CS) amplifier and a source follower (SF), each biased at ~1 µA — first in generic 45 nm CMOS, then, for the first time in the course, re-implemented in a 16 nm FinFET PDK. The GPDK045 versions were then laid out, extracted and re-simulated to quantify how much bandwidth layout parasitics actually cost. This exercise is where the two recurring threads of the course — dual-PDK comparison and the `cdl_gen` netlist-first flow — came together for the first time.

## Design values (GPDK045)

| Stage | Input W/L | Current-source W/L | VDD | Input DC | Bias current |
|---|---|---|---:|---:|---:|
| CS | 0.140/0.100 µm | 0.170/0.100 µm | 0.9 V | 0.500 V | 1.004 µA (with 423 mV bias) |
| SF | 0.120/0.100 µm | 0.140/0.100 µm | 0.9 V | 0.826 V | 1.010 µA (with 501 mV bias) |

## Design values (16 nm FinFET)

| Stage | Input W/L | Current-source W/L | VDD | Input DC | Bias current |
|---|---|---|---:|---:|---:|
| CS | 58/16 (2 fin) | 58/16 (2 fin) | 0.8 V | 0.333 V | 1.012 µA (with 450 mV bias) |
| SF | 106/16 (3 fin) | 58/16 (2 fin) | 0.8 V | 0.717 V | 1.002 µA (with 333 mV bias) |

## Two-PDK comparison (schematic level)

The 16 nm re-implementation used 2-fin standard-Vt core devices (3-fin for the SF input) at a 0.8 V supply, biased at ≈ 1.0 µA:

| Stage | Low f Gain, GPDK045 | Low f Gain, 16 nm | -3dB BW, GPDK045 | -3dB BW, 16 nm |
|---|---:|---:|---:|---:|
| Common source | 19.74 dB | 22.78 dB | 1.35 GHz | 5.38 GHz |
| Source follower | −1.66 dB | −0.68 dB | 16.41 GHz | 92.45 GHz |

![AC frequency responses in 45 nm PDK](figures/CAD5_1b_045.png)
*Figure 1. AC frequency responses in 45 nm PDK.*

![AC frequency responses in 16 nm PDK (CS)](figures/CAD5_n16_ac20db_CS.png)
*Figure 2. AC frequency responses in 16 nm PDK (CS).*

![AC frequency responses in 16 nm PDK (SF)](figures/CAD5_n16_ac20db_SF.png)
*Figure 3. AC frequency responses in 16 nm PDK (SF).*

The 16 nm versions win on both metrics: the CS gain follows Av = −gmN/(gdsN + gdsP), so the effective transconductance-to-output-conductance ratio is better, and the bandwidth (≈ 1/2πRoCout in the single-pole view) benefits from smaller parasitics. The SF similarly moves closer to unity gain with a much smaller RC time constant.

Two caveats I want to state:

- The design approach was opportunistic — I targeted the 1 µA bias without holding the bias and input DC levels constant between the two PDKs, so the improvement is only partially attributable to the technology.
- The 16 nm devices operate in weak inversion (the simulator's "subthreshold" region with VDS > VDS,sat), which is consistent with the bias point but should be kept in mind when extrapolating.

## Transient behavior

![Transient responses in 45 nm PDK (CS)](figures/CAD5_1c_045_CS.png)
*Figure 4. Transient responses in 45 nm PDK (CS).*

![Transient responses in 45 nm PDK (SF)](figures/CAD5_1c_045_SF.png)
*Figure 5. Transient responses in 45 nm PDK (SF).*

![Transient responses in 16 nm PDK (CS)](figures/CAD5_n16_trans_CS.png)
*Figure 6. Transient response in 16 nm PDK (CS).*

![Transient responses in 16 nm PDK (SF)](figures/CAD5_n16_trans_SF.png)
*Figure 7. Transient response in 16 nm PDK (SF).*

At 10 MHz: the CS output is amplified and inverted (10 mV in → ≈ 100 mV out, ≈ 20 dB, 180° phase shift) with mild distortion at the peaks; the SF is in phase and near unity gain — a buffer, as intended. One observation I could only half-explain: the output DC offset is lower than the input DC offset in both stages. For the SF this follows from the topology (output sits one VGS below the input); for the CS it seems to relate to the PMOS current-source biasing rather than the signal path, but I did not establish this conclusively.

## Physical implementation and post-layout results (GPDK045)

Both layouts passed DRC and LVS; parasitic extraction enabled the schematic-versus-extracted comparison:

| Stage | Gain: schematic → post-layout | BW: schematic → post-layout |
|---|---|---|
| Common source | 19.74 → 19.74 dB | 1.352 → 0.508 GHz (**−62%**) |
| Source follower | −1.66 → −1.92 dB | 16.41 → 3.16 GHz (**−81%**) |


![Layout of the CS stage](figures/CAD5_CS_Layout.png)
*Figure 8. Layout of the CS stage.*

![Layout of the SF stage](figures/CAD5_SF_Layout.png)
*Figure 9. Layout of the SF stage.*

![Post-layout AC responses](figures/CAD5_post_AC.png)
*Figure 10. Post-layout AC responses.*

![Post-layout transient response (CS)](figures/CAD5_post_Trans_CS.png)
*Figure 11. Post-layout transient response (CS).*

![Post-layout transient response (SF)](figures/CAD5_post_Trans_SF.png)
*Figure 12. Post-layout transient response (SF).*


Low-frequency behavior is essentially untouched; the cost is entirely at high frequency. For the CS stage, parasitic capacitance at the high-impedance output node raises the RC time constant and moves the dominant pole down. The SF loses even more, which points to additional parasitic resistance and distributed poles, not just one capacitor. The transients at 10 MHz are unaffected in both stages — still far below even the degraded post-layout bandwidths.

## cdl_gen artifacts

Both cells were defined as netlists first, with schematics generated from code:

| File | Purpose |
|---|---|
| [cad5_cs.py](artifacts/cad5_cs.py) · [cad5_cs.json](artifacts/cad5_cs.json) | CS amplifier: NMOS input, PMOS current-source load, sizes and connectivity |
| [cad5_sf.py](artifacts/cad5_sf.py) · [cad5_sf.json](artifacts/cad5_sf.json) | SF: input device and bias device, sizes and connectivity |

## Tools and scope

Cadence Virtuoso (schematic and layout), Spectre, ViVA; Cadence PVS and Quantus/QRC; GPDK045 and a 16 nm FinFET PDK (anonymized). Simulation results under the exercise testbench conditions, not measured performance under arbitrary loading.

[Previous: two-transistor voltage reference](../2t-voltage-reference/) · [Next: 3T LDO final project](../3t-ldo-regulator/) · [Return to course repository](../)
