"""AFTERSKY late-game monsters, part 2: The Wound and The Skyfall Isles.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
      --python _Source/generators/monsters_b2.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monsters_b_lib import *          # noqa: F401,F403
from monsters_b_lib import K, V, Vector, bmesh

WO = "Monsters/The_Wound"
SI = "Monsters/Skyfall_Isles"

K.define_material("mb_char_cloth", "fabric", "2b2826", weave=0.03)
K.define_material("mb_wyrm_scale", "chitin", "3a332e")
K.define_material("mb_wyrm_belly", "bone", "6f6253")
K.define_material("mb_knight_steel", "metal", "4a4f55", rough=0.4)
K.define_material("mb_ink_gloss", "ink", "0a0810")
K.define_material("mb_heart_rock", "stone", "3a3330")
K.define_material("mb_star_crystal", "glass", "e9dfc0", rough=0.05)
K.define_material("mb_ray_belly", "skin", "b9b6ae")
K.define_material("mb_sentinel_stone", "stone", "9a958a")
K.define_material("mb_sentinel_metal", "metal", "b8a77a", rough=0.35, tarnish=0.4)
K.define_material("mb_harpy_skin", "skin", "8a8590")
K.define_material("mb_hair_storm", "fur", "3c3f48")
K.define_material("mb_whale_dark", "skin", "3f4650")
K.define_material("mb_barnacle", "stone", "8a8476")


# =================================================================================================
# THE WOUND
# =================================================================================================
def starburnt_hollowed():
    A = Asm()
    J = human_joints(5.7, sw=1.0, arm_out=26, elbow_bend=22, stoop=0.3, knee_bend=10)
    u = J['u']
    body = A(human_body(J, "mb_burnt_skin", build=0.92, belly=0.85, chest=1.0, arm_th=0.95, leg_th=0.95, lumpy=0.03,
                        seed=6))
    hc = J['head']
    hd = A(head_mesh(hc, 0.95, "mb_burnt_skin", gaunt=1.2, sockets=1.6, brow=1.3), "Head")
    for sx in (-1, 1):
        A(eye(hc + V(sx * 0.17, -0.38, 0.08), 0.055, "glow_whitegold"), "Head")
    # white-gold star burns cracking through charred skin (where the star's light went in)
    A(surface_lines(body, 16, 30, "glow_whitegold", 0.016, seed=2, lift=0.15,
                    filt=lambda co, n: co.z > 2.4))
    A(surface_lines(hd[0], 4, 14, "glow_whitegold", 0.01, seed=4, lift=0.15, filt=lambda co, n: n.y < 0.2), "Head")
    # scorched rags: a torn hood/mantle, ragged trousers, burnt wraps
    A(head_wrap(hc + V(0, 0.03, -0.02), 0.98, "mb_char_cloth", "cloth_grey", layers=3, seed=6), "Head")
    A(robe(J['neck'].z, J['chest'].z - 0.2, 0.34, 0.95, "mb_char_cloth", folds=8, fold_amp=0.07, segs=36, rings=6,
           depth=0.78, hem_jag=0.32, seed=4), "UpperTorso")
    sk = Skel()
    pel = sk.add(J['pelvis'], (0.56, 0.4))
    for s_ in ('L', 'R'):
        hp, kn, an = J['hip' + s_], J['kn' + s_], J['an' + s_]
        sk.path(pel, [hp, lerp(hp, kn, 0.5), kn, lerp(kn, an, 0.45)], [(0.35, 0.37), (0.31, 0.32), (0.23, 0.24), (0.22, 0.24)])
    A(sk.build("cloth_grey", lumpy=0.03, name="trousers"))
    A(belt(J['pelvis'].z + 0.2, 0.5, 0.37, "leather_dark", center=J['pelvis'], buckle="steel_dark", h=0.15), "LowerTorso")
    for k in range(6):                              # hanging rag strips from the belt
        a = math.radians(-160 + 320 * k / 5)
        top = J['pelvis'] + V(math.sin(a) * 0.5, -math.cos(a) * 0.38, 0.2)
        A(cape(top, 0.25, random.Random(k).uniform(0.6, 1.1), "mb_char_cloth", sway=0.1, seed=k, jag=0.15,
               rot=(0, 0, math.degrees(a)), nx=3, ny=6), "LowerTorso")
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        A(wraps(lerp(J['el' + s_], J['wr' + s_], 0.3), J['wr' + s_], 0.15, 0.11, 5, "mb_char_cloth"), nm + "LowerArm")
        A(boot(J['an' + s_], 1.0, "leather_dark", "rubber", top=0.6), nm + "Foot")
    human_hands(A, J, "mb_burnt_skin", curl=60, claws="bone_dark", claw_len=0.05)
    # Crater Reaper: a scythe of a bent signpost with a blade of black crater glass, edge still glowing
    grip = J['wrR'] + J['armdirR'] * 0.18 * u
    sd = nrm(V(-0.1, -0.25, 1.0))
    A(tube([grip - sd * 1.3, grip + sd * 0.8, grip + sd * 2.6 + V(0, -0.15, 0)], 0.055, color="rust", segs=8, smooth=3),
      "RightHand")
    top = grip + sd * 2.6 + V(0, -0.15, 0)
    X, Y, Z = frame(V(0, -1, 0))
    sc = blade([(0, -0.18), (0.8, -0.28), (1.7, -0.2), (2.4, 0.05), (1.7, 0.02), (0.8, 0.0), (0, 0.12)], thickness=0.07,
               spine=lambda x: 0.05 - 0.04 * x, flat=0.4, color="obsidian")
    subdivide(sc, 2)
    bend(sc, "X", "Y", 35)
    basis(sc, top, V(0.3, -1, -0.15).normalized(), V(0, 0, 1), V(1, 0.3, 0).normalized())
    A(sc, "RightHand")
    A(tube([top + V(0.05, -0.3, -0.24), top + V(0.25, -1.15, -0.35), top + V(0.62, -1.95, -0.22)],
           [0.02, 0.025, 0.008], color="glow_whitegold", segs=5, smooth=3), "RightHand")
    A(wraps(grip - sd * 0.3, grip + sd * 0.3, 0.06, 0.06, 4, "mb_char_cloth", thick=0.025), "RightHand")
    rnd = random.Random(5)                          # ash flakes drifting off the shoulders
    for k in range(14):
        p = J['upchest'] + V(rnd.uniform(-1.0, 1.0), rnd.uniform(-0.2, 0.6), rnd.uniform(0.3, 1.2))
        fl = slab([(0, 0), (0.12, 0.03), (0.09, 0.1), (0.02, 0.08)], 0.01, color="ash_dark")
        A(move(fl, rot=(rnd.uniform(0, 90), rnd.uniform(0, 90), rnd.uniform(0, 90)), loc=p), "UpperTorso")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Starburnt_Hollowed", WO, origin="bottom", rig=rig,
                   roblox="R15-style rig. Crater Reaper scythe in right hand. Glow = white-gold star burns + eyes + blade edge. Ash flakes ride UpperTorso.")


def myth_engine_drone():
    A = Asm()
    c = V(0, 0, 2.4)
    hull = lathe([(0.0, -1.05), (0.55, -0.98), (0.95, -0.6), (1.1, -0.1), (1.05, 0.35), (0.8, 0.8), (0.4, 1.0), (0.0, 1.05)],
                 color="mb_engine_plate", segs=24)
    move(hull, rot=(90, 0, 0), scale=(1.0, 1.0, 1.0), loc=c)
    A(hull, "Body")
    # armour bands, panel seams, rivets
    for y in (-0.55, 0.05, 0.6):
        A(orient(torus(1.08 - abs(y) * 0.35, 0.05, seg=28, seg2=5, color="mb_engine_dark"), (0, 1, 0), c + V(0, y, 0)), "Body")
    for k in range(10):
        a = 2 * math.pi * k / 10
        A(rivets([c + V(math.cos(a) * 1.08, 0.05, math.sin(a) * 1.08)], 0.04, "brass", d=(math.cos(a), 0, math.sin(a))), "Body")
    A(box((0.5, 1.2, 0.18), loc=c + V(0, 0.1, 1.02), color="mb_engine_plate2", bevel=0.05), "Body")
    # the eye: a lens in a brass bezel, amber light
    e = c + V(0, -1.0, 0.05)
    A(orient(cyl(0.48, 0.24, segs=24, color="mb_old_brass"), (0, -1, 0), e), "Body")
    A(orient(cyl(0.38, 0.2, segs=24, color="glass_dark"), (0, -1, 0), e + V(0, -0.06, 0)), "Body")
    A(sphere(0.2, loc=e + V(0, -0.1, 0), color="glow_amber", segs=14, rings=8), "Body")
    A(orient(torus(0.45, 0.04, seg=24, seg2=5, color="steel_dark"), (0, -1, 0), e + V(0, -0.13, 0)), "Body")
    for sx in (-1, 1):                              # visor brow plates
        A(box((0.55, 0.12, 0.14), loc=e + V(sx * 0.3, 0.02, 0.48), rot=(0, sx * 15, 0), color="mb_engine_dark", bevel=0.03),
          "Body")
    # ducted fans on pylons
    for sx, nm in ((-1, "FanR"), (1, "FanL")):
        p = c + V(sx * 1.85, 0.15, 0.25)
        A(tube([c + V(sx * 0.9, 0.15, 0.2), p], 0.14, color="mb_engine_dark", segs=10), "Body")
        duct = lathe([(0.62, -0.25), (0.72, -0.22), (0.74, 0.22), (0.62, 0.25), (0.6, 0.0)], color="mb_engine_plate2", segs=28)
        A(move(duct, loc=p), nm)
        A(cyl(0.12, 0.3, loc=p, color="steel_dark", segs=12), nm)
        for k in range(5):
            bl = box((0.55, 0.13, 0.025), color="steel", bevel=0.01)
            move(bl, loc=(0.32, 0, 0), rot=(18, 0, 0))
            A(move(bl, rot=(0, 0, 72 * k), loc=p), nm)
        for k in range(2):
            A(box((1.4, 0.06, 0.05), loc=p + V(0, 0, 0.12 - 0.24 * k), rot=(0, 0, 45 + 90 * k), color="steel_dark"), nm)
        A(gear(0.35, 0.08, 10, loc=c + V(sx * 1.08, 0.5, -0.3), d=(sx, 0, 0), color="mb_old_brass"), "Body")
    # underslung arm: a jointed claw-cannon
    g0 = c + V(0, -0.2, -1.0)
    A(sphere(0.22, loc=g0, color="steel_dark", segs=12, rings=8), "Gun")
    A(piston(g0, g0 + V(0, -0.7, -0.45), 0.08), "Gun")
    A(orient(cyl(0.14, 0.9, segs=14, color="gunmetal"), (0, -1, -0.3), g0 + V(0, -1.0, -0.55)), "Gun")
    A(orient(cyl(0.07, 0.95, segs=10, color="steel_dark"), (0, -1, -0.3), g0 + V(0, -1.1, -0.58)), "Gun")
    A(orient(torus(0.15, 0.04, seg=14, seg2=5, color="mb_old_brass"), (0, -1, -0.3), g0 + V(0, -1.5, -0.7)), "Gun")
    # antenna, exhaust stacks, dangling cables
    A(tube([c + V(0.2, 0.5, 1.0), c + V(0.3, 0.8, 1.9)], 0.025, color="steel", segs=6), "Body")
    A(sphere(0.06, loc=c + V(0.3, 0.8, 1.95), color="glow_amber", segs=8, rings=6), "Body")
    for sx in (-0.35, 0.35):
        A(orient(cyl(0.11, 0.5, segs=12, color="rust_dark"), (0, 1, 0.4), c + V(sx, 1.05, 0.45)), "Body")
    A(cable([c + V(-0.4, 0.4, -0.95), c + V(-0.5, 0.6, -1.6), c + V(-0.3, 0.9, -2.0)], 0.035), "Body")
    A(cable([c + V(0.45, 0.5, -0.9), c + V(0.6, 0.7, -1.4)], 0.03), "Body")
    rig = A.rig([("Body", c + V(0, 0.8, 0), c + V(0, -1.0, 0), None),
                 ("FanL", c + V(1.85, 0.15, -0.3), c + V(1.85, 0.15, 0.7), "Body"),
                 ("FanR", c + V(-1.85, 0.15, -0.3), c + V(-1.85, 0.15, 0.7), "Body"),
                 ("Gun", g0, g0 + V(0, -1.5, -0.7), "Body")])
    K.export_asset(A.parts, "Myth_Engine_Drone", WO, origin="bottom", rig=rig,
                   roblox="Hovering drone (rig: Body, FanL/FanR spin, Gun aims). Glow = amber eye + antenna light.")


def crater_wyrm():
    A = Asm()
    path = [(0.0, 7.4, 0.35), (-0.9, 5.8, 0.6), (-0.6, 4.0, 0.95), (0.6, 2.3, 1.2), (0.7, 0.5, 1.35), (0.0, -1.2, 1.55),
            (0.0, -2.6, 2.4), (0.0, -3.6, 3.4), (0.0, -4.6, 3.8)]
    rads = [0.12, 0.38, 0.62, 0.85, 1.0, 1.05, 0.85, 0.66, 0.6]
    sk = Skel()
    prev = sk.add(path[5], (rads[5], rads[5] * 0.92))
    root = prev
    tail_ids = sk.path(root, [path[i] for i in (4, 3, 2, 1, 0)], [(rads[i], rads[i] * 0.9) for i in (4, 3, 2, 1, 0)], sub=2)
    neck_ids = sk.path(root, [path[6], path[7]], [(rads[6], rads[6] * 0.95), (rads[7], rads[7])], sub=2)
    hd = sk.path(neck_ids[-1], [(0, -4.4, 3.75), (0, -5.1, 3.6), (0, -5.6, 3.45)], [(0.62, 0.5), (0.42, 0.34), (0.26, 0.22)])
    # four short powerful legs
    legs = {}
    for tag, at, y0, yk in (("F", 0, -1.0, -1.3), ("B", 1, 1.7, 1.4)):
        for sx, sd in ((1, "L"), (-1, "R")):
            base = V(path[5]) if tag == "F" else V(path[4])
            ap = root if tag == "F" else tail_ids[1]
            pts = [base + V(sx * 0.75, 0.0, -0.05), V(sx * 1.35, y0, 1.05), V(sx * 1.45, yk, 0.5), V(sx * 1.45, yk - 0.3, 0.12)]
            sk.path(ap, pts, [(0.5, 0.5), (0.34, 0.36), (0.22, 0.22), (0.24, 0.16)], sub=2)
            legs[tag + sd] = pts
    body = A(sk.build("mb_wyrm_scale", lumpy=0.04, seed=3))
    body = limit(body, 9500)
    rnd = random.Random(8)
    # overlapping back scales: fractured plates of starburnt rock along the spine
    sp = [V(p) for p in K.smooth_path(path, 4)]
    for i in range(1, len(sp) - 1):
        p, t = sp[i], nrm(sp[i + 1] - sp[i - 1])
        r = max(0.15, 1.0 - abs(i - 20) * 0.035) * 0.9
        X, Y, Z = frame(-t, (0, 0, 1))
        for sx in ((-1, 1) if i % 2 else (0,)):
            pl = chunk(0.32 * r + 0.1, color=rnd.choice(("mb_slag", "mb_star_rock", "mb_wyrm_scale")), seed=i * 3 + sx,
                       cuts=5, scale=(1.0, 1.3, 0.35))
            basis(pl, p + Z * (r * 0.95 + 0.1) + X * sx * r * 0.45, X, -t, Z)
            A(pl)
        if i % 3 == 0 and i < len(sp) - 4:
            A(spike(p + Z * r * 1.1, nrm(Z + t * -0.8), 0.5 + r * 0.6, 0.12, "bone_dark", segs=7, curve=0.2))
    # head: horns, brow plates, glowing eyes, jaw with teeth, white-gold throat-light
    hp = V(0, -4.95, 3.7)
    for sx in (-1, 1):
        A(spike(V(sx * 0.32, -4.5, 4.05), (sx * 0.5, 1.0, 0.55), 1.6, 0.16, "bone_dark", segs=8, curve=0.25), "Head")
        A(spike(V(sx * 0.4, -4.8, 3.8), (sx * 1.0, 0.8, 0.1), 0.7, 0.09, "bone_dark", segs=7), "Head")
        A(eye(V(sx * 0.3, -5.0, 3.88), 0.08, "glow_whitegold", lid=True, lid_color="mb_slag", d=(sx * 0.6, -1, 0)), "Head")
        A(teeth_row([(sx * (0.28 - 0.06 * t), -5.0 - 0.6 * t, 3.33) for t in (0, 0.25, 0.5, 0.75, 1.0)], (0, -0.2, -1),
                    0.16, 0.04, color="tooth", seed=sx + 3), "Head")
    sk2 = Skel()
    j0 = sk2.add((0, -4.55, 3.4), (0.4, 0.2))
    sk2.path(j0, [(0, -5.1, 3.12), (0, -5.55, 3.0)], [(0.32, 0.14), (0.2, 0.09)])
    A(sk2.build("mb_wyrm_scale", name="jaw"), "Jaw")
    A(teeth_row([(sx * (0.24 - 0.05 * t), -4.95 - 0.55 * t, 3.2) for sx in (-1, 1) for t in (0.1, 0.4, 0.7)], (0, -0.2, 1),
                0.13, 0.035, color="tooth", seed=9), "Jaw")
    A(sphere(0.25, loc=(0, -4.6, 3.38), color="glow_whitegold", segs=12, rings=8), "Head")
    # glowing star cracks between the scales and down the belly
    A(surface_lines(body, 14, 26, "glow_whitegold", 0.035, seed=4, lift=0.15))
    for tag, pts in legs.items():
        sx = 1 if tag[1] == "L" else -1
        paw(A, pts[-1] + V(0, -0.1, -0.08), 0.5, "mb_wyrm_scale", "bone_dark", bone=f"Leg{tag}_Foot", toes=3, claw_len=0.6)
    P = [V(p) for p in path]
    specs = [("Spine", P[4], P[5], None), ("Chest", P[5], P[6], "Spine"), ("Neck", P[6], P[7], "Chest"),
             ("Head", P[7], V(0, -5.6, 3.5), "Neck"), ("Jaw", V(0, -4.55, 3.4), V(0, -5.55, 3.0), "Head"),
             ("Tail1", P[4], P[3], "Spine"), ("Tail2", P[3], P[2], "Tail1"), ("Tail3", P[2], P[1], "Tail2"),
             ("Tail4", P[1], P[0], "Tail3")]
    for tag, pts in legs.items():
        par = "Chest" if tag[0] == "F" else "Spine"
        nm = "Leg" + tag
        specs += [(nm + "_Upper", pts[0], pts[1], par), (nm + "_Lower", pts[1], pts[2], nm + "_Upper"),
                  (nm + "_Foot", pts[2], pts[3], nm + "_Lower")]
    rig = A.rig(specs)
    K.export_asset(A.parts, "Crater_Wyrm", WO, origin="bottom", rig=rig,
                   roblox="Rigged wyrm (spine/neck/tail chain, 4 legs, jaw). Glow = white-gold star cracks, eyes, throat.")


def unwritten_knight():
    A = Asm()
    J = human_joints(7.0, sw=1.12, arm_out=22, elbow_bend=20, stoop=0.05)
    u = J['u']
    body = A(human_body(J, "mb_knight_steel", build=1.18, belly=1.05, chest=1.12, arm_th=1.2, leg_th=1.15, lumpy=0.0,
                        seed=1))
    hc = J['head']
    # great helm with a smooth, blank face plate: no visor, no eyes, nothing written there
    helm = lathe([(0.0, -0.5), (0.36, -0.5), (0.42, -0.35), (0.44, 0.05), (0.42, 0.3), (0.3, 0.48), (0.0, 0.55)],
                 color="mb_knight_steel", segs=28)
    move(helm, scale=(u * 0.95, u * 1.02, u), loc=hc)
    A(helm, "Head")
    face = sphere(0.5, segs=24, rings=16, color="mb_mirror_dull", scale=(0.74, 0.5, 0.92))
    move(face, scale=(u, u, u), loc=hc + V(0, -0.2 * u, 0.0))
    A(face, "Head")
    A(orient(torus(0.44 * u, 0.035 * u, seg=28, seg2=6, color="steel_dark"), (0, 0, 1), hc + V(0, 0, -0.35 * u)), "Head")
    A(box((0.05 * u, 0.4 * u, 0.85 * u), loc=hc + V(0, 0.05 * u, 0.25 * u), color="steel_dark", bevel=0.02 * u), "Head")
    # plate: gorget, layered pauldrons, couters, vambraces, tassets, poleyns, greaves, sabatons
    A(torus(0.36 * u, 0.12 * u, seg=26, seg2=8, color="mb_knight_steel", loc=J['neck'] + V(0, 0, -0.05 * u)), "UpperTorso")
    for s_, sx, nm in (('L', 1, 'Left'), ('R', -1, 'Right')):
        sh = J['sh' + s_]
        for k in range(3):
            pd = sphere(0.5, segs=20, rings=10, color="mb_knight_steel" if k % 2 == 0 else "steel_dark",
                        scale=((0.9 - 0.12 * k) * u, (0.9 - 0.1 * k) * u, (0.5 - 0.05 * k) * u))
            A(move(pd, rot=(0, sx * -30, 0), loc=sh + V(sx * 0.08 * k * u, 0, (0.25 - 0.22 * k) * u)), nm + "UpperArm")
        el, wr = J['el' + s_], J['wr' + s_]
        A(sphere(0.2 * u, loc=el + V(0, 0.08 * u, 0), color="mb_knight_steel", segs=14, rings=8), nm + "LowerArm")
        A(spike(el + V(0, 0.18 * u, 0), (sx * 0.2, 1, -0.2), 0.3 * u, 0.06 * u, "steel_dark"), nm + "LowerArm")
        A(robe(lerp(el, wr, 0.15).z, wr.z - 0.05 * u, 0.2 * u, 0.17 * u, "mb_knight_steel",
               center=(lerp(el, wr, 0.5).x, lerp(el, wr, 0.5).y, 0), folds=0, fold_amp=0, segs=16, rings=2), nm + "LowerArm")
        kn, an = J['kn' + s_], J['an' + s_]
        A(sphere(0.22 * u, loc=kn + V(0, -0.12 * u, 0), color="mb_knight_steel", segs=14, rings=8), nm + "LowerLeg")
        A(spike(kn + V(0, -0.28 * u, 0), (0, -1, 0.2), 0.22 * u, 0.06 * u, "steel_dark"), nm + "LowerLeg")
        A(boot(an, 1.05 * u, "mb_knight_steel", "steel_dark", top=0.65, cuff="steel_dark", toe_cap="mb_knight_steel"),
          nm + "Foot")
    for k in range(5):                              # tassets
        a = math.radians(-60 + 30 * k)
        p = J['pelvis'] + V(math.sin(a) * 0.62 * u, -math.cos(a) * 0.45 * u, 0.05 * u)
        pl = plate((0.36 * u, 0.06 * u, 0.6 * u), (0, 0, 0), color="mb_knight_steel", bevel=0.02 * u)
        A(move(pl, rot=(12, 0, math.degrees(a)), loc=p), "LowerTorso")
    A(belt(J['waist'].z - 0.05 * u, 0.56 * u, 0.42 * u, "leather_dark", center=J['waist'], buckle="steel_dark",
           h=0.15 * u), "LowerTorso")
    # torn black tabard and a cape of blank pages; ink running from every joint
    A(cape(J['upchest'] + V(0, -0.47 * u, 0.0), 0.75 * u, 2.6 * u, "cloth_black", sway=-0.15, seed=3, jag=0.3 * u,
           rot=(0, 0, 180), nx=6, ny=12), "UpperTorso")
    A(cape(J['upchest'] + V(0, 0.48 * u, 0.25 * u), 1.7 * u, 4.2 * u, "cloth_black", sway=0.3, seed=5, jag=0.45 * u,
           nx=10, ny=16), "UpperTorso")
    rnd = random.Random(4)
    for k in range(9):
        p = J['upchest'] + V(rnd.uniform(-0.7, 0.7) * u, 0.55 * u, rnd.uniform(-2.5, 0.0) * u)
        pg = slab([(0, 0), (0.32, 0.02), (0.3, 0.42), (0.01, 0.4)], 0.01, color="mb_inkpaper", scale=(u, u, u))
        A(move(pg, rot=(90 + rnd.uniform(-20, 20), rnd.uniform(-25, 25), rnd.uniform(-15, 15)), loc=p), "UpperTorso")
    drips = [(hc + V(0.2 * u, -0.35 * u, -0.2 * u), 0.9), (hc + V(-0.25 * u, -0.3 * u, -0.25 * u), 0.6)]
    for s_ in ('L', 'R'):
        drips += [(J['el' + s_] + V(0, 0, -0.1 * u), 0.5), (J['kn' + s_] + V(0, -0.15 * u, -0.1 * u), 0.6),
                  (J['sh' + s_] + V(0, -0.3 * u, -0.1 * u), 0.7)]
    for p, L in drips:
        pts = [p, p + V(0, -0.02, -L * 0.5 * u), p + V(0, -0.03, -L * u)]
        A(tube(pts, [0.06 * u, 0.04 * u, 0.055 * u], color="mb_ink_gloss", segs=8, smooth=2))
        A(sphere(0.06 * u, loc=pts[-1] + V(0, 0, -0.03 * u), color="mb_ink_gloss", segs=8, rings=6))
    for co, nm in surf_pts(body, 14, lambda co, n: co.z > 2.5, seed=6, min_dist=0.5):
        A(orient(sphere(0.5, segs=10, rings=6, color="mb_ink_gloss", scale=(0.35 * u, 0.25 * u, 0.04 * u)), nm, co))
    A(surface_lines(body, 5, 20, "glow_ink", 0.018 * u, seed=3, lift=0.2, filt=lambda co, n: n.y < -0.3 and co.z > 3.5),
      "UpperTorso")
    human_hands(A, J, "mb_knight_steel", size=1.1, curl=55, fat=1.15)
    # Inkstained Longsword, held point-down at the side
    grip = J['wrR'] + J['armdirR'] * 0.15 * u
    sd = nrm(V(-0.05, -0.35, -1.0))
    X, Y, Z = frame(sd)
    sw = blade([(0, -0.09), (2.4, -0.085), (2.75, 0.0), (2.4, 0.085), (0, 0.09)], thickness=0.06, spine=0.0, flat=0.45,
               color="mb_knight_steel")
    move(sw, scale=(u, u, u))
    basis(sw, grip + sd * 0.4 * u, sd, X, Z)
    A(sw, "RightHand")
    A(orient(box((0.7 * u, 0.09 * u, 0.09 * u), color="steel_dark", bevel=0.02 * u), sd, grip + sd * 0.35 * u), "RightHand")
    A(orient(cyl(0.055 * u, 0.5 * u, segs=10, color="leather_dark"), sd, grip + sd * 0.05 * u), "RightHand")
    A(sphere(0.09 * u, loc=grip - sd * 0.25 * u, color="steel_dark", segs=10, rings=6), "RightHand")
    for k in range(4):
        A(orient(sphere(0.5, segs=10, rings=6, color="mb_ink_gloss", scale=(0.12 * u, 0.06 * u, 0.02 * u)), Z,
                 grip + sd * (0.8 + 0.4 * k) * u + Z * 0.02 * u), "RightHand")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Unwritten_Knight", WO, origin="bottom", rig=rig,
                   roblox="R15-style rig. The Forgotten: a knight with a blank face plate; ink drips. Glow = faint ink seams.")


def ink_behemoth():
    A = Asm()
    J = human_joints(13.5, sw=1.3, arm_out=20, elbow_bend=24, stoop=1.25, arm_len=1.45, leg_len=0.8, knee_bend=18)
    u = J['u']
    body = A(human_body(J, "mb_ink_gloss", build=1.5, belly=1.35, chest=1.35, arm_th=1.55, leg_th=1.5, neck=1.6,
                        lumpy=0.06, seed=4))
    body = limit(body, 9500)
    hc = J['head'] + V(0, -0.2 * u, -0.45 * u)
    hb = sphere(0.5, segs=20, rings=14, color="mb_ink_gloss", scale=(1.0 * u, 0.95 * u, 0.85 * u))
    A(add_noise(move(hb, loc=hc), 0.04 * u, seed=3), "Head")
    rnd = random.Random(7)
    # too many eyes, scattered and mismatched, all lit violet
    for k in range(9):
        a = rnd.uniform(-1.1, 1.1)
        z = rnd.uniform(-0.15, 0.3)
        p = hc + V(math.sin(a) * 0.48 * u, -math.cos(a) * 0.45 * u, z * u)
        A(eye(p, rnd.uniform(0.04, 0.09) * u, "glow_ink"), "Head")
    # a maw of quill-nib teeth
    for k in range(9):
        a = math.radians(-50 + 100 * k / 8)
        p = hc + V(math.sin(a) * 0.38 * u, -math.cos(a) * 0.42 * u, -0.28 * u)
        A(orient(cone(0.05 * u, 0.22 * u, segs=5, color="mb_old_brass"), (0, -0.3, -1), p), "Head")
    # pages and paper scraps stuck in the ink, quills and broken pens bristling from the back
    for co, nm in surf_pts(body, 26, lambda co, n: co.z > 4, seed=3, min_dist=0.6):
        pg = slab([(0, 0), (0.5, 0.03), (0.48, 0.68), (0.02, 0.64)], 0.012, color="mb_inkpaper", scale=(u * 0.9, u * 0.9, u))
        X, Y, Z = frame(nm.orthogonal(), nm)
        basis(pg, co - nm * 0.1, X, nrm(nm.cross(X)), nm)
        A(move(pg, loc=(0, 0, 0)))
    for co, nm in surf_pts(body, 22, lambda co, n: n.y > 0.3 and co.z > 6, seed=4, min_dist=0.5):
        d = nrm(nm + V(0, 0.5, 0.6))
        A(tube([co - d * 0.2, co + d * rnd.uniform(1.2, 2.2)], [0.06, 0.03], color=rnd.choice(("feather_white", "bone_dark",
                                                                                                 "mb_old_brass")),
               segs=6))
    # ink tendrils dripping off the arms and belly
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        for k in range(4):
            p = lerp(J['el' + s_], J['wr' + s_], 0.2 + 0.2 * k) + V(0, 0.2, -0.4)
            L = rnd.uniform(0.8, 1.8)
            A(tube([p, p + V(0, 0.05, -L * 0.5), p + V(0, 0.1, -L)], [0.18, 0.1, 0.14], color="mb_ink_gloss", segs=8,
                   smooth=2), nm + "LowerArm")
        A(hand(J['wr' + s_], J['armdir' + s_], V(1 if s_ == 'L' else -1, 0, 0.3), 1.45 * u, "mb_ink_gloss",
               side=1 if s_ == 'L' else -1, curl=70, fat=1.5, claws="obsidian", claw_len=0.12), nm + "Hand")
        A(bare_foot(J['an' + s_], 1.6 * u, "mb_ink_gloss", toes=3, claws="obsidian"), nm + "Foot")
    for k in range(6):
        p = J['waist'] + V(rnd.uniform(-1.5, 1.5), rnd.uniform(-1.0, -0.4), rnd.uniform(-0.8, 0.0))
        L = rnd.uniform(1.0, 2.2)
        A(tube([p, p + V(0, -0.1, -L * 0.6), p + V(0, -0.15, -L)], [0.22, 0.12, 0.16], color="mb_ink_gloss", segs=8,
               smooth=2), "LowerTorso")
    # the Crater Heartstone it swallowed, burning in its chest
    hs = J['chest'] + V(0, -1.35 * u * 0.55, -0.1 * u)
    A(sphere(0.55, loc=hs, color="glow_ember", segs=14, rings=8), "UpperTorso")
    for k in range(6):
        a = 2 * math.pi * k / 6
        A(shard(hs + V(math.cos(a) * 0.5, 0.15, math.sin(a) * 0.5), V(math.cos(a), -0.6, math.sin(a)), 0.7, 0.13, "mb_slag",
                segs=5), "UpperTorso")
    A(surface_lines(body, 7, 24, "glow_ink", 0.05, seed=2, lift=0.1, filt=lambda co, n: co.z > 5))
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Ink_Behemoth", WO, origin="bottom", rig=rig,
                   roblox="R15-style rig, knuckle-walker. Living ink with stuck pages. Glow = eyes/ink veins (violet) + Crater Heartstone (ember).")


def crater_heart():
    A = Asm()
    rnd = random.Random(12)
    # the nest: a ring of fused crater rock and slag the heart is wedged in
    for k in range(13):
        a = 2 * math.pi * k / 13 + rnd.uniform(-0.1, 0.1)
        r = rnd.uniform(8.5, 10.5)
        sz = rnd.uniform(2.6, 4.2)
        A(chunk(sz, (math.cos(a) * r, math.sin(a) * r, sz * 0.45), color=rnd.choice(("mb_slag", "mb_heart_rock", "mb_star_rock")),
                seed=k, cuts=7, scale=(1.3, 1.0, 0.9)), "Base")
    A(chunk(7.5, (0, 0, 1.2), color="mb_slag", seed=40, cuts=9, scale=(1.4, 1.4, 0.45)), "Base")
    # ribs of black star-glass arching over the heart like a cage
    for k in range(7):
        a = 2 * math.pi * k / 7 + 0.3
        d = V(math.cos(a), math.sin(a), 0)
        pts = [d * 9.0 + V(0, 0, 1.5), d * 9.8 + V(0, 0, 8.0), d * 7.4 + V(0, 0, 15.5), d * 3.8 + V(0, 0, 21.0)]
        A(tube(pts, [1.0, 0.85, 0.55, 0.12], color="obsidian", segs=10, smooth=3), "Base")
    # the heart: a star-stone organ, two great lobes and a pointed apex, arteries of crystal
    c = V(0, 0, 13.5)
    sk = Skel()
    r0 = sk.add(c, (5.6, 5.0))
    sk.path(r0, [c + V(0.8, -0.6, -4.5), c + V(1.5, -1.0, -7.8)], [(4.4, 4.0), (1.4, 1.3)])
    sk.path(r0, [c + V(-3.0, 0.4, 3.6)], [(3.6, 3.4)])
    sk.path(r0, [c + V(3.0, 0.8, 3.2)], [(3.3, 3.2)])
    heart = A(sk.build("mb_heart_rock", lumpy=0.4, seed=5), "Core")
    heart = limit(heart, 6000)
    for k, (p0, d, L, r) in enumerate((((-1.5, 0.5, 18.0), (-0.3, 0.2, 1.0), 9.5, 1.8), ((1.6, 1.4, 17.6), (0.4, 0.5, 1.0), 8.5, 1.5),
                                       ((0.0, 2.8, 16.0), (0.0, 1.0, 0.6), 7.0, 1.3), ((-3.5, -1.2, 15.5), (-1, -0.6, 0.4), 7.5, 1.1))):
        d = nrm(d)
        p0 = V(p0)
        pts = [p0, p0 + d * L * 0.5, p0 + d * L * 0.8 + V(0, 0, -L * 0.25), p0 + d * L + V(0, 0, -L * 0.55)]
        A(tube(pts, [r, r * 0.9, r * 0.75, r * 0.5], color="mb_star_crystal", segs=12, smooth=3), f"Artery{k + 1}")
        A(sphere(r * 0.55, loc=pts[-1], color="glow_whitegold", segs=12, rings=8), f"Artery{k + 1}")
        for j in range(3):
            A(ring_band(lerp(pts[0], pts[1], 0.3 + 0.3 * j), pts[1], r * 1.02, "mb_whitegold", thick=0.18), f"Artery{k + 1}")
    # crystal plates fused to the surface, and white-gold light pouring from the cracks between them
    for co, nm in surf_pts(heart, 26, None, seed=2, min_dist=2.0):
        A(orient(chunk(rnd.uniform(0.9, 1.7), color=rnd.choice(("mb_star_crystal", "mb_whitegold", "mb_slag")),
                       seed=rnd.randint(0, 99), cuts=5, scale=(1.3, 1.3, 0.4)), nm, co), "Core")
    A(surface_lines(heart, 22, 30, "glow_whitegold", 0.22, seed=3, lift=0.2, stride=2), "Core")
    A(sphere(2.2, loc=c + V(0, -4.6, 0.6), color="glow_star", segs=18, rings=12), "Core")    # the exposed core
    for k in range(9):
        a = 2 * math.pi * k / 9
        A(shard(c + V(math.cos(a) * 2.6, -4.2, 0.6 + math.sin(a) * 2.6), V(math.cos(a), -0.6, math.sin(a)), 2.4, 0.4,
                "mb_star_crystal", segs=6), "Core")
    # roots of molten starlight running from the heart into the ground
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.2
        d = V(math.cos(a), math.sin(a), 0)
        pts = [c + d * 3.0 + V(0, 0, -5.0), d * 6.0 + V(0, 0, 3.0), d * 9.5 + V(0, 0, 0.8), d * 13.0 + V(0, 0, 0.3)]
        A(tube(pts, [0.9, 0.7, 0.5, 0.2], color="mb_slag", segs=8, smooth=3), "Base")
        A(tube([p + V(0, 0, 0.25) for p in pts], [0.25, 0.22, 0.16, 0.05], color="glow_whitegold", segs=6, smooth=3), "Base")
    # orbiting shards held by the heartbeat
    for k in range(10):
        a = 2 * math.pi * k / 10
        p = c + V(math.cos(a) * 12.0, math.sin(a) * 12.0, rnd.uniform(-3, 6))
        A(chunk(rnd.uniform(0.6, 1.2), p, color=rnd.choice(("mb_star_crystal", "mb_slag")), seed=k + 50, cuts=6,
                scale=(0.7, 0.7, 1.4)), "Orbit")
    specs = [("Base", V(0, 0, 0), V(0, 0, 4), None), ("Core", c + V(0, 0, -6), c + V(0, 0, 5), "Base"),
             ("Orbit", c, c + V(0, 0, 3), "Base")]
    for k in range(4):
        specs.append((f"Artery{k + 1}", c + V(0, 0, 3), c + V(0, 0, 9), "Core"))
    rig = A.rig(specs)
    K.export_asset(A.parts, "The_Crater_Heart", WO, origin="bottom", rig=rig,
                   roblox="Region boss, anchored. Bones: Base, Core (scale-pulse it to beat), Artery1-4, Orbit (spin). Glow = white-gold star light.")


# =================================================================================================
# THE SKYFALL ISLES
# =================================================================================================
def sky_ray():
    A = Asm()
    z0 = 2.4
    sk = Skel()
    c = sk.add((0, 0.2, z0), (1.6, 0.55))                         # body disc (along Y: rx width, ry thickness)
    front = sk.path(c, [(0, -1.6, z0 + 0.05)], [(1.2, 0.42)])[0]
    sk.path(c, [(0, 2.0, z0), (0, 3.0, z0 + 0.05)], [(0.9, 0.38), (0.4, 0.22)])
    for sx in (-1, 1):                                            # wings along X: rx = chord (Y), ry = thickness
        sk.path(c, [(sx * 2.0, 0.15, z0 + 0.25), (sx * 3.8, 0.55, z0 + 0.55), (sx * 5.4, 1.25, z0 + 0.45),
                    (sx * 6.3, 2.0, z0 + 0.15)], [(1.7, 0.32), (1.25, 0.18), (0.65, 0.09), (0.18, 0.04)], sub=2)
        sk.path(front, [(sx * 0.75, -2.3, z0 - 0.05), (sx * 0.8, -2.9, z0 - 0.35)], [(0.28, 0.13), (0.12, 0.08)])
    body = A(sk.build("mb_ray_skin", lumpy=0.02, seed=1))
    tail = A(tube([V(0, 2.9, z0), V(0, 4.5, z0 + 0.1), V(0.3, 6.5, z0 - 0.3), V(0.1, 8.5, z0 - 0.9)],
                  [0.22, 0.12, 0.06, 0.01], color="mb_ray_skin", segs=8, smooth=3), "Tail1")
    # pale underside (separate belly shell just under the body), gill slits
    bel = sphere(1.0, segs=24, rings=10, color="mb_ray_belly", scale=(1.8, 2.3, 0.35))
    A(move(bel, loc=(0, 0.1, z0 - 0.28)))
    for sx in (-1, 1):
        for k in range(5):
            A(box((0.04, 0.42, 0.04), loc=(sx * (0.7 + 0.12 * k), -0.6 + 0.08 * k, z0 - 0.52), rot=(0, 0, sx * 12),
                  color="mb_whale_dark"))
        A(eye((sx * 1.0, -1.7, z0 + 0.12), 0.09, "glow_stardust"), "Body")
    # starlight spots along the back and wing edges (it feeds near falling stars)
    for co, nm in surf_pts(body, 34, lambda co, n: n.z > 0.6, seed=4, min_dist=0.5):
        A(orient(cyl(rnd_r := 0.06 + 0.04 * ((co.x * 7) % 1), 0.02, segs=8, color="glow_stardust"), nm, co + nm * 0.0))
    # trailing membrane edge: tattered fringe along the back edge of the wings
    for sx in (-1, 1):
        for k in range(8):
            t = k / 7
            p = V(sx * (1.0 + 5.0 * t), 1.15 + 1.1 * t * t, z0 + 0.2 + 0.3 * math.sin(t * 3))
            fr = slab([(0, 0), (0.3, 0.0), (0.15, 0.45)], 0.03, color="mb_ray_skin")
            A(move(fr, rot=(90, 0, 0), loc=p), "WingL1" if sx > 0 and t < 0.5 else ("WingL2" if sx > 0 else
                                                                                    ("WingR1" if t < 0.5 else "WingR2")))
    specs = [("Body", V(0, 1.5, z0), V(0, -1.6, z0), None), ("Tail1", V(0, 2.8, z0), V(0, 5.5, z0), "Body"),
             ("Tail2", V(0, 5.5, z0), V(0.1, 8.5, z0 - 0.9), "Tail1")]
    for sx, nm in ((1, "WingL"), (-1, "WingR")):
        specs += [(nm + "1", V(sx * 1.2, 0.15, z0), V(sx * 3.8, 0.55, z0 + 0.55), "Body"),
                  (nm + "2", V(sx * 3.8, 0.55, z0 + 0.55), V(sx * 6.3, 2.0, z0 + 0.15), nm + "1")]
    rig = A.rig(specs)
    K.export_asset(A.parts, "Sky_Ray", SI, origin="bottom", rig=rig,
                   roblox="Flying ray (glides). Bones: Body, WingL1/2, WingR1/2 (flap), Tail1/2. Glow = star spots + eyes.")


def gravity_wisp():
    A = Asm()
    c = V(0, 0, 2.6)
    A(sphere(0.55, loc=c, color="glow_stardust", segs=20, rings=12), "Core")
    A(sphere(0.3, loc=c, color="glow_star", segs=12, rings=8), "Core")
    rnd = random.Random(3)
    # a broken shell of star-glass petals around the light
    for k in range(9):
        a = 2 * math.pi * k / 9
        e = rnd.uniform(-0.6, 0.6)
        d = V(math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))
        pl = chunk(0.34, color=rnd.choice(("mb_star_crystal", "crystal")), seed=k, cuts=5, scale=(1.0, 1.4, 0.3))
        A(orient(pl, d, c + d * 0.85), "Core")
    # three tilted orbits of captured debris: rock, rebar, a bolt, a bottle cap of an old world
    for ring, (R, tilt, n) in enumerate(((1.45, (20, 0, 0), 7), (1.85, (-35, 30, 0), 8), (2.2, (70, -20, 0), 6))):
        nm = f"Orbit{ring + 1}"
        t = torus(R, 0.018, seg=48, seg2=4, color="glow_stardust")
        A(move(t, rot=tilt, loc=c), nm)
        for k in range(n):
            a = 2 * math.pi * k / n + ring
            p = V(math.cos(a) * R, math.sin(a) * R, 0)
            kind = (k + ring) % 4
            if kind == 0:
                o = chunk(rnd.uniform(0.16, 0.3), color=rnd.choice(("mb_driftstone", "concrete", "stone_dark")), seed=k * 7 + ring,
                          cuts=5)
            elif kind == 1:
                o = tube([V(-0.3, 0, 0), V(0, 0.05, 0.1), V(0.35, 0, 0)], 0.03, color="rust", segs=6, smooth=2)
            elif kind == 2:
                o = cyl(0.08, 0.3, color="steel_dark", segs=6, rot=(0, 90, 0))
            else:
                o = chunk(0.14, color="mb_star_crystal", seed=k + 30, cuts=4, scale=(0.6, 0.6, 1.5))
            move(o, rot=(rnd.uniform(0, 90), rnd.uniform(0, 90), 0))
            move(o, loc=p)
            A(move(o, rot=tilt, loc=c), nm)
    # a few motes of stardust trailing below
    for k in range(6):
        p = c + V(rnd.uniform(-0.4, 0.4), rnd.uniform(-0.2, 0.6), -0.9 - k * 0.3)
        A(sphere(0.06 + 0.02 * (5 - k) / 5, loc=p, color="glow_stardust", segs=8, rings=6), "Core")
    rig = A.rig([("Core", c - V(0, 0, 0.6), c + V(0, 0, 0.6), None)] +
                [(f"Orbit{i + 1}", c, c + V(0, 0, 1.0), "Core") for i in range(3)])
    K.export_asset(A.parts, "Gravity_Wisp", SI, origin="bottom", rig=rig,
                   roblox="Floating wisp. Spin bones Orbit1-3 around Core. Glow = core + orbit rings (stardust/star).")


def storm_harpy():
    A = Asm()
    J = human_joints(7.0, sw=0.95, arm_out=55, elbow_bend=10, stoop=0.25, arm_len=1.05, digi=True, leg_len=1.0)
    u = J['u']
    body = A(human_body(J, "mb_harpy_skin", build=0.82, belly=0.8, chest=0.95, arm_th=0.85, leg_th=0.95, neck=0.85,
                        lumpy=0.015, seed=2))
    hc = J['head']
    A(head_mesh(hc, 0.92 * u, "mb_harpy_skin", gaunt=0.7, sockets=1.2, nose=0.8), "Head")
    for sx in (-1, 1):
        A(eye(hc + V(sx * 0.16 * u, -0.36 * u, 0.07 * u), 0.045 * u, "glow_silverblue"), "Head")
    # wild storm-blown hair: long strands streaming back and up
    rnd = random.Random(6)
    for k in range(26):
        a = rnd.uniform(-1.6, 1.6)
        p0 = hc + V(math.sin(a) * 0.42 * u, math.cos(a) * 0.3 * u + 0.05 * u, rnd.uniform(0.1, 0.4) * u)
        d = nrm(V(math.sin(a) * 0.6, 1.0, rnd.uniform(-0.2, 0.7)))
        L = rnd.uniform(1.0, 2.0) * u
        pts = [p0, p0 + d * L * 0.4 + V(0, 0, 0.15 * u), p0 + d * L + V(rnd.uniform(-0.2, 0.2) * u, 0, rnd.uniform(-0.3, 0.3) * u)]
        A(tube(pts, [0.06 * u, 0.05 * u, 0.01 * u], color="mb_hair_storm", segs=5, flat=0.5, smooth=2), "Head")
    A(sphere(0.47 * u, loc=hc + V(0, 0.06 * u, 0.12 * u), color="mb_hair_storm", segs=18, rings=10, scale=(1, 1.05, 0.95)), "Head")
    # feathered mantle and body plumage; feather "skirt" over the thighs
    A(tufts(body, 120, "mb_harpy_feather", 0.45 * u * 0.6, 0.12 * u * 0.6,
            lambda co, n: J['chest'].z - 0.6 * u < co.z < J['neck'].z + 0.1 and abs(co.x) < 1.0 * u, seed=3, droop=0.8,
            lift=0.2), "UpperTorso")
    A(tufts(body, 90, "mb_harpy_feather_lt", 0.5 * u * 0.6, 0.13 * u * 0.6,
            lambda co, n: J['kn' + 'L'].z < co.z < J['pelvis'].z + 0.4 * u, seed=4, droop=1.2, lift=0.2))
    # wings grow from the arms; clawed hands at the wrist joint
    wj = {}
    for side, s_, nm in ((1, 'L', 'Left'), (-1, 'R', 'Right')):
        sh, el, wr = J['sh' + s_], J['el' + s_], J['wr' + s_]
        feathers = []
        arm_pts = K.smooth_path([sh, el, wr, wr + J['armdir' + s_] * 1.6 * u], 5)
        arm_pts = [V(p) for p in arm_pts]
        m = len(arm_pts)
        for k in range(15):
            t = k / 14
            i = min(m - 2, int(t * (m - 1)))
            p = arm_pts[i]
            tan = nrm(arm_pts[i + 1] - arm_pts[i])
            fd = nrm(V(side * 0.4 * t, 0.9, -0.55 + 0.3 * t))
            Z = nrm(tan.cross(fd))
            fd = nrm(fd - Z * fd.dot(Z))
            Y = Z.cross(fd).normalized()
            L = (1.2 + 1.6 * t) * u
            for li, (sc, col) in enumerate(((1.0, "mb_harpy_feather"), (0.6, "mb_harpy_feather_lt"))):
                f = blade([(0, -0.12 * u), (L * sc * 0.7, -0.14 * u), (L * sc, 0), (L * sc * 0.6, 0.13 * u), (0, 0.1 * u)],
                          thickness=0.02 * u, flat=0.5, color=col)
                basis(f, p + Z * 0.04 * u * li, fd, Y, Z)
                feathers.append(f)
        A(feathers[:12], nm + "UpperArm")
        A(feathers[12:22], nm + "LowerArm")
        A(feathers[22:], nm + "Hand")
        A(hand(wr, J['armdir' + s_], V(side, 0, 0.3), 1.0 * u, "mb_harpy_skin", side=side, curl=55, claws="horn",
               claw_len=0.18, fingers=3, finger_len=1.4, fat=0.8), nm + "Hand")
        an, toe = J['an' + s_], J['toe' + s_]
        A(wraps(J['hock' + s_], an, 0.11 * u, 0.09 * u, 6, "horn", thick=0.03 * u, tilt=0), nm + "LowerLeg")
        for k, (dx, dy) in enumerate(((-0.2, -1), (0, -1), (0.2, -1), (0, 0.8))):
            d = nrm(V(dx, dy, -0.05))
            p1 = an + d * 0.45 * u + V(0, 0, -0.06 * u)
            A(tube([an, p1], [0.07 * u, 0.05 * u], color="horn", segs=7), nm + "Foot")
            A(claw(p1, d, 0.26 * u, 0.045 * u, color="obsidian"), nm + "Foot")
    # charged brass torc; storm light crackles along the leading edge of each wing
    A(torus(0.32 * u, 0.04 * u, seg=20, seg2=6, color="mb_old_brass", loc=J['neck'] + V(0, 0, 0.02 * u)), "UpperTorso")
    for side, s_, nm in ((1, 'L', 'Left'), (-1, 'R', 'Right')):
        sh, el, wr = J['sh' + s_], J['el' + s_], J['wr' + s_]
        pts = [lerp(sh, el, 0.3), lerp(sh, el, 0.65), el, lerp(el, wr, 0.5), wr]
        pts = [p + V(0, -0.12 * u, 0.1 * u * ((-1) ** i)) for i, p in enumerate(pts)]
        A(tube(pts, 0.02 * u, color="glow_silverblue", segs=4), nm + "UpperArm")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Storm_Harpy", SI, origin="bottom", rig=rig,
                   roblox="R15-style rig; wings are the arms (feathers on Upper/LowerArm/Hand), digitigrade legs. Glow = eyes + storm arcs.")


def _floating_rig_joints(H, sw=1.0):
    J = human_joints(H, sw=sw, arm_out=24, elbow_bend=22)
    return J


def skyfall_sentinel():
    A = Asm()
    J = human_joints(12.0, sw=1.2, arm_out=22, elbow_bend=25, stoop=0.05)
    u = J['u']
    # no body: armour plates and stone held in formation by star-gravity, joints are light
    def piece(a, b, r, bone, col="mb_sentinel_stone", trim="mb_sentinel_metal", gap=0.18):
        a, b = V(a), V(b)
        d = b - a
        L = d.length
        m = lerp(a, b, 0.5)
        sh = lathe([(r * 0.7, -L / 2 + gap * u), (r, -L / 2 + gap * u + 0.15 * u), (r * 1.05, 0), (r * 0.92, L / 2 - gap * u - 0.1 * u),
                    (r * 0.75, L / 2 - gap * u)], color=col, segs=12)
        A(orient(sh, d, m), bone)
        A(ring_band(lerp(a, b, 0.25), b, r * 1.04, trim, thick=0.05 * u), bone)
        A(ring_band(lerp(a, b, 0.75), b, r * 0.97, trim, thick=0.05 * u), bone)
        A(sphere(r * 0.45, loc=a, color="glow_whitegold", segs=10, rings=6), bone)
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        piece(J['sh' + s_], J['el' + s_], 0.27 * u, nm + "UpperArm")
        piece(J['el' + s_], J['wr' + s_], 0.24 * u, nm + "LowerArm")
        piece(J['hip' + s_], J['kn' + s_], 0.32 * u, nm + "UpperLeg")
        piece(J['kn' + s_], J['an' + s_], 0.27 * u, nm + "LowerLeg")
        sx = 1 if s_ == 'L' else -1
        pd = sphere(0.5, segs=20, rings=10, color="mb_sentinel_metal", scale=(1.05 * u, 0.95 * u, 0.55 * u))
        A(move(pd, rot=(0, sx * -25, 0), loc=J['sh' + s_] + V(sx * 0.1 * u, 0, 0.32 * u)), nm + "UpperArm")
        A(spike(J['sh' + s_] + V(sx * 0.3 * u, 0, 0.5 * u), (sx * 0.4, 0.2, 1), 0.7 * u, 0.08 * u, "mb_sentinel_metal"),
          nm + "UpperArm")
        g = box((0.42 * u, 0.5 * u, 0.42 * u), color="mb_sentinel_stone", bevel=0.06 * u)
        A(orient(g, J['armdir' + s_], J['wr' + s_] + J['armdir' + s_] * 0.35 * u), nm + "Hand")
        for k in range(3):
            A(orient(box((0.1 * u, 0.12 * u, 0.32 * u), color="mb_sentinel_metal", bevel=0.02 * u), J['armdir' + s_],
                     J['wr' + s_] + J['armdir' + s_] * 0.72 * u + V(sx * (k - 1) * 0.13 * u, -0.08 * u, 0)), nm + "Hand")
        ft = box((0.55 * u, 0.95 * u, 0.32 * u), color="mb_sentinel_stone", bevel=0.06 * u, taper=(0.85, 0.8))
        A(move(ft, loc=J['an' + s_] + V(0, -0.2 * u, -0.12 * u)), nm + "Foot")
        A(sphere(0.12 * u, loc=J['an' + s_] + V(0, 0, 0.12 * u), color="glow_whitegold", segs=10, rings=6), nm + "Foot")
    # torso: breastplate and back plate around a star core, a floating pelvis girdle
    up = J['chest']
    bp = lathe([(0.0, -0.75), (0.55, -0.72), (0.72, -0.3), (0.78, 0.2), (0.7, 0.55), (0.35, 0.7), (0.0, 0.72)],
               color="mb_sentinel_stone", segs=20)
    move(bp, scale=(u * 1.05, u * 0.62, u), loc=up + V(0, 0, 0.1 * u))
    A(bp, "UpperTorso")
    for k in range(4):
        A(box((1.3 * u - 0.15 * k * u, 0.1 * u, 0.08 * u), loc=up + V(0, -0.5 * u, -0.35 * u + 0.25 * k * u),
              color="mb_sentinel_metal", bevel=0.02 * u), "UpperTorso")
    core = up + V(0, -0.5 * u, 0.15 * u)
    A(sphere(0.2 * u, loc=core + V(0, -0.08 * u, 0), color="glow_star", segs=14, rings=8), "UpperTorso")
    A(orient(torus(0.24 * u, 0.05 * u, seg=20, seg2=6, color="mb_sentinel_metal"), (0, -1, 0), core), "UpperTorso")
    gird = lathe([(0.55, -0.25), (0.62, 0.0), (0.58, 0.22), (0.45, 0.3)], color="mb_sentinel_stone", segs=20)
    A(move(gird, scale=(u, u * 0.75, u), loc=J['pelvis']), "LowerTorso")
    A(sphere(0.25 * u, loc=J['waist'], color="glow_whitegold", segs=12, rings=8), "LowerTorso")
    for k in range(5):
        a = math.radians(-70 + 35 * k)
        p = J['pelvis'] + V(math.sin(a) * 0.62 * u, -math.cos(a) * 0.46 * u, -0.3 * u)
        A(move(plate((0.32 * u, 0.06 * u, 0.7 * u), (0, 0, 0), color="mb_sentinel_metal", bevel=0.02 * u),
               rot=(10, 0, math.degrees(a)), loc=p), "LowerTorso")
    # helm: tall crested stone helm, one star-eye
    hc = J['head']
    helm = lathe([(0.0, -0.45), (0.33, -0.44), (0.4, -0.2), (0.42, 0.15), (0.35, 0.4), (0.15, 0.55), (0.0, 0.58)],
                 color="mb_sentinel_stone", segs=24)
    A(move(helm, scale=(u * 0.95, u, u), loc=hc), "Head")
    A(slab([(0, 0.0), (0.12, 0.0), (0.9, 0.55), (0.2, 0.55)], 0.06 * u, color="mb_sentinel_metal", scale=(u, u, u),
           rot=(90, 0, 90), loc=hc + V(0, -0.1 * u, 0.4 * u)), "Head")
    A(box((0.5 * u, 0.1 * u, 0.06 * u), loc=hc + V(0, -0.41 * u, 0.04 * u), color="void"), "Head")
    A(sphere(0.07 * u, loc=hc + V(0, -0.43 * u, 0.05 * u), color="glow_whitegold", segs=10, rings=6), "Head")
    # Skyfall Halberd in the right hand
    grip = J['wrR'] + J['armdirR'] * 0.35 * u
    hd = nrm(V(-0.1, -0.2, 1.0))
    A(tube([grip - hd * 2.0 * u, grip + hd * 3.2 * u], 0.07 * u, color="mb_sentinel_metal", segs=10), "RightHand")
    tip = grip + hd * 3.2 * u
    X, Y, Z = frame(hd, (0, -1, 0))
    ax = blade([(0, -0.1), (0.15, -0.65), (0.55, -0.75), (0.7, -0.35), (0.6, 0.0), (0, 0.05)], thickness=0.06,
               spine=0.05, flat=0.4, color="mb_sentinel_metal")
    move(ax, scale=(u, u, u))
    basis(ax, tip - hd * 0.5 * u, hd, -Z, X)
    A(ax, "RightHand")
    A(shard(tip, hd, 0.9 * u, 0.08 * u, "mb_star_crystal", segs=4, tip=0.5), "RightHand")
    A(sphere(0.1 * u, loc=tip - hd * 0.55 * u, color="glow_whitegold", segs=10, rings=6), "RightHand")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Skyfall_Sentinel", SI, origin="bottom", rig=rig,
                   roblox="R15-style rig; floating segmented armour (all parts rigid per bone). Glow = white-gold joints, star core and eye.")


def driftstone_colossus():
    A = Asm()
    rnd = random.Random(44)
    J = {'pelvis': V(0, 0.3, 5.0), 'waist': V(0, 0.2, 6.2), 'neck': V(0, -0.4, 10.2), 'headtop': V(0, -0.9, 12.2)}
    for s, sx in (('L', 1), ('R', -1)):
        J['sh' + s] = V(sx * 3.4, 0.0, 9.3)
        J['el' + s] = V(sx * 4.4, -0.3, 6.6)
        J['wr' + s] = V(sx * 4.8, -0.9, 3.9)
        J['tip' + s] = V(sx * 4.9, -1.2, 1.8)
        J['hip' + s] = V(sx * 1.5, 0.3, 4.7)
        J['kn' + s] = V(sx * 1.7, -0.1, 2.7)
        J['an' + s] = V(sx * 1.7, 0.2, 1.0)
        J['toe' + s] = V(sx * 1.7, -1.0, 0.3)

    def st(r, loc, sc=(1, 1, 1), bone=None, color="mb_driftstone", seed=0, cuts=8):
        return A(chunk(r, loc, color=color, seed=seed, cuts=cuts, scale=sc, jitter=0.12), bone)

    def glow_gap(a, b, bone, r=0.18):
        A(tube([V(a), V(b)], r, color="glow_stardust", segs=8), bone)
    torso = st(2.6, (0, 0.2, 8.3), (1.3, 0.9, 1.0), "UpperTorso", seed=1, cuts=10)
    st(1.7, (0, 0.3, 5.5), (1.15, 0.85, 0.6), "LowerTorso", seed=2, color="stone_dark")
    st(0.95, (0, -0.5, 11.0), (1.0, 0.95, 0.9), "Head", seed=3)
    for sx in (-1, 1):
        A(eye((sx * 0.38, -1.38, 11.05), 0.12, "glow_stardust"), "Head")
    glow_gap((0, 0.25, 6.0), (0, 0.2, 6.6), "LowerTorso", 0.35)
    glow_gap((0, -0.3, 10.1), (0, -0.3, 10.5), "Head", 0.25)
    # an island's worth of topsoil on its shoulders: turf, a fallen lamppost, rebar
    A(move(rock(2.0, seed=9, color="dirt", subdiv=3, jitter=0.12, flat_bottom=True), scale=(1.6, 1.1, 0.4),
           loc=(0, 0.4, 10.2)), "UpperTorso")
    A(tufts(A.parts[-1], 70, "grass", 0.5, 0.1, lambda co, n: n.z > 0.5, seed=3, droop=0.0, lift=1.2), "UpperTorso")
    A(tube([V(1.6, 0.9, 10.4), V(2.0, 1.4, 13.5), V(1.4, 1.4, 14.2)], 0.12, color="steel_dark", segs=8, smooth=2), "UpperTorso")
    A(lathe([(0.0, 0.0), (0.35, 0.0), (0.3, -0.35), (0.0, -0.4)], loc=(1.3, 1.4, 14.2), color="glass_dark", segs=12), "UpperTorso")
    for k in range(5):
        p = V(rnd.uniform(-2.5, 2.5), rnd.uniform(0.2, 1.4), 10.3)
        A(tube([p, p + V(rnd.uniform(-0.6, 0.6), rnd.uniform(-0.3, 0.6), rnd.uniform(1.0, 2.2))], 0.06, color="rust", segs=6),
          "UpperTorso")
    for s, sx, nm in (('L', 1, 'Left'), ('R', -1, 'Right')):
        st(1.4, J['sh' + s] + V(0, 0.1, 0.1), (1.0, 0.9, 0.85), nm + "UpperArm", seed=10 + sx)
        st(1.05, lerp(J['sh' + s], J['el' + s], 0.55), (0.85, 0.8, 1.2), nm + "UpperArm", seed=12 + sx, color="stone_dark")
        st(1.15, lerp(J['el' + s], J['wr' + s], 0.5), (0.9, 0.85, 1.2), nm + "LowerArm", seed=14 + sx)
        # Giant's Grip: a huge hand of separate stone fingers around a stardust palm
        hcn = J['wr' + s] + V(0, -0.2, -0.9)
        st(1.0, hcn, (1.1, 0.9, 0.8), nm + "Hand", seed=16 + sx, color="stone_dark")
        for k in range(4):
            uu = (k - 1.5) / 1.5
            base = hcn + V(uu * 0.75, -0.75, -0.4)
            st(0.42, base, (0.8, 0.9, 1.3), nm + "Hand", seed=60 + k + sx * 10)
            st(0.36, base + V(0, -0.2, -0.8), (0.8, 0.9, 1.1), nm + "Hand", seed=70 + k + sx * 10, color="stone_dark")
        st(0.5, hcn + V(-sx * 1.1, -0.5, -0.1), (0.9, 0.9, 1.2), nm + "Hand", seed=80 + sx)
        st(1.0, lerp(J['hip' + s], J['kn' + s], 0.5), (1.0, 1.0, 1.2), nm + "UpperLeg", seed=20 + sx, color="stone_dark")
        st(1.05, lerp(J['kn' + s], J['an' + s], 0.5), (1.0, 1.0, 1.05), nm + "LowerLeg", seed=22 + sx)
        st(1.0, J['an' + s] + V(0, -0.35, -0.45), (1.0, 1.35, 0.5), nm + "Foot", seed=24 + sx, color="stone_dark")
        for a, b, bn in ((J['sh' + s], lerp(J['sh' + s], J['el' + s], 0.3), nm + "UpperArm"),
                         (J['el' + s] + V(0, 0, 0.5), J['el' + s] - V(0, 0, 0.5), nm + "LowerArm"),
                         (J['wr' + s] + V(0, 0, 0.3), J['wr' + s] - V(0, 0, 0.3), nm + "Hand"),
                         (J['kn' + s] + V(0, 0, 0.4), J['kn' + s] - V(0, 0, 0.4), nm + "LowerLeg"),
                         (J['hip' + s], J['hip' + s] - V(0, 0, 0.4), nm + "UpperLeg"),
                         (J['an' + s] + V(0, 0, 0.3), J['an' + s] - V(0, 0, 0.2), nm + "Foot")):
            glow_gap(a, b, bn, 0.22)
        for k in range(5):                                       # small driftstones orbiting the arms
            p = lerp(J['sh' + s], J['wr' + s], k / 4) + V(sx * 1.2, rnd.uniform(-0.8, 0.8), rnd.uniform(-0.5, 0.5))
            st(rnd.uniform(0.25, 0.45), p, (1, 1, 1), nm + ("UpperArm" if k < 2 else "LowerArm"), seed=90 + k + sx * 7)
    A(surface_lines(torso, 6, 20, "glow_stardust", 0.05, seed=3, lift=0.1, filt=lambda co, n: n.y < -0.3), "UpperTorso")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Driftstone_Colossus", SI, origin="bottom", rig=rig,
                   roblox="R15-style rig; separate driftstones rigid per bone, joints are stardust light. Giant's Grip hands.")


def star_eater():
    A = Asm()
    rnd = random.Random(21)
    # an 80-stud sky-whale, belly full of swallowed stars
    sp = [(0, -36.0, 14.0), (0, -27.0, 16.5), (0, -14.0, 17.0), (0, 0.0, 16.0), (0, 14.0, 14.5), (0, 26.0, 13.8),
          (0, 34.0, 14.5)]
    rr = [(9.0, 8.0), (11.5, 10.5), (12.5, 11.5), (11.0, 10.0), (7.5, 7.0), (3.6, 3.4), (1.8, 1.6)]
    sk = Skel()
    r0 = sk.add(sp[3], rr[3])
    sk.path(r0, sp[2::-1], rr[2::-1])
    sk.path(r0, sp[4:], rr[4:])
    for sx in (-1, 1):                                        # long pectoral fins
        sk.path(r0 + 2, [(sx * 12.0, -16.0, 11.0), (sx * 22.0, -10.0, 7.5), (sx * 31.0, -3.0, 5.0), (sx * 37.0, 2.0, 4.2)],
                [(5.0, 1.6), (3.6, 1.0), (2.2, 0.6), (0.6, 0.25)], sub=2)
    body = A(sk.build("mb_whale_dark", lumpy=0.25, seed=4), "Spine")
    body = limit(body, 8000)
    fl = sheet(16, 10, nx=8, ny=6, color="mb_whale_dark", thickness=0.6,
               shape=lambda u, v: (0, -v * 2.0 + abs(u - 0.5) * 6 * v, 0))
    move(fl, rot=(90, 0, 0), loc=(0, 34.5, 14.6))
    A(fl, "Tail3")
    # pale belly with throat grooves, and glass windows showing the swallowed stars glowing inside
    bel = sphere(1.0, segs=28, rings=14, color="mb_whale_belly", scale=(10.5, 30.0, 6.5))
    A(move(bel, loc=(0, -10.0, 9.0)), "Spine")
    for k in range(9):
        x = -6.4 + 1.6 * k
        A(tube([V(x, -33.0, 7.5 + abs(x) * 0.25), V(x * 1.05, -22.0, 3.2 + abs(x) * 0.22), V(x * 0.95, -8.0, 3.0 + abs(x) * 0.2)],
               0.22, color="mb_whale_dark", segs=6, smooth=3), "Spine")
    for k in range(7):
        p = V(rnd.uniform(-6, 6), rnd.uniform(-6, 10), rnd.uniform(4.5, 7.5))
        p.z = 9.0 - 6.5 * math.sqrt(max(0.0, 1 - (p.x / 10.5) ** 2 - ((p.y + 10) / 30) ** 2)) + 0.4
        A(orient(cyl(rnd.uniform(1.0, 1.6), 0.25, segs=16, color="mb_star_crystal"), (0, 0, -1), p), "Spine")
        A(sphere(rnd.uniform(0.6, 0.9), loc=p + V(0, 0, 0.5), color="glow_star", segs=12, rings=8), "Spine")
    # head: knobbly tubercles, small eyes, a huge jaw line with baleen plates
    for co, nm in surf_pts(body, 30, lambda co, n: co.y < -26 and n.z > 0.2, seed=3, min_dist=1.6):
        A(orient(sphere(0.5, segs=10, rings=6, color="mb_barnacle", scale=(1.0, 1.0, 0.6)), nm, co), "Head")
    for sx in (-1, 1):
        A(eye((sx * 9.4, -26.5, 12.0), 0.8, "glow_star", lid=True, lid_color="mb_whale_dark", d=(sx, -0.3, 0)), "Head")
        jl = [V(sx * 8.8, -37.0, 11.0), V(sx * 10.6, -30.0, 10.6), V(sx * 11.5, -20.0, 11.3)]
        A(tube(jl, 0.5, color="mb_whale_belly", segs=8, smooth=3), "Jaw")
    for k in range(18):
        t = k / 17
        a = math.radians(-70 + 140 * t)
        p = V(math.sin(a) * 9.0, -36.5 + 7.0 * (1 - math.cos(a)) * 0.9, 10.2)
        A(orient(box((0.8, 0.18, 2.3), color="horn", bevel=0.05), (0, 0, -1), p + V(0, 0, -1.0)), "Jaw")
    # its back is a drifting island: debris, a broken spire, rocks and scrap anchored in barnacles
    for co, nm in surf_pts(body, 26, lambda co, n: n.z > 0.7 and -20 < co.y < 20, seed=8, min_dist=3.0):
        A(orient(chunk(rnd.uniform(1.0, 2.4), color=rnd.choice(("mb_barnacle", "mb_driftstone", "concrete")),
                       seed=rnd.randint(0, 99), cuts=6, scale=(1.3, 1.2, 0.55)), nm, co), "Spine")
    A(move(box((3.0, 3.0, 9.0), color="concrete_dark", bevel=0.2, taper=(0.7, 0.7)), rot=(0, 12, 8), loc=(1.5, 2.0, 30.0)),
      "Spine")
    for k in range(4):
        A(tube([V(1.0 + k * 0.6, 1.0, 27.0), V(1.5 + k * 0.7, 1.5 + k * 0.3, 36.0 + k)], 0.2, color="rust", segs=6), "Spine")
    A(tufts(body, 60, "grass", 1.4, 0.3, lambda co, n: n.z > 0.8 and -12 < co.y < 12, seed=5, droop=0.0, lift=1.5), "Spine")
    # starlight leaking from a seam along the flank and the blowhole
    A(surface_lines(body, 8, 30, "glow_star", 0.22, seed=6, lift=0.1,
                    filt=lambda co, n: abs(n.x) > 0.6 and -20 < co.y < 15 and co.z < 15), "Spine")
    A(sphere(0.9, loc=(0, -22.0, 27.8), color="glow_star", segs=12, rings=8), "Head")
    specs = [("Spine", V(sp[3]), V(sp[2]), None), ("Chest", V(sp[2]), V(sp[1]), "Spine"),
             ("Head", V(sp[1]), V(sp[0]) + V(0, -9, 0), "Chest"), ("Jaw", V(0, -20, 9), V(0, -37, 9), "Head"),
             ("Tail1", V(sp[3]), V(sp[4]), "Spine"), ("Tail2", V(sp[4]), V(sp[5]), "Tail1"),
             ("Tail3", V(sp[5]), V(sp[6]) + V(0, 2, 0), "Tail2")]
    for sx, nm in ((1, "FinL"), (-1, "FinR")):
        specs += [(nm + "1", V(sx * 10, -16, 11), V(sx * 22, -10, 7.5), "Chest"),
                  (nm + "2", V(sx * 22, -10, 7.5), V(sx * 37, 2, 4.2), nm + "1")]
    rig = A.rig(specs)
    K.export_asset(A.parts, "The_Star_Eater", SI, origin="bottom", rig=rig,
                   roblox="Region boss sky-whale, 80 studs long, flies. Bones: Spine/Chest/Head/Jaw/Tail1-3/FinL1-2/FinR1-2. Glow = swallowed stars + eyes.")


BUILDERS = [
    ("Starburnt_Hollowed", starburnt_hollowed),
    ("Myth_Engine_Drone", myth_engine_drone),
    ("Crater_Wyrm", crater_wyrm),
    ("Unwritten_Knight", unwritten_knight),
    ("Ink_Behemoth", ink_behemoth),
    ("The_Crater_Heart", crater_heart),
    ("Sky_Ray", sky_ray),
    ("Gravity_Wisp", gravity_wisp),
    ("Storm_Harpy", storm_harpy),
    ("Skyfall_Sentinel", skyfall_sentinel),
    ("Driftstone_Colossus", driftstone_colossus),
    ("The_Star_Eater", star_eater),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
