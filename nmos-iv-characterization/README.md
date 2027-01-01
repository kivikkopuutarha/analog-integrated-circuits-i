# NMOS I–V Characterization in GPDK045

**ELEC-E9510 – Analog Integrated Circuit I**
Aalto University | Autumn 2026 | CAD Exercise 2

## Overview

Device-level foundation for the rest of the course: characterize a single NMOS and pin down where the operating regions actually are, how far the saturation boundary deviates from the textbook relation, and what the output resistance really is. The weak-inversion references and 1 µA amplifiers that follow are designed against these observations.

| Quantity | Value |
|---|---|
| Device / cell | NMOS, nmos1v (GPDK045, TT) |
| W / L | 250 nm / 250 nm |
| VDS sweep | 0 – 1 V |
| VGS values | 0 : 0.2 : 1 V |

*The plots below are from a re-run of the same sweeps and testbench (replication); the tabulated numbers are those extracted in the submitted report.*

## Output characteristics and the saturation boundary

![Output characteristics: ID versus VDS for six gate voltages](figures/cad2_Id-vds.png)
*Figure 1. Output characteristics: ID versus VDS for six gate voltages.*

Of the six gate voltages swept, only VGS ≥ 0.6 V drives the transistor into saturation. At VD = 1 V the current is still 5.4 pA at VGS = 0 V (cutoff) and only 3.1 nA at 0.2 V (weak inversion), rising to 471 nA at 0.4 V. The boundary was located by plotting the simulated VDSAT against VD and finding the intersections with the X = Y diagonal:

![VDSAT versus VD, with the X = Y diagonal locating the triode/saturation boundary](figures/cad2_vdsat-vds.png)
*Figure 2. VDSAT versus VD, with the X = Y diagonal locating the triode/saturation boundary.*

A low-resolution sweep interpolation, adequate for a qualitative map — the VDS,sat values below should be read with that caveat.

## VDS,sat versus overdrive

![VDS,sat versus VGS from the sweep](figures/cad2_vdsat-vgs.png)
*Figure 3. VDS,sat versus VGS from the sweep.*

| VGS | VDS,sat from plot | VOV = VGS − VTH |
|---:|---:|---:|
| 0.6 V | 185.9 mV | 167.7 mV |
| 0.8 V | 344.3 mV | 372.3 mV |
| 1.0 V | 500.4 mV | 574.9 mV |

The extracted threshold voltage falls from ≈ 442 mV at VD = 0 to ≈ 423 mV at VD = 1 V (drain-induced shift), so the overdrive was evaluated at each VDS,sat point rather than at a single VTH:

![Extracted VTH versus VDS](figures/cad2_vth.png)
*Figure 4. Extracted VTH versus VDS.*

The deviation from the ideal VDS,sat ≈ VOV grows systematically with gate drive — a real effect (velocity saturation, channel-length modulation), not an artifact of the sweep resolution.

## Output resistance and channel-length modulation

The residual slope of ID in saturation is channel-length modulation: ID = (µnCoxW/2L)·V²OV·(1 + λVDS). From two points on the VGS = 1 V curve, (600 mV, 41.21 µA) and (900 mV, 44.09 µA):

- slope dID/dVDS = 9.61 µA/V → **ro ≈ 104.1 kΩ**
- with the Shichman–Hodges relation ro = (1 + λVDS)/(λID), **λ ≈ 0.27 V⁻¹**

![Output resistance versus VDS. VDS,sat and saturation marked](figures/cad2_Rout-vds.png)
*Figure 5. Output resistance versus VDS. VDS,sat and saturation marked.*

## Inversion regions on the transfer characteristic

| Region | VGS range |
|---|---|
| Cutoff | 0 – 170 mV |
| Subthreshold | 170 – 428 mV |
| Saturation | 428 – 800 mV |
| Triode/Linear | 800 – 1000 mV |

![Transfer characteristic, linear axis](figures/cad2_Id-vgs_linear.png)
*Figure 6. Transfer characteristic, linear axis.*

![Transfer characteristic, semilog axis](figures/cad2_Id-vgs_log.png)
*Figure 7. Transfer characteristic, semilog axis.*

![Transfer characteristic, semilog axis with the regions marked](figures/cad2_regions.png)
*Figure 8. Transfer characteristic, semilog axis with the regions marked.*

The subthreshold current spans 1 nA to ≈ 70 nA — nearly two decades, invisible on a linear axis. On the logarithmic axis it is a straight line because ID = I₀·exp(VGS/ξV_T) with non-ideality factor ξ > 1.

## Small-signal parameters across bias

The remaining characterization views — transconductance and output resistance versus gate bias, and the threshold voltage versus gate bias — form the small-signal backdrop against which the [1 µA amplifier designs](../single-stage-amplifiers/) were sized:

| Transconductance vs VGS | Output resistance vs VGS | VTH vs VGS |
|:---:|:---:|:---:|
| <img src="figures/cad2_gm.png" width="320" alt="gm versus VGS"> | <img src="figures/cad2_Rout-vgs.png" width="320" alt="ro versus VGS"> | <img src="figures/cad2_vth_vgs.png" width="320" alt="VTH versus VGS"> |

## Why this mattered later

- The weak-inversion window identified here is exactly where the [2T voltage reference](../2t-voltage-reference/) and the 1 µA amplifiers operate — and where the simulator labels devices "cutoff" while they still conduct usefully.
- The ro/λ extraction sets realistic expectations for single-stage gain before simulating any amplifier.

## Tools and scope

Cadence Virtuoso, Spectre and ViVA; GPDK045, TT corner, 27 °C. Single-device characterization at schematic level; no mismatch, temperature or corner variation in this exercise.

[Next: two-transistor voltage reference](../2t-voltage-reference/) · [Return to course repository](../)
