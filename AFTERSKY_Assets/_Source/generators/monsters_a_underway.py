"""AFTERSKY monsters: The Underway (Lv 100-300), the old metro network.
Tunnel Rat Swarm, Echo Bat, Signal Wraith, Train Ghoul, Stationmaster, BOSS The Last Train (locomotive + carriage).
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup --python _Source/generators/monsters_a_underway.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monsters_a_lib import *
from monsters_a_lib import _co_nrm
from monsters_a_graveyard import place_axes, hollowed_eyes, ink_wound, rat_body
from monsters_a_babel import bx

CAT = "Monsters/Underway"


# =====================================================================================================
# TUNNEL RAT SWARM (one asset, 6 rats)
# =====================================================================================================
def tunnel_rat_swarm():
    layout = [  # (x, y, yaw, scale, tail_curve, colour, mutated)
        (0.0, 0.0, 0, 0.72, 0.6, "ma_rat_fur_dark", True),
        (-2.3, 1.2, 25, 0.62, -0.7, "ma_rat_fur", False),
        (2.2, 0.8, -30, 0.66, 0.9, "ma_rat_fur_dark", False),
        (-1.0, -2.0, 12, 0.55, -0.5, "ma_rat_fur", False),
        (1.6, -1.9, -18, 0.58, 0.7, "ma_rat_fur_dark", True),
        (0.4, 2.9, 175, 0.6, 0.8, "ma_rat_fur", False),
    ]
    parts, rig = [], []
    for i, (x, y, yaw, sc, tc, col, mut) in enumerate(layout):
        rp, bones, info = rat_body(s=sc, color=col, seed=10 + i, mutation=mut, tail_curve=tc, origin=(x, y, 0), yaw=yaw)
        # lighten: decimate the dense skin body, drop most whiskers
        decimate(rp[0], 0.28)
        for o in rp:
            if o.name.startswith(("toe", "ear", "tail")):
                decimate(o, 0.4)
        for w in info["whiskers"][1::2]:
            rp.remove(w)
            K.delete(w)
        info["whiskers"] = info["whiskers"][0::2]
        parts += rp
        pre = f"Rat{i + 1}_"
        owner = {"Head": info["eyes"] + info["ears"] + info["teeth"] + info["nose"] + info["whiskers"],
                 "Spine": info["plates"] + info["spikes"]}
        for n, a, b, p in bones:
            if n.startswith("Leg") and ("Lower" in n or "Foot" in n):
                continue
            rig.append(make_bone(pre + n, a, b, parent=(pre + p) if p else None, parts=owner.get(n, [])))
    auto_parts(rig, [p for p in parts if p.name.startswith(("toe", "claw"))])
    export(parts, "Tunnel_Rat_Swarm", CAT, rig=rig,
           roblox="One asset, six rigged rats (bones prefixed Rat1_..Rat6_: Spine, Chest, Neck, Head, Tail1-2, upper "
                  "legs). Eyes = _Glow (Neon ember). Animate as a pack or split in Studio.",
           notes="A pack of six soot-dark tunnel rats (two with rusted nails grown through their backs) in a loose "
                 "cluster ~7 x 8 studs; each rat ~4.5 studs incl. tail.")


# =====================================================================================================
# ECHO BAT
# =====================================================================================================
def echo_bat():
    Z = 3.4
    sk = Skel()
    t = sk.add((0, 1.55, Z - 0.75), 0.05, "TailTip")
    sk.chain(t, [(0, 1.0, Z - 0.35), (0, 0.45, Z - 0.05), (0, -0.25, Z + 0.15), (0, -0.7, Z + 0.25), (0, -1.0, Z + 0.25)],
             [0.1, (0.42, 0.4), (0.55, 0.5), (0.34, 0.36), (0.4, 0.38)], names=[None, "Hips", "Chest", "Neck", "Head"], sub=2)
    legs_j = {}
    for side, L in ((1, "L"), (-1, "R")):
        k0 = (side * 0.35, 0.65, Z - 0.3)
        kn = (side * 0.7, 1.05, Z - 0.75)
        ft = (side * 0.6, 0.9, Z - 1.45)
        sk.chain("Hips", [k0, kn, ft], [0.16, 0.08, 0.06], sub=1)
        legs_j[L] = (k0, kn, ft)
    body = sk.build("ma_bat_fur", subdiv=2, lumpy=0.04, seed=5, name="bat")
    hc = Vector((0, -1.05, Z + 0.25))
    sculpt(body, [("push", tuple(hc + Vector((0, -0.3, -0.05))), 0.3, (0, -0.15, -0.05)),        # snout
                  ("bulge", tuple(hc + Vector((0.18, -0.25, 0.1))), 0.1, -0.03), ("bulge", tuple(hc + Vector((-0.18, -0.25, 0.1))), 0.1, -0.03),
                  ("bulge", (0, -0.35, Z - 0.1), (0.45, 0.4, 0.4), 0.06)])
    parts = [body]
    # huge ridged ears like old speaker horns, nose-leaf, fangs, pale blind eyes
    ears = []
    for sx in (1, -1):
        e = lathe([(0.0, 0.0), (0.18, 0.05), (0.32, 0.4), (0.4, 0.9), (0.3, 1.25), (0.0, 1.35)], color="ma_bat_wing", segs=14,
                  name="ear", scale=(1.0, 0.45, 1.0))
        sculpt(e, [("push", (0, -0.25, 0.7), (0.5, 0.25, 0.8), (0, 0.2, 0))])
        orient_ob(e, tuple(hc + Vector((sx * 0.22, 0.05, 0.2))), (sx * 0.45, 0.2, 1.0))
        ears.append(e)
        for k in range(4):
            r = tube([tuple(hc + Vector((sx * (0.26 + 0.05 * k), -0.05, 0.4 + 0.2 * k))),
                      tuple(hc + Vector((sx * (0.36 + 0.07 * k), -0.12, 0.5 + 0.22 * k)))], 0.022, color="ma_bat_wing", segs=4,
                     name="ear_ridge")
            ears.append(r)
    leaf = cone(0.14, 0.35, color="ma_bat_wing", segs=8, name="noseleaf", scale=(1.0, 0.3, 1.0))
    move(leaf, rot=(-15, 0, 0), loc=tuple(hc + Vector((0, -0.48, 0.12))))
    fangs = []
    for sx in (1, -1):
        f = cone(0.035, 0.2, color="tooth", segs=6, name="fang")
        move(f, rot=(180, 0, 0), loc=tuple(hc + Vector((sx * 0.08, -0.45, -0.2))))
        fangs.append(f)
    eyes = [sphere(0.05, loc=tuple(hc + Vector((sx * 0.17, -0.3, 0.1))), color="glow_silverblue", segs=8, rings=6)
            for sx in (1, -1)]
    parts += ears + [leaf] + fangs + eyes
    # wings: arm + four long fingers, membrane to the ankle; thumb claw
    wings = {}
    for side, L in ((1, "L"), (-1, "R")):
        S = Vector((side * 0.4, -0.35, Z + 0.25))
        E = Vector((side * 1.6, -0.15, Z + 0.9))
        W = Vector((side * 2.6, -0.55, Z + 1.25))
        F = [Vector((side * 3.7, -1.4, Z + 1.7)), Vector((side * 5.0, -0.9, Z + 1.35)), Vector((side * 4.8, 0.4, Z + 0.4)),
             Vector((side * 3.3, 1.0, Z - 0.3))]
        A = Vector(legs_j[L][2]) + Vector((0, 0.05, 0.1))
        bones_ = [tube([tuple(S), tuple(E), tuple(W)], [0.12, 0.09, 0.07], color="ma_bat_fur", segs=7, smooth=2, name="armbone")]
        for f in F:
            m = W.lerp(f, 0.45) + Vector((0, 0, 0.1))
            bones_.append(tube([tuple(W), tuple(m), tuple(f)], [0.05, 0.035, 0.01], color="ma_bat_wing", segs=5, smooth=2,
                               name="finger"))
        th = cone(0.05, 0.3, color="bone_dark", segs=6, name="thumbclaw")
        move(th, loc=(0, 0, 0.15))
        orient_ob(th, tuple(W), (side * 0.2, -1, 0.5))
        mem = membrane([[W, f] for f in F] + [[E, A]], "ma_bat_wing", n=7, m=4, sag=0.22, thick=0.025, billow=0.1,
                       normal_hint=(0, 0.3, 1), name="wing")
        mem2 = membrane([[S, E], [Vector((side * 0.3, 0.6, Z - 0.3)), A]], "ma_bat_wing", n=5, m=3, sag=0.0, thick=0.025,
                        name="wing")
        wings[L] = (S, E, W, F, bones_ + [th, mem, mem2])
        parts += bones_ + [th, mem, mem2]
    # tail membrane between the legs, clawed feet
    uro = membrane([[Vector(legs_j["L"][2]), Vector((0, 1.55, Z - 0.75))], [Vector(legs_j["R"][2]), Vector((0, 1.55, Z - 0.75))]],
                   "ma_bat_wing", n=5, m=3, sag=0.25, thick=0.025, name="tail_membrane")
    feet = []
    for side, L in ((1, "L"), (-1, "R")):
        ft = Vector(legs_j[L][2])
        for k in range(4):
            feet.append(tube([tuple(ft), tuple(ft + Vector(((k - 1.5) * 0.06, -0.1, -0.15))),
                              tuple(ft + Vector(((k - 1.5) * 0.08, -0.2, -0.12)))], [0.025, 0.02, 0.005], color="bone_dark",
                             segs=4, smooth=2, name="foot_claw"))
    parts += [uro] + feet
    rig = [make_bone("Body", (0, 1.0, Z - 0.35), (0, -0.7, Z + 0.25), parts=[uro]),
           make_bone("Head", (0, -0.7, Z + 0.25), tuple(hc + Vector((0, -0.6, 0))), parent="Body", parts=ears + [leaf] + fangs + eyes)]
    for side, L in ((1, "L"), (-1, "R")):
        S, E, W, F, wp = wings[L]
        k0, kn, ft = legs_j[L]
        rig += [make_bone(f"Wing{L}_Upper", tuple(S), tuple(E), parent="Body"),
                make_bone(f"Wing{L}_Lower", tuple(E), tuple(W), parent=f"Wing{L}_Upper"),
                make_bone(f"Wing{L}_Hand", tuple(W), tuple(F[1]), parent=f"Wing{L}_Lower"),
                make_bone(f"Leg{L}", k0, ft, parent="Body")]
    auto_parts(rig, feet)
    export(parts, "Echo_Bat", CAT, rig=rig,
           roblox="Rigged flying creature (bones), wings spread; pivot at the bottom. Blind silver-blue eyes = _Glow (Neon).",
           notes="Ashborn. A tunnel bat with a ~10-stud wingspan, oversized ridged ears like old speaker horns, a "
                 "nose-leaf and fangs, leathery membranes, sooty fur.")


# =====================================================================================================
# SIGNAL WRAITH (Forgotten)
# =====================================================================================================
def signal_wraith():
    h = humanoid(H=7.2, color="ma_ink_wet", thin=0.55, muscle=0.5, hunch=10, arm_a=30, elbow_bend=55, arm_len=1.2,
                 finger_len=1.7, hand_curl=25, seed=101, head=False, arm_fwd=30, claws="steel_dark", lumpy=0.02)
    J, s, body = h["J"], h["s"], h["body"]
    pz = J["Pelvis"][2]
    remove_faces(body, lambda x, y, z: z < pz - 0.3)
    parts = [body] + h["hands"]["Left"] + h["hands"]["Right"]
    robe = garment(body, lambda x, y, z: z > pz - 0.5 and (abs(x) < 0.55 * s + 0.2 or z > J["LeftElbow"][2] + 0.1),
                   "cloth_black", offset=0.08, thick=0.04, tatter=0.5, holes=0.04, seed=3, noise=0.05, name="robe")
    hem = skirt((0, 0.1, 0), 0.55, 0.42, pz + 0.3, 0.25, "cloth_black", flare=2.2, gap=0, tatter=0.9, seed=6, thick=0.04,
                rows=12, segs=26, wave=0.15, tilt=(0, 0.9))
    parts += [robe, hem]
    # copper coils wound round the forearms (signal coils) with ceramic insulators
    coils = {}
    for nm, side in (("Left", 1), ("Right", -1)):
        hp = helix_around([J[nm + "Elbow"], J[nm + "Wrist"]], 0.16, 7.0, phase=side, n=60, smooth_n=1)
        c = [tube(hp, 0.035, color="copper", segs=5, name="coil")]
        for t in (0.1, 0.9):
            ins = lathe([(0.0, -0.12), (0.14, -0.12), (0.18, -0.05), (0.14, 0.0), (0.18, 0.05), (0.14, 0.12), (0.0, 0.12)],
                        color="plastic_white", segs=10, name="insulator")
            orient_ob(ins, lerp(J[nm + "Elbow"], J[nm + "Wrist"], t), tuple(Vector(J[nm + "Wrist"]) - Vector(J[nm + "Elbow"])))
            c.append(ins)
        coils[nm] = c
        parts += c
    # head: a three-aspect railway signal (red / amber / green) with hoods, backplate and a ladder-stub neck
    n1 = Vector(J["Neck1"])
    hc = n1 + Vector((0, -0.05, 0.95))
    head = [bx((0.75, 0.5, 1.75), loc=(0, 0, 0), color="steel_dark", bevel=0.08),
            cyl(0.95, 0.06, loc=(0, 0.3, 0.0), rot=(90, 0, 0), color="cloth_black", segs=20),
            cyl(0.12, 0.7, loc=(0, 0.1, -1.1), color="steel_dark", segs=8)]
    glows = {}
    for k, (z, col) in enumerate(((0.55, "glow_red"), (0.0, "glow_amber"), (-0.55, "glow_green"))):
        hood = cyl(0.27, 0.32, color="steel_dark", segs=14, name="hood", r_top=0.27)
        move(hood, rot=(90, 0, 0), loc=(0, -0.38, z + 0.03))
        sculpt(hood, [("push", (0, -0.5, z - 0.25), 0.25, (0, 0, 0.2))])
        lens = cyl(0.21, 0.08, loc=(0, -0.27, z), rot=(90, 0, 0), color=col, segs=16)
        head += [hood]
        glows.setdefault(col, []).append(lens)
    for o in head + [g for v in glows.values() for g in v]:
        move(o, rot=(-8, 0, 0), loc=tuple(hc))
    parts += head + [g for v in glows.values() for g in v]
    # cables trailing from beneath the robe along the ground behind
    cables = []
    for k, (x, c) in enumerate(((-0.25, "rubber"), (0.15, "plastic_grey"), (0.35, "copper"))):
        cables.append(tube([(x, 0.3, pz - 0.5), (x * 1.5, 1.0, 1.2), (x * 2.0, 1.8, 0.12), (x * 2.5 + 0.3, 3.0, 0.08),
                            (x * 2.0 + 0.8, 3.8, 0.1)], 0.07 - 0.015 * k, color=c, segs=6, smooth=3, name="drag_cable"))
    plug = bx((0.2, 0.3, 0.16), loc=(1.35, 3.95, 0.1), color="steel", bevel=0.02)
    parts += cables + [plug]
    glow_all = [g for v in glows.values() for g in v]
    rig = [make_bone("LowerTorso", J["Pelvis"], J["Waist"]),
           make_bone("UpperTorso", J["Waist"], J["Neck0"], parent="LowerTorso"),
           make_bone("Head", J["Neck0"], tuple(hc + Vector((0, 0, 1.0))), parent="UpperTorso", parts=head + glow_all),
           make_bone("Tail", (0, 0.3, pz - 0.5), (0.6, 3.8, 0.1), parent="LowerTorso", parts=[plug])]
    for nm in ("Left", "Right"):
        rig += [make_bone(nm + "UpperArm", J[nm + "Shoulder"], J[nm + "Elbow"], parent="UpperTorso"),
                make_bone(nm + "LowerArm", J[nm + "Elbow"], J[nm + "Wrist"], parent=nm + "UpperArm", parts=coils[nm]),
                make_bone(nm + "Hand", J[nm + "Wrist"], J[nm + "HandEnd"], parent=nm + "LowerArm", parts=h["hands"][nm])]
    export(parts, "Signal_Wraith", CAT, rig=rig,
           roblox="Rigged floating wraith (R15 upper body + Tail). Three glow meshes: red/amber/green signal lamps (Neon).",
           notes="Forgotten. A tall robed wraith whose head is a three-aspect railway signal; copper signal coils with "
                 "insulators wound round its ink-black forearms, cables dragging behind it. ~8.3 studs.")


# =====================================================================================================
# TRAIN GHOUL
# =====================================================================================================
def train_ghoul():
    h = humanoid(H=6.2, color="ma_ghoul_skin", thin=0.8, muscle=0.95, gaunt=1.3, ribs=1.3, face="hollow", hunch=58,
                 head_tilt=-48, arm_a=14, elbow_bend=10, arm_len=1.42, arm_fwd=28, leg_len=0.92, knee_bend=34,
                 finger_len=1.4, hand_curl=15, claws="bone_dark", seed=111, stance=1.25, neck_len=1.2)
    J, s, body = h["J"], h["s"], h["body"]
    parts = list(h["parts"])
    # drop the whole figure so the knuckles touch the ground
    low = min(min(v.co.z for v in o.data.vertices) for o in h["hands"]["Left"] + h["hands"]["Right"])
    # stretched jaw: open, teeth
    hc = Vector(J["Head"])
    jaw = sphere(1.0, segs=14, rings=8, color="ma_ghoul_skin", scale=(0.22 * s, 0.3 * s, 0.1 * s), name="jaw")
    move(jaw, rot=(25, 0, 0), loc=tuple(hc + Vector((0, -0.34 * s, -0.38 * s))))
    teeth = []
    for k in range(7):
        a = math.radians(-60 + k * 20)
        p = hc + Vector((math.sin(a) * 0.17 * s, -0.33 * s - math.cos(a) * 0.12 * s, -0.27 * s))
        t = cone(0.025 * s, 0.11 * s, color="tooth", segs=5, name="tooth")
        move(t, rot=(180, 0, 0), loc=tuple(p))
        teeth.append(t)
    eyes = hollowed_eyes(h["face"], r=0.045, color="glow_amber")
    parts += [jaw] + teeth + eyes
    # torn conductor's uniform: waistcoat + trousers rags, a cap knocked askew, ticket punch, ticket stubs stuck on
    pz, nz = J["Pelvis"][2], J["Neck0"][2]
    vest = garment(body, lambda x, y, z: abs(x) < 0.7 * s and pz - 0.1 < z < nz - 0.05, "ma_uniform", offset=0.06, thick=0.0,
                   tatter=0.35, holes=0.08, seed=2, noise=0.03, name="waistcoat")
    trousers = garment(body, lambda x, y, z: abs(x) < 0.72 * s and J["LeftKnee"][2] - 0.4 < z < pz + 0.1, "ma_uniform",
                       offset=0.05, thick=0.0, tatter=0.45, holes=0.06, seed=3, noise=0.03, name="trousers")
    parts += [vest, trousers]
    cap = [cyl(0.3 * s, 0.22 * s, color="ma_uniform", segs=16, r_top=0.33 * s),
           cyl(0.34 * s, 0.05, loc=(0, 0, 0.11 * s), color="ma_uniform", segs=16),
           bx((0.42 * s, 0.22 * s, 0.03), loc=(0, -0.3 * s, -0.08 * s), rot=(-15, 0, 0), color="leather_dark"),
           cyl(0.05, 0.03, loc=(0, -0.31 * s, 0.02), rot=(90, 0, 0), color="ma_brass_old", segs=8)]
    for o in cap:
        move(o, rot=(0, 25, 10))
        move(o, loc=tuple(hc + Vector((0.12 * s, 0.05, 0.36 * s))))
        move(o, loc=(0, 0, 0))
    for o in cap:
        rot_ob(o, tuple(hc), (-48, 0, 0))
    stubs = pages_on(body, 14, 0.2, ["ma_paper_clean", "ma_paper_old", "ma_bus_paint"], seed=4,
                     region=lambda x, y, z: z > 1.6, lift=0.07, thick=0.01, curl=8, jag=0.05)
    punch = [bx((0.08, 0.35, 0.12), loc=(0, 0, 0), color="steel", bevel=0.02), bx((0.08, 0.3, 0.1), loc=(0, 0.08, -0.12),
                                                                                  rot=(-12, 0, 0), color="steel_dark", bevel=0.02)]
    pc = Vector(J["Waist"]) + Vector((0.45 * s, -0.1, -0.35))
    for o in punch:
        move(o, loc=tuple(pc))
    chainp = tube([tuple(pc + Vector((0, 0, 0.1))), tuple(pc + Vector((-0.2, -0.25, 0.25))), tuple(Vector(J["Waist"]) + Vector((0, -0.45 * s, 0.05)))],
                  0.015, color="ma_brass_old", segs=4, smooth=2, name="punch_chain")
    parts += cap + stubs + punch + [chainp]
    parts += ink_wound(tuple(Vector(J["LeftShoulder"]).lerp(Vector(J["LeftElbow"]), 0.5) + Vector((0.12, -0.1, 0))), (1, -0.4, 0),
                       L=0.3, seed=8)
    parts += ink_wound(tuple(Vector(J["Chest"]) + Vector((-0.25, -0.35, -0.2))), (0, -1, -0.5), L=0.35, seed=9)
    rig = r15_rig(J, head_parts=[jaw] + teeth + eyes + cap, lower_parts=punch + [chainp])
    export(parts, "Train_Ghoul", CAT, rig=rig,
           roblox="Rigged R15-style humanoid (bones) in a crouched knuckle-walking pose. Eyes = _Glow (Neon amber).",
           notes="A gaunt grey ghoul in the rags of a train conductor's uniform: long clawed arms reaching the ground, "
                 "stretched open jaw, cap knocked askew, ticket punch on a chain, ticket stubs stuck to its skin, ink "
                 "seeping from cracks. ~4.5 studs tall crouched.")


# =====================================================================================================
# STATIONMASTER
# =====================================================================================================
def stationmaster():
    h = humanoid(H=7.4, color="ma_hull_skin_pale", thin=0.78, muscle=0.8, hunch=4, arm_a=12, elbow_bend=55, seed=121,
                 head=False, hand_curl=50, stance=0.95, neck_len=1.2, arm_fwd=8)
    J, s, body = h["J"], h["s"], h["body"]
    parts = list(h["parts"])
    pz, nz, wz = J["Pelvis"][2], J["Neck0"][2], J["LeftWrist"][2]
    coat = garment(body, lambda x, y, z: (abs(x) < 0.78 * s and pz - 0.3 < z < nz + 0.12) or
                   (abs(x) >= 0.78 * s and z > wz + 0.2), "ma_uniform", offset=0.08, thick=0.0, seed=2, noise=0.015,
                   name="frock_coat")
    tails = skirt((0, 0.06, 0), 0.5 * s * 0.78, 0.36 * s * 0.78, pz + 0.2, J["LeftKnee"][2] - 0.2, "ma_uniform", flare=1.25,
                  gap=38, tatter=0.06, seed=3, thick=0.05, rows=8, segs=24, wave=0.03)
    trousers = garment(body, lambda x, y, z: abs(x) < 0.75 * s and 0.45 < z < pz, "ma_suit", offset=0.05, thick=0.0, seed=4,
                       noise=0.01, name="trousers")
    shoes = garment(body, lambda x, y, z: z < 0.5, "leather_dark", offset=0.05, thick=0.0, seed=5, noise=0.005, name="shoes",
                    dec=0.7)
    parts += [coat, tails, trousers, shoes]
    # brass buttons (double-breasted), epaulettes, gold braid cuffs, a whistle on a chain
    for k in range(5):
        for x in (-0.22, 0.22):
            sm = surface_line(coat, [(x, -5, J["Chest"][2] + 0.35 - k * 0.38)], (0, 1, 0), back=0.0)
            if sm:
                b = cyl(0.06, 0.04, color="brass", segs=10, name="button")
                orient_ob(b, tuple(sm[0][0] + sm[0][1] * 0.02), tuple(sm[0][1]))
                parts.append(b)
    for nm in ("Left", "Right"):
        sh = Vector(J[nm + "Shoulder"])
        ep = cyl(0.3, 0.1, loc=tuple(sh + Vector((0, 0, 0.28))), color="brass", segs=14, scale=(1.0, 0.75, 1.0))
        fr = [cyl(0.015, 0.25, loc=tuple(sh + Vector((math.cos(a) * 0.28, math.sin(a) * 0.2, 0.12))), color="gold", segs=4)
              for a in [i / 10 * 2 * math.pi for i in range(10)]]
        cuff = torus(0.17, 0.035, color="gold", seg=14, seg2=4, name="cuff")
        orient_ob(cuff, lerp(J[nm + "Elbow"], J[nm + "Wrist"], 0.8), tuple(Vector(J[nm + "Wrist"]) - Vector(J[nm + "Elbow"])))
        parts += [ep, cuff] + fr
    # head: a station clock (the face is the dial, backlit), stopped at 3:12, under a peaked stationmaster's cap
    n1 = Vector(J["Neck1"])
    hc = n1 + Vector((0, -0.05, 0.5))
    clock = [cyl(0.55, 0.3, loc=(0, 0, 0), rot=(90, 0, 0), color="ma_train_iron", segs=28),
             torus(0.53, 0.05, loc=(0, -0.16, 0), rot=(90, 0, 0), color="brass", seg=28, seg2=5)]
    dial = [cyl(0.48, 0.04, loc=(0, -0.15, 0), rot=(90, 0, 0), color="glow_lantern", segs=28)]
    for k in range(12):
        a = k / 12 * 2 * math.pi
        L = 0.1 if k % 3 == 0 else 0.05
        m = bx((0.03 if k % 3 else 0.045, 0.02, L), loc=(math.sin(a) * 0.4, -0.18, math.cos(a) * 0.4), rot=(0, math.degrees(a), 0),
               color="ma_ink_wet")
        clock.append(m)
    for ang, L, w in ((360 * (3 + 12 / 60) / 12, 0.24, 0.045), (360 * 12 / 60, 0.38, 0.03)):      # 3:12
        a = math.radians(ang)
        hd = bx((w, 0.02, L), loc=(math.sin(a) * L / 2, -0.19, math.cos(a) * L / 2), rot=(0, ang, 0), color="ma_ink_wet")
        clock.append(hd)
    clock.append(cyl(0.035, 0.03, loc=(0, -0.2, 0), rot=(90, 0, 0), color="brass", segs=8))
    cap = [cyl(0.5, 0.32, loc=(0, 0.02, 0.62), color="ma_uniform", segs=20, r_top=0.56),
           cyl(0.58, 0.07, loc=(0, 0.02, 0.8), color="ma_uniform", segs=20),
           bx((0.75, 0.38, 0.04), loc=(0, -0.48, 0.48), rot=(-18, 0, 0), color="leather_dark", bevel=0.02),
           torus(0.51, 0.035, loc=(0, 0.02, 0.52), color="gold", seg=20, seg2=4),
           bx((0.2, 0.04, 0.16), loc=(0, -0.5, 0.68), color="brass", bevel=0.01)]
    neckp = cyl(0.17, 0.4, loc=(0, 0.05, -0.58), color="ma_train_iron", segs=10)
    head_parts = clock + cap + [neckp]
    for o in head_parts + dial:
        move(o, loc=tuple(hc))
    parts += head_parts + dial
    # signal lantern in the right hand, the stationmaster's pocket watch dangling from the left on its chain
    rw, rd = Vector(J["RightWrist"]), Vector(J["RightHandDir"])
    g = rw + rd * 0.4 * s
    lant = [bx((0.42, 0.42, 0.55), loc=(0, 0, -0.55), color="ma_train_iron", bevel=0.03),
            cone(0.32, 0.25, loc=(0, 0, -0.15), color="ma_train_iron", segs=4, rot=(0, 0, 45)),
            torus(0.14, 0.025, loc=(0, 0, 0.0), rot=(90, 0, 0), color="steel_dark", seg=10, seg2=4)]
    lglow = [cyl(0.14, 0.06, loc=(0, -0.22, -0.55), rot=(90, 0, 0), color="glow_red", segs=12)]
    for o in lant + lglow:
        move(o, loc=tuple(g + Vector((0, 0, -0.12))))
    lw, ld = Vector(J["LeftWrist"]), Vector(J["LeftHandDir"])
    g2 = lw + ld * 0.35 * s
    wchain = tube([tuple(g2), tuple(g2 + Vector((0.02, -0.05, -0.35))), tuple(g2 + Vector((0.0, -0.08, -0.7)))], 0.015,
                  color="gold", segs=4, smooth=2, name="watch_chain")
    watch = [cyl(0.2, 0.08, loc=tuple(g2 + Vector((0, -0.08, -0.9))), rot=(90, 0, 0), color="gold", segs=18),
             cyl(0.04, 0.08, loc=tuple(g2 + Vector((0, -0.08, -0.67))), color="gold", segs=8)]
    wglow = [cyl(0.16, 0.03, loc=tuple(g2 + Vector((0, -0.13, -0.9))), rot=(90, 0, 0), color="glow_lantern", segs=16)]
    whistle = tube([tuple(Vector(J["Chest"]) + Vector((0.3, -0.42, 0.25))), tuple(Vector(J["Chest"]) + Vector((0.35, -0.45, -0.15))),
                    tuple(Vector(J["Chest"]) + Vector((0.25, -0.47, -0.35)))], 0.012, color="brass", segs=4, smooth=2,
                   name="whistle_chain")
    wh = cyl(0.05, 0.22, loc=tuple(Vector(J["Chest"]) + Vector((0.25, -0.5, -0.45))), rot=(0, 80, 0), color="brass", segs=8)
    parts += lant + lglow + [wchain] + watch + wglow + [whistle, wh]
    J["Head"] = tuple(hc)
    J["HeadTop"] = tuple(hc + Vector((0, 0, 0.9)))
    rig = r15_rig(J, head_parts=head_parts + dial, hand_parts={"Right": h["hands"]["Right"] + lant + lglow,
                                                               "Left": h["hands"]["Left"] + [wchain] + watch + wglow})
    export(parts, "Stationmaster", CAT, rig=rig,
           roblox="Rigged R15-style humanoid (bones). Glow: backlit clock-dial face + pocket-watch face (lantern), red "
                  "signal lamp (Neon).",
           notes="Underway elite. A tall figure in a stationmaster's double-breasted frock coat with gold epaulettes and a "
                 "peaked cap; its face is a backlit station clock stopped at 3:12. Carries a red signal lantern and its "
                 "pocket watch on a chain. ~8.3 studs.")


# =====================================================================================================
# BOSS: THE LAST TRAIN  (locomotive + carriage, separate assets)
# =====================================================================================================
def spoked_wheel(center, r, w, side, spokes=10, color="ma_train_iron", seg=24):
    """Train driving wheel: tyre + spokes + hub (+ counterweight). Axis along X."""
    parts = []
    tyre = lathe([(r * 0.82, -w / 2), (r, -w / 2), (r * 1.06, -w * 0.35), (r * 1.06, -w * 0.2), (r, w / 2), (r * 0.82, w / 2)],
                 color="steel_dark", segs=seg, name="tyre")
    orient_ob(tyre, center, (side, 0, 0))
    parts.append(tyre)
    hub = cyl(r * 0.2, w * 1.3, color=color, segs=12, name="hub")
    orient_ob(hub, center, (side, 0, 0))
    parts.append(hub)
    for k in range(spokes):
        a = k / spokes * 2 * math.pi
        sp = bx((w * 0.4, r * 0.08, r * 0.66), loc=(0, 0, r * 0.5), color=color, name="spoke")
        move(sp, rot=(math.degrees(a), 0, 0))
        move(sp, loc=center)
        parts.append(sp)
    cw = cyl(r * 0.55, w * 0.5, color=color, segs=12, r_top=r * 0.55, name="counterweight")
    sculpt(cw, [("flat", (0, 0, r * 0.55), (r, r, r * 0.45), 2, r * 0.1)])
    orient_ob(cw, center, (side, 0, 0))
    parts.append(cw)
    return parts


def last_train_locomotive():
    P = {"Body": [], "Bell": [], "Glow": []}
    paint, iron = "ma_train_paint", "ma_train_iron"
    zb = 9.0      # boiler centre height
    # boiler, smokebox, firebox, cab
    P["Body"] += [cyl(3.0, 22.0, loc=(0, -2.0, zb), rot=(90, 0, 0), color=paint, segs=24),
                  cyl(3.15, 4.2, loc=(0, -14.5, zb), rot=(90, 0, 0), color="ma_train_iron", segs=24),
                  cyl(2.6, 0.4, loc=(0, -16.7, zb), rot=(90, 0, 0), color="ma_train_iron", segs=24)]
    for y in (-11.5, -6.0, -0.5, 5.0):
        P["Body"].append(torus(3.04, 0.09, loc=(0, y, zb), rot=(90, 0, 0), color="ma_brass_old", seg=24, seg2=4))
    for k in range(10):                                                          # smokebox door rivets
        a = k / 10 * 2 * math.pi
        P["Body"].append(cyl(0.12, 0.15, loc=(math.cos(a) * 2.3, -16.95, zb + math.sin(a) * 2.3), rot=(90, 0, 0), color="steel",
                             segs=6))
    P["Body"].append(bx((0.5, 0.2, 2.2), loc=(1.4, -16.95, zb), color="steel_dark"))   # door dogs
    # chimney with a plume of ghost-smoke, domes, the bell
    P["Body"] += [lathe([(1.2, zb + 2.5), (1.0, zb + 3.2), (0.95, zb + 5.0), (1.35, zb + 6.0), (1.45, zb + 6.3), (1.0, zb + 6.35)],
                        color="ma_train_iron", segs=18, name="chimney"),
                  lathe([(1.5, zb + 2.6), (1.4, zb + 3.6), (1.0, zb + 4.4), (0.0, zb + 4.6)], color="ma_brass_old", segs=18,
                        name="steam_dome"),
                  lathe([(1.3, zb + 2.6), (1.2, zb + 3.3), (0.8, zb + 3.9), (0.0, zb + 4.05)], color=paint, segs=18,
                        name="sand_dome")]
    move(P["Body"][-3], loc=(0, -13.2, 0))
    move(P["Body"][-2], loc=(0, -3.0, 0))
    move(P["Body"][-1], loc=(0, -7.6, 0))
    plume = []
    for k in range(3):
        hp = helix_around([(0, -13.2, zb + 6.2), (0.3, -12.4, zb + 8.5), (0.0, -10.8, zb + 10.6), (-0.4, -8.4, zb + 11.5)],
                          lambda t: 0.25 + 0.6 * t, 1.1, phase=k * 2.1, n=26, smooth_n=2)
        plume.append(tube(hp, [0.55 + 0.6 * i / 25 for i in range(26)], color="glow_silverblue", segs=7, name="ghost_smoke"))
    P["Glow"] += plume
    # bell in a brass yoke (the Last Train Bell)
    bell = [lathe([(0.0, 0.0), (0.75, 0.0), (0.7, 0.15), (0.55, 0.6), (0.45, 1.1), (0.3, 1.3), (0.0, 1.35)], color="brass", segs=18,
                  name="bell"),
            torus(0.12, 0.04, loc=(0, 0, 1.4), rot=(90, 0, 0), color="brass", seg=10, seg2=4)]
    yoke = [bx((0.15, 0.2, 1.9), loc=(x, 0, 0.6), color="ma_brass_old", bevel=0.02) for x in (-0.95, 0.95)] + \
        [cyl(0.08, 2.0, loc=(0, 0, 1.45), rot=(0, 90, 0), color="ma_brass_old", segs=8),
         bx((2.3, 0.6, 0.25), loc=(0, 0, -0.35), color="ma_train_iron", bevel=0.03)]
    for o in bell:
        move(o, loc=(0, -5.4, zb + 3.3))
    for o in yoke:
        move(o, loc=(0, -5.4, zb + 3.3))
    P["Bell"] += bell
    P["Body"] += yoke
    # headlamp (glowing), cab with glowing windows and a stopped clock, firebox glow
    P["Body"] += [bx((1.6, 1.6, 1.8), loc=(0, -16.2, zb + 3.6), color=iron, bevel=0.1),
                  cyl(0.75, 0.3, loc=(0, -17.0, zb + 3.6), rot=(90, 0, 0), color="ma_brass_old", segs=16)]
    P["Glow"].append(cyl(0.62, 0.2, loc=(0, -17.1, zb + 3.6), rot=(90, 0, 0), color="glow_silverblue", segs=16))
    cab_y = 11.0
    P["Body"] += [bx((8.6, 7.0, 0.4), loc=(0, cab_y, 5.4), color=iron, bevel=0.05),
                  bx((0.35, 7.0, 6.5), loc=(4.1, cab_y, 8.8), color=paint, bevel=0.08),
                  bx((0.35, 7.0, 6.5), loc=(-4.1, cab_y, 8.8), color=paint, bevel=0.08),
                  bx((8.6, 0.35, 6.5), loc=(0, cab_y - 3.4, 8.8), color=paint, bevel=0.08),
                  bx((9.4, 8.0, 0.35), loc=(0, cab_y + 0.2, 12.3), rot=(0, 0, 0), color=iron, bevel=0.08)]
    roof = P["Body"][-1]
    subdivide(roof, 3)
    sculpt(roof, [("push", (0, cab_y, 12.3), (5.0, 6.0, 1.0), (0, 0, 0.7))])
    for x in (-4.25, 4.25):
        P["Body"].append(bx((0.2, 2.6, 2.2), loc=(x, cab_y - 0.8, 10.0), color="glass_dark"))
        P["Glow"].append(bx((0.1, 2.3, 1.9), loc=(x * 0.96, cab_y - 0.8, 10.0), color="glow_silverblue"))
    for x in (-2.4, 2.4):
        P["Glow"].append(cyl(0.9, 0.12, loc=(x, cab_y - 3.62, 10.4), rot=(90, 0, 0), color="glow_silverblue", segs=16))
        P["Body"].append(torus(0.95, 0.08, loc=(x, cab_y - 3.65, 10.4), rot=(90, 0, 0), color="ma_brass_old", seg=16, seg2=4))
    P["Glow"].append(bx((2.6, 0.2, 1.4), loc=(0, cab_y - 3.0, 6.6), color="glow_silverblue"))      # firebox door glow
    # clock on the cab front stopped at 3:12
    ck = [cyl(0.7, 0.15, loc=(0, cab_y - 3.62, 12.6 - 1.2), rot=(90, 0, 0), color="paint_white", segs=20)]
    for ang, L in ((360 * (3 + 12 / 60) / 12, 0.35), (360 * 12 / 60, 0.55)):
        a = math.radians(ang)
        ck.append(bx((0.06, 0.05, L), loc=(math.sin(a) * L / 2, cab_y - 3.72, 11.4 + math.cos(a) * L / 2), rot=(0, ang, 0),
                     color="ma_ink_wet"))
    P["Body"] += ck
    # running board, frame, cylinders, pilot (cowcatcher), buffers
    for x in (-3.4, 3.4):
        P["Body"].append(bx((1.2, 26.0, 0.25), loc=(x, -3.0, 6.0), color=iron, bevel=0.03))
        P["Body"].append(bx((0.5, 30.0, 1.6), loc=(x * 0.55, -2.0, 4.0), color="steel_dark", bevel=0.05))
        P["Body"].append(cyl(1.25, 3.4, loc=(x * 1.0, -13.6, 4.4), rot=(90, 0, 0), color=iron, segs=16))
        P["Body"].append(cyl(1.32, 0.3, loc=(x * 1.0, -15.3, 4.4), rot=(90, 0, 0), color="ma_brass_old", segs=16))
    P["Body"].append(bx((6.2, 1.2, 1.6), loc=(0, -16.6, 4.0), color="ma_cab_paint", bevel=0.08))         # buffer beam
    for x in (-2.4, 2.4):
        P["Body"].append(cyl(0.45, 1.2, loc=(x, -17.6, 4.0), rot=(90, 0, 0), color="steel", segs=12))
        P["Body"].append(cyl(0.7, 0.2, loc=(x, -18.2, 4.0), rot=(90, 0, 0), color="steel_dark", segs=14))
    for k in range(9):                                                            # pilot bars
        x = -2.8 + k * 0.7
        P["Body"].append(beam((x, -17.2, 3.2), (x * 0.6, -20.0, 0.45), 0.18, 0.25, iron, bevel=0.02))
    P["Body"].append(beam((-2.9, -17.3, 3.2), (2.9, -17.3, 3.2), 0.3, 0.3, iron, bevel=0.02))
    P["Body"].append(beam((-1.8, -20.0, 0.45), (1.8, -20.0, 0.45), 0.3, 0.3, iron, bevel=0.02))
    # wheels: leading truck + three coupled drivers each side, coupling rods, chains of spectral rust
    wheels = {}
    for side, L in ((1, "L"), (-1, "R")):
        x = side * 3.0
        for k, y in enumerate((-6.5, -0.7, 5.1)):
            w = spoked_wheel((x, y, 2.75), 2.75, 0.5, side, spokes=12)
            wheels[f"{L}{k + 1}"] = w
        lw = spoked_wheel((x * 0.85, -12.0, 1.3), 1.3, 0.4, side, spokes=8)
        wheels[f"{L}0"] = lw
        rod = bx((0.25, 12.0, 0.45), loc=(x * 1.12, -0.7, 2.0), color="steel_light", bevel=0.04)
        crod = beam((x * 1.15, -13.6, 4.4), (x * 1.15, -6.5, 2.0), 0.25, 0.5, "steel_light", bevel=0.03)
        P["Body"] += [rod, crod]
    P["Body"].append(bx((9.0, 0.3, 4.5), loc=(0, 14.6, 7.2), color=iron, bevel=0.05))                  # cab back plate
    P["Body"].append(bx((2.2, 0.8, 0.8), loc=(0, 15.0, 3.8), color="steel_dark", bevel=0.05))           # coupler
    parts = [p for v in P.values() for p in v] + [p for v in wheels.values() for p in v]
    rig = [make_bone("Body", (0, 14.0, 6.0), (0, -17.0, 6.0), parts=P["Body"] + P["Glow"]),
           make_bone("Bell", (0, -5.4, zb + 4.6), (0, -5.4, zb + 3.3), parent="Body", parts=P["Bell"])]
    for key, w in wheels.items():
        c = Vector(w[1].data.vertices[0].co) if False else None
        xs = [v.co.x for v in w[0].data.vertices]
        ys = [v.co.y for v in w[0].data.vertices]
        zs = [v.co.z for v in w[0].data.vertices]
        ctr = Vector(((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, (max(zs) + min(zs)) / 2))
        side = 1 if key[0] == "L" else -1
        rig.append(make_bone(f"Wheel{key}", tuple(ctr - Vector((side * 0.4, 0, 0))), tuple(ctr + Vector((side * 0.6, 0, 0))),
                             parent="Body", parts=w))
    export(parts, "The_Last_Train_Locomotive", CAT, rig=rig,
           roblox="Boss part 1/2. Rigged locomotive (Body, Bell, WheelL0-3/R0-3 bones). Glow = ghost-light headlamp, cab "
                  "windows, firebox and the spectral smoke plume (Neon silver-blue). Couple to The_Last_Train_Carriage at +Y.",
           notes="Region boss. The Last Train: a ghostly steam locomotive (boiler, smokebox, chimney trailing silver-blue "
                 "ghost smoke, domes, the Last Train Bell in its yoke, cowcatcher, three coupled spoked drivers per side, "
                 "cab clock stopped at 3:12). ~36 studs long, ~21 tall incl. plume. Players fight on top of it.")


def last_train_carriage():
    P = {"Body": [], "Glow": [], "BogieF": [], "BogieR": []}
    paint, iron = "ma_carriage_paint", "ma_train_iron"
    L, W, z0, H = 34.0, 9.0, 4.2, 8.6
    # floor + underframe
    P["Body"] += [bx((W, L, 0.5), loc=(0, 0, z0), color="wood_dark", bevel=0.05),
                  bx((W - 1.4, L - 2.0, 0.9), loc=(0, 0, z0 - 0.7), color="steel_dark", bevel=0.05)]
    # side walls with window openings: lower panel, upper band, pillars between windows
    nwin = 8
    span = L - 6.0
    for side in (1, -1):
        x = side * (W / 2 - 0.15)
        P["Body"].append(bx((0.3, L, 3.6), loc=(x, 0, z0 + 2.05), color=paint, bevel=0.06))           # lower panel
        P["Body"].append(bx((0.3, L, 1.3), loc=(x, 0, z0 + H - 0.9), color=paint, bevel=0.06))        # top band
        P["Body"].append(bx((0.36, L, 0.18), loc=(x * 1.01, 0, z0 + 3.9), color="ma_brass_old"))       # waist rail
        for k in range(nwin + 1):
            y = -span / 2 + span * k / nwin
            P["Body"].append(bx((0.3, 0.55, 3.4), loc=(x, y, z0 + 5.6), color=paint))
        for k in range(nwin):
            y = -span / 2 + span * (k + 0.5) / nwin
            if (k + (side > 0)) % 3 == 0:
                P["Glow"].append(bx((0.06, span / nwin - 0.7, 2.9), loc=(x * 0.93, y, z0 + 5.55), color="glow_silverblue"))
            elif k % 3 == 1:
                shard = slab([(-1.2, -1.4), (0.6, -1.4), (-0.3, 0.2), (-1.2, 1.0)], thickness=0.06, color="glass_dark",
                             name="broken_glass")
                move(shard, rot=(0, 90, 0), loc=(x, y, z0 + 5.6))
                P["Body"].append(shard)
        # side doors (one left ajar)
        for y in (-L / 2 + 1.6, L / 2 - 1.6):
            P["Body"].append(bx((0.35, 2.4, 6.6), loc=(x * 1.02, y, z0 + 3.6), color=paint, bevel=0.05))
            P["Body"].append(bx((0.4, 0.2, 0.5), loc=(x * 1.05, y + 0.9, z0 + 3.5), color="brass"))
    # end walls with doorways, platforms with railings
    for sy in (1, -1):
        y = sy * (L / 2 - 0.15)
        for x in (-3.0, 3.0):
            P["Body"].append(bx((3.0, 0.3, H), loc=(x, y, z0 + H / 2), color=paint, bevel=0.05))
        P["Body"].append(bx((3.0, 0.3, 1.6), loc=(0, y, z0 + H - 0.8), color=paint, bevel=0.05))
        P["Body"].append(bx((W, 2.0, 0.4), loc=(0, sy * (L / 2 + 0.9), z0 - 0.1), color="steel_dark", bevel=0.04))
        for x in (-4.2, -2.4, 2.4, 4.2):
            P["Body"].append(cyl(0.07, 2.6, loc=(x, sy * (L / 2 + 1.8), z0 + 1.2), color=iron, segs=6))
        for x0, x1 in ((-4.2, -2.4), (2.4, 4.2)):
            P["Body"].append(beam((x0, sy * (L / 2 + 1.8), z0 + 2.5), (x1, sy * (L / 2 + 1.8), z0 + 2.5), 0.12, 0.12, iron, bevel=0.0))
            P["Body"].append(beam((x0, sy * (L / 2 + 1.8), z0 + 1.4), (x1, sy * (L / 2 + 1.8), z0 + 1.4), 0.1, 0.1, iron, bevel=0.0))
        P["Body"].append(bx((2.2, 0.8, 0.8), loc=(0, sy * (L / 2 + 2.2), z0 - 0.7), color="steel_dark", bevel=0.05))
    # curved roof with vents (walkable)
    roof = bx((W + 0.8, L + 0.6, 0.35), loc=(0, 0, z0 + H + 0.15), color=iron, bevel=0.05)
    subdivide(roof, 4)
    sculpt(roof, [("rpush", (0, -L, z0 + H), (0, L, z0 + H), W * 0.55, (0, 0, 1.1))])
    P["Body"].append(roof)
    for k in range(5):
        y = -L / 2 + 4 + k * (L - 8) / 4
        P["Body"].append(lathe([(0.55, 0.0), (0.45, 0.5), (0.7, 0.6), (0.0, 0.8)], loc=(0, y, z0 + H + 1.15), color="steel_dark",
                               segs=10, name="roof_vent"))
    # interior: bench seats facing each other, strap handles, lamps (two glowing)
    for k in range(7):
        y = -span / 2 + 2.0 + k * (span - 4.0) / 6
        for side in (1, -1):
            x = side * 2.6
            P["Body"] += [bx((2.4, 1.2, 0.35), loc=(x, y, z0 + 1.5), color="leather_dark", bevel=0.05),
                          bx((2.4, 0.3, 1.6), loc=(x, y + 0.6, z0 + 2.4), color="leather_dark", bevel=0.05),
                          bx((0.25, 1.1, 1.2), loc=(x, y, z0 + 0.85), color=iron)]
    for k in range(10):
        y = -span / 2 + 1 + k * (span - 2) / 9
        for side in (1, -1):
            P["Body"].append(tube([(side * 1.1, y, z0 + H - 0.5), (side * 1.1, y, z0 + H - 1.4)], 0.03, color="cloth_grey", segs=4,
                                  name="strap"))
            P["Body"].append(torus(0.14, 0.03, loc=(side * 1.1, y, z0 + H - 1.55), rot=(90, 0, 90), color="plastic_white",
                                   seg=3, seg2=4))
    for k, y in enumerate((-8.0, 0.0, 8.0)):
        P["Body"].append(cyl(0.45, 0.4, loc=(0, y, z0 + H - 0.4), color="ma_brass_old", segs=10))
        if k != 1:
            P["Glow"].append(sphere(0.35, loc=(0, y, z0 + H - 0.8), color="glow_silverblue", segs=10, rings=6))
    # bogies: frame + 4 wheels each, springs
    for key, yc in (("BogieF", -L / 2 + 5.5), ("BogieR", L / 2 - 5.5)):
        P[key] += [bx((W - 2.2, 7.0, 0.6), loc=(0, yc, 2.6), color="steel_dark", bevel=0.05),
                   cyl(1.0, 0.5, loc=(0, yc, 3.2), color=iron, segs=12)]
        for dy in (-2.4, 2.4):
            for side in (1, -1):
                P[key] += spoked_wheel((side * 3.1, yc + dy, 1.5), 1.5, 0.4, side, spokes=8)
            P[key].append(beam((-3.0, yc + dy, 1.5), (3.0, yc + dy, 1.5), 0.3, 0.3, "steel_dark", bevel=0.0))
        for side in (1, -1):
            for dy in (-1.0, 1.0):
                P[key].append(lathe([(0.3, 0.0), (0.3, 0.8)], loc=(side * 2.4, yc + dy, 2.6), color="steel", segs=8))
    # ghostly passengers' luggage left on the racks
    for k in range(4):
        P["Body"].append(bx((1.6, 1.0, 0.8), loc=((-1) ** k * 3.3, -10 + k * 6.5, z0 + H - 1.8), color="leather", bevel=0.05))
    parts = [p for v in P.values() for p in v]
    rig = [make_bone("Body", (0, L / 2, z0 + 2), (0, -L / 2, z0 + 2), parts=P["Body"] + P["Glow"]),
           make_bone("BogieFront", (0, -L / 2 + 5.5, 3.0), (0, -L / 2 + 5.5, 0.5), parent="Body", parts=P["BogieF"]),
           make_bone("BogieRear", (0, L / 2 - 5.5, 3.0), (0, L / 2 - 5.5, 0.5), parent="Body", parts=P["BogieR"])]
    export(parts, "The_Last_Train_Carriage", CAT, rig=rig,
           roblox="Boss part 2/2. Rigged carriage (Body, BogieFront, BogieRear). Open doorways and window openings: "
                  "players fight inside and on the walkable roof. Glow = ghost-lit windows and lamps (Neon silver-blue). "
                  "Couples behind The_Last_Train_Locomotive.",
           notes="Region boss part 2. A passenger carriage of the ghost train: open interior with facing bench seats, "
                 "strap handles, luggage, broken and ghost-lit windows, end platforms with railings, curved roof with "
                 "vents, two spoked-wheel bogies. ~38 studs long incl. platforms, ~14 tall.")


if __name__ == "__main__":
    K.run_batch([("Tunnel_Rat_Swarm", tunnel_rat_swarm), ("Echo_Bat", echo_bat), ("Signal_Wraith", signal_wraith),
                 ("Train_Ghoul", train_ghoul), ("Stationmaster", stationmaster),
                 ("The_Last_Train_Locomotive", last_train_locomotive), ("The_Last_Train_Carriage", last_train_carriage)])
