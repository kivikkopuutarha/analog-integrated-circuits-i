# cdl_gen artifacts

Files submitted with the ELEC-E9510 final project report, reproduced as submitted except for one comment correction (see note below).

| File | Purpose |
|---|---|
| `techmap.json` | Maps generic device names (`nmos`, `pmos`) to GPDK045 PDK cells and CDF parameter names. The single place where the process is defined. |
| `3T_LDO.py` | Netlist definition of the 3T LDO: device sizes, terminal connectivity, subcircuit pins. Running it through `cdl_gen` writes the CDL netlist and generates the Cadence schematic. |
| `3T_LDO.json` | Instance placement and wiring used for the generated schematic. |

## Attribution

The [cdl_gen](https://github.com/KwantaeKim/cdl_gen) Python-to-schematic generator for Cadence Virtuoso, developed by Kwantae Kim, and the Tiny Systems and Circuits (TSirc) Group at Aalto University, is **not** included here.
The modifications in `3T_LDO.py` — the LDO netlist, sizing and placement — are my own work, building on the flow I first validated in the 2T reference exercise.

## Note
The two inline comments next to the nmos/pmos lookups were swapped in the submitted file; they are corrected here. techmap.json is authoritative: nmos → nmos2v (g45n2svt), pmos → pmos1v_lvt (g45p1lvt).
