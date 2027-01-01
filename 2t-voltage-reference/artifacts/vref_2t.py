# -----------------------------------------------------------------------------
# File          : vref_2t.py
# Template      : Kwantae Kim <kwantae.kim@aalto.fi>
# Template date : 28.Jun.2026
# Group         : TSirc Group, Aalto University
# Modification  : Stergios Tsiormpatzis <stergios.tsiormpatzis@aalto.fi>
# Modified      : 08.Nov.2026

# -----------------------------------------------------------------------------
# README        : 2-transistor voltage reference built directly from PDK primitives
#                 (techmap)
# -----------------------------------------------------------------------------

"""
1. Initialize (do not edit)
"""
print("[CDL Gen]: === 1. Initialize ===")
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cdl_gen
cdl_gen.pathsetup()

"""
2. Write a Netlist
"""
print("[CDL Gen]: === 2. Write a Netlist ===")
cell = "vref_2t"
cdl_filename = f"{cell}.cdl"

tm          = cdl_gen.techmap()               # process map (single source of truth)
nmos_nat    = tm["cells"]["nmos_nat"]         # PDK cell for Native nmos1v (g45n1nvt)
nmos_2v     = tm["cells"]["nmos_2v"]          # PDK cell for I/O nmos2v (g45n2svt)
pdk         = cdl_gen.pdkparams              # general sizing -> PDK params (adds w_tot)
cdl_gen.reflib_list = [tm["lib"]]             # import the PDK cells from the PDK lib

# device sizes (l, w_f, n_f)
size_M1 = dict(l="1.2u", w_f="5.8u", n_f=1)
size_M2 = dict(l="0.5u", w_f="1u", n_f=1)

sizes = {
    "V0": {"vdc": "0.3"},
    "V1": {"vdc": "0"},
    "M1": pdk(size_M1),
    "M2": pdk(size_M2),

#    "M1": {"l": "1.2u", "fw": "5.8u", "fingers": 1, "w": "5.8u"},
#    "M2": {"l": "0.5u", "fw": "1u", "fingers": 1, "w": "1u"}
#    "M1": size_M1,
#    "M2": size_M2
#    "M1": {"nmos_nat": pdk(dict(l="1.2u", w_f="5.8u", n_f=1))},
#    "M2": {"nmos_2v": pdk(dict(l="0.5u", w_f="1u", n_f=1))}
}

print("M1 sizing:", sizes["M1"])
print("M2 sizing:", sizes["M2"])

# supply sizes
#VDD = "0.3"                                 # Minimum VDD
#sizes = {
#        "V0": {"vdc": VDD},
#        "V1": {"vdc": "0"},
#        }

# Terminals are [D, G, S, B]. Bulk tied to Ground.
# V0: VDD referenced to VSS
# V1: VSS referenced to Ground
# M1: [VDD, VSS, Vref, VSS]
# M2: [Vref, Vref, VSS, VSS] (diode-connected)
ckt = cdl_gen.subckt(name=cell, pins=["Vref"])
ckt.add_device(cdl_gen.device(name="M1", model=nmos_nat, terminals=["VDD", "VSS", "Vref", "VSS"], **pdk(size_M1)))
ckt.add_device(cdl_gen.device(name="M2", model=nmos_2v, terminals=["Vref", "Vref", "VSS", "VSS"], **pdk(size_M2)))
ckt.add_device(cdl_gen.device(name="V0", model="vdc", terminals=["VDD", "VSS"], ))
ckt.add_device(cdl_gen.device(name="V1", model="vdc", terminals=["VSS", "0"], ))
# **pdk(size_M1)
# **pdk(size_M2)

"""
3. Tidy schematic placement
"""
print("[CDL Gen]: === 3. Tidy schematic placement ===")
tidy = True                                       # False to skip placement
placement = os.path.join(cdl_gen.lib_dir, f"{cell}.json") if tidy else None

"""
4. Generate (do not edit)
"""
print("[CDL Gen]: === 4. Generate ===")
cdl_filename = cdl_gen.write_cdl(cdl_filename)
cdl_gen.scratchstart(cdl_gen.lib_dir)
cdl_gen.spicein(cdl_filename, cdl_gen.work_dir, cdl_gen.lib_dir)
cdl_gen.topsymgen(cdl_gen.subckt.all_subckts[-1].name)
cdl_gen.del_pycache(cdl_gen.script_dir)
#print("M1:", sizes["M1"])
#print("M2:", sizes["M2"])
cdl_gen.placesch(cell, placement, params=sizes)
