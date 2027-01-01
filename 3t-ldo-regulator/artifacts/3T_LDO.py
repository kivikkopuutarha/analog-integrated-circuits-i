# -----------------------------------------------------------------------------
# File          : vref_2t.py
# Template      : Kwantae Kim <kwantae.kim@aalto.fi>
# Template date : 28.Jun.2026
# Group         : TSirc Group, Aalto University
# Modification  : Stergios Tsiormpatzis <stergios.tsiormpatzis@aalto.fi>
# Modified      : 09.Dec.2026
# -----------------------------------------------------------------------------

# -----------------------------------------------------------------------------
# README : 3-transistor low-dropout (LDO) regulator built directly from PDK
#          primitives (techmap)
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
cell = "3T_LDO"
cdl_filename = f"{cell}.cdl"

tm          = cdl_gen.techmap()            # process map (single source of truth)
nmos        = tm["cells"]["nmos"]          # PDK cell for I/O nmos2v (g45n2svt)
pmos        = tm["cells"]["pmos"]          # PDK cell for lvt pmos1v (g45p1lvt)
pdk         = cdl_gen.pdkparams            # general sizing -> PDK params (adds w_tot)
cdl_gen.reflib_list = [tm["lib"]]          # import the PDK cells from the PDK lib

# device sizes (l, w_f, n_f)
size_M1     = dict(l="1u", w_f="5u", n_f=1)
size_M2     = dict(l="10u", w_f="2.5u", n_f=1)
size_M3     = dict(l="250n", w_f="6u", n_f=1)
size_cap    = dict(l="6.5u", w_f="10u", n_f=1)

sizes = {
    "M1": pdk(size_M1),
    "M2": pdk(size_M2),
    "M3": pdk(size_M3),
    "MOSCAP": pdk(size_cap),
}

print("M1 sizing:", sizes["M1"])
print("M2 sizing:", sizes["M2"])
print("M3 sizing:", sizes["M3"])
print("MOSCAP sizing:", sizes["MOSCAP"])


# Terminals are [D, G, S, B]. Bulk tied to Ground.
# M1: [VX, VIN, VIN, VIN]
# M2: [VX, VFB, VSS, VSS]
# M3: [VIN, VX, VOUT, VSS]
# MOSCAP: [VSS, VX, VSS, VSS]


ckt = cdl_gen.subckt(name=cell, pins=["VIN", "VOUT", "VSS", "VFB"])
ckt.add_device(cdl_gen.device(name="M1", model=pmos, terminals=["VX", "VIN", "VIN", "VIN"], **pdk(size_M1)))
ckt.add_device(cdl_gen.device(name="M2", model=nmos, terminals=["VX", "VFB", "VSS", "VSS"], **pdk(size_M2)))
ckt.add_device(cdl_gen.device(name="M3", model=pmos, terminals=["VIN", "VX", "VOUT", "VSS"], **pdk(size_M3)))
ckt.add_device(cdl_gen.device(name="MOSCAP", model=nmos, terminals=["VSS", "VX", "VSS", "VSS"], **pdk(size_cap)))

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
