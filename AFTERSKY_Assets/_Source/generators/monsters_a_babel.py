"""AFTERSKY monsters: Old Babel (Lv 15-80), the sunken megacity.
Faceless Clerk, Drowned Commuter, Spire Gargoyle, Cable Serpent, Crane Stalker, BOSS The Spire Warden.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup --python _Source/generators/monsters_a_babel.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monsters_a_lib import *
from monsters_a_lib import _co_nrm
from monsters_a_graveyard import place_axes, feather, hollowed_eyes, ink_wound
from monsters_a_towking import beam, piston, between

CAT = "Monsters/Old_Babel"


def bx(size, loc=(0, 0, 0), rot=(0, 0, 0), color="ash", bevel=0.0, name="box", taper=None):
    return box(size, loc, rot, color, bevel, name, taper, 1)


def front_samples(ob, x, z0, z1, n=8, y0=-5.0):
    return surface_line(ob, [(x, y0, z0 + (z1 - z0) * i / (n - 1)) for i in range(n)], (0, 1, 0), back=0.0)


# =====================================================================================================
# FACELESS CLERK (Forgotten)
# =====================================================================================================
def faceless_clerk():
    h = humanoid(H=6.6, color="ma_paper_clean", head_color="ma_paper_blank", thin=0.7, flat=0.85, muscle=0.75, arm_len=1.18, leg_len=1.05,
                 finger_len=1.35, hand_curl=32, face="blank", hunch=8, head_tilt=-6, arm_a=11, elbow_bend=22,
                 seed=21, neck_len=1.3, stance=0.92, lumpy=0.008)
    J, s, body = h["J"], h["s"], h["body"]
    parts = list(h["parts"])
    pz, nz, wz = J["Pelvis"][2], J["Neck0"][2], J["LeftWrist"][2]
    jacket = garment(body, lambda x, y, z: (abs(x) < 0.78 * s and pz - 0.35 < z < nz + 0.05) or
                     (abs(x) >= 0.78 * s and z > wz + 0.18), "ma_suit", offset=0.06, thick=0.0, tatter=0.06,
                     seed=3, noise=0.015, name="jacket", dec=0.55)
    trousers = garment(body, lambda x, y, z: abs(x) < 0.75 * s and 0.4 < z < pz + 0.05, "ma_suit", offset=0.05,
                       thick=0.0, tatter=0.04, seed=4, noise=0.015, name="trousers", dec=0.55)
    shoes = garment(body, lambda x, y, z: z < 0.45, "leather_dark", offset=0.05, thick=0.0, seed=5, noise=0.005,
                    name="shoes", dec=0.7)
    tails = skirt((0, 0.06, 0), 0.52 * s * 0.75, 0.34 * s * 0.8, pz + 0.15, pz - 1.35, "ma_suit", flare=1.18, gap=55,
                  tatter=0.12, seed=6, thick=0.035, rows=8, segs=22)
    parts += [jacket, trousers, shoes, tails]
    for side in (1, -1):
        parts.append(bx((0.36, 0.95, 0.08), loc=(J["LeftAnkle" if side > 0 else "RightAnkle"][0], -0.25, 0.04),
                        color="rubber", bevel=0.02))
    # shirt V, tie, lapels following the jacket front
    cz = J["Chest"][2]
    shirt = ribbon(front_samples(jacket, 0.0, nz + 0.02, cz - 0.15, 7), [0.42, 0.38, 0.32, 0.25, 0.18, 0.1, 0.03],
                   "ma_paper_clean", lift=0.015, thick=0.012, name="shirt", side_hint=(1, 0, 0))
    tie = ribbon(front_samples(jacket, 0.0, nz - 0.05, J["Waist"][2] - 0.2, 9),
                 [0.1, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.02], "ma_ink_wet", lift=0.04, thick=0.02, name="tie",
                 side_hint=(1, 0, 0))
    knot = sphere(0.08, loc=front_samples(jacket, 0.0, nz - 0.02, nz - 0.03, 2)[0][0] + Vector((0, -0.06, 0)),
                  color="ma_ink_wet", segs=8, rings=6, scale=(1.2, 0.7, 1))
    parts += [shirt, tie, knot]
    for side in (1, -1):
        lap = ribbon(surface_line(jacket, [(side * (0.16 + 0.1 * t) * s * 0.75, -5, nz - (nz - cz + 0.25) * t)
                                           for t in [i / 6 for i in range(7)]], (0, 1, 0), back=0.0),
                     [0.06, 0.12, 0.16, 0.18, 0.16, 0.1, 0.03], "ma_suit", lift=0.03, thick=0.025, name="lapel")
        parts.append(lap)
    for k in range(3):
        sm = surface_line(jacket, [(0.07, -5, cz - 0.3 - k * 0.32)], (0, 1, 0), back=0.0)
        if sm:
            b = cyl(0.045, 0.04, color="brass", segs=10, name="button")
            orient_ob(b, tuple(sm[0][0] + sm[0][1] * 0.02), tuple(sm[0][1]))
            parts.append(b)
    # green accountant's eyeshade + wire spectacles on the blank face
    hc = Vector(J["Head"])
    band = torus(0.3 * s, 0.025, color="ma_ink_wet", seg=24, seg2=5, scale=(1.0, 1.2, 1.0), name="visor_band")
    move(band, rot=(-14, 0, 0), loc=tuple(hc + Vector((0, 0.0, 0.17 * s))))
    brim = torus(0.33 * s, 0.17 * s, color="glass_green", seg=20, seg2=8, arc=150, scale=(1.0, 1.15, 0.12),
                 name="visor_brim")
    move(brim, rot=(0, 0, 195))
    move(brim, rot=(-24, 0, 0), loc=tuple(hc + Vector((0, -0.04, 0.17 * s))))
    specs = []
    for sx in (1, -1):
        r = torus(0.075, 0.009, color="brass", seg=16, seg2=4, name="spec_rim")
        move(r, rot=(90, 0, 0), loc=tuple(hc + Vector((sx * 0.105, -0.375 * s * 0.98, 0.02))))
        ln = cyl(0.07, 0.008, loc=tuple(hc + Vector((sx * 0.105, -0.37 * s * 0.98, 0.02))), rot=(90, 0, 0), color="glass",
                 segs=14)
        arm = tube([tuple(hc + Vector((sx * 0.18, -0.36 * s, 0.03))), tuple(hc + Vector((sx * 0.3 * s, -0.05, 0.04)))],
                   0.008, color="brass", segs=4, name="spec_arm")
        specs += [r, ln, arm]
    specs.append(tube([tuple(hc + Vector((0.035, -0.38 * s, 0.03))), tuple(hc + Vector((-0.035, -0.38 * s, 0.03)))],
                      0.008, color="brass", segs=4, name="spec_bridge"))
    parts += [band, brim] + specs
    # office ledger in the left hand, its pages glowing like a storybook; letter opener in the right
    lw, ld = Vector(J["LeftWrist"]), Vector(J["LeftHandDir"])
    bc = lw + ld * 0.35 * s + Vector((0.12, -0.15, -0.1))
    ledger = [bx((0.22, 0.95, 1.25), loc=(0, 0, 0), color="leather_dark", bevel=0.03),
              bx((0.17, 0.88, 1.2), loc=(0, -0.04, 0), color="ma_paper_old", bevel=0.01),
              bx((0.24, 0.12, 1.27), loc=(0, 0.45, 0), color="leather", bevel=0.02)]
    book_glow = [bx((0.12, 0.02, 1.0), loc=(0, -0.5, 0.0), color="glow_silverblue")]
    for o in ledger + book_glow:
        move(o, rot=(0, -8, 12), loc=tuple(bc))
    rw, rd = Vector(J["RightWrist"]), Vector(J["RightHandDir"])
    g = rw + rd * 0.33 * s
    opener = [blade([(0, -0.05), (0.75, -0.04), (1.0, 0.0), (0.75, 0.03), (0, 0.04)], thickness=0.03, spine=0.0,
                    color="steel_light", name="opener")]
    place_axes(opener[0], tuple(g + Vector((0, 0, -0.12))), (0.1, -0.35, -1), (1, 0, 0))
    hdl = cyl(0.045, 0.42, color="brass", segs=10, name="opener_handle")
    orient_ob(hdl, tuple(g + Vector((0, 0.04, 0.08))), (0.1, -0.35, -1))
    opener.append(hdl)
    parts += ledger + book_glow + opener
    # ink dripping from the cuffs, paper slips spilling from pockets and coat
    for nm in ("Left", "Right"):
        w = Vector(J[nm + "Wrist"])
        for k in range(2):
            p0 = w + Vector((0.05 * k, 0.04, 0.02))
            parts.append(tube([tuple(p0), tuple(p0 + Vector((0.02, 0, -0.35 - 0.2 * k))),
                               tuple(p0 + Vector((0.0, 0.02, -0.7 - 0.25 * k)))], [0.04, 0.025, 0.035],
                              color="ma_ink_wet", segs=6, smooth=2, name="inkdrip"))
    slips = strips([(x, 0.05, pz - 1.2) for x in (-0.4, -0.15, 0.2, 0.45)] + [(0.45, -0.4, pz + 0.1)], 0.9, 0.22,
                   "ma_paper_old", seed=9, curl=0.2, thick=0.01)
    parts += slips
    rig = r15_rig(J, head_parts=[band, brim] + specs, hand_parts={"Left": h["hands"]["Left"] + ledger + book_glow,
                                                                  "Right": h["hands"]["Right"] + opener})
    export(parts, "Faceless_Clerk", CAT, rig=rig,
           roblox="Rigged R15-style humanoid (bones). Ledger bound to LeftHand (glowing pages = _Glow, Neon), letter "
                  "opener to RightHand.",
           notes="Forgotten. A paper office clerk in an ink-black suit with a blank face, green eyeshade and wire "
                 "spectacles, ink dripping from its cuffs. ~6.6 studs.")


# =====================================================================================================
# DROWNED COMMUTER (Hollowed)
# =====================================================================================================
def barnacles(src, n, region, seed=0, s=1.0, rmin=0.04, rmax=0.09):
    """barnacle cones glued onto the surface of src (sampled vertices inside region)"""
    rnd = random.Random(seed)
    co, nr = _co_nrm(src)
    idx = [i for i in range(len(co)) if region(*co[i])]
    out = []
    for k in range(n if idx else 0):
        i = rnd.choice(idx)
        p, nn = Vector(co[i]), Vector(nr[i]).normalized()
        r = rnd.uniform(rmin, rmax) * s
        b = lathe([(r, -r * 0.3), (r, 0.0), (r * 0.9, r * 0.8), (r * 0.45, r * 1.1), (r * 0.3, r * 0.9), (0.0, r * 0.8)],
                  color="ma_barnacle", segs=7, name="barnacle")
        orient_ob(b, tuple(p), tuple(nn))
        out.append(b)
    return out


def drowned_commuter():
    h = humanoid(H=5.7, color="ma_drowned_skin", thin=0.88, muscle=0.8, gaunt=0.8, face="hollow", hunch=24,
                 head_tilt=22, arm_a=9, elbow_bend=10, hand_curl=22, knee_bend=14, seed=31, stance=0.95)
    J, s, body = h["J"], h["s"], h["body"]
    parts = list(h["parts"])
    pz, nz, wz = J["Pelvis"][2], J["Neck0"][2], J["LeftWrist"][2]
    coat = garment(body, lambda x, y, z: (abs(x) < 0.8 * s and pz - 0.3 < z < nz + 0.12) or
                   (abs(x) >= 0.8 * s and z > wz + 0.25), "ma_coat_wet", offset=0.09, thick=0.0, tatter=0.25,
                   holes=0.0, seed=1, noise=0.035, name="trenchcoat", sag=0.04)
    hem = skirt((0, 0.08, 0), 0.5 * s * 0.88, 0.36 * s * 0.88, pz + 0.1, J["LeftKnee"][2] - 0.45, "ma_coat_wet",
                flare=1.32, gap=28, tatter=0.45, seed=2, thick=0.04, rows=9, segs=24, wave=0.08, tilt=(0, -0.35))
    trousers = garment(body, lambda x, y, z: abs(x) < 0.75 * s and 0.35 < z < pz, "cloth_black", offset=0.05,
                       thick=0.0, tatter=0.2, seed=3, noise=0.02, name="trousers")
    shoes = garment(body, lambda x, y, z: z < 0.42, "leather_dark", offset=0.05, thick=0.0, seed=5, noise=0.01,
                    name="shoes", dec=0.7)
    parts += [coat, hem, trousers, shoes]
    # collar turned up
    n0 = Vector(J["Neck0"])
    collar = torus(0.36 * s * 0.9, 0.09, color="ma_coat_wet", seg=18, seg2=6, scale=(1.0, 1.05, 1.6), name="collar")
    move(collar, rot=(-30, 0, 0), loc=tuple(n0 + Vector((0, -0.02, 0.08))))
    add_noise(collar, 0.03, scale=5, seed=2)
    parts.append(collar)
    # loose tie hanging forward (hunched)
    tie = tube([tuple(n0 + Vector((0, -0.32, -0.05))), tuple(n0 + Vector((0.02, -0.5, -0.5))),
                tuple(n0 + Vector((0.0, -0.55, -1.05))), tuple(n0 + Vector((-0.03, -0.5, -1.45)))],
               [0.06, 0.08, 0.1, 0.03], color="cloth_blue", segs=6, smooth=2, flat=0.25, name="tie")
    parts.append(tie)
    # briefcase in the right hand
    rw, rd = Vector(J["RightWrist"]), Vector(J["RightHandDir"])
    g = rw + rd * 0.42 * s
    case = [bx((0.36, 1.35, 1.0), loc=(0, 0, -0.62), color="leather", bevel=0.05),
            bx((0.38, 1.37, 0.08), loc=(0, 0, -0.32), color="leather_dark", bevel=0.02),
            bx((0.1, 0.12, 0.08), loc=(-0.18, -0.35, -0.26), color="brass", bevel=0.01),
            bx((0.1, 0.12, 0.08), loc=(-0.18, 0.35, -0.26), color="brass", bevel=0.01)]
    hd = torus(0.16, 0.035, color="leather_dark", seg=12, seg2=5, arc=180, name="case_handle")
    move(hd, rot=(90, 0, 90), loc=(0, 0, -0.16))
    case.append(hd)
    kelp_case = strips([(0, 0.3, -1.1), (0, -0.4, -1.1)], 0.6, 0.12, "kelp", seed=4, curl=0.15, thick=0.01)
    case += kelp_case
    for o in case:
        move(o, rot=(0, 0, 8), loc=tuple(g))
    parts += case
    # subway grab-strap still hanging from the left wrist
    lw = Vector(J["LeftWrist"])
    strap = tube([tuple(lw + Vector((0.02, 0, 0.05))), tuple(lw + Vector((0.08, -0.05, -0.35))),
                  tuple(lw + Vector((0.1, -0.08, -0.75)))], 0.035, color="cloth_grey", segs=5, smooth=2, flat=0.3,
                 name="grabstrap")
    handle = torus(0.17, 0.035, color="plastic_white", seg=3, seg2=6, name="grab_handle")
    move(handle, rot=(90, 0, 90), loc=tuple(lw + Vector((0.1, -0.08, -0.92))))
    parts += [strap, handle]
    # copper cable wound around the torso
    wz2, cz = J["Waist"][2], J["Chest"][2]
    cpath = helix_around([(0, 0.02, wz2 - 0.2), (0, 0.0, cz + 0.3)], lambda t: (0.64 - 0.1 * math.sin(t * 3.14)) * s * 0.88,
                         1.6, phase=0.4, n=48, smooth_n=1)
    cable = tube(cpath, 0.05, color="copper", segs=6, name="copper_cable")
    end = tube([cpath[-1], tuple(Vector(cpath[-1]) + Vector((0.2, 0.1, -0.6))),
                tuple(Vector(cpath[-1]) + Vector((0.35, 0.2, -1.4)))], 0.05, color="copper", segs=6, smooth=2,
               name="copper_cable")
    parts += [cable, end]
    # barnacles + kelp on shoulders and back
    parts += barnacles(coat, 26, lambda x, y, z: z > J["Chest"][2] - 0.2 and (abs(x) > 0.55 or y > 0.2), seed=7, s=s)
    parts += barnacles(hem, 8, lambda x, y, z: z < J["LeftKnee"][2], seed=8, s=s)
    kelp = strips([add(J[nm + "Shoulder"], (0, 0.12, 0.15)) for nm in ("Left", "Right")] +
                  [add(J["Upper"], (x, 0.4, -0.1)) for x in (-0.3, 0.25)], 1.6, 0.16, "kelp", seed=11, curl=0.25,
                  thick=0.01)
    parts += kelp
    # wet hair plastered down
    hc = Vector(J["Head"])
    hair = garment(h["head"][0], lambda x, y, z: z > hc.z + 0.05 and y > hc.y - 0.28, "ash_black", offset=0.03,
                   thick=0.0, tatter=0.25, seed=12, noise=0.02, name="hair")
    parts.append(hair)
    eyes = hollowed_eyes(h["face"], r=0.045, color="glow_cyan")
    parts += eyes
    parts += ink_wound(tuple(Vector(J["RightElbow"]).lerp(Vector(J["RightWrist"]), 0.4) + Vector((-0.1, -0.1, 0))),
                       (-0.5, -1, 0), L=0.28, seed=3)
    rig = r15_rig(J, head_parts=eyes + [hair], hand_parts={"Left": h["hands"]["Left"] + [handle],
                                                         "Right": h["hands"]["Right"] + case},
                  torso_parts=[collar])
    export(parts, "Drowned_Commuter", CAT, rig=rig,
           roblox="Rigged R15-style humanoid (bones). Briefcase bound to RightHand. Eyes = _Glow (Neon cyan).",
           notes="Hollowed. A drowned office commuter: sodden trench coat, loose tie, briefcase, subway grab-strap on "
                 "its wrist, copper cable wound round its chest, barnacles and kelp. ~5.7 studs, hunched.")


# =====================================================================================================
# SPIRE GARGOYLE
# =====================================================================================================
def spire_gargoyle():
    s = 1.15
    sk = Skel()
    tail_tip = sk.add((2.0 * s, 2.0 * s, 0.25 * s), 0.05 * s, "TailTip")
    sk.chain(tail_tip, [(1.5 * s, 2.8 * s, 0.22 * s), (0.6 * s, 2.7 * s, 0.5 * s), (0.1 * s, 1.9 * s, 1.4 * s),
                        (0, 1.15 * s, 2.05 * s)],
             [0.08 * s, 0.13 * s, 0.2 * s, (0.4 * s, 0.38 * s)], names=[None, None, None, "Pelvis"], sub=2)
    sk.chain("Pelvis", [(0, 0.45 * s, 2.55 * s), (0, -0.3 * s, 2.85 * s), (0, -0.85 * s, 3.05 * s)],
             [(0.55 * s, 0.5 * s), (0.75 * s, 0.62 * s), (0.62 * s, 0.55 * s)], names=["Spine", "Chest", "Upper"], sub=2)
    sk.chain("Upper", [(0, -1.25 * s, 3.25 * s), (0, -1.55 * s, 3.25 * s)], [(0.33 * s, 0.33 * s), (0.36 * s, 0.38 * s)],
             names=["Neck", "HeadBase"])
    J = {}
    for side, L in ((1, "L"), (-1, "R")):
        sh = (side * 0.72 * s, -0.75 * s, 3.0 * s)
        el = (side * 1.25 * s, -0.55 * s, 1.95 * s)
        wr = (side * 1.05 * s, -1.25 * s, 0.55 * s)
        sk.chain("Upper", [sh, lerp(sh, el, 0.45), el, lerp(el, wr, 0.35), wr],
                 [0.36 * s, (0.3 * s, 0.32 * s), 0.17 * s, (0.22 * s, 0.2 * s), 0.12 * s], sub=1)
        hp = (side * 0.55 * s, 1.0 * s, 1.9 * s)
        kn = (side * 0.85 * s, 0.05 * s, 1.35 * s)
        hk = (side * 0.75 * s, 1.0 * s, 0.6 * s)
        ft = (side * 0.78 * s, 0.45 * s, 0.13 * s)
        sk.chain("Pelvis", [hp, lerp(hp, kn, 0.5), kn, lerp(kn, hk, 0.4), hk, ft],
                 [0.42 * s, (0.36 * s, 0.38 * s), 0.2 * s, (0.2 * s, 0.22 * s), 0.12 * s, (0.13 * s, 0.09 * s)], sub=1)
        J[L] = dict(sh=sh, el=el, wr=wr, hp=hp, kn=kn, hk=hk, ft=ft)
    body = sk.build("ma_gargoyle_skin", subdiv=2, lumpy=0.03, seed=4, name="gargoyle")
    ops = [("ridge", (0, 1.0 * s, 2.55 * s), (0, -0.8 * s, 3.55 * s), 0.18 * s, 0.07 * s),   # spine ridge
           ("bulge", (0, -0.75 * s, 2.55 * s), (0.6 * s, 0.4 * s, 0.4 * s), 0.08 * s)]        # chest
    for side, L in ((1, "L"), (-1, "R")):
        j = J[L]
        ops += [("bulge", j["sh"], 0.45 * s, 0.07 * s), ("bulge", lerp(j["sh"], j["el"], 0.45), 0.35 * s, 0.05 * s),
                ("bulge", lerp(j["hp"], j["kn"], 0.4), 0.45 * s, 0.07 * s),
                ("bulge", lerp(j["kn"], j["hk"], 0.3), 0.25 * s, 0.04 * s)]
        for k in range(4):
            z = 2.75 * s - k * 0.17 * s
            ops.append(("ridge", (side * 0.25 * s, -0.95 * s, z), (side * 0.65 * s, -0.45 * s, z - 0.12 * s), 0.06 * s,
                        0.025 * s))
    sculpt(body, ops)
    parts = [body]
    # head: brutish skull, heavy brow, open jaw with fangs, horns, pointed ears
    hc = Vector((0, -1.75 * s, 3.3 * s))
    skull = sphere(1.0, segs=24, rings=16, color="ma_gargoyle_skin", scale=(0.36 * s, 0.42 * s, 0.34 * s), name="skull")
    sculpt(skull, [("push", (0, -0.35 * s, -0.05 * s), (0.3 * s, 0.3 * s, 0.25 * s), (0, -0.18 * s, -0.04 * s)),   # snout
                   ("ridge", (-0.25 * s, -0.3 * s, 0.13 * s), (0.25 * s, -0.3 * s, 0.13 * s), 0.09 * s, 0.07 * s),   # brow
                   ("bulge", (0.14 * s, -0.36 * s, 0.03 * s), 0.08 * s, -0.04 * s),
                   ("bulge", (-0.14 * s, -0.36 * s, 0.03 * s), 0.08 * s, -0.04 * s),
                   ("bulge", (0.25 * s, -0.1 * s, -0.12 * s), 0.15 * s, 0.05 * s),
                   ("bulge", (-0.25 * s, -0.1 * s, -0.12 * s), 0.15 * s, 0.05 * s)])
    move(skull, loc=tuple(hc))
    jaw = sphere(1.0, segs=16, rings=10, color="ma_gargoyle_skin", scale=(0.26 * s, 0.4 * s, 0.12 * s), name="jaw")
    move(jaw, rot=(22, 0, 0), loc=tuple(hc + Vector((0, -0.28 * s, -0.27 * s))))
    teeth, fangs = [], []
    for k in range(6):
        a = math.radians(-60 + k * 24)
        p = hc + Vector((math.sin(a) * 0.2 * s, -0.42 * s - math.cos(a) * 0.17 * s, -0.12 * s))
        t = cone(0.035 * s, (0.17 if k in (0, 5) else 0.1) * s, color="tooth", segs=6, name="tooth")
        move(t, rot=(180, 0, 0), loc=tuple(p + Vector((0, 0, -0.05 * s))))
        teeth.append(t)
    for sx in (1, -1):
        f = cone(0.05 * s, 0.26 * s, color="tooth", segs=6, name="fang")
        move(f, rot=(200, 0, 0), loc=tuple(hc + Vector((sx * 0.15 * s, -0.48 * s, -0.33 * s))))
        fangs.append(f)
    horns, ears, eyes = [], [], []
    for sx in (1, -1):
        hp = [hc + Vector((sx * 0.2 * s, -0.12 * s, 0.25 * s)), hc + Vector((sx * 0.38 * s, 0.2 * s, 0.55 * s)),
              hc + Vector((sx * 0.45 * s, 0.6 * s, 0.6 * s)), hc + Vector((sx * 0.42 * s, 0.85 * s, 0.35 * s)),
              hc + Vector((sx * 0.5 * s, 0.85 * s, 0.1 * s))]
        horns.append(tube([tuple(p) for p in hp], [0.12 * s, 0.1 * s, 0.075 * s, 0.045 * s, 0.01 * s], color="horn", segs=9,
                          smooth=3, name="horn"))
        for k in range(4):
            r = torus(0.1 * s - k * 0.012 * s, 0.015 * s, color="horn", seg=10, seg2=4, name="horn_ring")
            p = Vector(hp[0]).lerp(Vector(hp[1]), 0.3 + k * 0.22)
            orient_ob(r, tuple(p), tuple(Vector(hp[1]) - Vector(hp[0])))
            horns.append(r)
        e = cone(0.13 * s, 0.42 * s, color="ma_gargoyle_skin", segs=8, name="ear", scale=(1.0, 0.35, 1.0))
        move(e, rot=(-60, 0, sx * -70), loc=tuple(hc + Vector((sx * 0.4 * s, 0.05 * s, 0.05 * s))))
        ears.append(e)
        eyes.append(sphere(0.055 * s, loc=tuple(hc + Vector((sx * 0.14 * s, -0.37 * s, 0.04 * s))), color="glow_ember",
                           segs=10, rings=6))
    parts += [skull, jaw] + teeth + fangs + horns + ears + eyes
    # hands and feet with talons
    claws = []
    for side, L in ((1, "L"), (-1, "R")):
        j = J[L]
        claws += hand(j["wr"], (side * 0.1, -0.7, -0.7), side=side, s=1.35 * s, color="ma_gargoyle_skin", curl=60,
                      claws="obsidian", fingers=4, spread=1.4, thick=1.3, seed=side)
        claws += toes(add(j["ft"], (0, -0.1, -0.02)), (side * 0.15, -1, 0), 3, 0.3 * s, 0.42 * s, 0.06 * s,
                      "ma_gargoyle_skin", claws="obsidian", s=s, down=0.05)
    parts += claws
    # wings: bony arm + fingers + leathery membrane, half-raised
    wings = {}
    for side, L in ((1, "L"), (-1, "R")):
        R0 = Vector((side * 0.45 * s, -0.2 * s, 3.25 * s))
        E = Vector((side * 1.5 * s, 0.55 * s, 4.35 * s))
        W = Vector((side * 2.3 * s, 0.75 * s, 4.85 * s))
        F = [Vector((side * 3.9 * s, 1.05 * s, 5.35 * s)), Vector((side * 3.8 * s, 1.75 * s, 3.7 * s)),
             Vector((side * 3.1 * s, 2.25 * s, 2.5 * s)), Vector((side * 2.0 * s, 2.0 * s, 1.95 * s))]
        A = Vector((side * 0.45 * s, 0.9 * s, 2.45 * s))
        bones_ = [tube([tuple(R0), tuple(E), tuple(W)], [0.16 * s, 0.11 * s, 0.09 * s], color="ma_gargoyle_skin", segs=8,
                       smooth=2, name="wingbone")]
        for f in F:
            mid = W.lerp(f, 0.5) + Vector((0, 0, 0.12 * s))
            bones_.append(tube([tuple(W), tuple(mid), tuple(f)], [0.07 * s, 0.05 * s, 0.015 * s], color="ma_gargoyle_skin",
                               segs=6, smooth=2, name="wingfinger"))
        thumb = cone(0.05 * s, 0.35 * s, color="obsidian", segs=6, name="wingclaw")
        move(thumb, loc=(0, 0, 0.17 * s))
        orient_ob(thumb, tuple(W), (side * 0.3, -1, 0.6))
        rays = [[W, f] for f in F] + [[E, A]]
        mem = membrane(rays, "ma_bat_wing", n=7, m=4, sag=0.28, thick=0.03, billow=0.12 * s,
                       normal_hint=(0, 1, 0.2), name="wing_membrane")
        mem2 = membrane([[R0, E, W], [A, A, A + (W - A) * 0.05]], "ma_bat_wing", n=6, m=3, sag=0.0, thick=0.03,
                        name="wing_membrane")
        wings[L] = (R0, E, W, F, bones_ + [thumb, mem, mem2])
        parts += bones_ + [thumb, mem, mem2]
    # tail spade + stone plates grown on shoulders/back (chipped masonry)
    tp = Vector((2.0 * s, 2.0 * s, 0.25 * s))
    spade = slab([(0, 0), (0.25, 0.18), (0.5, 0.0), (0.25, -0.05)], thickness=0.05, color="ma_gargoyle", name="spade")
    move(spade, scale=(1.4 * s, 1.4 * s, 1), rot=(0, 0, -40), loc=tuple(tp + Vector((-0.05, 0.0, 0.0))))
    parts.append(spade)
    plates = []
    for k, (p, sc) in enumerate((((0.55, -0.7, 3.4), (0.4, 0.35, 0.16)), ((-0.55, -0.7, 3.4), (0.4, 0.35, 0.16)),
                                 ((0.0, 0.2, 3.05), (0.38, 0.5, 0.14)), ((0.0, 0.8, 2.75), (0.3, 0.38, 0.12)),
                                 ((0.0, -0.45, 3.35), (0.32, 0.35, 0.12)))):
        pl = rock(1.0, loc=tuple(c * s for c in p), color="ma_gargoyle", seed=10 + k, subdiv=2, jitter=0.25,
                  scale=tuple(c * s for c in sc))
        plates.append(pl)
    parts += plates
    rig = [make_bone("Spine", (0, 1.15 * s, 2.05 * s), (0, -0.3 * s, 2.85 * s), parts=plates[2:4]),
           make_bone("Chest", (0, -0.3 * s, 2.85 * s), (0, -0.85 * s, 3.05 * s), parent="Spine", parts=plates[:2] + plates[4:]),
           make_bone("Neck", (0, -0.85 * s, 3.05 * s), (0, -1.4 * s, 3.25 * s), parent="Chest"),
           make_bone("Head", (0, -1.4 * s, 3.25 * s), tuple(hc + Vector((0, -0.5 * s, 0))), parent="Neck",
                     parts=[skull] + teeth + horns + ears + eyes),
           make_bone("Jaw", tuple(hc + Vector((0, 0.0, -0.18 * s))), tuple(hc + Vector((0, -0.6 * s, -0.4 * s))), parent="Head",
                     parts=[jaw] + fangs),
           make_bone("Tail1", (0, 1.15 * s, 2.05 * s), (0.1 * s, 1.9 * s, 1.4 * s), parent="Spine"),
           make_bone("Tail2", (0.1 * s, 1.9 * s, 1.4 * s), (0.6 * s, 2.7 * s, 0.5 * s), parent="Tail1"),
           make_bone("Tail3", (0.6 * s, 2.7 * s, 0.5 * s), (2.0 * s, 2.0 * s, 0.25 * s), parent="Tail2", parts=[spade])]
    for side, L in ((1, "L"), (-1, "R")):
        j = J[L]
        R0, E, W, F, wp = wings[L]
        rig += [make_bone(f"Arm{L}_Upper", j["sh"], j["el"], parent="Chest"),
                make_bone(f"Arm{L}_Lower", j["el"], j["wr"], parent=f"Arm{L}_Upper"),
                make_bone(f"Hand{L}", j["wr"], add(j["wr"], (0, -0.5, -0.4)), parent=f"Arm{L}_Lower"),
                make_bone(f"Leg{L}_Upper", j["hp"], j["kn"], parent="Spine"),
                make_bone(f"Leg{L}_Lower", j["kn"], j["hk"], parent=f"Leg{L}_Upper"),
                make_bone(f"Foot{L}", j["hk"], j["ft"], parent=f"Leg{L}_Lower"),
                make_bone(f"Wing{L}_Upper", tuple(R0), tuple(E), parent="Chest"),
                make_bone(f"Wing{L}_Lower", tuple(E), tuple(W), parent=f"Wing{L}_Upper"),
                make_bone(f"Wing{L}_Hand", tuple(W), tuple(F[1]), parent=f"Wing{L}_Lower")]
    export(parts, "Spire_Gargoyle", CAT, rig=rig,
           roblox="Rigged winged creature (bones). Perched crouch pose. Eyes = _Glow (Neon ember).",
           notes="Ash-grey gargoyle that roosts on Old Babel's spires: horned brutish head, bat wings, talons, spade "
                 "tail, chipped masonry grown into its hide. ~6 studs tall crouched, ~9 stud wingspan.")


# =====================================================================================================
# CABLE SERPENT
# =====================================================================================================
def cable_serpent():
    path = [(2.6, 6.6, 0.32), (0.6, 6.9, 0.4), (-1.6, 5.7, 0.45), (-1.7, 3.6, 0.5), (0.2, 2.4, 0.55),
            (1.9, 1.2, 0.6), (1.7, -0.6, 0.75), (0.6, -1.4, 1.6), (0.05, -1.5, 3.0), (0.0, -1.25, 4.2),
            (0.0, -1.55, 5.0)]
    radii = [0.08, 0.2, 0.3, 0.38, 0.44, 0.46, 0.46, 0.42, 0.38, 0.34, 0.32]
    sk = Skel()
    i0 = sk.add(path[0], radii[0])
    sk.chain(i0, path[1:], radii[1:], sub=3)
    core = sk.build("rubber", subdiv=2, lumpy=0.01, seed=3, name="core")
    floor_clamp(core, 0.0)
    parts = [core]
    # braided cables (insulation colours) spiralling around the core
    P = K.smooth_path(path, 3)
    rfun = lambda t: 0.92 * (radii[0] + (radii[-1] - radii[0]) * t + 0.15 * math.sin(math.pi * t) * 1.2)
    cols = ["plastic_grey", "ma_wetsuit", "plastic_black"]
    for k in range(3):
        hp = helix_around(path[1:], lambda t: 0.36 + 0.06 * math.sin(t * 9), 7.0, phase=k * 2.1, n=140, smooth_n=3)
        parts.append(tube(hp, [0.13 - 0.05 * (i / 139) for i in range(140)], color=cols[k], segs=7, name="braid"))
    # stripped sections showing bare copper + zip ties
    fr = K._frames([tuple(p) for p in resample(P, 40)])
    for i in (8, 15, 22, 29):
        p, t, n, b = fr[i]
        r = torus(0.44, 0.08, color="copper", seg=16, seg2=6, name="copper_wrap")
        orient_ob(r, tuple(p), tuple(t))
        parts.append(r)
    for i in (5, 11, 18, 25, 33):
        p, t, n, b = fr[i]
        z = torus(0.47, 0.03, color="plastic_white", seg=16, seg2=4, name="zip_tie")
        orient_ob(z, tuple(p), tuple(t))
        tab = bx((0.08, 0.12, 0.1), color="plastic_white", name="zip_tab")
        orient_ob(tab, tuple(p + n * 0.47), tuple(t))
        parts += [z, tab]
    # junction box segment (steel) on the body
    p, t, n, b = fr[19]
    jb = bx((0.75, 0.75, 0.9), color="steel_dark", bevel=0.04, name="junction")
    orient_ob(jb, tuple(p), tuple(t))
    parts.append(jb)
    # head: plug-faced cobra head with a hood of split insulation
    hc = Vector(path[-1])
    head = sphere(1.0, segs=20, rings=12, color="rubber", scale=(0.36, 0.52, 0.26), name="head")
    sculpt(head, [("push", (0, -0.35, 0), (0.3, 0.3, 0.3), (0, -0.1, -0.03)),
                  ("ridge", (-0.2, -0.1, 0.18), (0.2, -0.1, 0.18), 0.1, 0.04)])
    move(head, rot=(10, 0, 0), loc=tuple(hc + Vector((0, -0.3, 0.05))))
    jaw = sphere(1.0, segs=14, rings=8, color="rubber", scale=(0.3, 0.45, 0.1), name="jaw")
    move(jaw, rot=(-30, 0, 0), loc=tuple(hc + Vector((0, -0.45, -0.28))))
    hood = membrane([[hc + Vector((-0.2, 0.15, -0.6)), hc + Vector((-0.75, 0.25, -0.2)), hc + Vector((-0.55, 0.2, 0.35))],
                     [hc + Vector((0, 0.2, -0.6)), hc + Vector((0, 0.35, 0.0)), hc + Vector((0, 0.25, 0.4))],
                     [hc + Vector((0.2, 0.15, -0.6)), hc + Vector((0.75, 0.25, -0.2)), hc + Vector((0.55, 0.2, 0.35))]],
                    "ma_wetsuit", n=6, m=4, sag=0.0, thick=0.05, billow=0.08, normal_hint=(0, 1, 0), name="hood")
    plate = cyl(0.3, 0.12, color="plastic_white", segs=18, name="plug_face")
    orient_ob(plate, tuple(hc + Vector((0, -0.62, 0.1))), (0, -1, 0.35))
    prongs = []
    for sx in (1, -1):
        pr = bx((0.05, 0.11, 0.42), color="brass", name="prong")
        move(pr, rot=(-70, sx * 10, 0), loc=tuple(hc + Vector((sx * 0.11, -0.78, 0.18))))
        prongs.append(pr)
    eyes = [sphere(0.06, loc=tuple(hc + Vector((sx * 0.22, -0.48, 0.16))), color="glow_cyan", segs=10, rings=6)
            for sx in (1, -1)]
    arc = [tube([tuple(hc + Vector((0, -0.4, -0.12))), tuple(hc + Vector((0.08, -0.6, -0.2))),
                 tuple(hc + Vector((-0.06, -0.75, -0.17))), tuple(hc + Vector((0.04, -0.9, -0.24)))], 0.03,
                color="glow_cyan", segs=5, name="arc")]
    fangs = []
    for sx in (1, -1):
        f = tube([tuple(hc + Vector((sx * 0.14, -0.7, -0.05))), tuple(hc + Vector((sx * 0.15, -0.78, -0.25))),
                  tuple(hc + Vector((sx * 0.13, -0.74, -0.4)))], [0.035, 0.03, 0.006], color="copper", segs=6,
                 smooth=2, name="fang")
        fangs.append(f)
    # frayed copper strands at the neck (like a mane) and tail tip
    frays = []
    rnd = random.Random(5)
    for k in range(10):
        a = k / 10 * 2 * math.pi
        b0 = hc + Vector((math.cos(a) * 0.3, 0.25 + math.sin(a) * 0.1, -0.7 + math.sin(a) * 0.3))
        d = Vector((math.cos(a), 0.6, math.sin(a) * 0.6)).normalized()
        frays.append(tube([tuple(b0), tuple(b0 + d * 0.3 + Vector((0, 0, 0.05))), tuple(b0 + d * rnd.uniform(0.5, 0.8))],
                          [0.025, 0.018, 0.004], color="copper", segs=4, smooth=2, name="fray"))
    tt = Vector(path[0])
    for k in range(6):
        d = Vector((1.0, rnd.uniform(-0.6, 0.6), rnd.uniform(-0.1, 0.3))).normalized()
        frays.append(tube([tuple(tt), tuple(tt + d * 0.35), tuple(tt + d * 0.6 + Vector((0, 0, 0.05)))],
                          [0.03, 0.02, 0.004], color="copper", segs=4, smooth=2, name="fray"))
    for o in [head, jaw, hood, plate] + prongs + eyes + arc + fangs + frays[:10]:
        move(o, loc=tuple(-hc))
        move(o, scale=(1.4, 1.4, 1.4))
        move(o, loc=tuple(hc))
    parts += [head, jaw, hood, plate] + prongs + eyes + arc + fangs + frays
    # rig: spine chain along the path
    pts = resample(K.smooth_path(path, 3), 11)
    rig = []
    for i in range(10):
        rig.append(make_bone(f"Spine{i + 1}", tuple(pts[i]), tuple(pts[i + 1]), parent=f"Spine{i}" if i else None))
    rig.append(make_bone("Head", tuple(pts[-1]), tuple(hc + Vector((0, -0.9, 0.1))), parent="Spine10",
                         parts=[head, hood, plate] + prongs + eyes))
    rig.append(make_bone("Jaw", tuple(hc + Vector((0, -0.2, -0.2))), tuple(hc + Vector((0, -0.85, -0.35))), parent="Head",
                         parts=[jaw] + fangs + arc))
    export(parts, "Cable_Serpent", CAT, rig=rig,
           roblox="Rigged serpent (Spine1-10, Head, Jaw). Glow = eyes + electric arc in the mouth (Neon cyan).",
           notes="A serpent of braided power cables around a rubber core: bare copper bands, zip ties, a junction box, a "
                 "plug-faced cobra head with copper fangs and a frayed copper mane. ~9 studs long, rears 5.4 studs.")


# =====================================================================================================
# CRANE STALKER (Ashborn wading bird of the flooded streets)
# =====================================================================================================
def crane_stalker():
    sk = Skel()
    tail = sk.add((0, 2.1, 5.3), (0.18, 0.12), "TailTip")
    sk.chain(tail, [(0, 1.3, 5.75), (0, 0.4, 6.15), (0, -0.4, 6.5)],
             [(0.5, 0.45), (0.78, 0.72), (0.62, 0.62)], names=["Rump", "Body", "Breast"], sub=2)
    sk.chain("Breast", [(0, -0.75, 7.2), (0, -0.55, 8.0), (0, -0.75, 8.8), (0, -1.15, 9.35), (0, -1.45, 9.55)],
             [0.3, 0.22, 0.19, 0.2, (0.26, 0.24)], names=[None, None, None, None, "Head"], sub=2)
    J = {}
    for side, L in ((1, "L"), (-1, "R")):
        step = -0.5 if side > 0 else 0.6
        kn = (side * 0.42, 0.55, 5.55)
        hl = (side * 0.45, 1.05 + step * 0.4, 3.1)
        ft = (side * 0.5, 0.45 + step, 0.2)
        sk.chain("Body", [kn, lerp(kn, hl, 0.5)], [(0.3, 0.32), (0.13, 0.13)], sub=1)
        J[L] = dict(kn=kn, hl=hl, ft=ft)
    body = sk.build("ma_crane_feather", subdiv=2, lumpy=0.02, seed=7, name="crane")
    parts = [body]
    hc = Vector((0, -1.45, 9.55))
    # long spear beak (rusted iron colour, like a crane jib)
    up = tube([tuple(hc + Vector((0, -0.15, 0.06))), tuple(hc + Vector((0, -0.9, -0.08))), tuple(hc + Vector((0, -1.8, -0.35))),
               tuple(hc + Vector((0, -2.5, -0.6)))], [0.14, 0.09, 0.05, 0.005], color="horn", segs=8, smooth=2, flat=0.7,
              name="beak_up")
    lo = tube([tuple(hc + Vector((0, -0.15, -0.08))), tuple(hc + Vector((0, -0.9, -0.22))), tuple(hc + Vector((0, -1.75, -0.48))),
               tuple(hc + Vector((0, -2.35, -0.68)))], [0.11, 0.07, 0.04, 0.005], color="rust_light", segs=8, smooth=2,
              flat=0.7, name="beak_lo")
    eyes = [sphere(0.07, loc=tuple(hc + Vector((sx * 0.21, -0.12, 0.07))), color="glow_amber", segs=10, rings=6)
            for sx in (1, -1)]
    crest = []
    rnd = random.Random(3)
    for k in range(7):
        d = Vector((rnd.uniform(-0.3, 0.3), 1.0, rnd.uniform(0.1, 0.6))).normalized()
        b0 = hc + Vector((rnd.uniform(-0.08, 0.08), 0.1, 0.18))
        crest.append(tube([tuple(b0), tuple(b0 + d * 0.6 + Vector((0, 0, 0.1))), tuple(b0 + d * 1.25 + Vector((0, 0, -0.1)))],
                          [0.025, 0.018, 0.004], color="steel_light", segs=4, smooth=2, name="wire_crest"))
    parts += [up, lo] + eyes + crest
    # legs: long scaly shanks with reverse 'knee', wrapped in cable rings
    legs = {}
    for side, L in ((1, "L"), (-1, "R")):
        j = J[L]
        kn, hl, ft = Vector(j["kn"]), Vector(j["hl"]), Vector(j["ft"])
        shin = tube([tuple(kn.lerp(hl, 0.45)), tuple(hl)], [0.12, 0.1], color="ma_crane_feather", segs=8, name="tibia")
        shank = tube([tuple(hl), tuple(hl.lerp(ft, 0.5) + Vector((0, 0.05, 0))), tuple(ft)], [0.1, 0.07, 0.08],
                     color="chitin", segs=8, smooth=2, name="shank")
        joint = sphere(0.13, loc=tuple(hl), color="chitin", segs=10, rings=6)
        tz = toes(tuple(ft + Vector((0, -0.05, -0.08))), (side * 0.1, -1, 0), 3, 0.7, 0.85, 0.05, "chitin",
                  claws="obsidian", down=0.04)
        tz += toes(tuple(ft + Vector((0, 0.05, -0.08))), (0, 1, 0), 1, 0.0, 0.4, 0.045, "chitin", claws="obsidian",
                   down=0.04)
        rings = []
        for k in range(4):
            p = hl.lerp(ft, 0.25 + k * 0.08)
            r = torus(0.1, 0.03, color="copper" if k % 2 else "steel", seg=10, seg2=4, name="leg_cable")
            orient_ob(r, tuple(p), tuple(ft - hl))
            rings.append(r)
        legs[L] = ([shin], [shank, joint] + rings, tz)
        parts += [shin, shank, joint] + tz + rings
    # wings folded along the body: layered ragged feathers drooping back over the tail
    wing = {}
    for side, L in ((1, "L"), (-1, "R")):
        fs = []
        for row, (z0, L0, cnt) in enumerate(((6.85, 2.6, 8), (6.6, 2.0, 7), (6.35, 1.3, 7))):
            for k in range(cnt):
                t = k / (cnt - 1)
                base = Vector((side * (0.62 - 0.05 * row), -0.6 + t * 1.5, z0 - t * 0.25))
                d = Vector((side * 0.12, 1.0, -0.42 - 0.1 * row)).normalized()
                fs.append(feather(tuple(base), tuple(d), (side * 1.0, 0, 0.25), L0 * (0.8 + 0.3 * t), 0.34,
                                  "ma_crane_feather", thick=0.035, notch=0.1 * (k % 3)))
        wing[L] = fs
        parts += fs
    tailf = []
    for k in range(6):
        d = Vector(((k - 2.5) * 0.12, 1.0, -0.7)).normalized()
        tailf.append(feather((0.0 + (k - 2.5) * 0.06, 2.0, 5.3), tuple(d), (0, 0.6, 1), 1.8 + 0.2 * (k % 2), 0.3,
                             "ma_crane_feather", thick=0.03, notch=0.15))
    # rebar spurs along the back (mutation)
    spurs = []
    for k in range(5):
        p0 = Vector((0, -0.6 + k * 0.45, 6.95 - k * 0.12))
        spurs.append(tube([tuple(p0), tuple(p0 + Vector((0.05, 0.25, 0.55 - k * 0.05)))], [0.06, 0.015], color="rust",
                          segs=6, name="spur"))
    parts += tailf + spurs
    rig = [make_bone("Body", (0, 1.3, 5.75), (0, -0.4, 6.5), parts=spurs),
           make_bone("Neck1", (0, -0.4, 6.5), (0, -0.55, 8.0), parent="Body"),
           make_bone("Neck2", (0, -0.55, 8.0), (0, -1.15, 9.35), parent="Neck1"),
           make_bone("Head", (0, -1.15, 9.35), tuple(hc + Vector((0, -2.4, -0.5))), parent="Neck2",
                     parts=[up] + eyes + crest),
           make_bone("Jaw", tuple(hc + Vector((0, -0.15, -0.1))), tuple(hc + Vector((0, -2.3, -0.68))), parent="Head",
                     parts=[lo]),
           make_bone("Tail", (0, 1.3, 5.75), (0, 3.0, 4.6), parent="Body", parts=tailf)]
    for side, L in ((1, "L"), (-1, "R")):
        j = J[L]
        shin, low, tz = legs[L]
        rig += [make_bone(f"Leg{L}_Upper", (side * 0.4, 0.4, 6.0), j["kn"], parent="Body"),
                make_bone(f"Leg{L}_Lower", j["kn"], j["hl"], parent=f"Leg{L}_Upper", parts=shin),
                make_bone(f"Leg{L}_Shank", j["hl"], j["ft"], parent=f"Leg{L}_Lower", parts=low),
                make_bone(f"Foot{L}", j["ft"], add(j["ft"], (0, -0.8, 0)), parent=f"Leg{L}_Shank", parts=tz),
                make_bone(f"Wing{L}", (side * 0.6, -0.6, 6.85), (side * 0.6, 2.2, 6.0), parent="Body", parts=wing[L])]
    export(parts, "Crane_Stalker", CAT, rig=rig,
           roblox="Rigged wading bird (bones). Eyes = _Glow (Neon amber).",
           notes="Ashborn. A 10-stud ash-grey heron that stalks the flooded streets: spear beak, wire crest, steel and "
                 "copper cable rings on its long shanks, rebar spurs along its back.")


# =====================================================================================================
# BOSS: THE SPIRE WARDEN
# =====================================================================================================
def windows(center, w, h, cols, rows, normal=(0, -1, 0), depth=0.15, glass="glass_dark", frame="steel_dark", lit=()):
    """Grid of inset windows on a facade plane (built facing -Y then oriented)."""
    out = []
    cw, rh = w / cols, h / rows
    for i in range(cols):
        for j in range(rows):
            x = -w / 2 + cw * (i + 0.5)
            z = -h / 2 + rh * (j + 0.5)
            col = "glow_amber" if (i, j) in lit else glass
            out.append(bx((cw * 0.72, depth, rh * 0.68), loc=(x, 0, z), color=col, name="window"))
    for i in range(cols + 1):
        out.append(bx((0.12, depth * 1.6, h), loc=(-w / 2 + cw * i, -0.03, 0), color=frame, name="mullion"))
    n = Vector(normal).normalized()
    q = Vector((0, -1, 0)).rotation_difference(n)
    for o in out:
        o.data.transform(q.to_matrix().to_4x4())
        move(o, loc=center)
    return out


def spire_warden():
    P = []
    J = {"Pelvis": (0, 0.0, 15.0), "Waist": (0, 0.2, 17.6), "Neck0": (0, 0.4, 25.4), "Neck1": (0, 0.0, 26.3),
         "HeadTop": (0, -0.2, 33.5)}
    for side, nm in ((1, "Left"), (-1, "Right")):
        J[nm + "Shoulder"] = (side * 6.2, 0.2, 23.6)
        J[nm + "Elbow"] = (side * 8.6, -0.6, 16.8)
        J[nm + "Wrist"] = (side * 9.2, -3.0, 10.6)
        J[nm + "HandEnd"] = (side * 9.4, -4.6, 7.4)
        J[nm + "Hip"] = (side * 2.7, 0.0, 14.0)
        J[nm + "Knee"] = (side * 3.3, -1.2, 7.6)
        J[nm + "Ankle"] = (side * 3.5, 0.6, 1.6)
        J[nm + "Toe"] = (side * 3.6, -3.8, 0.4)
    # pelvis: a building floor with a window band
    P += [bx((6.6, 4.8, 3.2), loc=(0, 0.1, 15.0), color="ma_warden_stone", bevel=0.15),
          bx((6.8, 5.0, 0.45), loc=(0, 0.1, 16.5), color="ma_warden_dark", bevel=0.08),
          bx((6.8, 5.0, 0.4), loc=(0, 0.1, 13.5), color="ma_warden_dark", bevel=0.08)]
    P += windows((0, -2.36, 15.0), 5.8, 1.6, 5, 1, lit={(1, 0)})
    # waist: exposed girder skeleton + broken slab edges + rebar
    for x, y in ((-1.6, -1.0), (1.6, -1.0), (-1.6, 1.2), (1.6, 1.2)):
        P.append(beam((x, y, 16.4), (x * 1.15, y - 0.3, 19.6), 0.7, 0.7, "steel_dark", bevel=0.04))
    for k in range(2):
        P.append(beam((-2.1, -1.1 + k * 2.3, 17.0 + k * 1.4), (2.1, -1.1 + k * 2.3, 18.7 - k * 1.4), 0.4, 0.4, "rust",
                      bevel=0.03))
    P.append(cyl(1.6, 3.2, loc=(0, 0.2, 18.0), color="ma_warden_dark", segs=12))                        # core column
    rnd = random.Random(4)
    for k in range(10):
        a = k / 10 * 2 * math.pi
        p0 = Vector((math.cos(a) * 3.0, math.sin(a) * 2.2 - 0.1, 19.4 + rnd.uniform(-0.2, 0.2)))
        P.append(tube([tuple(p0), tuple(p0 + Vector((math.cos(a) * 0.4, math.sin(a) * 0.3, -rnd.uniform(0.6, 1.4))))],
                      0.08, color="rust_dark", segs=5, name="rebar"))
    # chest: a tapering tower section with window grid and art-deco setbacks
    P += [bx((11.0, 6.0, 6.0), loc=(0, 0.2, 22.4), color="ma_warden_stone", bevel=0.2, taper=(0.92, 0.9)),
          bx((9.6, 5.2, 1.2), loc=(0, 0.2, 25.9), color="ma_warden_dark", bevel=0.12, taper=(0.85, 0.85)),
          bx((11.6, 6.4, 0.6), loc=(0, 0.2, 19.6), color="ma_warden_dark", bevel=0.1)]
    P += windows((-3.0, -2.78, 22.3), 3.4, 4.6, 3, 4, lit={(0, 1), (2, 3)})
    P += windows((3.0, -2.78, 22.3), 3.4, 4.6, 3, 4, lit={(1, 0)})
    P += windows((0, 3.18, 22.3), 9.0, 4.6, 6, 4, normal=(0, 1, 0), lit={(4, 2)})
    for x in (-5.35, 5.35):
        P += windows((x, 0.2, 22.2), 4.6, 4.2, 3, 3, normal=(1 if x > 0 else -1, 0, 0))
    # pilasters (vertical deco ribs) and broken corner exposing rebar
    for x in (-1.15, 1.15):
        P.append(bx((0.5, 0.5, 6.4), loc=(x, -2.85, 22.4), color="ma_warden_dark", bevel=0.06))
    # the Keystone in the chest: carved wedge with glowing core and cracks
    ks = slab([(-1.0, 1.1), (1.0, 1.1), (0.65, -1.3), (-0.65, -1.3)], thickness=0.8, color="ma_warden_stone",
              name="keystone")
    move(ks, rot=(90, 0, 0), loc=(0, -2.9, 22.6))
    ks_glow = [slab([(-0.55, 0.62), (0.55, 0.62), (0.36, -0.72), (-0.36, -0.72)], thickness=0.3, color="glow_amber",
                    name="key_glow")]
    move(ks_glow[0], rot=(90, 0, 0), loc=(0, -3.3, 22.6))
    for k in range(5):
        a = math.radians(-70 + k * 35)
        c = tube([(0, -2.97, 22.6), (math.sin(a) * 1.5, -2.96, 22.6 + math.cos(a) * 1.4),
                  (math.sin(a) * 2.6, -2.95, 22.6 + math.cos(a) * 2.3 + 0.3)], [0.08, 0.06, 0.02],
                 color="glow_amber", segs=4, name="crack")
        ks_glow.append(c)
    P += [ks] + ks_glow
    # head: art-deco spire crown, recessed face with a glowing visor slit, antenna + aviation light
    head = [bx((4.2, 4.0, 2.6), loc=(0, 0.0, 27.4), color="ma_warden_stone", bevel=0.12),
            bx((3.4, 3.2, 1.6), loc=(0, 0.0, 29.4), color="ma_warden_stone", bevel=0.1),
            bx((2.4, 2.2, 1.2), loc=(0, 0.0, 30.8), color="ma_warden_dark", bevel=0.08),
            lathe([(1.1, 31.4), (0.8, 32.3), (0.25, 33.0), (0.0, 33.1)], color="steel_light", segs=8),
            bx((3.0, 0.4, 1.0), loc=(0, -2.0, 27.5), color="void"),
            cyl(0.06, 3.0, loc=(0, 0.0, 34.4), color="steel_dark", segs=6)]
    for k in range(6):                                                    # deco sunburst ribs on the crown
        a = math.radians(-60 + k * 24)
        head.append(bx((0.18, 0.2, 1.4), loc=(math.sin(a) * 1.3, -1.65, 29.5 + math.cos(a) * 0.3), rot=(0, -math.degrees(a) * 0.6, 0),
                       color="brass", bevel=0.02))
    visor = [bx((2.6, 0.15, 0.32), loc=(0, -2.12, 27.55), color="glow_amber")]
    beacon = [sphere(0.28, loc=(0, 0.0, 35.95), color="glow_red", segs=10, rings=6),
              sphere(0.18, loc=(0, 0.0, 33.4), color="glow_red", segs=8, rings=6)]
    P += head + visor + beacon
    # shoulders: rooftop water tower on the left, a billboard frame + HVAC unit on the right
    ls = Vector(J["LeftShoulder"])
    tower = [cyl(2.0, 3.0, loc=tuple(ls + Vector((0.3, 0.2, 2.6))), color="wood_dark", segs=14),
             cone(2.2, 1.6, loc=tuple(ls + Vector((0.3, 0.2, 4.9))), color="steel_dark", segs=14)]
    for z in (1.5, 2.4, 3.4):
        tower.append(torus(2.03, 0.06, loc=tuple(ls + Vector((0.3, 0.2, z))), color="steel", seg=16, seg2=4))
    for x in (-1.2, 1.2):
        for y in (-1.2, 1.2):
            tower.append(beam(tuple(ls + Vector((0.3 + x * 0.8, 0.2 + y * 0.8, 1.1))),
                              tuple(ls + Vector((0.3 + x, 0.2 + y, -0.4))), 0.2, 0.2, "steel_dark", bevel=0.02))
    tower.append(bx((3.4, 3.4, 0.5), loc=tuple(ls + Vector((0.2, 0.1, -0.3))), color="ma_warden_dark", bevel=0.08))
    rs = Vector(J["RightShoulder"])
    bill = [bx((3.4, 3.2, 2.2), loc=tuple(rs + Vector((-0.2, 0.3, 0.6))), color="steel", bevel=0.08),
            bx((3.0, 0.3, 2.0), loc=tuple(rs + Vector((-0.2, -1.35, 0.6))), color="steel_dark", bevel=0.03)]
    for k in range(5):
        bill.append(bx((0.12, 0.35, 1.8), loc=tuple(rs + Vector((-1.4 + k * 0.6, -1.55, 0.6))), color="steel_light"))
    bill.append(cyl(0.9, 0.3, loc=tuple(rs + Vector((-0.2, 0.3, 1.85))), color="steel_dark", segs=14))
    for k in range(4):
        bill.append(beam(tuple(rs + Vector((-1.8 + k * 1.1, 1.6, 1.4))), tuple(rs + Vector((-1.7 + k * 1.1, 1.9, 5.2))), 0.18,
                         0.18, "rust_dark", bevel=0.02))
    bill.append(bx((4.0, 0.15, 2.0), loc=tuple(rs + Vector((-1.2, 2.05, 4.4))), rot=(0, 6, 0), color="ma_paper_dark"))
    bill.append(beam(tuple(rs + Vector((-3.0, 1.95, 3.5))), tuple(rs + Vector((0.6, 1.95, 3.7))), 0.2, 0.2, "rust_dark"))
    P += tower + bill
    # arms: steel columns clad in broken concrete, girder forearms, gripping claws
    for side, nm in ((1, "Left"), (-1, "Right")):
        S, E, W, HE = (Vector(J[nm + k]) for k in ("Shoulder", "Elbow", "Wrist", "HandEnd"))
        P.append(beam(tuple(S), tuple(E), 2.0, 2.0, "steel_dark", bevel=0.08))
        for t, sc in ((0.25, 1.4), (0.6, 1.25)):
            P.append(rock(1.0, loc=tuple(S.lerp(E, t)), color="ma_warden_stone", seed=int(t * 10) + side, subdiv=1,
                          jitter=0.2, scale=(sc * 1.1, sc, sc * 1.5), flat_bottom=False))
        P.append(sphere(1.35, loc=tuple(E), color="ma_warden_dark", segs=12, rings=8))
        for dx in (-0.6, 0.6):
            P.append(beam(tuple(E + Vector((dx, 0, -0.5))), tuple(W + Vector((dx * 0.8, 0, 0.4))), 0.55, 0.9, "rust",
                          bevel=0.04))
        for k in range(4):
            a = E.lerp(W, 0.15 + k * 0.2)
            b = E.lerp(W, 0.25 + k * 0.2)
            P.append(beam(tuple(a + Vector((-0.55, 0, 0))), tuple(b + Vector((0.55, 0, 0))), 0.18, 0.25, "steel_dark",
                          bevel=0.02))
        P.append(bx((2.0, 2.0, 1.4), loc=tuple(W), color="ma_warden_stone", bevel=0.1))
        d = (HE - W).normalized()
        for k in range(4):
            off = Vector((side * (-0.75 + k * 0.5), 0, 0))
            b0 = W + off + d * 0.6
            f = tube([tuple(b0), tuple(b0 + d * 1.6 + Vector((0, -0.4, 0))), tuple(b0 + d * 2.8 + Vector((0, -0.2, -0.6))),
                      tuple(b0 + d * 3.4 + Vector((0, 0.5, -1.1)))], [0.32, 0.28, 0.22, 0.05], color="steel_dark", segs=6,
                     smooth=1, name="claw_finger")
            P.append(f)
        th = tube([tuple(W + Vector((-side * 0.9, -0.6, 0))), tuple(W + Vector((-side * 1.7, -1.6, -0.6))),
                   tuple(W + Vector((-side * 1.6, -2.4, -1.6)))], [0.32, 0.26, 0.05], color="steel_dark", segs=6,
                  name="claw_thumb")
        P.append(th)
    # legs: concrete pillars with window strips, block knees, foundation feet with rebar
    for side, nm in ((1, "Left"), (-1, "Right")):
        H, Kn, A, T = (Vector(J[nm + k]) for k in ("Hip", "Knee", "Ankle", "Toe"))
        P.append(between(lambda L: bx((3.2, 3.0, L), color="ma_warden_stone", bevel=0.12, name="thigh"), tuple(H),
                         tuple(Kn)))
        P += windows(tuple(H.lerp(Kn, 0.5) + Vector((0, -1.56, 0))), 2.2, 4.0, 2, 3)
        P.append(bx((3.4, 3.4, 2.4), loc=tuple(Kn), rot=(10, 0, 0), color="ma_warden_dark", bevel=0.12))
        P.append(beam(tuple(Kn), tuple(A), 1.9, 1.9, "steel_dark", bevel=0.06))
        P.append(between(lambda L: bx((2.4, 1.0, L * 0.7), color="ma_warden_stone", bevel=0.08, name="shin_facade"),
                         tuple(Kn + Vector((0, -1.2, -0.6))), tuple(A + Vector((0, -1.0, 0.8)))))
        P.append(bx((3.4, 6.2, 1.7), loc=(A.x, -1.5, 0.85), color="ma_warden_stone", bevel=0.15, taper=(0.9, 0.85)))
        P.append(bx((3.8, 6.6, 0.4), loc=(A.x, -1.5, 0.2), color="ma_warden_dark", bevel=0.08))
        for k in range(4):
            p0 = Vector((A.x - 1.2 + k * 0.8, -4.6, 0.9))
            P.append(tube([tuple(p0), tuple(p0 + Vector((0.1, -0.5, 0.3)))], 0.09, color="rust_dark", segs=5, name="rebar"))
    # the Spire Warden's Blade: a lightning-rod mast forged into a long blade, held in the right hand
    W = Vector(J["RightWrist"])
    grip = W + (Vector(J["RightHandEnd"]) - W) * 0.5
    bdir = Vector((-0.05, -0.75, 0.66)).normalized()
    bl = blade([(0, -0.55), (9.0, -0.75), (13.5, -0.45), (15.0, 0.0), (12.0, 0.4), (0, 0.42)], thickness=0.45,
               spine=0.2, flat=0.4, color="steel_light", name="warden_blade")
    place_axes(bl, tuple(grip + bdir * 1.6), tuple(bdir), (1, 0, 0))
    hilt = [between(lambda L: cyl(0.4, L, color="steel_dark", segs=10, name="hilt"), tuple(grip - bdir * 1.8),
                    tuple(grip + bdir * 1.6)),
            between(lambda L: bx((3.2, 0.7, L), color="brass", bevel=0.05, name="guard"), tuple(grip + bdir * 1.5),
                    tuple(grip + bdir * 1.95)),
            sphere(0.6, loc=tuple(grip - bdir * 2.0), color="brass", segs=10, rings=6)]
    glass_inlay = blade([(0, -0.12), (11.0, -0.16), (12.5, 0.0), (11.0, 0.1), (0, 0.1)], thickness=0.5, spine=0.0,
                        flat=0.6, color="glass_dark", name="blade_inlay")
    place_axes(glass_inlay, tuple(grip + bdir * 2.2 + Vector((0, 0.0, 0.0))), tuple(bdir), (1, 0, 0))
    weapon = [bl, glass_inlay] + hilt
    P += weapon
    # hanging cables
    for side in (1, -1):
        P.append(tube([(side * 5.4, -2.0, 19.8), (side * 5.6, -2.6, 17.5), (side * 5.0, -2.2, 15.8)],
                      0.12, color="rubber", segs=6, smooth=2, name="cable"))
    rig = r15_rig(J, hand_parts={"Right": weapon})
    auto_parts(rig, P)
    export(P, "The_Spire_Warden", CAT, rig=rig,
           roblox="Boss. Rigged R15-style giant (bones, all parts bound rigidly). Blade bound to RightHand. Glow: amber "
                  "keystone/cracks/visor/lit windows, red aviation beacon (Neon).",
           notes="Region boss. A skyscraper guardian built from Old Babel's towers: concrete floors with window grids, "
                 "girder waist, water-tower and billboard pauldrons, art-deco spire head with aviation light, the "
                 "glowing Warden's Keystone in its chest, and a 15-stud lightning-rod blade. ~36 studs tall.")


if __name__ == "__main__":
    K.run_batch([("Faceless_Clerk", faceless_clerk), ("Drowned_Commuter", drowned_commuter),
                 ("Spire_Gargoyle", spire_gargoyle), ("Cable_Serpent", cable_serpent),
                 ("Crane_Stalker", crane_stalker), ("The_Spire_Warden", spire_warden)])
