"""Reference examples for the AFTERSKY kit v2 (near-realistic): a weapon, an organic rigged creature,
and an environment prop.  Run:
  xvfb-run -a blender -b --factory-startup --python _Source/examples/example_assets.py
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet, wedge,
                               skin_body, make_bone, smooth, add_noise, subdivide, bend)

CAT = "_Examples"


def rust_machete():
    # WEAPON convention: business end points UP (+Z), cutting edge faces -Y, grip centre = origin.
    p = []
    edge = [(0.0, -0.17), (1.6, -0.21), (2.5, -0.17), (2.95, 0.0), (3.0, 0.2), (0.0, 0.15)]
    b = blade(edge, thickness=0.09, spine=0.13, flat=0.45, color="rust", name="blade")
    K.move(b, rot=(0, -90, 0), loc=(0, 0, 0.62))       # length along +Z, edge toward -Y, flats face +-X
    p.append(b)
    p.append(box((0.16, 0.62, 0.1), loc=(0, 0.0, 0.58), color="steel_dark", bevel=0.02))       # guard plate
    p.append(cyl(0.1, 1.05, loc=(0, 0, 0.0), color="wood_dark", segs=12))                    # grip core
    for i in range(7):                                                                        # cloth wrap
        p.append(torus(0.105, 0.03, loc=(0, 0, -0.42 + i * 0.13), rot=(8 if i % 2 else -8, 0, 0),
                       color="cloth_grey", seg=14, seg2=6))
    p.append(lathe([(0.0, -0.66), (0.13, -0.63), (0.14, -0.56), (0.1, -0.5)], color="steel_dark", segs=12))  # pommel
    for z in (0.75, 1.1):                                                                     # rivets
        p.append(cyl(0.035, 0.12, loc=(0, 0.03, z), rot=(0, 90, 0), color="brass", segs=8))
    K.export_asset(p, "Example_Rust_Machete", CAT, origin=(0, 0, 0),
                   roblox="Tool Handle. Grip at pivot, blade along +Y in Roblox.")


def rust_rat():
    # CREATURE convention: faces -Y, feet on z=0, origin bottom-centre. One organic skin_body + rigid extras.
    nodes = [(0, 0.3, 0.95),   # 0 body centre (root)
             (0, -0.6, 1.0),   # 1 chest
             (0, -1.35, 1.05),  # 2 neck/head base
             (0, -1.95, 0.95),  # 3 snout
             (0, 1.1, 0.9),    # 4 hips
             (0, 1.9, 0.75), (0.2, 2.7, 0.7), (0.5, 3.4, 0.9), (0.7, 3.9, 1.2),  # 5-8 tail
             (-0.45, -0.6, 0.55), (-0.5, -0.75, 0.08),   # 9,10 front-left leg
             (0.45, -0.6, 0.55), (0.5, -0.75, 0.08),     # 11,12 front-right
             (-0.5, 1.0, 0.5), (-0.55, 0.8, 0.08),       # 13,14 back-left
             (0.5, 1.0, 0.5), (0.55, 0.8, 0.08)]         # 15,16 back-right
    edges = [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 6), (6, 7), (7, 8),
             (1, 9), (9, 10), (1, 11), (11, 12), (4, 13), (13, 14), (4, 15), (15, 16)]
    radii = [(0.62, 0.55), (0.52, 0.5), (0.36, 0.38), (0.12, 0.14), (0.55, 0.5),
             0.16, 0.12, 0.08, 0.04,
             0.14, 0.1, 0.14, 0.1, 0.17, 0.11, 0.17, 0.11]
    body = skin_body(nodes, edges, radii, color="fur_dark", subdiv=2, lumpy=0.03, name="rat_body")
    p = [body]
    eyes = [sphere(0.07, loc=(x, -1.62, 1.18), color="glow_red", segs=10, rings=6) for x in (-0.2, 0.2)]
    ears = []
    for x in (-0.28, 0.28):
        e = cyl(0.2, 0.04, loc=(x, -1.2, 1.42), rot=(70, 0, -25 if x < 0 else 25), color="skin_pale", segs=14)
        ears.append(e)
    plate = box((0.95, 1.1, 0.09), loc=(0, 0.25, 1.52), rot=(6, 0, 0), color="rust", bevel=0.03)   # bolted scrap
    plate2 = box((0.8, 0.7, 0.08), loc=(0, -0.65, 1.45), rot=(-10, 0, 0), color="rust_dark", bevel=0.03)
    bolts = [cyl(0.055, 0.08, loc=(x, y, z), color="steel", segs=8)
             for x in (-0.36, 0.36) for (y, z) in ((-0.15, 1.58), (0.65, 1.6))]
    teeth = [cone(0.035, 0.14, loc=(x, -2.02, 0.84), rot=(180, 0, 0), color="tooth", segs=6) for x in (-0.04, 0.04)]
    p += eyes + ears + [plate, plate2] + bolts + teeth
    rig = [
        make_bone("Spine", (0, 1.1, 0.9), (0, -0.6, 1.0), parts=[plate] + bolts),
        make_bone("Chest", (0, -0.6, 1.0), (0, -1.35, 1.05), parent="Spine", parts=[plate2]),
        make_bone("Head", (0, -1.35, 1.05), (0, -2.0, 0.95), parent="Chest", parts=eyes + ears + teeth),
        make_bone("Tail1", (0, 1.1, 0.9), (0.2, 2.7, 0.7), parent="Spine"),
        make_bone("Tail2", (0.2, 2.7, 0.7), (0.7, 3.9, 1.2), parent="Tail1"),
        make_bone("LegFL", (-0.45, -0.6, 0.6), (-0.5, -0.75, 0.05), parent="Chest"),
        make_bone("LegFR", (0.45, -0.6, 0.6), (0.5, -0.75, 0.05), parent="Chest"),
        make_bone("LegBL", (-0.5, 1.0, 0.6), (-0.55, 0.8, 0.05), parent="Spine"),
        make_bone("LegBR", (0.5, 1.0, 0.6), (0.55, 0.8, 0.05), parent="Spine"),
    ]
    K.export_asset(p, "Example_Rust_Rat", CAT, origin="bottom", rig=rig,
                   roblox="Rigged creature (bones). Eyes = _Glow mesh (Neon).")


def rusted_cab():
    p = []
    K.define_material("cab_paint", "painted", "7a2f28", rust=0.55)
    lower = box((8, 6.5, 3.6), loc=(0, -4.2, 3.0), color="cab_paint", bevel=0.25, segments=3)
    upper = box((7.6, 5.2, 3.4), loc=(0, -3.6, 6.4), color="cab_paint", bevel=0.35, taper=(0.96, 0.86), segments=3)
    p += [lower, upper]
    p.append(box((6.4, 0.12, 2.3), loc=(0, -6.05, 6.55), rot=(-14, 0, 0), color="glass_dark"))       # windscreen
    for x in (-3.86, 3.86):
        p.append(box((0.12, 3.0, 1.9), loc=(x, -3.4, 6.6), color="glass_dark"))                       # side windows
        p.append(box((0.1, 2.6, 2.8), loc=(x * 1.01, -3.3, 3.3), color="cab_paint", bevel=0.05))      # door panel
        p.append(box((0.18, 0.6, 0.15), loc=(x * 1.03, -2.3, 4.3), color="chrome", bevel=0.04))      # handle
    p.append(box((7.0, 0.35, 2.2), loc=(0, -7.5, 3.2), color="steel_dark", bevel=0.08))                # grille
    for i in range(7):
        p.append(box((6.6, 0.2, 0.09), loc=(0, -7.68, 2.35 + i * 0.28), color="chrome", bevel=0.02))
    p.append(box((8.6, 0.6, 0.9), loc=(0, -7.8, 1.6), color="rust", bevel=0.12))                       # bumper
    for x in (-2.9, 2.9):
        p.append(cyl(0.48, 0.25, loc=(x, -7.65, 4.3), rot=(90, 0, 0), color="chrome", segs=20))        # light ring
        p.append(cyl(0.4, 0.2, loc=(x, -7.72, 4.3), rot=(90, 0, 0), color="glass_amber", segs=20))
    p.append(box((8.2, 22, 1.0), loc=(0, 8.5, 1.9), color="rust_dark", bevel=0.1))                     # chassis
    for y in (-4.6, 7.0, 11.5):
        for x in (-3.75, 3.75):
            p.append(lathe([(0.0, -0.5), (1.15, -0.5), (1.5, -0.42), (1.55, 0.0), (1.5, 0.42), (1.15, 0.5),
                            (0.0, 0.5)], loc=(x, y, 1.55), rot=(0, 90, 0), color="rubber", segs=28))
            p.append(cyl(0.75, 1.06, loc=(x, y, 1.55), rot=(0, 90, 0), color="rust", segs=16))
    p.append(cyl(0.22, 7.5, loc=(3.2, -1.3, 7.0), color="rust_dark", segs=12))                         # exhaust
    K.export_asset(p, "Example_Rusted_Truck_Cab", CAT, origin="bottom",
                   roblox="Anchored static prop. A 5-stud character fits through the door.")


K.run_batch([("machete", rust_machete), ("rat", rust_rat), ("cab", rusted_cab)])
