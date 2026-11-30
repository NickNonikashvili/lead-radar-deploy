"""AFTERSKY monsters: The Drowned Coast (Lv 60-200), flooded suburbs and the grey Ash Sea.
Ash Crab, Diver Hollowed, Kelp Horror, Tide Wraith, Lighthouse Echo, BOSS The Deep Crab Queen.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup --python _Source/generators/monsters_a_coast.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monsters_a_lib import *
from monsters_a_lib import _co_nrm
from monsters_a_graveyard import place_axes, hollowed_eyes, ink_wound
from monsters_a_towking import between, beam, wheel
from monsters_a_babel import barnacles, bx
from monsters_a_rootwild import branch_tree

CAT = "Monsters/Drowned_Coast"
K.define_material("ma_car_paint", "painted", "4d5d66", rust=0.85)
K.define_material("ma_kelp_light", "plant", "5a6b3a")


# -----------------------------------------------------------------------------------------------------
# crab limbs
# -----------------------------------------------------------------------------------------------------
def crab_leg(A, side, reach, height, s=1.0, color="ma_crab_leg", spines=True, fwd=0.0):
    """Walking leg from attach point A, splaying outward (side) and down to the ground. Returns (parts, joints)."""
    A = Vector(A)
    out = Vector((side, fwd, 0)).normalized()
    K1 = A + out * reach * 0.42 + Vector((0, 0, height * 0.55))
    K2 = K1 + out * reach * 0.38 + Vector((0, 0, -height * 0.15))
    T = Vector((K2.x + out.x * reach * 0.22, K2.y + out.y * reach * 0.22, 0.02))
    parts = [tube([tuple(A), tuple(A.lerp(K1, 0.5) + Vector((0, 0, 0.08 * s))), tuple(K1)], [0.22 * s, 0.24 * s, 0.17 * s],
                  color=color, segs=8, smooth=2, flat=0.8, name="merus"),
             tube([tuple(K1), tuple(K2)], [0.16 * s, 0.14 * s], color=color, segs=8, name="carpus"),
             tube([tuple(K2), tuple(K2.lerp(T, 0.55) + out * 0.08 * s), tuple(T)], [0.13 * s, 0.09 * s, 0.015 * s],
                  color=color, segs=8, smooth=2, name="dactyl"),
             sphere(0.19 * s, loc=tuple(K1), color=color, segs=8, rings=6, name="knee"),
             sphere(0.15 * s, loc=tuple(K2), color=color, segs=8, rings=6, name="knee")]
    if spines:
        for t in (0.3, 0.6, 0.85):
            p = A.lerp(K1, t) + Vector((0, 0, 0.17 * s))
            c = cone(0.04 * s, 0.18 * s, color="bone_dark", segs=5, name="spine")
            orient_ob(c, tuple(p), (out.x * 0.3, out.y * 0.3, 1))
            parts.append(c)
    return parts, (A, K1, K2, T)


def crab_claw(A, side, fwd_len, s=1.0, color="ma_crab_shell", tip="bone_dark", open_deg=28, raise_=0.6):
    """Cheliped: arm forward-out, big hand with fixed finger + hinged dactyl. Returns (arm_parts, hand_parts, joints)."""
    A = Vector(A)
    E = A + Vector((side * 0.9 * s, -0.55 * fwd_len, raise_ * s))
    W = E + Vector((side * 0.15 * s, -0.55 * fwd_len, -0.1 * s))
    arm = [tube([tuple(A), tuple(A.lerp(E, 0.5) + Vector((0, 0, 0.1 * s))), tuple(E)], [0.3 * s, 0.36 * s, 0.28 * s],
                color=color, segs=9, smooth=2, flat=0.85, name="claw_arm"),
           tube([tuple(E), tuple(W)], [0.3 * s, 0.34 * s], color=color, segs=9, name="claw_carpus"),
           sphere(0.32 * s, loc=tuple(E), color=color, segs=10, rings=6, name="claw_elbow")]
    d = (W - E).normalized()
    up = Vector((0, 0, 1))
    hand_c = W + d * 0.55 * s
    hand = sphere(1.0, segs=14, rings=10, color=color, scale=(0.45 * s, 0.75 * s, 0.4 * s), name="claw_hand")
    q = Vector((0, 1, 0)).rotation_difference(d)
    hand.data.transform(q.to_matrix().to_4x4())
    move(hand, loc=tuple(hand_c))
    sculpt(hand, [("ridge", tuple(hand_c - d * 0.5 * s + up * 0.3 * s), tuple(hand_c + d * 0.5 * s + up * 0.3 * s),
                   0.15 * s, 0.05 * s)])
    base = hand_c + d * 0.6 * s
    fixed = tube([tuple(base - up * 0.1 * s), tuple(base + d * 0.55 * s - up * 0.12 * s), tuple(base + d * 1.05 * s + up * 0.02 * s)],
                 [0.2 * s, 0.14 * s, 0.03 * s], color=tip, segs=8, smooth=2, flat=0.75, name="claw_fixed")
    R = Matrix.Rotation(math.radians(open_deg), 3, d.cross(up).normalized() if abs(d.z) < 0.9 else Vector((1, 0, 0)))
    dd = (R @ d).normalized()
    hinge = base + up * 0.18 * s - d * 0.15 * s
    dact = tube([tuple(hinge), tuple(hinge + dd * 0.6 * s + up * 0.08 * s), tuple(hinge + dd * 1.15 * s - up * 0.05 * s)],
                [0.18 * s, 0.13 * s, 0.03 * s], color=tip, segs=8, smooth=2, flat=0.75, name="claw_dactyl")
    teeth = []
    for k in range(4):
        p = (base + d * (0.15 + 0.2 * k) * s + up * 0.04 * s)
        t = cone(0.04 * s, 0.12 * s, color="bone", segs=5, name="claw_tooth")
        move(t, loc=tuple(p))
        teeth.append(t)
    return arm, [hand, fixed] + teeth, [dact], (A, E, W, hand_c, hinge, hinge + dd * 1.15 * s)


def eyestalk(base, top, s=1.0, color="ma_crab_shell", glow="glow_ember"):
    return [tube([tuple(base), tuple(Vector(base).lerp(Vector(top), 0.5) + Vector((0, -0.05, 0))), tuple(top)],
                 [0.09 * s, 0.07 * s, 0.08 * s], color=color, segs=7, smooth=2, name="eyestalk"),
            sphere(0.13 * s, loc=tuple(Vector(top) + Vector((0, -0.04, 0.06))), color=glow, segs=10, rings=6, name="eye")]


# =====================================================================================================
# ASH CRAB (lives in a drowned car)
# =====================================================================================================
def ash_crab():
    # --- the car shell: a rusted hatchback, carried nose-down with the engine bay as the crab's doorway ---
    car = []
    car.append(bx((4.6, 8.6, 1.7), loc=(0, 0.6, 0.0), color="ma_car_paint", bevel=0.35))
    car.append(bx((4.3, 5.0, 1.6), loc=(0, 1.6, 1.55), color="ma_car_paint", bevel=0.35, taper=(0.9, 0.82)))
    car.append(bx((4.0, 0.12, 1.3), loc=(0, -0.95, 1.5), rot=(-35, 0, 0), color="glass_dark"))              # windscreen
    car.append(bx((3.8, 0.12, 1.2), loc=(0, 4.0, 1.5), rot=(25, 0, 0), color="glass_dark"))                 # hatch glass
    for x in (-2.0, 2.0):
        car.append(bx((0.12, 3.6, 1.0), loc=(x * 1.04, 1.55, 1.55), color="glass_dark"))                    # side windows
        car.append(bx((0.06, 0.05, 1.55), loc=(x * 1.17, 0.6, 0.0), color="soot"))                            # door seam
        car.append(bx((0.06, 0.05, 1.55), loc=(x * 1.17, 2.5, 0.0), color="soot"))
        car.append(bx((0.16, 0.5, 0.14), loc=(x * 1.17, 1.0, 0.45), color="chrome", bevel=0.03))            # handle
        car.append(bx((0.2, 0.45, 0.3), loc=(x * 1.12, -1.0, 1.2), color="plastic_black", bevel=0.05))      # mirror
    car.append(bx((4.8, 0.5, 0.55), loc=(0, 4.95, -0.4), color="plastic_grey", bevel=0.12))                 # rear bumper
    car.append(bx((1.4, 0.15, 0.5), loc=(1.3, 4.9, 0.35), color="ma_cab_paint", bevel=0.05))                 # tail lamp
    car.append(bx((1.4, 0.15, 0.5), loc=(-1.3, 4.9, 0.35), color="ma_cab_paint", bevel=0.05))
    car.append(bx((4.4, 2.2, 0.15), loc=(0, -2.6, 0.75), rot=(-55, 0, 0), color="ma_car_paint", bevel=0.05))  # hood flipped up
    car.append(bx((4.7, 0.5, 0.55), loc=(0, -3.55, -0.45), color="plastic_grey", bevel=0.12))               # front bumper
    for x in (-1.6, 1.6):
        car.append(cyl(0.32, 0.15, loc=(x, -3.45, 0.25), rot=(90, 0, 0), color="chrome", segs=14))
        car.append(cyl(0.27, 0.12, loc=(x, -3.52, 0.25), rot=(90, 0, 0), color="glass_amber", segs=14))
    # wheel wells (dark arches the legs come out of) + one bare rim left on
    for y in (-1.9, 3.3):
        for x in (-2.32, 2.32):
            car.append(cyl(1.0, 0.25, loc=(x, y, -0.4), rot=(0, 90, 0), color="soot", segs=16))
    car += wheel((2.2, 3.3, -0.6), r=0.85, w=0.5, axis=(1, 0, 0), tire="rust_dark", rim="rust", segs=14)
    # roof crust: barnacles, kelp, ash
    roof = car[1]
    crust = barnacles(roof, 30, lambda x, y, z: z > 2.0, seed=4, s=1.4)
    kelp = strips([(x, y, 2.3) for x, y in ((-1.5, 0.5), (1.4, 1.2), (-1.2, 2.8), (1.5, 3.4), (0.3, 0.2))], 1.8, 0.3,
                  "kelp", seed=6, curl=0.3, thick=0.012)
    ash = pages_on(roof, 6, 0.9, ["ash_light", "ash"], seed=7, region=lambda x, y, z: z > 2.1, lift=0.02, thick=0.06,
                   curl=5)
    car += crust + kelp + ash
    # carry pose: car tilted nose-down/back-up, lifted on the legs
    for o in car:
        move(o, rot=(-9, 0, 0), loc=(0, 0.6, 2.45))
    # --- the crab ---
    sk = Skel()
    t0 = sk.add((0, 1.5, 2.2), (0.6, 0.5), "Abdomen")
    sk.chain(t0, [(0, -0.3, 2.0), (0, -1.9, 1.85), (0, -2.75, 1.75)], [(1.6, 0.85), (1.5, 0.9), (1.1, 0.7)],
             names=["Thorax", "Front", "Face"], sub=2)
    crab = sk.build("ma_crab_shell_ash", subdiv=2, lumpy=0.04, seed=3, name="crab")
    sculpt(crab, [("ridge", (-1.0, -2.95, 2.25), (1.0, -2.95, 2.25), 0.18, 0.08),
                  ("bulge", (0, -2.9, 1.6), (0.5, 0.3, 0.3), -0.08)])
    parts = car + [crab]
    eyes = eyestalk((0.35, -2.85, 2.25), (0.5, -3.05, 3.0), s=1.1) + eyestalk((-0.35, -2.85, 2.25), (-0.5, -3.05, 3.0), s=1.1)
    mouth = []
    for sx in (1, -1):
        for k in range(2):
            m = tube([(sx * 0.15 * (k + 1), -3.2, 1.75), (sx * 0.18 * (k + 1), -3.35, 1.45), (sx * 0.12 * (k + 1), -3.3, 1.15)],
                     [0.08, 0.06, 0.02], color="ma_crab_leg", segs=6, smooth=2, name="maxilliped")
            mouth.append(m)
    parts += eyes + mouth
    legs = {}
    for side, L in ((1, "L"), (-1, "R")):
        for k, (y, z, reach, fwd) in enumerate(((-1.9, 1.7, 3.2, -0.45), (0.5, 1.7, 3.4, 0.0), (2.6, 1.9, 3.0, 0.5))):
            lp, j = crab_leg((side * 1.4, y, z), side, reach, 1.6, s=1.1, fwd=fwd)
            legs[f"{L}{k + 1}"] = (lp, j)
            parts += lp
    claws = {}
    for side, L in ((1, "L"), (-1, "R")):
        big = 1.3 if side > 0 else 1.0
        arm, hand, dact, j = crab_claw((side * 1.2, -2.4, 1.6), side, 2.6 * big, s=big, raise_=0.4)
        claws[L] = (arm, hand, dact, j)
        parts += arm + hand + dact
    rig = [make_bone("Body", (0, 1.5, 2.2), (0, -2.75, 1.85), parts=[]),
           make_bone("Shell", (0, 2.5, 3.0), (0, -1.5, 3.5), parent="Body", parts=car),
           make_bone("Eyes", (0, -2.85, 2.25), (0, -3.05, 3.0), parent="Body", parts=eyes + mouth)]
    for key, (lp, (A, K1, K2, T)) in legs.items():
        rig += [make_bone(f"Leg{key}_Upper", tuple(A), tuple(K1), parent="Body", parts=lp[0:1] + lp[3:4] + lp[5:]),
                make_bone(f"Leg{key}_Mid", tuple(K1), tuple(K2), parent=f"Leg{key}_Upper", parts=lp[1:2] + lp[4:5]),
                make_bone(f"Leg{key}_Tip", tuple(K2), tuple(T), parent=f"Leg{key}_Mid", parts=lp[2:3])]
    for L, (arm, hand, dact, (A, E, W, hc, hinge, dt)) in claws.items():
        rig += [make_bone(f"Claw{L}_Arm", tuple(A), tuple(E), parent="Body", parts=arm[:1] + arm[2:]),
                make_bone(f"Claw{L}_Wrist", tuple(E), tuple(W), parent=f"Claw{L}_Arm", parts=arm[1:2]),
                make_bone(f"Claw{L}_Hand", tuple(W), tuple(hc + (hc - W)), parent=f"Claw{L}_Wrist", parts=hand),
                make_bone(f"Claw{L}_Pincer", tuple(hinge), tuple(dt), parent=f"Claw{L}_Hand", parts=dact)]
    export(parts, "Ash_Crab", CAT, rig=rig,
           roblox="Rigged crab (bones). The car shell is bound to the 'Shell' bone. Eyes = _Glow (Neon ember).",
           notes="Ashborn. An ash-grey hermit crab that wears a drowned rusted hatchback as its shell: legs out of the "
                 "wheel wells, claws and eyestalks out of the open engine bay, barnacles and kelp on the roof. "
                 "~12 studs long.")


# =====================================================================================================
# DIVER HOLLOWED
# =====================================================================================================
def diver_hollowed():
    h = humanoid(H=5.8, color="ma_hull_skin", thin=0.95, muscle=0.95, gaunt=0.8, face="hollow", hunch=12, arm_a=16,
                 elbow_bend=30, hand_curl=50, knee_bend=12, seed=61, stance=1.12, head=True)
    J, s, body = h["J"], h["s"], h["body"]
    parts = [p for p in h["parts"]]
    pz, nz = J["Pelvis"][2], J["Neck0"][2]
    suit = garment(body, lambda x, y, z: z > 0.5 and z < nz + 0.1, "ma_wetsuit", offset=0.04, thick=0.0, tatter=0.0,
                   holes=0.025, seed=2, noise=0.01, name="wetsuit", dec=0.6)
    parts.append(suit)
    # weighted lead boots
    boots = []
    for nm, side in (("Left", 1), ("Right", -1)):
        a = J[nm + "Ankle"]
        boots += [bx((0.62 * s, 1.25 * s, 0.55 * s), loc=(a[0], -0.25 * s, 0.28 * s), color="lead", bevel=0.06),
                  bx((0.68 * s, 1.32 * s, 0.12 * s), loc=(a[0], -0.25 * s, 0.06 * s), color="ma_brass_old", bevel=0.03),
                  cyl(0.24 * s, 0.35 * s, loc=(a[0], 0.0, 0.7 * s), color="rubber", segs=12)]
    parts += boots
    # brass hard-hat diving helmet + corselet (breastplate)
    hc = Vector(J["Head"])
    helm = sphere(0.52 * s, loc=tuple(hc + Vector((0, 0.02, 0.05))), color="copper", segs=24, rings=16, name="helmet")
    neck_ring = torus(0.46 * s, 0.07 * s, loc=tuple(hc + Vector((0, 0.02, -0.42 * s))), color="ma_brass_old", seg=20, seg2=6)
    corselet = lathe([(0.0, 0.25), (0.5, 0.22), (0.85, 0.08), (1.0, -0.15), (0.98, -0.3), (0.5, -0.12), (0.0, -0.1)],
                     color="ma_brass_old", segs=20, name="corselet", scale=(0.95 * s, 0.75 * s, 0.9 * s))
    move(corselet, loc=tuple(Vector(J["Neck0"]) + Vector((0, 0.0, -0.05))))
    bolts = []
    for k in range(10):
        a = k / 10 * 2 * math.pi
        bolts.append(cyl(0.05, 0.08, loc=tuple(Vector(J["Neck0"]) + Vector((math.cos(a) * 0.85 * s, math.sin(a) * 0.64 * s,
                                                                           -0.17 * s))), color="ma_brass_old", segs=6))
    ports, grills = [], []
    for d_, r in (((0, -1, 0), 0.22), ((1, -0.2, 0), 0.15), ((-1, -0.2, 0), 0.15), ((0, -0.5, 0.85), 0.12)):
        dv = Vector(d_).normalized()
        c = hc + Vector((0, 0.02, 0.05)) + dv * 0.5 * s
        rim = torus(r * s, 0.05 * s, color="ma_brass_old", seg=18, seg2=5, name="port_rim")
        orient_ob(rim, tuple(c), tuple(dv))
        gl = cyl(r * s * 0.95, 0.04, color="glass_dark", segs=18, name="port_glass")
        orient_ob(gl, tuple(c - dv * 0.02), tuple(dv))
        ports += [rim, gl]
        if d_ == (0, -1, 0):
            for k in range(3):
                g = cyl(0.025, r * 2 * s, color="ma_brass_old", segs=5, name="grill")
                orient_ob(g, tuple(c + dv * 0.05 + Vector(((k - 1) * 0.12 * s, 0, 0))), (0, 0, 1))
                grills.append(g)
    valve = cyl(0.08, 0.3, color="ma_brass_old", segs=8, name="air_valve")
    orient_ob(valve, tuple(hc + Vector((0.1, 0.45 * s, 0.1))), (0.2, 1, 0.3))
    hose = tube([tuple(hc + Vector((0.12, 0.6 * s, 0.15))), tuple(hc + Vector((0.3, 1.0, -0.2))),
                 tuple(Vector(J["Waist"]) + Vector((0.4, 0.9, -0.2))), tuple(Vector(J["Pelvis"]) + Vector((0.2, 1.3, -1.6))),
                 (0.5, 1.6 * s, 0.12)], [0.08, 0.08, 0.08, 0.075, 0.07], color="rubber", segs=7, smooth=3, name="air_hose")
    eyes = hollowed_eyes(h["face"], r=0.045, color="glow_cyan")
    parts += [helm, neck_ring, corselet, valve, hose] + bolts + ports + grills + eyes
    # kelp rope coiled over the shoulder, a net bag of brine pearls at the belt
    coil = torus(0.75 * s, 0.07, color="ma_kelp_light", seg=20, seg2=6, scale=(1.0, 0.45, 1.3), name="kelp_rope")
    move(coil, rot=(0, 0, 0))
    move(coil, rot=(0, -35, 0), loc=tuple(Vector(J["Chest"]) + Vector((0.05, 0.0, 0.0))))
    belt = torus(0.58 * s, 0.06, loc=tuple(Vector(J["Waist"]) + Vector((0, 0.0, -0.15))), color="leather_dark", seg=20,
                 seg2=5, scale=(1.0, 0.78, 1.0))
    bag = sphere(0.3, loc=tuple(Vector(J["Waist"]) + Vector((-0.55, -0.15, -0.5))), color="ma_kelp_light", segs=10, rings=8,
                 scale=(0.9, 0.8, 1.1))
    pearls = [sphere(0.08, loc=tuple(Vector(J["Waist"]) + Vector((-0.55 + dx, -0.42, -0.5 + dz))), color="pearl", segs=8,
                     rings=6) for dx, dz in ((-0.1, 0.05), (0.08, -0.05), (0.0, 0.14))]
    knife = [bx((0.08, 0.12, 0.5), loc=tuple(Vector(J["RightHip"]) + Vector((-0.42, -0.1, 0.0))), color="ma_brass_old", bevel=0.02)]
    parts += [coil, belt, bag] + pearls + knife
    # harpoon spear in the right hand (barbed iron head, rope)
    rw, rd = Vector(J["RightWrist"]), Vector(J["RightHandDir"])
    g = rw + rd * 0.33 * s
    ax = Vector((0.05, -0.55, 1.0)).normalized()
    shaft = between(lambda L: cyl(0.06, L, color="wood_dark", segs=8, name="harpoon_shaft"), tuple(g - ax * 1.6),
                    tuple(g + ax * 3.4))
    head = cone(0.13, 0.65, color="iron", segs=8, name="harpoon_head")
    orient_ob(head, tuple(g + ax * 3.7), tuple(ax))
    barbs = []
    for k in range(2):
        b = cone(0.06, 0.4, color="iron", segs=5, name="barb")
        orient_ob(b, tuple(g + ax * 3.5 + Vector((0.12 * (1 - 2 * k), 0, 0))), tuple((-ax + Vector((0.6 * (1 - 2 * k), 0, 0))).normalized()))
        barbs.append(b)
    ferrule = cyl(0.09, 0.3, color="iron", segs=8, name="ferrule")
    orient_ob(ferrule, tuple(g + ax * 3.3), tuple(ax))
    rope = tube([tuple(g + ax * 3.2), tuple(g + ax * 2.0 + Vector((0.3, 0.1, -0.4))), tuple(g + Vector((0.4, 0.2, -0.6)))],
                0.025, color="burlap", segs=4, smooth=2, name="harpoon_rope")
    harpoon = [shaft, head, ferrule, rope] + barbs
    parts += harpoon
    # torn suit: grey husk skin + ink wounds showing through tears
    parts += ink_wound(tuple(Vector(J["LeftElbow"]).lerp(Vector(J["LeftWrist"]), 0.4) + Vector((0.1, -0.08, 0))), (0.4, -1, 0),
                       L=0.3, seed=4)
    parts += ink_wound(tuple(Vector(J["LeftKnee"]) + Vector((0.0, -0.2, 0.35))), (0, -1, 0), L=0.25, seed=5)
    rig = r15_rig(J, head_parts=[helm, neck_ring, valve] + ports + grills + eyes,
                  hand_parts={"Right": h["hands"]["Right"] + harpoon},
                  foot_parts={"Left": boots[0:3], "Right": boots[3:6]},
                  torso_parts=[corselet, coil] + bolts, lower_parts=[belt, bag] + pearls + knife)
    export(parts, "Diver_Hollowed", CAT, rig=rig,
           roblox="Rigged R15-style humanoid (bones). Harpoon bound to RightHand, helmet to Head. Eyes behind the "
                  "viewport = _Glow (Neon cyan).",
           notes="Hollowed. A Stray lost in an old brass hard-hat diving suit: torn wetsuit over grey husk skin, lead "
                 "boots, cut air hose, kelp rope coil, net of brine pearls, barbed harpoon. ~6 studs.")


# =====================================================================================================
# KELP HORROR
# =====================================================================================================
def kelp_horror():
    h = humanoid(H=9.5, color="ma_kelp_dark", thin=1.15, muscle=1.1, hunch=30, head_tilt=10, arm_a=14, elbow_bend=25,
                 arm_len=1.3, knee_bend=20, seed=71, stance=1.2, head=False, feet=False, fingers=4, finger_len=1.5,
                 hand_curl=40, lumpy=0.08, body_dec=0.55)
    J, s, body = h["J"], h["s"], h["body"]
    parts = list(h["parts"])
    rnd = random.Random(5)
    # the head: a hooded mass of kelp with a hollow and two glowing eyes
    n1 = Vector(J["Neck1"])
    hc = n1 + Vector((0, -0.55, 0.45))
    head = ico(0.85, loc=tuple(hc), color="ma_kelp_dark", subdiv=3, scale=(1.0, 1.1, 1.15))
    add_noise(head, 0.12, scale=2.5, seed=3)
    sculpt(head, [("bulge", tuple(hc + Vector((0, -0.9, -0.1))), (0.55, 0.4, 0.45), -0.35)])
    eyes = [sphere(0.11, loc=tuple(hc + Vector((sx * 0.22, -0.72, 0.0))), color="glow_cyan", segs=10, rings=6)
            for sx in (1, -1)]
    parts += [head] + eyes
    # kelp blades hanging everywhere (long wavy strips) and float bladders, some glowing
    co, nr = _co_nrm(body)
    idx = [i for i in range(len(co)) if co[i][2] > 2.0]
    tops = [tuple(Vector(co[i]) + Vector(nr[i]) * 0.05) for i in rnd.sample(idx, 34)]
    blades = strips(tops, 2.6, 0.32, "kelp", seed=11, curl=0.35, thick=0.015)
    blades += strips([tuple(Vector(hc) + Vector((rnd.uniform(-0.6, 0.6), rnd.uniform(-0.3, 0.6), 0.5))) for _ in range(10)],
                     2.2, 0.3, "ma_kelp_light", seed=12, curl=0.35, thick=0.015)
    floats, fglow = [], []
    for k in range(14):
        i = rnd.choice(idx)
        p = Vector(co[i]) + Vector(nr[i]) * 0.15
        col = "glow_aurora" if k % 3 == 0 else "ma_kelp_light"
        f = sphere(rnd.uniform(0.13, 0.24), loc=tuple(p), color=col, segs=10, rings=7, scale=(1, 1, 1.25), name="float")
        (fglow if col.startswith("glow") else floats).append(f)
    parts += blades + floats + fglow
    # tentacle bundles instead of hands
    tents = {}
    for nm, side in (("Left", 1), ("Right", -1)):
        w = Vector(J[nm + "Wrist"])
        d = Vector(J[nm + "HandDir"])
        tl = []
        for k in range(4):
            a = k / 4 * 2 * math.pi
            off = Vector((math.cos(a), math.sin(a), 0)) * 0.2
            pts = [w + off, w + d * 0.8 + off * 1.8 + Vector((0, -0.2, 0)), w + d * 1.6 + off * 2.5 + Vector((side * 0.2, -0.1, 0.1)),
                   w + d * 2.2 + off * 2.0 + Vector((side * 0.4, 0.2, 0.0))]
            tl.append(tube([tuple(p) for p in pts], [0.16, 0.12, 0.07, 0.015], color="ma_kelp_dark", segs=7, smooth=3,
                           name="tentacle"))
        tents[nm] = tl
        parts += tl
    # legs: kelp stalks rooted in a holdfast spreading on the ground
    hold = []
    for nm in ("Left", "Right"):
        a = Vector(J[nm + "Ankle"])
        hold.append(ico(0.55, loc=(a.x, a.y, 0.25), color="ma_kelp_dark", subdiv=2, scale=(1.3, 1.3, 0.55)))
        for k in range(6):
            ang = k / 6 * 2 * math.pi + rnd.uniform(-0.3, 0.3)
            dd = Vector((math.cos(ang), math.sin(ang), 0))
            hold.append(tube([tuple(Vector((a.x, a.y, 0.3)) + dd * 0.3), tuple(Vector((a.x, a.y, 0.1)) + dd * 0.9),
                              tuple(Vector((a.x, a.y, 0.03)) + dd * 1.4)], [0.13, 0.08, 0.02], color="ma_kelp_dark", segs=6,
                             smooth=2, name="holdfast"))
    parts += hold
    # driftwood ribs + anchor chain + barnacles
    ch = Vector(J["Chest"])
    drift = []
    for k in range(4):
        z = ch.z + 0.4 - k * 0.45
        for side in (1, -1):
            drift.append(tube([(side * 0.2, ch.y - 0.95, z), (side * 0.9, ch.y - 0.7, z - 0.15), (side * 1.25, ch.y - 0.1, z - 0.3)],
                              [0.1, 0.09, 0.05], color="driftwood", segs=6, smooth=2, name="driftwood_rib"))
    staff = between(lambda L: cyl(0.13, L, color="driftwood", segs=8, name="driftwood_staff"),
                    tuple(Vector(J["RightShoulder"]) + Vector((0.3, 0.9, 1.8))), tuple(Vector(J["Pelvis"]) + Vector((-1.0, 0.9, -2.2))))
    chain = chain_links(tuple(Vector(J["LeftShoulder"]) + Vector((0.1, -0.5, 0.2))),
                        tuple(Vector(J["Pelvis"]) + Vector((-0.6, -0.9, -0.6))), link=0.42, wire=0.07, color="rust", sag=0.3)
    parts += drift + [staff] + chain
    parts += barnacles(body, 30, lambda x, y, z: z > J["Waist"][2] and y > -0.2, seed=8, s=1.6)
    rig = r15_rig(J, head_parts=[head] + eyes, hand_parts={"Left": tents["Left"], "Right": tents["Right"]},
                  torso_parts=drift + [staff] + chain)
    export(parts, "Kelp_Horror", CAT, rig=rig,
           roblox="Rigged R15-style hulk (bones); tentacle bundles bound to the Hand bones. Glow = cyan eyes + aurora "
                  "float bladders (Neon).",
           notes="A hunched 10-stud mass of drowned kelp: blades hanging from every surface, glowing float bladders, "
                 "tentacle-bundle hands, holdfast feet, driftwood ribs, a draped anchor chain, barnacles.")


# =====================================================================================================
# TIDE WRAITH (Forgotten)
# =====================================================================================================
def tide_wraith():
    h = humanoid(H=7.0, color="ma_drowned_skin", thin=0.62, muscle=0.6, gaunt=1.2, face="hollow", hunch=18, head_tilt=6,
                 arm_a=38, elbow_bend=45, arm_len=1.2, finger_len=1.6, hand_curl=30, seed=81, arm_fwd=25, head=True,
                 claws="bone_dark")
    J, s, body = h["J"], h["s"], h["body"]
    # the wraith floats: delete the legs, the robe streams down into a twisting column of brine
    pz = J["Pelvis"][2]
    remove_faces(body, lambda x, y, z: z < pz - 0.3)
    parts = [body] + h["head"] + h["hands"]["Left"] + h["hands"]["Right"]
    robe = garment(body, lambda x, y, z: z > pz - 0.6 and (abs(x) < 0.78 * s * 0.62 + 0.25 or z > J["LeftElbow"][2] - 0.1),
                   "ma_wraith_cloth", offset=0.07, thick=0.04, tatter=0.5, holes=0.0, seed=3, noise=0.04, name="robe")
    hem = skirt((0, 0.1, 0), 0.6, 0.48, pz + 0.3, 0.55, "ma_wraith_cloth", flare=2.0, gap=0, tatter=1.1, seed=4, thick=0.04,
                rows=12, segs=26, wave=0.12, tilt=(0, 0.6))
    hc = Vector(J["Head"])
    hood = garment(h["head"][0], lambda x, y, z: y > hc.y - 0.22 or z > hc.z + 0.18, "ma_wraith_cloth", offset=0.16,
                   thick=0.04, tatter=0.2, seed=5, noise=0.05, name="hood")
    sculpt(hood, [("push", tuple(hc + Vector((0, 0.1, 0.4))), 0.6, (0, -0.15, 0.1)),
                  ("push", tuple(hc + Vector((0, 0.45, -0.2))), 0.5, (0, 0.2, -0.3))])
    # column of brine swirling down to the sea (touches the ground)
    col = []
    for k in range(3):
        hp = helix_around([(0, 0.4, pz - 0.2), (0.1, 0.9, pz * 0.55), (0.0, 1.3, 0.4)],
                          lambda t: 0.55 * (1 - t) + 0.25, 1.2, phase=k * 2.1, n=30, smooth_n=2)
        col.append(tube(hp + [(hp[-1][0] * 1.6, hp[-1][1] + 0.3, 0.05)], [0.3 - 0.2 * i / 30 for i in range(31)],
                        color="brine", segs=7, name="brine_column"))
    pool = ico(1.0, loc=(0, 1.3, 0.08), color="brine", subdiv=2, scale=(1.3, 1.2, 0.12))
    col.append(pool)
    # fishing net draped over the shoulders with cork floats, a string of brine pearls
    net = []
    for i in range(7):
        a = math.radians(20 + i * 23)
        pts = [tuple(Vector(J["Upper"]) + Vector((math.cos(a) * 0.75, math.sin(a) * 0.5 + 0.3 + 0.16 * k,
                                                  0.15 - k * 0.38 - abs(math.cos(a)) * 0.1))) for k in range(6)]
        net.append(tube(pts, 0.018, color="cloth_brown", segs=4, smooth=2, name="net"))
    for k in range(5):
        z = J["Upper"][2] + 0.15 - k * 0.38
        pts = [tuple(Vector(J["Upper"]) + Vector((math.cos(math.radians(a)) * (0.77 + 0.02 * k),
                                                  math.sin(math.radians(a)) * 0.52 + 0.3 + 0.16 * k,
                                                  z - J["Upper"][2] - abs(math.cos(math.radians(a))) * 0.1)))
               for a in range(10, 171, 15)]
        net.append(tube(pts, 0.016, color="cloth_brown", segs=4, name="net"))
    corks = [cyl(0.09, 0.18, loc=tuple(Vector(J["Upper"]) + Vector((math.cos(math.radians(a)) * 0.82,
                                                                    math.sin(math.radians(a)) * 0.55 + 0.75, -1.75))),
                 rot=(90, 0, a), color="wood_light", segs=8) for a in (30, 75, 115, 160)]
    pearls = [sphere(0.07, loc=tuple(Vector(J["Neck0"]) + Vector((math.cos(a) * 0.32, math.sin(a) * 0.28 - 0.05,
                                                                   -0.15 - 0.15 * max(0, -math.sin(a))))),
                     color="pearl", segs=8, rings=6) for a in [i / 14 * 2 * math.pi for i in range(14)]]
    eyes = hollowed_eyes(h["face"], r=0.06, color="glow_cyan")
    parts += [robe, hem, hood] + col + net + corks + pearls + eyes
    J2 = dict(J)
    rig = [make_bone("LowerTorso", J["Pelvis"], J["Waist"]),
           make_bone("UpperTorso", J["Waist"], J["Neck0"], parent="LowerTorso", parts=pearls),
           make_bone("Head", J["Neck0"], J["HeadTop"], parent="UpperTorso", parts=eyes),
           make_bone("Tail1", (0, 0.4, pz - 0.2), (0.1, 0.9, pz * 0.55), parent="LowerTorso"),
           make_bone("Tail2", (0.1, 0.9, pz * 0.55), (0.0, 1.3, 0.3), parent="Tail1")]
    for nm in ("Left", "Right"):
        rig += [make_bone(nm + "UpperArm", J[nm + "Shoulder"], J[nm + "Elbow"], parent="UpperTorso"),
                make_bone(nm + "LowerArm", J[nm + "Elbow"], J[nm + "Wrist"], parent=nm + "UpperArm"),
                make_bone(nm + "Hand", J[nm + "Wrist"], J[nm + "HandEnd"], parent=nm + "LowerArm", parts=h["hands"][nm])]
    export(parts, "Tide_Wraith", CAT, rig=rig,
           roblox="Rigged floating wraith (R15 upper body + Tail1/Tail2 for the brine column). Eyes = _Glow (Neon cyan).",
           notes="Forgotten. A drowned hooded wraith with long clawed hands, a fishing net and corks over its shoulders, "
                 "a string of brine pearls, its tattered robe streaming down into a twisting column of brine. ~7 studs.")


# =====================================================================================================
# LIGHTHOUSE ECHO (Forgotten)
# =====================================================================================================
def lighthouse_echo():
    h = humanoid(H=7.0, color="ma_hull_skin_pale", thin=0.85, muscle=0.8, hunch=6, arm_a=14, elbow_bend=40, seed=91,
                 head=False, hand_curl=55, stance=1.0, arm_fwd=10)
    J, s, body = h["J"], h["s"], h["body"]
    parts = list(h["parts"])
    pz, nz = J["Pelvis"][2], J["Neck0"][2]
    coat = garment(body, lambda x, y, z: (abs(x) < 0.8 * s and pz - 0.3 < z < nz + 0.15) or
                   (abs(x) >= 0.8 * s and z > J["LeftWrist"][2] + 0.2), "ma_oilskin", offset=0.1, thick=0.0, tatter=0.05,
                   seed=2, noise=0.03, name="oilskin", sag=0.03)
    hem = skirt((0, 0.06, 0), 0.52 * s * 0.85, 0.36 * s * 0.85, pz + 0.2, J["LeftKnee"][2] - 0.5, "ma_oilskin", flare=1.3,
                gap=24, tatter=0.15, seed=3, thick=0.05, rows=8, segs=24, wave=0.05)
    boots = garment(body, lambda x, y, z: z < J["LeftKnee"][2] - 0.2, "rubber", offset=0.07, thick=0.0, seed=4, noise=0.01,
                    name="sea_boots", dec=0.7)
    trousers = garment(body, lambda x, y, z: abs(x) < 0.75 * s and J["LeftKnee"][2] - 0.3 < z < pz, "cloth_blue", offset=0.05,
                       thick=0.0, seed=5, noise=0.02, name="trousers")
    parts += [coat, hem, boots, trousers]
    # toggles down the front
    for k in range(4):
        sm = surface_line(coat, [(0.05, -5, J["Chest"][2] + 0.25 - k * 0.42)], (0, 1, 0), back=0.0)
        if sm:
            t = cyl(0.04, 0.22, color="wood_dark", segs=6, name="toggle")
            orient_ob(t, tuple(sm[0][0] + sm[0][1] * 0.04), (1, 0, 0))
            parts.append(t)
    # head = a lighthouse lamp room: brass gallery, Fresnel lens rings around a lamp, domed cap + sou'wester brim
    n1 = Vector(J["Neck1"])
    lc = n1 + Vector((0, -0.05, 0.75))
    lamp = [lathe([(0.0, -0.75), (0.45, -0.75), (0.5, -0.6), (0.48, -0.5), (0.0, -0.5)], color="ma_brass_old", segs=20,
                  name="lamp_base"),
            lathe([(0.0, 0.48), (0.5, 0.48), (0.55, 0.55), (0.42, 0.75), (0.15, 0.9), (0.06, 1.05), (0.0, 1.1)],
                  color="ma_brass_old", segs=20, name="lamp_dome"),
            torus(0.62, 0.035, loc=(0, 0, -0.5), color="steel_dark", seg=24, seg2=4)]
    for k in range(8):                                                   # glazing bars
        a = k / 8 * 2 * math.pi
        lamp.append(bx((0.05, 0.05, 1.0), loc=(math.cos(a) * 0.47, math.sin(a) * 0.47, 0.0), color="ma_brass_old"))
    for k in range(5):                                                   # fresnel prism rings
        z = -0.32 + k * 0.16
        r = 0.34 - abs(k - 2) * 0.03
        lamp.append(torus(r, 0.06, loc=(0, 0, z), color="crystal", seg=20, seg2=5, scale=(1, 1, 0.8)))
    lens_glow = [sphere(0.24, loc=(0, 0, 0.0), color="glow_lantern", segs=14, rings=10)]
    # sou'wester hat brim around the dome
    brim = lathe([(0.45, 0.5), (0.95, 0.38), (1.0, 0.33), (0.45, 0.43)], color="ma_oilskin", segs=24, name="souwester")
    sculpt(brim, [("push", (0, 0.9, 0.35), 0.6, (0, 0.15, -0.18))])
    vane = [cyl(0.02, 0.45, loc=(0, 0, 1.3), color="steel_dark", segs=6),
            slab([(0, 0), (0.35, 0.06), (0.35, 0.14), (0, 0.2)], thickness=0.02, color="ma_brass_old", name="vane")]
    move(vane[1], rot=(90, 0, 0), loc=(0.02, 0, 1.38))
    collar = cyl(0.28, 0.4, loc=(0, 0, -0.9), color="ma_brass_old", segs=14)
    head_parts = lamp + [brim, collar] + vane
    for o in head_parts + lens_glow:
        move(o, loc=tuple(lc))
    parts += head_parts + lens_glow
    # storm lantern held in the left hand (glowing), the keeper's oil can in the right
    lw, ld = Vector(J["LeftWrist"]), Vector(J["LeftHandDir"])
    g = lw + ld * 0.4 * s
    lant = [lathe([(0.0, -0.55), (0.28, -0.55), (0.3, -0.45), (0.22, -0.35), (0.0, -0.35)], color="ma_brass_old", segs=14),
            lathe([(0.0, 0.25), (0.25, 0.25), (0.2, 0.38), (0.08, 0.45), (0.0, 0.47)], color="ma_brass_old", segs=14),
            cyl(0.2, 0.6, loc=(0, 0, -0.05), color="glass_amber", segs=14),
            torus(0.18, 0.025, loc=(0, 0, 0.55), rot=(90, 0, 0), color="steel_dark", seg=12, seg2=4)]
    for k in range(4):
        a = k / 4 * 2 * math.pi + 0.4
        lant.append(cyl(0.02, 0.62, loc=(math.cos(a) * 0.23, math.sin(a) * 0.23, -0.05), color="steel_dark", segs=5))
    lant_glow = [sphere(0.11, loc=(0, 0, -0.05), color="glow_lantern", segs=10, rings=6)]
    for o in lant + lant_glow:
        move(o, loc=tuple(g + Vector((0, 0, -0.75))))
    rw, rd = Vector(J["RightWrist"]), Vector(J["RightHandDir"])
    g2 = rw + rd * 0.35 * s
    can = [cyl(0.25, 0.45, loc=tuple(g2 + Vector((0, 0, -0.45))), color="steel", segs=14),
           cone(0.25, 0.25, loc=tuple(g2 + Vector((0, 0, -0.1))), color="steel", segs=14),
           tube([tuple(g2 + Vector((0, -0.15, -0.3))), tuple(g2 + Vector((0, -0.55, -0.0))), tuple(g2 + Vector((0, -0.75, 0.15)))],
                [0.05, 0.035, 0.03], color="steel", segs=6, smooth=2, name="spout")]
    parts += lant + lant_glow + can
    # sea-salt crust: pale barnacles on the coat shoulders
    parts += barnacles(coat, 12, lambda x, y, z: z > J["Chest"][2] and abs(x) > 0.5, seed=12, s=1.0)
    J["Head"] = tuple(lc)
    J["HeadTop"] = tuple(lc + Vector((0, 0, 1.4)))
    rig = r15_rig(J, head_parts=head_parts + lens_glow, hand_parts={"Left": h["hands"]["Left"] + lant + lant_glow,
                                                                    "Right": h["hands"]["Right"] + can})
    export(parts, "Lighthouse_Echo", CAT, rig=rig,
           roblox="Rigged R15-style humanoid (bones). Glow = the lamp inside its Fresnel-lens head and the storm "
                  "lantern (Neon warm lantern light).",
           notes="Forgotten. The echo of a lighthouse keeper: yellow oilskin coat, sea boots, and in place of a head a "
                 "brass lamp room with Fresnel lens rings and a sou'wester brim. Carries a storm lantern and oil can. "
                 "~7.3 studs.")


# =====================================================================================================
# BOSS: THE DEEP CRAB QUEEN
# =====================================================================================================
def deep_crab_queen():
    S = 3.2
    sk = Skel()
    t0 = sk.add((0, 2.4 * S, 1.6 * S), (0.4 * S, 0.3 * S), "Tail")
    sk.chain(t0, [(0, 1.5 * S, 1.75 * S), (0, 0.2 * S, 1.95 * S), (0, -1.1 * S, 1.95 * S), (0, -1.8 * S, 1.8 * S)],
             [(1.75 * S, 0.95 * S), (2.3 * S, 1.2 * S), (2.2 * S, 1.12 * S), (1.4 * S, 0.75 * S)],
             names=["Rear", "Mid", "Front", "Face"], sub=2)
    shell = sk.build("ma_queen_shell", subdiv=2, lumpy=0.12, seed=9, name="carapace")
    bpy.context.view_layer.update()

    def top(x, y, dz=0.0):
        loc, n = hit(shell, (x, y, 60.0), (0, 0, -1), 80.0)
        return Vector((x, y, (loc.z if loc is not None else 2.4 * S) + dz))
    ops = [("ridge", (-1.6 * S, -1.85 * S, 2.25 * S), (1.6 * S, -1.85 * S, 2.25 * S), 0.35 * S, 0.12 * S),   # front rim
           ("ridge", (0, 1.2 * S, 2.6 * S), (0, -1.4 * S, 2.65 * S), 0.5 * S, 0.12 * S),                    # dorsal ridge
           ("bulge", (0, -1.95 * S, 1.6 * S), (0.6 * S, 0.3 * S, 0.3 * S), -0.15 * S)]                      # mouth recess
    for side in (1, -1):
        ops += [("bulge", (side * 1.0 * S, -0.2 * S, 2.6 * S), 0.9 * S, 0.12 * S),
                ("ridge", (side * 0.4 * S, 1.0 * S, 2.55 * S), (side * 1.9 * S, -0.3 * S, 2.25 * S), 0.18 * S, -0.06 * S)]
    sculpt(shell, ops)
    parts = [shell]
    # crown: spikes along the front rim (the Queen), coral + barnacle crusts
    crown = []
    for k in range(9):
        x = (-1.5 + k * 0.375) * S
        hgt = (0.9 + (0.8 if k == 4 else 0.4 * ((k + 1) % 2))) * S * 0.85
        c = cone(0.22 * S, hgt, color="ma_queen_shell", segs=7, name="crown_spike")
        move(c, rot=(-22 + 2 * abs(k - 4), (k - 4) * 7, 0), loc=tuple(top(x, -1.55 * S, hgt * 0.35)))
        crown.append(c)
    for side in (1, -1):
        for k in range(4):
            c = cone(0.1 * S, 0.45 * S, color="ma_queen_shell", segs=6, name="rim_spike")
            move(c, rot=(0, side * 70, 0), loc=(side * 2.15 * S, (-1.2 + k * 0.7) * S, 2.0 * S))
            crown.append(c)
    coral = []
    rnd = random.Random(7)
    for k in range(6):
        b0 = top(rnd.uniform(-1.4, 1.4) * S, rnd.uniform(-0.8, 1.4) * S, -0.1)
        tb, tips = [], []
        branch_tree(b0, (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), 1.0), 0.35 * S, 0.06 * S, 2, rnd, tb, tips,
                    color="coral", spread=40, segs=5)
        coral += tb
    crust = barnacles(shell, 60, lambda x, y, z: z > 2.6 * S, seed=3, s=S * 0.9)
    parts += crown + coral + crust
    # drowned street on her back: a bent street lamp (still glowing), a blank road sign, a slab of kerb + asphalt, roof tiles
    street = []
    sl0 = top(0.9 * S, 0.9 * S, -0.3)
    pole = tube([tuple(sl0), tuple(sl0 + Vector((0.1, 0.2, 2.2 * S))), tuple(sl0 + Vector((-0.4, 0.5, 3.6 * S))),
                 tuple(sl0 + Vector((-1.6, 0.4, 4.0 * S)))], [0.2, 0.17, 0.15, 0.12], color="steel_dark", segs=8, smooth=3,
                name="street_lamp")
    head_ = cone(0.75, 0.6, loc=tuple(sl0 + Vector((-1.9, 0.4, 4.0 * S - 0.25))), color="steel_dark", segs=12)
    lampglow = [sphere(0.35, loc=tuple(sl0 + Vector((-1.9, 0.4, 4.0 * S - 0.6))), color="glow_lantern", segs=10, rings=6)]
    sign0 = top(-1.2 * S, 1.5 * S, -0.5)
    sign = [cyl(0.1, 2.4 * S, loc=tuple(sign0 + Vector((0, 0, 1.0 * S))), rot=(12, -8, 0), color="steel", segs=8),
            cyl(1.0, 0.1, loc=tuple(sign0 + Vector((0.25 * S, -0.4, 2.2 * S))), rot=(80, 0, 20), color="paint_white", segs=8)]
    slab_ = bx((3.4 * S * 0.5, 2.0 * S * 0.5, 0.5), loc=tuple(top(-0.5 * S, -0.3 * S, 0.0)), rot=(6, -10, 20), color="asphalt",
               bevel=0.1)
    kerb = bx((3.4 * S * 0.5, 0.6, 0.8), loc=tuple(top(-0.4 * S, -0.65 * S, 0.1)), rot=(6, -10, 20), color="concrete", bevel=0.08)
    tiles = []
    for k in range(5):
        t = bx((0.9, 1.3, 0.12), loc=tuple(top((0.6 + 0.25 * k) * S, (-0.6 + 0.1 * k) * S, 0.05 + 0.15 * k)), rot=(-15, 20 - 3 * k, 30),
               color="ma_cab_paint", bevel=0.02)
        tiles.append(t)
    street = [pole, head_, slab_, kerb] + sign + tiles
    parts += street + lampglow
    # eyestalks, mouthparts
    eyes = eyestalk((0.55 * S, -2.0 * S, 2.3 * S), (0.8 * S, -2.3 * S, 3.15 * S), s=S * 1.1) + \
        eyestalk((-0.55 * S, -2.0 * S, 2.3 * S), (-0.8 * S, -2.3 * S, 3.15 * S), s=S * 1.1)
    mouth = []
    for sx in (1, -1):
        for k in range(3):
            mouth.append(tube([(sx * 0.18 * (k + 1) * S, -2.05 * S, 1.7 * S), (sx * 0.2 * (k + 1) * S, -2.25 * S, 1.3 * S),
                               (sx * 0.15 * (k + 1) * S, -2.2 * S, 0.95 * S)], [0.08 * S, 0.06 * S, 0.02 * S],
                              color="ma_crab_leg", segs=6, smooth=2, name="maxilliped"))
    parts += eyes + mouth
    # walking legs (burrowing stance: wide and low) + two claws, the right one a huge crusher
    legs = {}
    for side, L in ((1, "L"), (-1, "R")):
        for k, (y, reach, fwd) in enumerate(((-0.9, 2.7, -0.45), (0.1, 2.95, -0.1), (1.0, 2.85, 0.3), (1.8, 2.5, 0.65))):
            lp, j = crab_leg((side * 1.9 * S, y * S, 1.75 * S), side, reach * S, 1.35 * S, s=S * 1.3, fwd=fwd)
            legs[f"{L}{k + 1}"] = (lp, j)
            parts += lp
    claws = {}
    for side, L in ((1, "L"), (-1, "R")):
        big = 1.35 if side < 0 else 1.0
        arm, hand, dact, j = crab_claw((side * 1.5 * S, -1.7 * S, 1.7 * S), side, 2.2 * S * big, s=S * big * 1.2,
                                       raise_=0.55, open_deg=32 if side < 0 else 18)
        claws[L] = (arm, hand, dact, j)
        parts += arm + hand + dact
    rig = [make_bone("Body", (0, 2.4 * S, 1.7 * S), (0, -1.8 * S, 1.85 * S), parts=crown + coral + crust + street + lampglow),
           make_bone("Eyes", (0, -1.95 * S, 2.25 * S), (0, -2.15 * S, 3.0 * S), parent="Body", parts=eyes + mouth)]
    for key, (lp, (A, K1, K2, T)) in legs.items():
        rig += [make_bone(f"Leg{key}_Upper", tuple(A), tuple(K1), parent="Body", parts=lp[0:1] + lp[3:4] + lp[5:]),
                make_bone(f"Leg{key}_Mid", tuple(K1), tuple(K2), parent=f"Leg{key}_Upper", parts=lp[1:2] + lp[4:5]),
                make_bone(f"Leg{key}_Tip", tuple(K2), tuple(T), parent=f"Leg{key}_Mid", parts=lp[2:3])]
    for L, (arm, hand, dact, (A, E, W, hc, hinge, dt)) in claws.items():
        rig += [make_bone(f"Claw{L}_Arm", tuple(A), tuple(E), parent="Body", parts=arm[:1] + arm[2:]),
                make_bone(f"Claw{L}_Wrist", tuple(E), tuple(W), parent=f"Claw{L}_Arm", parts=arm[1:2]),
                make_bone(f"Claw{L}_Hand", tuple(W), tuple(hc + (hc - W)), parent=f"Claw{L}_Wrist", parts=hand),
                make_bone(f"Claw{L}_Pincer", tuple(hinge), tuple(dt), parent=f"Claw{L}_Hand", parts=dact)]
    export(parts, "The_Deep_Crab_Queen", CAT, rig=rig,
           roblox="Boss. Rigged crab (bones: Body, Eyes, 8 legs x3, 2 claws x4). Glow = ember eyes + the drowned street "
                  "lamp on her back (Neon).",
           notes="Region boss. A colossal burrowing crab queen: crown of spikes along her carapace rim, coral and "
                 "barnacle crust, a drowned street riding on her back (bent street lamp still lit, blank road sign, "
                 "kerb and asphalt slab, roof tiles), a huge crusher claw. ~30 studs across.")


if __name__ == "__main__":
    K.run_batch([("Ash_Crab", ash_crab), ("Diver_Hollowed", diver_hollowed), ("Kelp_Horror", kelp_horror),
                 ("Tide_Wraith", tide_wraith), ("Lighthouse_Echo", lighthouse_echo),
                 ("The_Deep_Crab_Queen", deep_crab_queen)])
