# -----------------------------------------------------------------------------
# File          : cad5_sf.py
# Template      : Kwantae Kim <kwantae.kim@aalto.fi>
# Template date : 28.Jun.2026
# Group         : TSirc Group, Aalto University
# Modification  : Stergios Tsiormpatzis <stergios.tsiormpatzis@aalto.fi>
# Modified      : 22.Nov.2026

# -----------------------------------------------------------------------------
# README        : Source Follower (Common Drain Amplifier) built directly from PDK
#                 primitives (techmap)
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
cell = "cad5_sf"
cdl_filename = f"{cell}.cdl"

tm          = cdl_gen.techmap()                  # process map (single source of truth)
nmos        = tm["cells"]["nmos"]                # PDK cell for nmos1v (g45n1svt)
# pmos        = tm["cells"]["pmos"]                # PDK cell for pmos1v (g45p1svt)
pdk         = cdl_gen.pdkparams                  # general sizing -> PDK params (adds w_tot)
cdl_gen.reflib_list = [tm["lib"]]                # import the PDK cells from the PDK lib

# device sizes (l, w_f, n_f)
size_MN0 = dict(l="0.1u", w_f="0.14u", n_f=1)
size_MN1 = dict(l="0.1u", w_f="0.12u", n_f=1)

sizes = {
    "MN0": pdk(size_MN0),
    "MN1": pdk(size_MN1),
}

print("MN0 sizing:", sizes["MN0"])
print("MN1 sizing:", sizes["MN1"])

# Terminals are [D, G, S, B]. Bulk tied to Ground.
# NM0: [VOUT2, VBIAS2_1, VSS, VSS]
# MN1: [VOUT2, VIN2, VDD, VSS]
ckt = cdl_gen.subckt(name=cell, pins=["VDD", "VSS", "VIN2", "VOUT2", "VBIAS2_1"])
ckt.add_device(cdl_gen.device(name="MN0", model=nmos, terminals=["VOUT2", "VBIAS2_1", "VSS", "VSS"], **pdk(size_MN0)))
ckt.add_device(cdl_gen.device(name="MN1", model=nmos, terminals=["VOUT2", "VIN2", "VDD", "VSS"], **pdk(size_MN1)))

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
