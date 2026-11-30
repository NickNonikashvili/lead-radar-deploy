r"""AFTERSKY - Fable constellation mission props, figures and bosses (GDD section 16) + Pages / Margin Notes.
Run (one Blender at a time):
  cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/missions_fable_god_fable.py 2>&1 | grep -E "\[AK\]|Error|Traceback|line "
Art notes: trigger props look ordinary (no glow, GDD section 13). Mission-active props, echoes and bosses carry
the Fable light, silver-blue (glow_silverblue), on eyes, runes and seams only. Forgotten are paper-thin and ink
smudged; echoes are pale ash-blue.
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from missions_fable_god_lib import *          # noqa: F401,F403
from missions_fable_god_lib import (K, V, Fig, humanoid, quadruped, bird, serpent, serpent_path, tree, chain, flame,
                                    candle, leaf_clump, plank_row, bolt_ring, cloth_strips, faceless_head, hood,
                                    cloak, belt, grip_point, export_fig, ripple, scale_xy, fcat, dirvec, lerp,
                                    ground_disc, _wolf_head, _horse_head, _hare_head, cloth, orient, rod, shift_fig,
                                    merge_figs, FAB)
from mathutils import Vector

SB = "glow_silverblue"
BUILDERS = []
K.define_material("msn_frost_skin", "skin", "b9c3cb")
K.define_material("msn_snow_gown", "fabric", "cfd7dc")
K.define_material("msn_motley_r", "fabric", "7a3a30")
K.define_material("msn_motley_y", "fabric", "8a7c44")
K.define_material("msn_ghost_cloth", "fabric", "7d8893")
K.define_material("msn_wool_ghost", "fur", "c3ccd6")
K.define_material("msn_coin_dark", "metal", "6b5a32", rough=0.5, tarnish=0.5)
K.define_material("msn_egg_stone", "stone", "a29d94")
K.define_material("msn_rose", "plant", "7a2830")
K.define_material("msn_vine", "plant", "56683f")
K.define_material("msn_gum", "plastic", "6e4a2a", rough=0.15)
K.define_material("msn_sign_green", "painted", "3d5a45", rust=0.5)


def builder(fn):
    BUILDERS.append((fn.__name__, fn))
    return fn


def feather_vane(L=1.6, W=0.35, col="feather_white", seed=0):
    """Single flight feather lying along +Y (quill at origin), vane in the XY plane."""
    rnd = random.Random(seed)
    out = []
    pts = []
    n = 12
    for i in range(n + 1):
        t = i / n
        w = W * math.sin(min(t * 1.15, 1.0) * math.pi) ** 0.7 * (0.9 if t > 0.1 else 0.2)
        pts.append((w * 0.55 + (rnd.uniform(-0.03, 0.0) if i % 3 == 1 else 0), 0.25 * L + t * 0.75 * L))
    back = []
    for i in range(n, -1, -1):
        t = i / n
        w = W * math.sin(min(t * 1.15, 1.0) * math.pi) ** 0.7 * (0.9 if t > 0.1 else 0.2)
        back.append((-w * 0.45 + (rnd.uniform(0.0, 0.03) if i % 4 == 2 else 0), 0.25 * L + t * 0.75 * L))
    v = slab(pts + back, 0.015, color=col)
    subdivide(v, 2)
    bend(v, "Y", "Z", -14)
    out.append(v)
    out.append(tube([(0, 0, 0), (0, 0.5 * L, 0.015), (0, L * 1.0, 0.0)], [0.03, 0.022, 0.004], color="horn", segs=6, smooth=2))
    return out


# =====================================================================================================
# THE TORTOISE - The Race No One Watched
# =====================================================================================================
@builder
def The_Hare():
    F = Fig()
    s = 1.35
    col = "msn_paper_forgot"
    P = lambda x, y, z: V(x, y, z) * s
    rump, mid, chest, neck, nend = P(0, 1.0, 1.45), P(0, 0.1, 1.62), P(0, -0.7, 1.78), P(0, -1.05, 2.25), P(0, -1.2, 2.6)
    tail = P(0, 1.85, 1.65)
    body = skin_body([tuple(rump), tuple(mid), tuple(chest), tuple(neck), tuple(nend), tuple(tail)],
                     [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5)],
                     [(0.95 * s, 1.0 * s), (0.8 * s, 0.85 * s), (0.68 * s, 0.78 * s), (0.42 * s, 0.45 * s),
                      (0.3 * s, 0.32 * s), (0.25 * s, 0.25 * s)], color=col, subdiv=2, lumpy=0.03, name="hare")
    F.add(body)
    F.add(sphere(0.38 * s, loc=tuple(tail + P(0, 0.12, 0.1)), color="msn_paper_old", segs=10, rings=8))
    for side, nm in ((1, "L"), (-1, "R")):
        hp, kn, hk, to = P(side * 0.62, 0.95, 1.1), P(side * 0.74, 0.2, 0.55), P(side * 0.72, 1.3, 0.26), P(side * 0.72, -0.2, 0.1)
        F.add(skin_body([tuple(hp), tuple(kn), tuple(hk), tuple(to)], [(0, 1), (1, 2), (2, 3)],
                        [0.62 * s, 0.34 * s, 0.17 * s, 0.13 * s], color=col, subdiv=2, name="hind"))
        sh, el, pw = P(side * 0.4, -0.75, 1.35), P(side * 0.44, -0.62, 0.75), P(side * 0.44, -1.0, 0.1)
        F.add(skin_body([tuple(sh), tuple(el), tuple(pw)], [(0, 1), (1, 2)], [0.27 * s, 0.15 * s, 0.13 * s],
                        color=col, subdiv=2, name="fore"))
        F.bone("LegB%s_Upper" % nm, hp, kn, "Spine")
        F.bone("LegB%s_Lower" % nm, kn, hk, "LegB%s_Upper" % nm)
        F.bone("LegB%s_Foot" % nm, hk, to, "LegB%s_Lower" % nm)
        F.bone("LegF%s_Upper" % nm, sh, el, "Chest")
        F.bone("LegF%s_Lower" % nm, el, pw, "LegF%s_Upper" % nm)
        # glowing seams (it glows at night)
        F.add(tube([tuple(hp + P(side * 0.45, -0.3, 0.3)), tuple(hp + P(side * 0.55, 0.2, -0.2)),
                    tuple(kn + P(side * 0.3, 0.2, 0.1))], 0.035 * s, color=SB, segs=5, smooth=2))
    _hare_head(F, nend, s, col, SB)
    # paper tatters streaming off the back and ears (Forgotten tear like wet paper)
    F.add(cloth_strips([tuple(mid + P(x, 0.25 * i, 0.78)) for i, x in enumerate((-0.25, 0.15, 0.3))],
                       length=0.7 * s, width=0.06 * s, color="msn_paper_old", seed=4, dir=(0, 1, -0.6)), "Spine")
    for (x, z) in ((0.5, 0.2), (-0.55, -0.1), (0.3, -0.4)):
        F.add(sphere(0.3 * s, loc=tuple(mid + P(x, 0.1, z)), color="ink", segs=10, rings=6, scale=(0.2, 1.0, 0.7)), "Spine")
    F.add(tube([tuple(mid + P(0, -0.5, 0.82)), tuple(rump + P(0, 0.2, 0.95))], 0.03 * s, color=SB, segs=5))
    F.bones[:0] = [("Spine", tuple(rump), tuple(mid), None), ("Chest", tuple(mid), tuple(chest), "Spine"),
                   ("Neck", tuple(chest), tuple(nend), "Chest")]
    F.bone("Head", nend, F.j["snout"], "Neck")
    F.bone("Tail", rump, tail, "Spine")
    export_fig(F, "The_Hare", fcat("The Tortoise"),
               "Rigged final-trial boss (quadruped bones). Paper-white Forgotten hare; eyes and seams are _Glow "
               "(Neon, silver-blue). Fastest boss: keep the hitbox small.")


@builder
def Broken_Highway_Sign():
    p = []
    p.append(box((1.6, 1.6, 0.8), loc=(-6.5, 0, 0.4), color="concrete", bevel=0.08))               # footing
    p.append(box((0.7, 0.7, 14.0), loc=(-6.5, 0, 7.4), color="steel_light", bevel=0.05))           # post
    for z in (0.95, 13.8):
        p.append(box((1.0, 1.0, 0.25), loc=(-6.5, 0, z), color="steel_dark", bevel=0.04))
    # snapped truss arm from the post top
    for dz in (13.0, 11.2):
        p.append(box((5.0, 0.35, 0.35), loc=(-3.9, 0, dz), color="steel_light", bevel=0.03))
    for i in range(4):
        x = -6.0 + i * 1.2
        p.append(rod((x, 0, 11.2), (x + 1.2, 0, 13.0), 0.09, color="steel_light"))
    p.append(rod((-1.4, 0, 13.0), (-0.9, 0.3, 12.2), 0.12, color="rust"))                             # bent tip
    p.append(rod((-1.4, 0, 11.2), (-1.0, -0.4, 10.3), 0.12, color="rust"))
    # far post: a broken stump with sheared bolts
    p.append(box((1.6, 1.6, 0.8), loc=(7.2, 0.6, 0.4), color="concrete", bevel=0.08))
    p.append(box((0.7, 0.7, 2.2), loc=(7.2, 0.6, 1.7), rot=(0, 8, 0), color="steel_light", bevel=0.05))
    for (x, y) in ((6.6, 0.0), (7.8, 0.0), (6.6, 1.2), (7.8, 1.2)):
        p.append(cyl(0.07, 0.4, loc=(x, y, 0.9), color="rust", segs=6))
    # the fallen sign panel: one end hanging from the stub, the other resting on the road
    a, b = V(-2.2, -0.6, 10.4), V(6.0, -1.3, 0.3)
    d = (b - a)
    L = d.length
    ang = math.degrees(math.atan2(d.z, d.x))
    sign = []
    sign.append(box((L, 0.16, 5.0), color="msn_sign_green", bevel=0.04))
    for zz in (-2.35, 2.35):
        sign.append(box((L - 0.3, 0.05, 0.14), loc=(0, -0.1, zz), color="paint_white"))
    for xx in (-L / 2 + 0.25, L / 2 - 0.25):
        sign.append(box((0.14, 0.05, 4.7), loc=(xx, -0.1, 0), color="paint_white"))
    arrow = slab([(-0.4, 1.4), (0.4, 1.4), (0.4, -0.2), (1.0, -0.2), (0.0, -1.4), (-1.0, -0.2), (-0.4, -0.2)], 0.05,
                 color="paint_white", rot=(90, 0, 0), loc=(L * 0.25, -0.1, 0))
    sign.append(arrow)
    for zz in (-1.4, 1.4):
        sign.append(box((L - 0.6, 0.35, 0.3), loc=(0, 0.25, zz), color="steel_light", bevel=0.03))      # stiffeners
    for k in range(5):
        sign.append(cyl(0.06, 0.12, loc=(-L / 2 + 1 + k * (L - 2) / 4, -0.12, 2.1), rot=(90, 0, 0), color="steel", segs=6))
    for o in sign:
        move(o, rot=(0, -ang, 0))
        move(o, rot=(0, 0, -5))
        move(o, loc=tuple((a + b) / 2))
    p += sign
    p.append(rod((-1.1, 0, 12.2), (-2.3, -0.5, 10.6), 0.05, color="rust_dark"))                    # hanger cable
    for i, (x, y) in enumerate(((2.0, 1.5), (4.5, -2.6), (-3.5, 2.0))):
        p.append(rock(0.45, loc=(x, y, 0.15), color="concrete_dark", seed=i, flat_bottom=True))
    K.export_asset(p, "Broken_Highway_Sign", fcat("The Tortoise"), origin="bottom",
                   roblox="Anchored. The sleeping hare lies in the lean-to under the fallen panel. Blank sign face.")


@builder
def Finish_Line():
    p = []
    # left: an old street-light pole, bent; right: stacked tyres with a rebar mast
    p.append(box((1.2, 1.2, 0.5), loc=(-7.0, 0, 0.25), color="concrete", bevel=0.06))
    p.append(tube([(-7.0, 0, 0.4), (-7.0, 0, 6.0), (-6.8, 0, 8.6), (-6.2, 0, 9.4), (-5.2, 0, 9.5)],
                  [0.22, 0.2, 0.17, 0.15, 0.14], color="steel_dark", segs=10, smooth=3))
    p.append(box((1.1, 0.5, 0.25), loc=(-4.8, 0, 9.4), color="steel_dark", bevel=0.05))
    for k in range(4):
        p.append(torus(0.75, 0.32, loc=(7.0, 0, 0.32 + k * 0.62), rot=(0, 0, k * 20), color="rubber", seg=20, seg2=8))
    p.append(cyl(0.09, 9.6, loc=(7.0, 0, 4.9), color="rust", segs=8))
    p.append(rope := tube([(-6.9, 0, 8.7), (-2, 0, 7.9), (2, 0, 7.8), (6.95, 0, 8.6)], 0.05, color="burlap", segs=6, smooth=3))
    # checkered banner, torn
    rnd = random.Random(8)
    cols = 16
    for c in range(cols):
        t = c / (cols - 1)
        x = -6.4 + t * 12.8
        sag = 0.9 * 4 * t * (1 - t)
        for r in range(2):
            if rnd.random() < 0.12:
                continue
            col = "cloth_white" if (c + r) % 2 == 0 else "cloth_black"
            h = 0.72 * (rnd.uniform(0.55, 1.0) if r == 1 else 1.0)
            p.append(box((0.8, 0.04, h), loc=(x, rnd.uniform(-0.04, 0.04), 8.55 - sag - 0.36 - r * 0.74 - (0.72 - h) / 2),
                         rot=(rnd.uniform(-6, 6), 0, rnd.uniform(-4, 4)), color=col))
    p.append(tube([(-6.9, 0, 8.7), (-6.2, -0.1, 7.4), (-6.5, -0.2, 6.2)], [0.08, 0.06, 0.02], color="cloth_white", segs=5, flat=0.3))
    K.export_asset(p, "Finish_Line", fcat("The Tortoise"), origin="bottom",
                   roblox="Anchored. Spans a 12-stud road lane. Crossing it wakes the hare.")


# =====================================================================================================
# ICARUS - Too Close
# =====================================================================================================
@builder
def Wax_Wings():
    p = []
    p.append(box((1.3, 0.2, 1.4), loc=(0, 0.62, 3.35), color="leather", bevel=0.05))
    for x in (-0.7, 0.7):
        p.append(torus(0.62, 0.07, loc=(x, 0.0, 3.55), rot=(0, 90, 0), color="leather_dark", seg=18, seg2=5, scale=(1.0, 1.0, 0.9)))
    p.append(cyl(0.14, 0.2, loc=(0, 0.75, 3.55), rot=(90, 0, 0), color="brass", segs=10))
    for side in (-1, 1):
        root = V(side * 0.5, 0.8, 3.8)
        out = V(side * 1.0, 0.18, 0.22).normalized()
        span = 4.6
        tip = root + out * span
        p.append(tube([tuple(root), tuple(root + out * span * 0.5 + V(0, 0, 0.25)), tuple(tip)], [0.08, 0.07, 0.04],
                      color="wood_light", segs=8, smooth=2))
        p.append(tube([tuple(root + out * span * 0.5 + V(0, 0, 0.25)), tuple(root + out * span * 0.5 + V(side * 0.3, 1.6, -0.3))], 0.04,
                      color="wood_light", segs=6))
        rows = ((15, 1.0, 0.0, "feather_white"), (11, 0.62, 0.06, "msn_wax_white"), (8, 0.36, 0.12, "feather_white"))
        for (n, Ls, dz, col) in rows:
            for k in range(n):
                t = k / (n - 1)
                base = root + out * span * (0.06 + 0.92 * t) + V(0, 0.05, 0.25 * math.sin(t * math.pi) + dz)
                # primaries sweep outward at the tip, secondaries trail straight back
                fd = (V(0, 1.0, -0.12) * (1 - t ** 2) + out * (t ** 2) * 1.2).normalized()
                L = (1.6 + 1.5 * math.sin(min(t * 1.4, 1.0) * math.pi * 0.5) + 0.6 * t) * Ls
                fv = feather_vane(L, 0.55 * (0.8 + 0.4 * Ls), col if (k % 4) else "feather_white", seed=k + int(Ls * 10))
                for o in fv:
                    move(o, rot=(0, side * -8, 0))
                    q = fd.to_track_quat('Y', 'Z')
                    move(o, rot=tuple(math.degrees(a) for a in q.to_euler()))
                    move(o, loc=tuple(base))
                p += fv
                if Ls > 0.9 and k % 2 == 0:
                    p.append(sphere(0.09, loc=tuple(base + V(0, 0.08, 0.03)), color="msn_wax", segs=6, rings=4, scale=(1, 1.3, 0.6)))
        p.append(tube([tuple(root + out * 0.5 + V(0, -0.08, 0.12)), tuple(root + out * span * 0.5 + V(0, -0.08, 0.37)),
                       tuple(tip + V(0, -0.06, 0.04))], 0.03, color=SB, segs=5, smooth=2))
        for k in range(5):
            q = root + out * span * (0.2 + 0.15 * k) + V(0, 0.3, 0.1)
            p.append(cone(0.05, 0.28, loc=tuple(q + V(0, 0, -0.2)), rot=(180, 0, 0), color="msn_wax", segs=6))
    K.export_asset(p, "Wax_Wings", fcat("Icarus"), origin=(0, 0.5, 3.2),
                   roblox="Accessory, BodyBackAttachment. Mission-only glider wings in glide pose; melt VFX in daylight. "
                          "Spar light is _Glow (Neon). Not the Wax-Feather Cloak item.")


@builder
def Wax_Feather():
    p = feather_vane(1.9, 0.55, "feather_white", seed=3)
    p.append(sphere(0.07, loc=(0, 0.06, 0.0), color="msn_wax", segs=10, rings=8, scale=(1, 1.5, 0.8)))
    p.append(cone(0.035, 0.18, loc=(0.02, 0.1, -0.1), rot=(180, 0, 0), color="msn_wax", segs=6))
    p.append(cone(0.03, 0.14, loc=(-0.03, 0.2, -0.08), rot=(180, 0, 0), color="msn_wax", segs=6))
    p.append(tube([(0, 0.5, 0.025), (0, 1.2, 0.03), (0, 1.8, 0.0)], [0.012, 0.012, 0.004], color=SB, segs=4, smooth=2))
    for o in p:
        move(o, rot=(-80, 0, 20), loc=(0, 0, 0))
    K.export_asset(p, "Wax_Feather", fcat("Icarus"), origin="center", tex=256,
                   roblox="Collectible (x12). Floats upright and slowly spins; melts 60 s after the first is taken. "
                          "Core line is _Glow (Neon).")


@builder
def Labyrinth_Platform():
    p = []
    base = rock(7.5, loc=(0, 0, -3.2), color="concrete_dark", seed=11, subdiv=3, jitter=0.22, scale=(1.05, 1.0, 0.55),
                flat_bottom=True)
    move(base, rot=(180, 0, 0), loc=(0, 0, -3.0))
    p.append(base)
    rnd = random.Random(4)
    for i in range(3):                                                    # cracked slab tiles
        for j in range(3):
            if (i, j) == (2, 2):
                continue
            p.append(box((4.6, 4.6, 0.8), loc=(-4.8 + i * 4.8, -4.8 + j * 4.8, -0.4 + rnd.uniform(-0.05, 0.05)),
                         rot=(rnd.uniform(-1.5, 1.5), rnd.uniform(-1.5, 1.5), rnd.uniform(-2, 2)), color="concrete",
                         bevel=0.12))
    p.append(box((3.4, 2.6, 0.8), loc=(4.2, 4.6, -0.9), rot=(8, -12, 6), color="concrete", bevel=0.12))
    # maze walls with exposed rebar
    for (x, y, L, rz, h) in ((-3.0, 2.0, 9.0, 0, 7.0), (3.5, -1.5, 6.0, 90, 6.2), (-5.5, -4.0, 4.0, 90, 4.0), (0.5, -5.5, 5.0, 0, 5.0)):
        w = box((L, 0.9, h), loc=(0, 0, h / 2), color="concrete", bevel=0.1)
        move(w, rot=(0, 0, rz), loc=(x, y, 0))
        p.append(w)
        for k in range(3):
            r = rod((-L / 2 + 0.3 + k * 0.4, 0, h - 0.3), (-L / 2 - 0.6 + k * 0.5, 0.2, h + 0.8 + k * 0.3), 0.05, color="rust")
            move(r, rot=(0, 0, rz), loc=(x, y, 0))
            p.append(r)
    p.append(box((0.6, 0.9, 4.0), loc=(-7.0, 2.0, 2.0), color="concrete", bevel=0.08))            # door jamb
    # dangling rebar and cable underneath
    for i in range(5):
        a = i * 1.3
        st = (math.cos(a) * 3.5, math.sin(a) * 3.0, -2.5)
        p.append(tube([st, (st[0] * 1.1, st[1] * 1.1, -5.5), (st[0] * 1.2, st[1], -7.5 - i * 0.3)], 0.06, color="rust", segs=5,
                      smooth=2))
    p.append(tube([(2, -2, -2.0), (3.0, -2.5, -6.0), (2.0, -3.0, -9.0)], 0.12, color="rubber", segs=6, smooth=2))
    for i in range(4):
        a = i * 1.7 + 0.5
        p.append(box((0.08, 0.08, 0.6), loc=(math.cos(a) * 6.5, math.sin(a) * 6.5, -0.4), rot=(0, 0, math.degrees(a)), color=SB))
    K.export_asset(p, "Labyrinth_Platform", fcat("Icarus"), origin=(0, 0, 0),
                   roblox="Floating debris platform for the Labyrinth and the final arena (pivot = walk surface). "
                          "Rearrange copies when unobserved. Gravity-rune chips are _Glow (Neon).",
                   notes="About 16 x 16 studs walkable, 11 deep.")


def _bull_head(F, nt, s):
    c = nt + V(0, -0.15 * s, 0.45 * s)
    tip = c + V(0, -0.85 * s, -0.25 * s)
    col = "msn_paper_forgot"
    F.add(skin_body([tuple(nt), tuple(c), tuple(c.lerp(tip, 0.55) + V(0, 0, 0.05 * s)), tuple(tip)],
                    [(0, 1), (1, 2), (2, 3)], [(0.38 * s, 0.4 * s), (0.45 * s, 0.42 * s), (0.32 * s, 0.3 * s),
                                               (0.28 * s, 0.24 * s)], color=col, subdiv=2, name="bull"), "Head")
    F.add(sphere(0.32 * s, loc=tuple(tip + V(0, -0.04 * s, -0.04 * s)), color="soot", segs=12, rings=8, scale=(1, 0.5, 0.75)), "Head")
    F.add(torus(0.14 * s, 0.035 * s, loc=tuple(tip + V(0, -0.15 * s, -0.22 * s)), rot=(90, 0, 0), color="rust", seg=14, seg2=5), "Head")
    for x in (-1, 1):
        base = c + V(x * 0.38 * s, 0.05 * s, 0.32 * s)
        F.add(tube([tuple(base), tuple(base + V(x * 0.6 * s, -0.05 * s, 0.1 * s)), tuple(base + V(x * 1.05 * s, -0.35 * s, 0.45 * s)),
                    tuple(base + V(x * 1.15 * s, -0.75 * s, 0.75 * s))], [0.17 * s, 0.13 * s, 0.08 * s, 0.015 * s],
                   color="horn", segs=10, smooth=3), "Head")
        F.add(sphere(0.07 * s, loc=tuple(c + V(x * 0.3 * s, -0.42 * s, 0.12 * s)), color=SB, segs=8, rings=6), "Head")
        ear = sphere(0.18 * s, loc=tuple(c + V(x * 0.55 * s, 0.1 * s, 0.15 * s)), color=col, segs=8, rings=6, scale=(1.4, 0.5, 0.7))
        F.add(ear, "Head")
    F.add(sphere(0.3 * s, loc=tuple(c + V(0.05 * s, -0.55 * s, 0.1 * s)), color="ink", segs=10, rings=6, scale=(1.1, 0.25, 0.6)), "Head")
    F.j["head_c"] = c


@builder
def Bull_Headed_Forgotten():
    s = 9.0 / 6
    F = humanoid(H=9.0, shoulders=1.35, hips=1.05, girth=1.3, hunch=18, skin="msn_paper_forgot", shirt="msn_paper_forgot",
                 pants="msn_paper_forgot", shoes="horn", head=_bull_head, arm_l=(22, 20, 30), arm_r=(16, 35, 45),
                 leg_l=(8, 8, 14), leg_r=(6, -6, 8), fists=(True, True), lumpy=0.04, neck=1.1, seed=12, limb=1.45, muscle=1.0,
                 foot_len=1.15)
    j = F.j
    rnd = random.Random(12)
    F.add(cloth_strips([tuple(V(x * s, j["waist"].y - 0.45 * s, j["waist"].z - 0.3 * s)) for x in (-0.45, -0.2, 0.05, 0.3, 0.5)] +
                       [tuple(V(x * s, j["waist"].y + 0.45 * s, j["waist"].z - 0.3 * s)) for x in (-0.3, 0.2)],
                       length=1.6 * s, width=0.14 * s, color="msn_paper_old", seed=5, dir=(0, -0.1, -1)), "LowerTorso")
    F.add(chain([tuple(V(-0.7, -0.15, 0) * s + V(0, 0, j["waist"].z - 0.2 * s)), tuple(V(0, -0.6, 0) * s + V(0, 0, j["waist"].z - 0.35 * s)),
                 tuple(V(0.7, -0.15, 0) * s + V(0, 0, j["waist"].z - 0.2 * s))], link=0.28 * s, wire=0.045 * s, color="rust"), "LowerTorso")
    F.add(cloth_strips([tuple(j["shL"] + V(0, 0.1 * s, 0)), tuple(j["shR"] + V(0, 0.1 * s, 0)), tuple(j["elL"]), tuple(j["elR"])],
                       length=1.0 * s, width=0.08 * s, color="msn_paper_old", seed=3), "UpperTorso")
    for k in range(9):                                                     # ink seeping through the paper skin
        base = [j["chest"], j["waist"], j["shL"], j["shR"], j["kneeL"], j["kneeR"], j["uchest"], j["elL"], j["hipR"]][k]
        F.add(sphere(0.16 * s, loc=tuple(base + V(rnd.uniform(-.3, .3) * s, -0.45 * s if k in (0, 1, 6) else rnd.uniform(-.2, .2), rnd.uniform(-.2, .2))),
                     color="ink", segs=8, rings=6, scale=(1.0, 0.25, 1.4)))
    F.add(tube([tuple(j["chest"] + V(0.15 * s, -0.66 * s, 0.4 * s)), tuple(j["chest"] + V(0.35 * s, -0.64 * s, -0.1 * s)),
                tuple(j["chest"] + V(0.1 * s, -0.6 * s, -0.5 * s))], 0.035 * s, color=SB, segs=5, smooth=2), "UpperTorso")
    for nm in ("L", "R"):                                                  # cloven hooves
        t = j["toe" + nm]
        for x in (-0.09, 0.09):
            F.add(sphere(0.17 * s, loc=tuple(t + V(x * s, 0.08 * s, 0.05 * s)), color="soot", segs=10, rings=6, scale=(0.8, 1.3, 0.7)),
                  ("Left" if nm == "L" else "Right") + "Foot")
    g = grip_point(F, "R")
    ax = [cyl(0.1 * s, 5.0 * s, loc=(0, 0, 1.0 * s), color="steel_dark", segs=10)]
    for k in range(5):
        ax.append(torus(0.11 * s, 0.03 * s, loc=(0, 0, -0.6 * s + k * 0.16 * s), color="leather_dark", seg=10, seg2=4))
    for side in (-1, 1):
        bl = blade([(0.15, 0.35), (0.6, 0.55), (1.2, 1.05), (1.45, 0.4), (1.5, 0.0), (1.45, -0.4), (1.2, -1.05), (0.6, -0.55), (0.15, -0.35)],
                   thickness=0.16, spine=0.0, flat=0.35, color="rust")
        move(bl, scale=(s, s, s), rot=(90, 0, 90 if side > 0 else -90), loc=(0, 0, 3.1 * s))
        ax.append(bl)
    ax.append(cyl(0.2 * s, 1.0 * s, loc=(0, 0, 3.1 * s), color="steel_dark", segs=10))
    ax.append(cone(0.1 * s, 0.4 * s, loc=(0, 0, 3.8 * s), color="steel_dark", segs=8))
    for o in ax:
        move(o, rot=(-25, 0, 15), loc=tuple(g))
    F.add(ax, "RightHand")
    export_fig(F, "Bull_Headed_Forgotten", fcat("Icarus"),
               "Rigged final-trial boss (R15 bones), ~9 studs. Paper-skinned Forgotten with a bull's head, fought on "
               "floating platforms. Eyes and heart seam are _Glow (Neon). Labrys bound to RightHand.")


# =====================================================================================================
# THE BIG BAD WOLF - Through the Woods
# =====================================================================================================
@builder
def The_Big_Bad_Wolf():
    F = quadruped(L=6.2, H=4.6, W=1.1, fur="fur_dark", leg_col="fur_dark", eyes=SB, head="wolf", tail=0.9,
                  chest=1.1, leg_t=1.25, lumpy=0.05, seed=7, neck_up=0.55, head_scale=1.2, stride=0.4, tail_r=1.3)
    s = 4.6 / 3.0
    j = F.j
    rnd = random.Random(3)
    for i in range(22):                                        # bristling ruff and hackles
        t = i / 21
        p = j["neck1"].lerp(j["hips"], t)
        for sx in (-1, 1):
            F.add(cone(0.18 * s, 0.55 * s * (1.2 - t * 0.7), loc=tuple(p + V(sx * rnd.uniform(0.15, 0.35) * s, 0, 0.5 * s * (1.1 - 0.3 * t))),
                       rot=(-70 - rnd.uniform(0, 15), sx * rnd.uniform(5, 25), 0), color="fur_dark", segs=5))
    for i in range(10):                                        # cheek ruff
        a = i / 9 * math.pi
        F.add(cone(0.16 * s, 0.5 * s, loc=tuple(j["neck1"] + V(math.cos(a) * 0.45 * s, 0.05 * s, -math.sin(a) * 0.35 * s)),
                   rot=(-110, math.degrees(math.cos(a)) * 0.6, 0), color="fur_grey", segs=5), "Neck")
    # grandmother's knitted shawl caught round the shoulders, and her frilled night-cap
    sh = cloth(3.6 * s, 1.6 * s, nx=14, ny=8, color="msn_quilt", thickness=0.05 * s,
               shape=lambda u, v: (0, 0.35 * s * v - 0.15 * s * math.sin(u * 22) * v, 0.0))
    for v in sh.data.vertices:                                 # wrap over the back
        x = v.co.x / (1.8 * s)
        v.co.z += -1.1 * s * x * x
    move(sh, rot=(0, 0, 0), loc=tuple(j["chest"] + V(0, 0.9 * s, 1.15 * s)))
    F.add(sh, "Chest")
    for x in (-0.9, 0.9):
        F.add(cloth_strips([tuple(j["chest"] + V(x * s, 0.6 * s, 0.1 * s))], length=1.4 * s, width=0.1 * s, color="msn_quilt",
                           seed=int(x * 10)), "Chest")
    hc = j["head_c"]
    F.add(sphere(0.4 * s, loc=tuple(hc + V(-0.18 * s, 0.1 * s, 0.32 * s)), color="cloth_white", segs=14, rings=8,
                 scale=(1.0, 1.0, 0.55), rot=(0, -15, 0)), "Head")
    fr = torus(0.4 * s, 0.07 * s, loc=tuple(hc + V(-0.18 * s, 0.1 * s, 0.27 * s)), rot=(0, -15, 0), color="cloth_white", seg=22, seg2=5)
    ripple(fr, n=16, amp=0.09)
    F.add(fr, "Head")
    tip = j["snout"]
    for x in (-0.13, 0.13):                                   # what big teeth
        F.add(cone(0.06 * s, 0.34 * s, loc=tuple(tip + V(x * s, 0.28 * s, -0.27 * s)), rot=(180, 0, 0), color="tooth", segs=6), "Head")
    export_fig(F, "The_Big_Bad_Wolf", fcat("The Big Bad Wolf"),
               "Rigged boss (quadruped bones). Eyes are _Glow (Neon). For the invisible hunt, fade Transparency. "
               "Grandmother's shawl and night-cap bound to Chest/Head.")


@builder
def Grandmothers_Bed():
    p = []
    W, L = 4.4, 7.4
    for (x, y, h) in ((-W / 2, L / 2, 5.0), (W / 2, L / 2, 5.0), (-W / 2, -L / 2, 3.2), (W / 2, -L / 2, 3.2)):
        p.append(cyl(0.13, h, loc=(x, y, h / 2), color="iron", segs=10))
        p.append(sphere(0.2, loc=(x, y, h + 0.1), color="brass", segs=10, rings=8))
    for (y, h) in ((L / 2, 5.0), (-L / 2, 3.2)):
        for z in (1.2, h - 0.35):
            p.append(cyl(0.07, W, loc=(0, y, z), rot=(0, 90, 0), color="iron", segs=8))
        for k in range(7):
            x = -W / 2 + (k + 1) * W / 8
            p.append(cyl(0.04, h - 1.55, loc=(x, y, 1.2 + (h - 1.55) / 2), color="iron", segs=6))
        p.append(torus(0.45, 0.05, loc=(0, y, (1.2 + h - 0.35) / 2), rot=(90, 0, 0), color="brass", seg=16, seg2=4))
    for x in (-W / 2, W / 2):
        p.append(box((0.12, L, 0.25), loc=(x, 0, 1.25), color="iron"))
    p.append(box((W - 0.2, L - 0.3, 0.9), loc=(0, 0, 1.75), color="canvas", bevel=0.25, segments=3))     # mattress
    pil = box((W * 0.75, 1.3, 0.55), loc=(0, L / 2 - 0.95, 2.45), color="cloth_white", bevel=0.25, segments=3)
    smooth(pil, 1)
    p.append(pil)
    # patchwork quilt draped over a lump that is not grandmother
    def qshape(u, v):
        x = (u - 0.5) * (W + 1.4)
        drop = max(0.0, abs(x) - (W - 0.2) / 2) * 1.6
        lump = 0.75 * math.exp(-((u - 0.5) ** 2) / 0.05 - ((v - 0.45) ** 2) / 0.06)
        head = 0.45 * math.exp(-((u - 0.45) ** 2) / 0.02 - ((v - 0.12) ** 2) / 0.01)
        return (0, 0, 0.0) if False else (0, -(lump + head) + drop, 0)
    q = cloth(W + 1.4, L - 1.6, nx=18, ny=20, shape=qshape, thickness=0.08, color="msn_quilt")
    move(q, rot=(-90, 0, 0), loc=(0, L / 2 - 1.75, 2.27))
    p.append(q)
    rnd = random.Random(1)
    for i in range(10):                                            # faded patches on top of the quilt
        u, v = rnd.uniform(0.25, 0.75), rnd.uniform(0.3, 0.9)
        x = (u - 0.5) * (W + 1.4)
        y = L / 2 - 1.75 - v * (L - 1.6)
        lump = 0.75 * math.exp(-((u - 0.5) ** 2) / 0.05 - ((v - 0.45) ** 2) / 0.06)
        p.append(box((0.7, 0.7, 0.03), loc=(x, y, 2.33 + lump), rot=(0, 0, rnd.uniform(-8, 8)),
                     color=["cloth_red", "cloth_blue", "cloth_green", "burlap"][i % 4]))
    # one grey ear and the tip of a snout poking from under the quilt
    p.append(cone(0.2, 0.45, loc=(-0.35, L / 2 - 1.5, 2.95), rot=(-20, -15, 0), color="fur_dark", segs=6))
    # bedside stool with a guttered candle
    p.append(cyl(0.55, 0.12, loc=(W / 2 + 1.0, L / 2 - 1.2, 1.7), color="wood", segs=16))
    for a in (0, 120, 240):
        p.append(rod((W / 2 + 1.0, L / 2 - 1.2, 1.65), (W / 2 + 1.0 + 0.45 * math.cos(math.radians(a)),
                                                         L / 2 - 1.2 + 0.45 * math.sin(math.radians(a)), 0.0), 0.06, color="wood"))
    p += candle((W / 2 + 1.0, L / 2 - 1.2, 1.76), h=0.45, r=0.09, lit=False)
    K.export_asset(p, "Grandmothers_Bed", fcat("The Big Bad Wolf"), origin="bottom",
                   roblox="Anchored cottage prop. Look at eyes/ears/teeth on the wolf rig that replaces the lump.")


def _house_shell(p, W, D, Hh, wall_fn, door_w=3.0, door_h=6.5, win=True):
    """Calls wall_fn(x0, x1, y, z0, z1, axis) for wall segments, leaving a door gap at -Y."""
    segs = []
    # front wall (y=-D/2) with door gap
    segs.append((-W / 2, -door_w / 2, -D / 2, 0.0, Hh, "X"))
    segs.append((door_w / 2, W / 2, -D / 2, 0.0, Hh, "X"))
    segs.append((-door_w / 2, door_w / 2, -D / 2, door_h, Hh, "X"))
    segs.append((-W / 2, W / 2, D / 2, 0.0, Hh, "X"))
    segs.append((-D / 2, D / 2, -W / 2, 0.0, Hh, "Y"))
    segs.append((-D / 2, D / 2, W / 2, 0.0, Hh, "Y"))
    for sg in segs:
        wall_fn(*sg)


@builder
def Straw_House():
    p = []
    W, D, Hh = 12.0, 10.0, 7.5
    rnd = random.Random(2)

    def wall(a0, a1, c, z0, z1, axis):
        z = z0 + 0.45
        while z < z1 - 0.2:
            L = a1 - a0
            b = cyl(0.48, L + rnd.uniform(-0.1, 0.3), color="msn_straw" if rnd.random() < 0.7 else "msn_hay", segs=12)
            subdivide(b, 2)
            add_noise(b, 0.09, 5.0, seed=int(z * 10 + c))
            ties = []
            for k in range(int(L / 2.2)):
                tie = torus(0.5, 0.05, color="kelp", seg=12, seg2=4)
                move(tie, rot=(0, 90, 0), loc=(-L / 2 + 1.1 + k * 2.2, 0, 0))
                ties.append(tie)
            for o in [b] + ties:
                if axis == "X":
                    if o is b:
                        move(o, rot=(0, 90, 0))
                    move(o, loc=((a0 + a1) / 2, c, z))
                else:
                    if o is b:
                        move(o, rot=(0, 90, 0))
                    move(o, rot=(0, 0, 90), loc=(c, (a0 + a1) / 2, z))
            p.append(b)
            p += ties
            z += 0.85
    _house_shell(p, W, D, Hh, wall, door_w=3.4, door_h=6.0)
    for (x, y) in ((-W / 2, -D / 2), (W / 2, -D / 2), (-W / 2, D / 2), (W / 2, D / 2), (-1.7, -D / 2), (1.7, -D / 2)):
        p.append(cyl(0.22, Hh + 0.6, loc=(x, y, (Hh + 0.6) / 2), color="driftwood", segs=8))
    p.append(cyl(0.2, 3.8, loc=(0, -D / 2 - 0.1, 6.1), rot=(0, 90, 0), color="driftwood", segs=8))
    # thatch: three overlapping shaggy courses per side, each with a hanging fringe
    pitch = 40
    for side in (-1, 1):
        for course in range(3):
            t0 = course / 3.0
            w = 7.4 / 3 + 0.9
            yc = side * (D / 2 + 1.0) * (1 - t0 - 0.5 / 3)
            zc = Hh + 0.2 + (D / 2 + 1.0) * math.tan(math.radians(pitch)) * (t0 + 0.5 / 3) - 0.2
            th = box((W + 2.2, w, 0.7), color="msn_straw" if course % 2 == 0 else "msn_hay", bevel=0.2)
            subdivide(th, 4)
            add_noise(th, 0.18, 1.6, seed=side * 7 + course)
            move(th, rot=(-side * pitch, 0, 0), loc=(0, yc, zc))
            p.append(th)
            lowy = side * (D / 2 + 1.0) * (1 - t0) + side * 0.1
            lowz = Hh + 0.2 + (D / 2 + 1.0) * math.tan(math.radians(pitch)) * t0 - 0.35
            for k in range(30):
                x = -W / 2 - 1.0 + k * (W + 2) / 29 + rnd.uniform(-0.1, 0.1)
                p.append(tube([(x, lowy, lowz + 0.25), (x + rnd.uniform(-.15, .15), lowy + side * 0.25, lowz - 0.45 - rnd.uniform(0, 0.4))],
                              [0.17, 0.03], color="msn_hay", segs=4))
    for side in (-1, 1):
        p.append(slab([(-D / 2, 0), (D / 2, 0), (0, 4.4)], 0.5, color="msn_straw", rot=(90, 0, 90), loc=(side * W / 2, 0, Hh)))
    ridge_z = Hh + 0.2 + (D / 2 + 1.0) * math.tan(math.radians(pitch))
    p.append(cyl(0.55, W + 2.4, loc=(0, 0, ridge_z - 0.1), rot=(0, 90, 0), color="msn_hay", segs=10))
    for k in range(6):
        p.append(torus(0.58, 0.06, loc=(-W / 2 + 0.5 + k * (W - 1) / 5, 0, ridge_z - 0.1), rot=(0, 90, 0), color="kelp", seg=12, seg2=4))
    pt = box((2.6, 0.08, 2.2), loc=(-3.8, -D / 2 - 0.55, 3.2), rot=(0, 6, 0), color="rust")
    p.append(pt)
    K.export_asset(p, "Straw_House", fcat("The Big Bad Wolf"), origin="bottom",
                   roblox="Anchored, enterable (door -Y). Destructible: the Wolf's breath blows it down (fracture in "
                          "Studio or swap for debris).", notes="12 x 10 footprint, ~13 tall.")


@builder
def Stick_House():
    p = []
    W, D, Hh = 12.0, 10.0, 7.5
    rnd = random.Random(5)

    def wall(a0, a1, c, z0, z1, axis):
        a = a0 + 0.2
        while a < a1 - 0.1:
            h = (z1 - z0) + rnd.uniform(-0.3, 0.6)
            r = rnd.uniform(0.12, 0.2)
            lean = rnd.uniform(-4, 4)
            if axis == "X":
                st = rod((a, c, z0 - 0.1), (a + math.sin(math.radians(lean)) * h, c + rnd.uniform(-0.1, 0.1), z0 + h), r,
                         color="bark" if rnd.random() < 0.6 else "driftwood", segs=6)
            else:
                st = rod((c, a, z0 - 0.1), (c + rnd.uniform(-0.1, 0.1), a + math.sin(math.radians(lean)) * h, z0 + h), r,
                         color="bark" if rnd.random() < 0.6 else "driftwood", segs=6)
            p.append(st)
            a += r * 2.1
        for zz in (z0 + 1.2, z0 + (z1 - z0) * 0.7):        # lashing rails
            if axis == "X":
                p.append(rod((a0, c - 0.25, zz), (a1, c - 0.25, zz + rnd.uniform(-0.2, 0.2)), 0.12, color="bark_dark"))
            else:
                p.append(rod((c - 0.25 * (1 if c > 0 else -1) * -1, a0, zz), (c - 0.25 * (1 if c > 0 else -1) * -1, a1, zz), 0.12,
                             color="bark_dark"))
    _house_shell(p, W, D, Hh, wall, door_w=3.2, door_h=6.2)
    p.append(rod((-1.8, -D / 2 - 0.2, 6.3), (1.8, -D / 2 - 0.2, 6.3), 0.18, color="bark_dark"))
    # roof of branches and dead leaves
    for side in (-1, 1):
        for k in range(16):
            x = -W / 2 - 0.8 + k * (W + 1.6) / 15
            a = V(x + rnd.uniform(-0.2, 0.2), 0, Hh + 4.4)
            b = V(x + rnd.uniform(-0.4, 0.4), side * (D / 2 + 1.3), Hh - 0.3)
            p.append(rod(a, b, rnd.uniform(0.12, 0.18), color="bark"))
        for k in range(6):
            p.append(leaf_clump((rnd.uniform(-W / 2, W / 2), side * rnd.uniform(1.5, 4.5), Hh + 2.4 - side * 0 + rnd.uniform(-0.6, 0.6)),
                                r=1.3, color="leaf_dead", seed=k + side * 10, squash=0.35))
    for side in (-1, 1):
        for k in range(7):
            x = -D / 2 + 0.6 + k * (D - 1.2) / 6
            h = 4.4 * (1 - abs(x) / (D / 2))
            p.append(rod((side * W / 2, x, Hh - 0.2), (side * W / 2, x, Hh + h), 0.14, color="bark"))
    p.append(rod((-W / 2 - 1, 0, Hh + 4.4), (W / 2 + 1, 0, Hh + 4.4), 0.22, color="bark_dark"))
    p.append(tube([(-1.5, -D / 2 - 0.3, 6.3), (-1.4, -D / 2 - 0.4, 5.2)], 0.04, color="burlap", segs=4))
    K.export_asset(p, "Stick_House", fcat("The Big Bad Wolf"), origin="bottom",
                   roblox="Anchored, enterable (door -Y). Destructible by the Wolf's breath.", notes="12 x 10 footprint.")


@builder
def Brick_House():
    p = []
    W, D, Hh = 14.0, 12.0, 9.0
    rnd = random.Random(6)
    t = 0.9

    def wall(a0, a1, c, z0, z1, axis):
        z = z0 + 0.25
        k = 0
        while z < z1:
            a = a0 + (0.55 if k % 2 else 0.0)
            pieces = []
            while a < a1 - 0.05:
                L = min(rnd.choice((1.1, 1.1, 2.2)), a1 - a)
                pieces.append((a, a + L))
                a += L
            if a0 + (0.55 if k % 2 else 0) > a0:
                pieces.insert(0, (a0, a0 + 0.55))
            for (b0, b1) in pieces:
                L = b1 - b0 - 0.06
                if L <= 0.1:
                    continue
                col = "msn_brick" if rnd.random() < 0.85 else "stone_dark"
                if axis == "X":
                    p.append(box((L, t, 0.46), loc=((b0 + b1) / 2, c + rnd.uniform(-0.02, 0.02), z), color=col))
                else:
                    p.append(box((t, L, 0.46), loc=(c + rnd.uniform(-0.02, 0.02), (b0 + b1) / 2, z), color=col))
            z += 0.5
            k += 1
    _house_shell(p, W, D, Hh, wall, door_w=3.4, door_h=7.0)
    p.append(box((W + 0.8, D + 0.8, 0.5), loc=(0, 0, 0.0), color="concrete", bevel=0.1))
    p.append(box((4.4, 1.3, 0.6), loc=(0, -D / 2, 7.3), color="concrete", bevel=0.06))                   # lintel
    # heavy door left ajar, small barred windows
    dr = box((3.2, 0.3, 6.8), loc=(1.5, 0, 3.4), color="wood_dark", bevel=0.08)
    move(dr, rot=(0, 0, -60), loc=(-1.6, -D / 2 - 0.1, 0.2))
    p.append(dr)
    for (x, y, rz) in ((-4.2, -D / 2, 0), (4.2, -D / 2, 0), (W / 2, 0, 90), (-W / 2, 2.0, 90)):
        fr = box((2.2, 1.1, 0.25), loc=(0, 0, 4.0), color="concrete")
        move(fr, rot=(0, 0, rz), loc=(x, y, 0.4))
        p.append(fr)
        gl = box((1.8, 1.0, 1.6), loc=(0, 0, 5.2), color="glass_dark")
        move(gl, rot=(0, 0, rz), loc=(x, y, 0.4))
        p.append(gl)
        for b in (-0.5, 0.0, 0.5):
            bar = cyl(0.05, 1.7, loc=(b, -0.55, 5.2), color="iron", segs=6)
            move(bar, rot=(0, 0, rz), loc=(x, y, 0.4))
            p.append(bar)
    # slate roof in rows, chimney
    for side in (-1, 1):
        for r in range(7):
            yy = side * (D / 2 + 0.9 - r * 0.95)
            zz = Hh + 0.3 + r * 0.72
            sl = box((W + 1.8, 1.25, 0.16), loc=(0, yy, zz), rot=(side * -37, 0, 0), color="stone_dark")
            p.append(sl)
    for side in (-1, 1):
        p.append(slab([(-D / 2, 0), (D / 2, 0), (0, 5.0)], t, color="msn_brick", rot=(90, 0, 90), loc=(side * W / 2, 0, Hh)))
    p.append(box((W + 2, 0.6, 0.4), loc=(0, 0, Hh + 5.3), color="stone_dark", bevel=0.06))
    p.append(box((1.8, 1.8, 5.5), loc=(4.0, 2.0, Hh + 3.4), color="msn_brick", bevel=0.05))
    p.append(box((2.1, 2.1, 0.4), loc=(4.0, 2.0, Hh + 6.2), color="concrete", bevel=0.05))
    K.export_asset(p, "Brick_House", fcat("The Big Bad Wolf"), origin="bottom",
                   roblox="Anchored, enterable final-trial arena (door -Y, 3.4 wide). Not destructible.",
                   notes="14 x 12 footprint, ~15 tall.")


# =====================================================================================================
# THE MONKEY KING - Havoc
# =====================================================================================================
@builder
def Stone_Egg_on_Boulder():
    p = []
    p.append(rock(2.6, loc=(0, 0, 1.0), color="stone", seed=21, subdiv=3, jitter=0.2, scale=(1.25, 1.0, 0.6),
                  flat_bottom=True))
    egg = lathe([(0.0, 0.0), (0.55, 0.06), (0.95, 0.4), (1.12, 1.0), (1.05, 1.6), (0.75, 2.2), (0.38, 2.5), (0.0, 2.6)],
                color="msn_egg_stone", segs=32)
    move(egg, rot=(0, 6, 0), loc=(0.2, 0.0, 2.15))
    p.append(egg)
    for i, (x, y) in enumerate(((1.8, -1.2), (-2.0, 0.8), (0.5, 1.9))):
        p.append(rock(0.35, loc=(x, y, 2.0), color="moss", seed=i + 3, subdiv=2, scale=(1.4, 1.0, 0.25)))
    K.export_asset(p, "Stone_Egg_on_Boulder", fcat("The Monkey King"), origin="bottom",
                   roblox="Anchored trigger (ordinary, no glow). Count hits on the egg part server-side; split VFX on 72.")


@builder
def Heavenly_Peach_Tree():
    p, tips = tree(height=13.0, trunk_r=0.75, col="bark_dark", leaf="leaf_dark", seed=5, branches=7, crown=0.75,
                   gnarl=0.6, spread=1.1)
    rnd = random.Random(9)
    for i, t in enumerate(tips):
        for k in range(3):
            c = t + V(rnd.uniform(-1.6, 1.6), rnd.uniform(-1.6, 1.6), rnd.uniform(-1.2, 0.2))
            if k < 2:
                p.append(sphere(0.38, loc=tuple(c), color=SB, segs=12, rings=8, scale=(1, 1, 1.1)))
                p.append(cone(0.05, 0.25, loc=tuple(c + V(0, 0, 0.4)), color="bark_dark", segs=5))
                lf = sphere(0.28, loc=tuple(c + V(0.25, 0, 0.42)), color="leaf", segs=8, rings=4, scale=(1, 0.35, 0.2))
                p.append(lf)
            else:
                for b in range(5):
                    p.append(sphere(0.14, loc=tuple(c + V(rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), rnd.uniform(-.2, .2))),
                                    color="cloth_white", segs=6, rings=4))
    p.append(ground_disc(3.0, 0.3, "dirt", seed=2, loc=(0, 0, 0.0)))
    K.export_asset(p, "Heavenly_Peach_Tree", fcat("The Monkey King"), origin="bottom",
                   roblox="Anchored, destructible (x9 on the Skyfall Isles). Glowing peaches are _Glow (Neon); "
                          "turn them off when the tree is destroyed.")


@builder
def Colossal_Hand():
    p = []
    col = "msn_porcelain"
    # open hand, palm up, fingers curling up at the tips: the final arena is the palm
    palm = skin_body([(0, 2.0, 3.0), (0, -3.5, 3.2), (0, -8.0, 3.6)], [(0, 1), (1, 2)], [(8.0, 3.2), (8.6, 3.0), (8.2, 2.8)],
                     color=col, subdiv=2, name="palm")
    p.append(palm)
    fingers = ((-6.0, 14.0, -6), (-2.0, 16.5, -2), (2.0, 15.5, 2), (5.8, 12.0, 7))
    for k, (x, L, spl) in enumerate(fingers):
        b = V(x, -9.5, 4.0)
        d = V(math.sin(math.radians(spl)), -1.0, 0).normalized()
        pts = [b, b + d * L * 0.36 + V(0, 0, 0.8), b + d * L * 0.66 + V(0, 0, 3.0), b + d * L * 0.86 + V(0, 0, 6.5)]
        r = 2.05 - 0.15 * abs(k - 1.5)
        p.append(skin_body([tuple(q) for q in pts], [(0, 1), (1, 2), (2, 3)], [r * 1.05, r, r * 0.92, r * 0.82], color=col,
                           subdiv=2, name="finger"))
        nail = sphere(r * 0.72, loc=tuple(pts[3] + d * r * 0.3 + V(0, 0, r * 0.35)), color="bone", segs=12, rings=8, scale=(1.0, 1.0, 0.3))
        orient(nail, (d * 0.9 + V(0, 0, 1.0)), pts[3] + d * r * 0.35 + V(0, 0, r * 0.25))
        p.append(nail)
        for kk in (1, 2):
            t = torus(r * 1.0, 0.14, color="stone_dark", seg=20, seg2=4)
            orient(t, pts[kk + 1] - pts[kk - 1], pts[kk])
            p.append(t)
    th = [V(8.0, -1.0, 3.6), V(12.5, -5.0, 4.6), V(14.5, -9.5, 6.8), V(14.0, -12.0, 9.5)]
    p.append(skin_body([tuple(q) for q in th], [(0, 1), (1, 2), (2, 3)], [3.0, 2.4, 2.1, 1.8], color=col, subdiv=2, name="thumb"))
    p.append(sphere(2.0, loc=(7.2, 0.0, 3.8), color=col, segs=14, rings=10, scale=(1.3, 1.6, 1.0)))
    fa = [V(0, 2.0, 3.0), V(0, 8.0, 6.0), V(0, 12.0, 14.0), V(0, 14.0, 24.0)]
    p.append(skin_body([tuple(q) for q in fa], [(0, 1), (1, 2), (2, 3)], [(7.0, 3.6), (6.2, 4.5), (5.8, 5.0), (5.8, 5.4)],
                       color=col, subdiv=2, name="arm"))
    p.append(torus(6.4, 0.6, loc=(0, 10.5, 10.5), rot=(-60, 0, 0), color="msn_gold_old", seg=28, seg2=6, scale=(1.0, 0.82, 1.0)))
    for line in ([(-6.5, -6.8, 6.1), (-2, -7.6, 6.3), (3, -7.2, 6.3), (7, -5.5, 6.0)],
                 [(-6.5, -3.0, 6.2), (-1, -3.8, 6.4), (5, -2.8, 6.3)],
                 [(5.0, 1.5, 6.1), (3.2, -1.5, 6.4), (2.2, -5.0, 6.4)]):
        p.append(tube(line, 0.2, color=SB, segs=6, smooth=4))
    rnd = random.Random(3)
    for i in range(14):
        a = i * 0.95
        p.append(ico(rnd.uniform(3.0, 4.6), loc=(math.cos(a) * 7, 14 + math.sin(a) * 4.5, 20 + rnd.uniform(-2, 4)), color="fog",
                     subdiv=2, scale=(1.3, 1.0, 0.7)))
    for q in p:
        if q.get("ak_color") == col:
            add_noise(q, 0.06, 0.3, seed=2)
    K.export_asset(p, "Colossal_Hand", fcat("The Monkey King"), origin="bottom", view=(0.9, -1.2, 0.9),
                   roblox="Anchored set piece and final arena (fight on the palm). The climb route runs inside a finger; "
                          "build that interior separately. Palm lines are _Glow (Neon).",
                   notes="~32 x 40 studs; palm ~16 wide. Scale x2-3 in Studio for a sky-filling version.")


def _monkey_head(F, nt, s):
    c = nt + V(0, -0.02 * s, 0.42 * s)
    F.add(skin_body([tuple(nt), tuple(c + V(0, 0, -0.1 * s)), tuple(c + V(0, 0.03 * s, 0.15 * s))], [(0, 1), (1, 2)],
                    [(0.17 * s, 0.17 * s), (0.32 * s, 0.34 * s), (0.27 * s, 0.28 * s)], color="fur_grey", subdiv=2, name="mh"), "Head")
    face = sphere(0.27 * s, loc=tuple(c + V(0, -0.17 * s, -0.04 * s)), color="skin_tan", segs=14, rings=10, scale=(0.95, 0.6, 1.0))
    F.add(face, "Head")
    F.add(skin_body([tuple(c + V(0, -0.24 * s, -0.12 * s)), tuple(c + V(0, -0.42 * s, -0.18 * s))], [(0, 1)],
                    [(0.16 * s, 0.13 * s), (0.13 * s, 0.1 * s)], color="skin_tan", subdiv=2, name="muzzle"), "Head")
    F.add(sphere(0.24 * s, loc=tuple(c + V(0, -0.2 * s, 0.13 * s)), color="skin_tan", segs=10, rings=6, scale=(1.2, 0.5, 0.35)), "Head")
    for x in (-1, 1):
        F.add(sphere(0.05 * s, loc=tuple(c + V(x * 0.11 * s, -0.37 * s, 0.05 * s)), color=SB, segs=8, rings=6), "Head")
        F.add(sphere(0.13 * s, loc=tuple(c + V(x * 0.33 * s, 0.0, 0.0)), color="skin_tan", segs=8, rings=6, scale=(0.4, 0.9, 1.1)), "Head")
        for k in range(4):                                        # side whiskers / fur ruff
            F.add(cone(0.06 * s, 0.3 * s, loc=tuple(c + V(x * 0.3 * s, -0.08 * s + k * 0.08 * s, -0.12 * s - k * 0.05 * s)),
                       rot=(0, x * (80 + k * 10), 0), color="fur_grey", segs=5), "Head")
    # the golden fillet
    F.add(torus(0.33 * s, 0.035 * s, loc=tuple(c + V(0, -0.01 * s, 0.14 * s)), rot=(-8, 0, 0), color="msn_gold_old", seg=26, seg2=5,
                scale=(1.0, 1.08, 1.0)), "Head")
    F.add(sphere(0.06 * s, loc=tuple(c + V(0, -0.36 * s, 0.17 * s)), color="msn_gold_old", segs=8, rings=6), "Head")
    F.j["head_c"] = c


@builder
def The_Monkey_King():
    s = 5.6 / 6
    F = humanoid(H=5.6, shoulders=1.05, girth=0.95, hunch=6, skin="fur_grey", shirt="fur_grey", pants="cloth_brown",
                 shoes="leather_dark", hand_col="skin_tan", head=_monkey_head, arm_l=(35, 20, 30), arm_r=(18, 40, 55),
                 leg_l=(12, 10, 18), leg_r=(8, -8, 10), fists=(False, True), seed=4, arm_len=1.1)
    j = F.j
    # scale vest of hammered scrap plates over the chest
    for r in range(4):
        for c in range(7):
            a = math.radians(-70 + c * 23)
            z = j["chest"].z + 0.5 * s - r * 0.3 * s
            rr = (0.66 - 0.04 * r) * s
            p = V(math.sin(a) * rr, -math.cos(a) * rr * 0.68 + j["chest"].y, z)
            F.add(box((0.24 * s, 0.05 * s, 0.3 * s), loc=tuple(p), rot=(10, 0, math.degrees(a)), color="steel_dark" if (r + c) % 3 else "rust"), "UpperTorso")
    F.add(torus(1.0, 0.11 * s, loc=(0, j["waist"].y, j["waist"].z - 0.15 * s), color="msn_red_hood", seg=24, seg2=6,
                scale=(0.62 * s, 0.45 * s, 1)), "LowerTorso")
    F.add(cloth_strips([tuple(V(0.3 * s, j["waist"].y - 0.4 * s, j["waist"].z - 0.2 * s)), tuple(V(0.45 * s, j["waist"].y - 0.3 * s, j["waist"].z - 0.2 * s))],
                       length=1.3 * s, width=0.12 * s, color="msn_red_hood", seed=2, dir=(0.2, -0.2, -1)), "LowerTorso")
    for nm in ("L", "R"):                                             # wraps on the shins
        for k in range(4):
            F.add(torus(0.2 * s, 0.04 * s, loc=tuple(j["knee" + nm].lerp(j["ankle" + nm], 0.3 + k * 0.17)), color="canvas", seg=12, seg2=4),
                  ("Left" if nm == "L" else "Right") + "LowerLeg")
    # tail: long, curling up behind
    t0 = j["pelvis"] + V(0, 0.45 * s, 0.1 * s)
    tail = tube([tuple(t0), tuple(t0 + V(0.2 * s, 0.9 * s, -0.6 * s)), tuple(t0 + V(0.5 * s, 1.6 * s, 0.2 * s)),
                 tuple(t0 + V(0.6 * s, 1.5 * s, 1.4 * s)), tuple(t0 + V(0.3 * s, 1.0 * s, 1.8 * s))],
                [0.12 * s, 0.1 * s, 0.09 * s, 0.07 * s, 0.04 * s], color="fur_grey", segs=8, smooth=4)
    F.add(tail, "LowerTorso")
    # staff: rebar-cored iron pole with gold-banded ends, held upright
    g = grip_point(F, "R")
    st = []
    st.append(cyl(0.11 * s, 7.4 * s, loc=(0, 0, 0.6 * s), color="iron", segs=12))
    for zz in (-3.0, 4.2):
        st.append(cyl(0.16 * s, 0.6 * s, loc=(0, 0, zz * s), color="msn_gold_old", segs=12))
        st.append(torus(0.16 * s, 0.03 * s, loc=(0, 0, (zz + 0.32) * s), color=SB, seg=14, seg2=4))
    for o in st:
        move(o, rot=(-12, 8, 0), loc=tuple(g))
    F.add(st, "RightHand")
    export_fig(F, "The_Monkey_King", fcat("The Monkey King"),
               "Rigged final-trial boss (R15 bones + tail on LowerTorso). Eyes and staff rings are _Glow (Neon). "
               "Extend the staff part along its axis for the 40-stud Ruyi sweep.")


# =====================================================================================================
# THE BOY WHO CRIED WOLF - Nobody Came
# =====================================================================================================
@builder
def Emergency_Siren_Tower():
    p = []
    Hh = 33.0
    base, top = 2.6, 1.0
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]

    def at(c, z):
        t = z / Hh
        r = base + (top - base) * t
        return V(c[0] * r, c[1] * r, z)
    for c in corners:
        p.append(rod(at(c, 0), at(c, Hh), 0.16, color="rust", segs=8))
        p.append(box((1.0, 1.0, 0.8), loc=tuple(at(c, 0) + V(0, 0, 0.1)), color="concrete", bevel=0.06))
    lv = [0.0, 4.5, 9.0, 13.5, 18.0, 22.5, 27.0, 31.0, Hh]
    for i in range(len(lv) - 1):
        for k in range(4):
            c0, c1 = corners[k], corners[(k + 1) % 4]
            p.append(rod(at(c0, lv[i]), at(c1, lv[i + 1]), 0.07, color="rust" if (i + k) % 3 else "rust_dark", segs=6))
            p.append(rod(at(c1, lv[i]), at(c0, lv[i + 1]), 0.07, color="rust", segs=6))
            p.append(rod(at(c0, lv[i + 1]), at(c1, lv[i + 1]), 0.08, color="rust_dark", segs=6))
    for k in range(int(Hh / 0.9)):                                                     # ladder
        z = 0.6 + k * 0.9
        a = at((1, -1), z) + V(0.3, -0.3, 0)
        p.append(rod(a + V(-0.35, -0.35, 0), a + V(0.35, 0.35, 0), 0.035, color="steel_dark", segs=5))
    p.append(box((3.2, 3.2, 0.25), loc=(0, 0, Hh + 0.1), color="steel_dark", bevel=0.04))      # platform
    for c in corners:
        p.append(cyl(0.05, 1.2, loc=(c[0] * 1.5, c[1] * 1.5, Hh + 0.75), color="rust", segs=6))
    for k in range(4):
        c0, c1 = corners[k], corners[(k + 1) % 4]
        p.append(rod((c0[0] * 1.5, c0[1] * 1.5, Hh + 1.3), (c1[0] * 1.5, c1[1] * 1.5, Hh + 1.3), 0.05, color="rust", segs=6))
    # siren head: a drum with six flared horns, faded yellow
    p.append(cyl(0.7, 1.6, loc=(0, 0, Hh + 1.2), color="paint_yellow", segs=16))
    p.append(cone(0.75, 0.5, loc=(0, 0, Hh + 2.25), color="paint_yellow", segs=16))
    for k in range(6):
        a = k * 60
        h = lathe([(0.25, 0.0), (0.3, 0.6), (0.5, 1.1), (0.85, 1.45), (0.8, 1.5), (0.25, 0.1)], color="paint_yellow", segs=14)
        move(h, rot=(0, 90, a), loc=(0, 0, Hh + 1.2 + (0.35 if k % 2 else -0.15)))
        p.append(h)
    # antenna mast with a small dish
    p.append(cyl(0.12, 5.5, loc=(0, 0, Hh + 5.0), color="steel", segs=8))
    p.append(lathe([(0.0, 0.0), (0.6, 0.2), (0.9, 0.45), (0.85, 0.5), (0.0, 0.25)], color="steel_light", segs=16,
                   loc=(0.45, 0, Hh + 5.5), rot=(0, 90, 0)))
    p.append(cone(0.09, 1.2, loc=(0, 0, Hh + 8.3), color="steel", segs=6))
    # hand-crank box at the base with conduit up the leg
    p.append(box((0.9, 0.6, 1.3), loc=(-1.5, -3.0, 1.4), color="paint_yellow", bevel=0.06))
    p.append(rod((-1.5, -3.0, 0.0), (-1.5, -3.0, 0.8), 0.12, color="steel_dark"))
    p.append(rod((-1.5, -3.35, 1.5), (-1.5, -3.6, 1.5), 0.05, color="steel"))
    p.append(rod((-1.5, -3.6, 1.5), (-1.5, -3.6, 1.0), 0.05, color="steel"))
    p.append(cyl(0.08, 0.3, loc=(-1.5, -3.75, 1.0), rot=(90, 0, 0), color="plastic_black", segs=8))
    p.append(tube([(-1.5, -2.75, 1.9), (-1.9, -2.2, 3.0), (-2.4, -2.4, 6.0), (-2.2, -2.2, 12.0)], 0.06, color="rubber", segs=5, smooth=2))
    K.export_asset(p, "Emergency_Siren_Tower", fcat("The Boy Who Cried Wolf"), origin="bottom",
                   roblox="Anchored trigger landmark on the Coast hills (no glow). Crank box at the base sounds the siren; "
                          "climb the ladder for the final broadcast.", notes="~42 tall, 5.2 x 5.2 base.")


def _sheep_head(F, nt, s):
    c = nt + V(0, -0.3 * s, 0.05 * s)
    tip = c + V(0, -0.45 * s, -0.25 * s)
    F.add(skin_body([tuple(nt), tuple(c), tuple(tip)], [(0, 1), (1, 2)], [(0.24 * s, 0.26 * s), (0.25 * s, 0.27 * s), (0.15 * s, 0.15 * s)],
                    color="msn_ghost", subdiv=2, name="shd"), "Head")
    for x in (-1, 1):
        F.add(sphere(0.05 * s, loc=tuple(c + V(x * 0.19 * s, -0.18 * s, 0.08 * s)), color=SB, segs=8, rings=6), "Head")
        F.add(sphere(0.15 * s, loc=tuple(c + V(x * 0.32 * s, 0.05 * s, 0.05 * s)), color="msn_ghost", segs=8, rings=6,
                     scale=(1.3, 0.5, 0.45), rot=(0, x * -20, 0)), "Head")
    for k in range(6):
        F.add(ico(0.15 * s, loc=tuple(c + V((k % 3 - 1) * 0.12 * s, 0.05 * s, 0.22 * s + (k // 3) * 0.06 * s)), color="msn_wool_ghost",
                  subdiv=1), "Head")
    F.j["snout"] = tip
    F.j["head_c"] = c


@builder
def Ghost_Sheep():
    F = quadruped(L=2.6, H=1.9, W=1.2, fur="msn_wool_ghost", leg_col="msn_ghost", eyes=SB, head=_sheep_head, tail=0.25,
                  chest=1.35, leg_t=0.6, lumpy=0.0, seed=3, neck_up=0.3, belly=1.2, crouch=0.2)
    s = 2.0 / 3.0
    j = F.j
    rnd = random.Random(2)
    wool = []
    for i in range(38):                                          # wool puffs
        t = rnd.random()
        c = j["hips"].lerp(j["chest"], t)
        a = rnd.uniform(-math.pi * 0.85, math.pi * 0.85)
        r = 0.75 * s
        wool.append(ico(rnd.uniform(0.25, 0.36) * s * 1.6, loc=tuple(c + V(math.sin(a) * r, rnd.uniform(-0.2, 0.2), math.cos(a) * r * 0.85)),
                        color="msn_wool_ghost", subdiv=1))
    F.add(wool, "Spine")
    export_fig(F, "Ghost_Sheep", fcat("The Boy Who Cried Wolf"),
               "Rigged (quadruped bones). Ghostly flock member: set ~0.3 Transparency in Studio. Eyes are _Glow (Neon). "
               "Physics body for the defend-the-flock stage.")


@builder
def Ashborn_Alpha():
    F = quadruped(L=10.5, H=8.0, W=1.15, fur="fur_dark", leg_col="fur_dark", eyes=SB, head="wolf", tail=0.8, chest=1.15,
                  leg_t=1.3, lumpy=0.12, seed=21, neck_up=0.35, head_scale=1.15, stride=0.6, tail_r=1.2, crouch=0.15)
    s = 8.0 / 3.0
    j = F.j
    rnd = random.Random(7)
    # ash crust plates and bone spurs along the back (Ashborn mutation)
    for i in range(14):
        t = i / 13
        c = j["neck1"].lerp(j["hips"], t)
        for sx in (-1, 1):
            if rnd.random() < 0.75:
                F.add(rock(rnd.uniform(0.35, 0.6) * s, loc=tuple(c + V(sx * rnd.uniform(0.25, 0.5) * s, 0, 0.55 * s)),
                           color="ash_dark" if rnd.random() < 0.6 else "charcoal", seed=i * 3 + sx, subdiv=2, jitter=0.3,
                           scale=(1.0, 1.3, 0.45)), "Spine" if t > 0.5 else "Chest")
        if i % 2 == 0:
            F.add(cone(0.18 * s, 0.9 * s * (1.2 - t * 0.5), loc=tuple(c + V(0, 0, 0.75 * s)), rot=(-40, 0, 0), color="bone_dark", segs=6),
                  "Spine" if t > 0.5 else "Chest")
    for nm in ("L", "R"):                                        # ash crust on the forelegs
        for k in range(3):
            F.add(rock(0.3 * s, loc=tuple(j["FE" + nm].lerp(j["FW" + nm], k * 0.35) + V(0, -0.15 * s, 0)), color="ash_dark",
                       seed=k + (5 if nm == "L" else 9), subdiv=2, jitter=0.25, scale=(1.0, 0.7, 1.3)), "LegF%s_Lower" % nm)
    # glowing scar across the muzzle and torn ear
    hc = j["head_c"]
    F.add(tube([tuple(hc + V(-0.35 * s, -0.25 * s, 0.25 * s)), tuple(hc + V(0.05 * s, -0.55 * s, 0.2 * s)),
                tuple(hc + V(0.3 * s, -0.8 * s, 0.05 * s))], 0.05 * s, color=SB, segs=5, smooth=2), "Head")
    export_fig(F, "Ashborn_Alpha", fcat("The Boy Who Cried Wolf"),
               "Rigged final-trial boss, truck-sized (~16 studs long). Quadruped bones. Eyes/scar are _Glow (Neon).")


# =====================================================================================================
# BABA YAGA - The Hut That Turns
# =====================================================================================================
@builder
def Baba_Yaga():
    s = 5.3 / 6
    F = humanoid(H=5.3, shoulders=0.9, hips=1.1, hunch=28, skin="skin_tan", shirt="cloth_brown", pants="cloth_black",
                 shoes="leather_dark", robe="cloth_black", robe_flare=1.15, arm_l=(14, 15, 40), arm_r=(16, 35, 50),
                 eyes=SB, hair=None, nose=2.0, lumpy=0.015, fists=(False, True), seed=3)
    j = F.j
    c = j["head_c"]
    hood(F, s, "msn_red_hood", depth=1.05)
    F.add(sphere(0.12 * s, loc=tuple(c + V(0, -0.22 * s, -0.4 * s)), color="msn_red_hood", segs=8, rings=6), "Head")
    for i, (a, l) in enumerate(((-0.9, 0.8), (-0.55, 1.0), (0.5, 0.95), (0.85, 0.75), (1.2, 0.6))):
        st = c + V(math.sin(a) * 0.34 * s, -0.05 * s, -0.05 * s)
        en = st + V(math.sin(a) * 0.3 * s, 0.15 * s, -l * s)
        F.add(tube([tuple(st), tuple(st.lerp(en, 0.5) + V(math.sin(a) * 0.08 * s, 0, 0)), tuple(en)],
                   [0.055 * s, 0.04 * s, 0.01 * s], color="fur_white", segs=5, smooth=2), "Head")
    for x in (-0.05, 0.0, 0.05):                                        # iron teeth
        F.add(box((0.035 * s, 0.03 * s, 0.07 * s), loc=tuple(c + V(x * s, -0.3 * s, -0.18 * s)), color="iron"), "Head")
    F.add(sphere(0.035 * s, loc=tuple(c + V(0.09 * s, -0.36 * s, -0.03 * s)), color="skin_tan", segs=6, rings=4), "Head")
    cloak(F, s, "cloth_grey", length=2.3 * s, width=2.2, flare=0.3, wrap=0.8, seed=2)
    F.add(box((0.5 * s, 0.05 * s, 0.4 * s), loc=tuple(j["chest"] + V(0.25 * s, 0.75 * s, -0.5 * s)), rot=(20, 0, 4), color="burlap"), "UpperTorso")
    F.add(cloth(1.0 * s, 1.9 * s, nx=6, ny=8, color="canvas", thickness=0.04 * s,
                shape=lambda u, v: (0, -0.12 * s * math.sin(u * math.pi) - 0.2 * s * v, 0),
                loc=tuple(V(0, j["waist"].y - 0.6 * s, j["waist"].z - 0.05 * s))), "LowerTorso")
    belt(F, s, col="kelp", buckle=None, rx=0.6 * s, ry=0.48 * s)
    # string of small bird skulls and bone beads
    nk = j["neck"] + V(0, -0.02 * s, -0.18 * s)
    for i in range(7):
        a = math.pi * (0.2 + 0.6 * i / 6)
        pnt = nk + V(math.cos(a) * 0.36 * s, -math.sin(a) * 0.33 * s, -math.sin(a) * 0.22 * s)
        F.add(sphere(0.06 * s if i % 2 else 0.04 * s, loc=tuple(pnt), color="bone", segs=8, rings=6, scale=(1, 1, 1.2)), "UpperTorso")
    F.add(tube([tuple(nk + V(-0.36 * s, -0.1 * s, 0.05 * s)), tuple(nk + V(0, -0.36 * s, -0.22 * s)),
                tuple(nk + V(0.36 * s, -0.1 * s, 0.05 * s))], 0.012 * s, color="leather_dark", segs=4, smooth=3), "UpperTorso")
    g = grip_point(F, "R")
    pest = lathe([(0.0, -1.2), (0.18, -1.15), (0.22, -0.9), (0.1, -0.6), (0.08, 0.6), (0.1, 0.75), (0.0, 0.8)],
                 color="wood_dark", segs=12)
    move(pest, rot=(-25, 0, 0), loc=tuple(g))
    F.add(pest, "RightHand")
    export_fig(F, "Baba_Yaga", fcat("Baba Yaga"),
               "Rigged final-trial boss (R15 bones), hunched, faces -Y. Eyes are _Glow (Neon). Pestle bound to "
               "RightHand. Pair with Flying_Mortar for her flying phase.")


@builder
def Flying_Mortar():
    p = []
    bowl = lathe([(0.0, 0.25), (0.95, 0.2), (1.25, 0.6), (1.45, 1.6), (1.5, 2.6), (1.62, 2.72), (1.55, 2.82),
                  (1.3, 2.8), (1.25, 2.4), (1.1, 1.2), (0.0, 1.0)], color="stone", segs=28)
    add_noise(bowl, 0.04, 2.0, seed=4)
    p.append(bowl)
    p.append(lathe([(0.0, 0.0), (0.7, 0.0), (0.95, 0.25), (0.0, 0.3)], color="stone_dark", segs=20))
    for z, r in ((0.75, 1.34), (2.0, 1.52)):
        p.append(torus(r, 0.07, loc=(0, 0, z), color="rust", seg=32, seg2=6))
        for i in range(10):
            a = 2 * math.pi * i / 10
            p.append(cyl(0.05, 0.08, loc=(math.cos(a) * (r + 0.06), math.sin(a) * (r + 0.06), z),
                         rot=(0, 90, math.degrees(a)), color="steel_dark", segs=6))
    for i in range(8):                                                   # flight runes
        a = 2 * math.pi * (i + 0.5) / 8
        p.append(box((0.08, 0.03, 0.22), loc=(math.cos(a) * 1.49, math.sin(a) * 1.49, 1.4), rot=(0, 0, math.degrees(a) + 90), color=SB))
    pest = lathe([(0.0, -0.1), (0.25, 0.0), (0.3, 0.35), (0.14, 0.7), (0.1, 2.6), (0.13, 2.8), (0.0, 2.9)],
                 color="wood_dark", segs=14)
    move(pest, rot=(18, -14, 0), loc=(0.3, 0.2, 0.95))
    p.append(pest)
    # old push-broom lashed along the side
    a, b = V(1.45, -0.9, 0.6), V(1.0, 1.6, 3.9)
    p.append(rod(a, b, 0.06, color="wood_light"))
    hd = box((0.32, 0.3, 1.0), color="wood", bevel=0.04)
    orient(hd, b - a, a + (a - b).normalized() * 0.1)
    p.append(hd)
    d = (a - b).normalized()
    for i in range(10):
        st = a + V(0, 0, -0.45 + i * 0.1)
        p.append(rod(st, st + d * 0.55 + V(0.05, 0, 0), 0.025, color="msn_straw", segs=4))
    for t in (0.3, 0.7):
        p.append(torus(0.1, 0.03, loc=tuple(a.lerp(b, t)), color="kelp", seg=8, seg2=4))
    K.export_asset(p, "Flying_Mortar", fcat("Baba Yaga"), origin="bottom",
                   roblox="Mount for Baba Yaga's flight phase; the broom sweeps the trail. Rune band is _Glow (Neon).")


@builder
def Hut_on_Chicken_Legs():
    F = Fig()
    lift = 12.0
    hx, hy, hz = 10.0, 8.5, 7.0
    bz = lift
    F.add(box((hx + 0.6, hy + 0.6, 0.8), loc=(0, 0, bz + 0.2), color="wood_dark", bevel=0.1), "Body")
    logs = []
    for k in range(9):
        z = bz + 0.9 + k * 0.72
        for (x, y, L, rot) in ((0, -hy / 2, hx + 0.8, (0, 90, 0)), (0, hy / 2, hx + 0.8, (0, 90, 0)),
                               (-hx / 2, 0, hy + 0.8, (90, 0, 0)), (hx / 2, 0, hy + 0.8, (90, 0, 0))):
            logs.append(cyl(0.38, L, loc=(x, y, z + (0.36 if rot[0] else 0)), rot=rot,
                            color="wood" if k % 3 else "driftwood", segs=10))
    F.add(logs, "Body")
    F.add(box((hx - 0.2, hy - 0.2, hz), loc=(0, 0, bz + 0.6 + hz / 2), color="wood_dark"), "Body")
    roof = []
    pitch = 36
    ridge = bz + hz + 4.0
    half = hy / 2 + 1.0
    slope_len = half / math.cos(math.radians(pitch))
    for side in (-1, 1):
        for i in range(15):
            x = -hx / 2 - 1.0 + i * (hx + 2.0) / 14
            r = cyl(0.12, slope_len, loc=(0, 0, 0), rot=(90, 0, 0), color="rust" if i % 4 else "rust_dark", segs=6)
            move(r, rot=(-side * pitch, 0, 0), loc=(x, side * half / 2, ridge - math.tan(math.radians(pitch)) * half / 2 + 0.12))
            roof.append(r)
        sh = box((hx + 2.1, slope_len, 0.08), color="rust_dark")
        move(sh, rot=(-side * pitch, 0, 0), loc=(0, side * half / 2, ridge - math.tan(math.radians(pitch)) * half / 2))
        roof.append(sh)
    for side in (-1, 1):
        roof.append(slab([(-hy / 2 - 0.2, 0), (hy / 2 + 0.2, 0), (0, ridge - (bz + hz + 0.7))], 0.3, color="wood",
                         rot=(90, 0, 90), loc=(side * (hx / 2 + 0.1), 0, bz + hz + 0.7)))
    roof.append(cyl(0.3, hx + 2.3, loc=(0, 0, ridge + 0.2), rot=(0, 90, 0), color="wood_dark", segs=10))
    F.add(roof, "Body")
    for x in (-4.5, 0, 4.5):
        F.add(sphere(0.42, loc=(x, 0, ridge + 0.75), color="bone", segs=12, rings=8, scale=(1, 1.15, 1)), "Body")
        for ex in (-0.15, 0.15):
            F.add(sphere(0.1, loc=(x + ex, -0.42, ridge + 0.8), color="soot", segs=6, rings=4), "Body")
    F.add(cyl(0.35, 4.0, loc=(3.2, 2.2, ridge), color="rust_dark", segs=12), "Body")
    F.add(cone(0.7, 0.6, loc=(3.2, 2.2, ridge + 2.2), color="rust", segs=12), "Body")
    F.add(box((2.6, 0.25, 4.6), loc=(-1.5, -hy / 2 - 0.45, bz + 3.2), color="msn_cream_paint", bevel=0.15), "Body")
    F.add(box((1.4, 0.1, 1.2), loc=(-1.5, -hy / 2 - 0.6, bz + 4.4), color="glass_dark", bevel=0.05), "Body")
    F.add(cyl(0.1, 0.5, loc=(-0.5, -hy / 2 - 0.65, bz + 3.0), rot=(90, 0, 0), color="chrome", segs=8), "Body")
    for (x, y, ry) in ((3.0, -hy / 2 - 0.4, 0), (hx / 2 + 0.4, 0.5, 90), (-hx / 2 - 0.4, 1.0, 90)):
        w = box((2.0, 0.2, 1.8), color=SB)
        move(w, rot=(0, 0, ry), loc=(x, y, bz + 4.5))
        F.add(w, "Body")
        for sx in (-1, 1):
            sh = box((1.0, 0.15, 2.2), loc=(sx * 1.55, -0.12, 0), rot=(0, 0, sx * 20), color="wood", bevel=0.05)
            move(sh, rot=(0, 0, ry), loc=(x, y, bz + 4.5))
            F.add(sh, "Body")
    for (x, y, z, ry) in ((3.6, -hy / 2 - 0.42, bz + 2.0, 0), (-hx / 2 - 0.42, -2.0, bz + 3.0, 90), (hx / 2 + 0.42, -2.6, bz + 2.2, 90)):
        pt = box((1.6, 0.06, 1.2), rot=(0, 7, 0), color="steel_dark")
        move(pt, rot=(0, 0, ry), loc=(x, y, z))
        F.add(pt, "Body")
    rnd = random.Random(5)
    fe = []
    for i in range(30):                                      # feathered underside
        a = 2 * math.pi * i / 30
        st = V(math.cos(a) * 3.2, math.sin(a) * 2.6, lift + 0.1)
        en = st + V(math.cos(a) * 0.5, math.sin(a) * 0.5, -rnd.uniform(1.4, 2.4))
        fe.append(tube([tuple(st), tuple(en)], [0.42, 0.02], color="feather", segs=5, flat=0.2))
    F.add(fe, "Body")
    for side, nm in ((1, "Left"), (-1, "Right")):
        hip = V(side * 2.4, 0.3, lift + 0.2)
        knee = V(side * 2.9, -2.2, lift * 0.58)
        ankle = V(side * 2.6, 1.1, 1.8)
        foot = V(side * 2.6, -1.2, 0.35)
        F.add(skin_body([tuple(hip), tuple(hip.lerp(knee, 0.5) + V(0, 0.4, 0)), tuple(knee)], [(0, 1), (1, 2)],
                        [1.75, 1.85, 0.8], color="feather", subdiv=2, lumpy=0.08, seed=side + 2, name="thigh"))
        for k in range(10):                                  # drumstick feathers
            a = k * 0.63
            st = hip.lerp(knee, 0.45) + V(math.cos(a) * 1.5, math.sin(a) * 1.4, -0.4)
            F.add(tube([tuple(st), tuple(st + V(math.cos(a) * 0.4, math.sin(a) * 0.4, -1.6))], [0.35, 0.02], color="feather",
                       segs=5, flat=0.25), nm + "UpperLeg")
        F.add(skin_body([tuple(knee), tuple(knee.lerp(ankle, 0.5)), tuple(ankle)], [(0, 1), (1, 2)], [0.9, 0.7, 0.72],
                        color="msn_peach", subdiv=2, lumpy=0.02, name="shin"))
        for k in range(10):
            pnt = knee.lerp(ankle, 0.12 + k * 0.085)
            t = torus(0.6, 0.07, color="bone_dark", seg=14, seg2=4)
            orient(t, ankle - knee, pnt)
            F.add(t, nm + "LowerLeg")
        F.add(sphere(0.8, loc=tuple(ankle), color="msn_peach", segs=12, rings=8), nm + "Foot")
        toes = []
        for ta in (-38, 0, 38, 180):
            d = V(math.sin(math.radians(ta)), -math.cos(math.radians(ta)), 0)
            L = 1.6 if ta == 180 else 3.4
            t1 = V(ankle.x, ankle.y, 0.45) + d * L * 0.55
            t2 = V(ankle.x, ankle.y, 0.25) + d * L
            toes.append(skin_body([tuple(ankle), tuple(t1), tuple(t2)], [(0, 1), (1, 2)], [0.5, 0.38, 0.22], color="msn_peach",
                                  subdiv=1, name="toe"))
            cl = cone(0.22, 0.95, color="horn", segs=8)
            orient(cl, d + V(0, 0, -0.5), t2 + d * 0.3)
            toes.append(cl)
        F.add(toes, nm + "Foot")
        F.bone(nm + "UpperLeg", hip, knee, "Body")
        F.bone(nm + "LowerLeg", knee, ankle, nm + "UpperLeg")
        F.bone(nm + "Foot", ankle, foot, nm + "LowerLeg")
    F.bones.insert(0, ("Body", (0, 0, lift + 0.2), (0, 0, lift + hz), None))
    K.export_asset(F.parts, "Hut_on_Chicken_Legs", fcat("Baba Yaga"), origin="bottom", rig=F.rig(),
                   roblox="Rigged walking hut (Body + two 3-bone legs). Kneel = fold UpperLeg/LowerLeg. Windows are "
                          "_Glow (Neon). The moving-house boss arena interior is a separate room.",
                   notes="About 25 studs tall; door faces -Y.")


@builder
def Skull_Lantern():
    p = []
    p.append(cyl(0.09, 4.2, loc=(0, 0, 0.6), color="wood_dark", segs=10))
    for k in range(5):
        p.append(torus(0.1, 0.03, loc=(0, 0, -0.5 + k * 0.12), color="leather_dark", seg=10, seg2=4))
    for side in (-1, 1):                                              # forked top cradling the skull
        p.append(tube([(0, 0, 2.6), (side * 0.25, 0, 2.9), (side * 0.38, 0, 3.4), (side * 0.3, 0.0, 3.7)],
                      [0.08, 0.07, 0.06, 0.04], color="wood_dark", segs=8, smooth=2))
    sk = V(0, 0, 3.35)
    cr = sphere(0.36, loc=tuple(sk + V(0, 0.04, 0.08)), color="bone", segs=16, rings=12, scale=(0.9, 1.05, 0.95))
    p.append(cr)
    p.append(sphere(0.25, loc=tuple(sk + V(0, -0.18, -0.15)), color="bone", segs=12, rings=8, scale=(1.0, 0.9, 0.9)))
    for x in (-0.13, 0.13):
        p.append(sphere(0.095, loc=tuple(sk + V(x, -0.28, 0.02)), color="soot", segs=10, rings=6, scale=(1, 0.6, 1)))
        p.append(sphere(0.06, loc=tuple(sk + V(x, -0.27, 0.02)), color=SB, segs=8, rings=6))
    p.append(cone(0.05, 0.1, loc=tuple(sk + V(0, -0.37, -0.1)), rot=(180, 0, 0), color="soot", segs=6))
    for k in range(6):
        p.append(box((0.04, 0.03, 0.07), loc=tuple(sk + V(-0.1 + k * 0.04, -0.37, -0.24)), color="tooth"))
    p.append(cyl(0.05, 0.12, loc=tuple(sk + V(0, 0, 0.45)), color="msn_wax", segs=8))
    p.append(flame(tuple(sk + V(0, 0, 0.5)), h=0.3, r=0.06, color=SB))
    for k in range(3):
        p.append(cone(0.03, 0.2, loc=tuple(sk + V(-0.12 + k * 0.12, 0.05, 0.38)), rot=(180, 0, 0), color="msn_wax", segs=5))
    K.export_asset(p, "Skull_Lantern", fcat("Baba Yaga"), origin=(0, 0, 0), tex=512,
                   roblox="Carried mission item (staff convention: grip at origin, along +Z). Eye-light and flame are "
                          "_Glow (Neon); turn off when the player sprints.")


@builder
def Frozen_Boy_in_Ice():
    p = []
    F = humanoid(H=4.4, shoulders=0.95, skin="msn_frost_skin", shirt="cloth_blue", pants="cloth_grey", shoes="leather_dark",
                 hair="cap", hair_col="fur_dark", eyes="ink", arm_l=(25, -10, 20), arm_r=(20, 15, 60), leg_l=(6, 0, 5),
                 leg_r=(4, 10, 25), seed=6)
    s = 4.4 / 6
    F.add(cloth(1.4 * s, 0.9 * s, nx=6, ny=4, color="cloth_red", thickness=0.04 * s,
                shape=lambda u, v: (0, -0.25 * s * math.sin(u * math.pi), 0), loc=tuple(F.j["neck"] + V(0, -0.15 * s, 0.05 * s))))
    for o in F.parts:                     # lie him on his back, face up, sunk into the lake
        move(o, rot=(-90, 0, 0), loc=(0, -2.2, 0.75))
    p += F.parts
    slabi = box((8.0, 5.0, 1.4), loc=(0, 0, 0.55), color="msn_ice_clear", bevel=0.3, segments=3)
    subdivide(slabi, 3)
    add_noise(slabi, 0.08, 0.8, seed=3)
    p.append(slabi)
    rnd = random.Random(4)
    for i in range(14):                   # ice crust and shards over his legs and chest
        x = rnd.uniform(-0.9, 0.9)
        y = rnd.uniform(-2.4, 1.6)
        p.append(rock(rnd.uniform(0.35, 0.7), loc=(x, y, 1.35), color="ice" if i % 3 else "frost", seed=i, subdiv=2, jitter=0.35,
                      scale=(1.0, 1.3, 0.45)))
    for i in range(7):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(1.8, 3.4)
        c = cone(rnd.uniform(0.15, 0.3), rnd.uniform(0.6, 1.4), color="ice_dark", segs=6)
        move(c, rot=(rnd.uniform(-35, 35), rnd.uniform(-35, 35), 0), loc=(math.cos(a) * r, math.sin(a) * r * 0.6, 1.2))
        p.append(c)
    for (a, b) in (((-3.5, -1.8), (-1.0, -0.6)), ((1.0, 0.8), (3.6, 2.0)), ((-0.5, 1.9), (-2.8, 2.3))):
        p.append(tube([(a[0], a[1], 1.27), ((a[0] + b[0]) / 2 + 0.3, (a[1] + b[1]) / 2, 1.27), (b[0], b[1], 1.27)], 0.03,
                      color="frost", segs=4))
    K.export_asset(p, "Frozen_Boy_in_Ice", fcat("The Snow Queen"), origin="bottom",
                   roblox="Anchored trigger set into the lake ice (no glow). Lay the rose on the slab during an Aurora.")


@builder
def Rootwild_Rose():
    p = []
    p.append(tube([(0, 0.55, 0), (0.03, 0.2, 0.01), (-0.02, -0.15, 0.0), (0, -0.45, 0.02)], [0.022, 0.024, 0.024, 0.02],
                  color="leaf_dark", segs=6, smooth=3))
    for k, (y, side) in enumerate(((0.35, 1), (0.05, -1), (-0.25, 1))):
        p.append(cone(0.018, 0.06, loc=(side * 0.03, y, 0.0), rot=(0, side * 90, 0), color="thorn", segs=4))
    for k, (y, side) in enumerate(((0.2, 1), (-0.05, -1))):
        lf = sphere(0.09, loc=(side * 0.1, y, 0.01), color="leaf_dark", segs=8, rings=4, scale=(1.0, 0.55, 0.12), rot=(0, 0, side * 30))
        p.append(lf)
    p.append(cone(0.06, 0.1, loc=(0, -0.48, 0.02), rot=(90, 0, 0), color="leaf_dark", segs=6))
    rnd = random.Random(2)
    for ring, (n, r, h) in enumerate(((5, 0.1, 0.12), (5, 0.075, 0.1), (4, 0.05, 0.09))):
        for k in range(n):
            a = 2 * math.pi * k / n + ring * 0.6
            pet = sphere(0.08 - ring * 0.012, loc=(math.cos(a) * r * 0.6, -0.58 - ring * 0.02, 0.02 + math.sin(a) * r * 0.6),
                         color="msn_rose", segs=8, rings=5, scale=(1.0, 0.45, 1.2), rot=(0, math.degrees(a), 0))
            p.append(pet)
    p.append(sphere(0.045, loc=(0, -0.62, 0.02), color="msn_rose", segs=8, rings=6))
    for o in p:
        move(o, loc=(0, 0, 0.05))
    K.export_asset(p, "Rootwild_Rose", fcat("The Snow Queen"), origin="bottom", tex=256,
                   roblox="Pickup / placeable. Wilts 10 real minutes after picking (swap to a desaturated tint).")


def _ice_letter(name, strokes):
    p = []
    rnd = random.Random(len(name))
    for (kind, a) in strokes:
        if kind == "box":
            (x, z, w, h) = a
            b = box((w, 0.7, h), loc=(x, 0, z), color="msn_ice_clear", bevel=0.08)
        elif kind == "arc":
            (x, z, R, r, ar, rot) = a
            b = torus(R, r, loc=(x, 0, z), rot=(90, 0, rot), color="msn_ice_clear", seg=12, seg2=6, arc=ar, scale=(1, 1, 1.0))
            scale_xy(b, 1.0, 1.0)
        elif kind == "rod":
            (x0, z0, x1, z1, w) = a
            b = rod((x0, 0, z0), (x1, 0, z1), w / 2, color="msn_ice_clear", segs=6)
            scale_xy(b, 1.0, 0.7 / w * 1.0 if w < 0.7 else 1.0)
        p.append(b)
    for i in range(4):                     # frost crust and chips
        q = p[rnd.randrange(len(p))]
        mn, mx = K.bounds([q])
        c = (mn + mx) / 2
        p.append(rock(0.16, loc=(c.x + rnd.uniform(-0.2, 0.2), -0.33, c.z + rnd.uniform(-0.4, 0.4)), color="frost", seed=i,
                      subdiv=1, jitter=0.3, scale=(1, 0.4, 1)))
    K.export_asset(p, "Ice_Letter_" + name, fcat("The Snow Queen"), origin="bottom", tex=256,
                   roblox="Physics puzzle piece (frictionless). Spell E-T-E-R-N-I-T-Y on the hall floor; needs 2x E, 2x T.")


@builder
def Ice_Letter_E():
    _ice_letter("E", [("box", (-0.55, 1.25, 0.6, 2.5)), ("box", (0.15, 2.2, 1.6, 0.6)), ("box", (0.05, 1.25, 1.3, 0.55)),
                      ("box", (0.15, 0.3, 1.6, 0.6))])


@builder
def Ice_Letter_T():
    _ice_letter("T", [("box", (0, 1.1, 0.65, 2.2)), ("box", (0, 2.2, 1.9, 0.6))])


@builder
def Ice_Letter_R():
    _ice_letter("R", [("box", (-0.55, 1.25, 0.6, 2.5)), ("arc", (-0.1, 1.75, 0.55, 0.28, 180, -90)), ("box", (-0.3, 2.3, 0.6, 0.5)),
                      ("box", (-0.3, 1.2, 0.6, 0.5)), ("rod", (-0.2, 1.2, 0.6, 0.05, 0.6))])


@builder
def Ice_Letter_N():
    _ice_letter("N", [("box", (-0.65, 1.25, 0.55, 2.5)), ("box", (0.65, 1.25, 0.55, 2.5)), ("rod", (-0.6, 2.35, 0.6, 0.15, 0.62))])


@builder
def Ice_Letter_I():
    _ice_letter("I", [("box", (0, 1.25, 0.65, 2.5)), ("box", (0, 2.3, 1.3, 0.4)), ("box", (0, 0.2, 1.3, 0.4))])


@builder
def Ice_Letter_Y():
    _ice_letter("Y", [("box", (0, 0.65, 0.62, 1.3)), ("rod", (0, 1.15, -0.75, 2.5, 0.6)), ("rod", (0, 1.15, 0.75, 2.5, 0.6))])


@builder
def The_Snow_Queen():
    s = 7.0 / 6
    F = humanoid(H=7.0, shoulders=0.92, hips=0.9, girth=0.9, skin="msn_frost_skin", shirt="msn_snow_gown", pants="msn_snow_gown",
                 shoes="ice", robe="msn_snow_gown", robe_flare=1.35, robe_folds=11, arm_l=(30, 45, 25), arm_r=(25, 10, 35),
                 eyes=SB, hair="long", hair_col="fur_white", neck=1.2, seed=8)
    j = F.j
    c = j["head_c"]
    # crown of icicles
    for k in range(11):
        a = math.radians(-70 + k * 14)
        h = (0.9 - abs(k - 5) * 0.11) * s
        F.add(cone(0.06 * s, h, loc=tuple(c + V(math.sin(a) * 0.28 * s, -math.cos(a) * 0.24 * s + 0.05 * s, 0.3 * s + h / 2)),
                   rot=(math.degrees(-math.cos(a)) * 0.15, math.degrees(math.sin(a)) * 0.25, 0), color="ice", segs=6), "Head")
    F.add(torus(0.3 * s, 0.04 * s, loc=tuple(c + V(0, 0.03 * s, 0.25 * s)), color="silver", seg=22, seg2=5), "Head")
    F.add(sphere(0.06 * s, loc=tuple(c + V(0, -0.3 * s, 0.28 * s)), color=SB, segs=8, rings=6), "Head")
    # high fan collar of ice shards behind the head
    for k in range(9):
        a = math.radians(-80 + k * 20)
        st = j["neck"] + V(math.sin(a) * 0.35 * s, 0.25 * s, 0)
        en = st + V(math.sin(a) * 0.55 * s, 0.35 * s, (1.1 - abs(k - 4) * 0.12) * s)
        F.add(tube([tuple(st), tuple(en)], [0.09 * s, 0.01 * s], color="ice" if k % 2 else "frost", segs=5), "UpperTorso")
    for nm in ("L", "R"):                                             # shoulder spikes
        for k in range(3):
            F.add(cone(0.1 * s, (0.5 - k * 0.1) * s, loc=tuple(j["sh" + nm] + V((0.1 if nm == "L" else -0.1) * s * k, 0.1 * s * k, 0.2 * s)),
                       rot=(0, (25 if nm == "L" else -25) + k * 10 * (1 if nm == "L" else -1), 0), color="ice", segs=6), "UpperTorso")
    # bodice trim and the long frost train
    F.add(torus(1.0, 0.04 * s, loc=(0, j["waist"].y, j["waist"].z + 0.1 * s), color="silver", seg=24, seg2=4, scale=(0.5 * s, 0.36 * s, 1)), "LowerTorso")
    tr = cloth(2.6 * s, 4.6 * s, nx=12, ny=16, color="frost", thickness=0.05 * s,
               shape=lambda u, v: (((u - 0.5) * 1.2 * s * v), -0.6 * s * (abs(u - 0.5) * 2) ** 2 + 2.6 * s * v * v, 2.6 * s * v * v * 0.9))
    move(tr, loc=tuple(j["uchest"] + V(0, 0.42 * s, 0.1 * s)))
    F.add(tr)
    # the mirror shard in her raised left hand
    g = grip_point(F, "L")
    sh = slab([(0.0, -0.2), (0.25, 0.1), (0.15, 1.0), (0.05, 1.6), (-0.1, 0.9), (-0.22, 0.2)], 0.06, color="mirror")
    sh2 = slab([(0.0, -0.2), (0.25, 0.1), (0.15, 1.0), (0.05, 1.6), (-0.1, 0.9), (-0.22, 0.2)], 0.012, color=SB)
    move(sh2, scale=(1.06, 1.03, 1), loc=(0, 0, -0.04))
    for o in (sh, sh2):
        move(o, scale=(s, s, 1), rot=(90, 0, 0))
        move(o, rot=(-20, 25, 0), loc=tuple(g))
    F.add([sh, sh2], "LeftHand")
    for k in range(5):                                                # icicle fringe on the sleeves
        for nm in ("L", "R"):
            p0 = j["el" + nm].lerp(j["wr" + nm], 0.85) + V(0, 0, -0.05 * s)
            F.add(cone(0.04 * s, 0.25 * s, loc=tuple(p0 + V((k - 2) * 0.05 * s, 0, -0.12 * s)), rot=(180, 0, 0), color="ice", segs=5),
                  ("Left" if nm == "L" else "Right") + "LowerArm")
    export_fig(F, "The_Snow_Queen", fcat("The Snow Queen"),
               "Rigged final-trial boss (R15 bones), 7 studs. Eyes, crown jewel and the mirror-shard edge are _Glow "
               "(Neon). Shard bound to LeftHand. Fight on a zero-friction lake.")


@builder
def Covered_Bridge():
    p = []
    L, W, H = 34.0, 11.0, 9.5
    deck_z = 1.6
    rnd = random.Random(1)
    for side in (-1, 1):                                                    # stone abutments
        p.append(box((W + 2.0, 3.0, deck_z + 0.5), loc=(0, side * (L / 2 - 0.5), (deck_z + 0.5) / 2 - 0.3), color="stone", bevel=0.2))
        for k in range(5):
            p.append(rock(0.8, loc=(-W / 2 - 0.6 + k * (W + 1.2) / 4, side * (L / 2 + 0.9), 0.4), color="stone_dark", seed=k + side,
                          subdiv=2, scale=(1.2, 0.8, 0.6), flat_bottom=True))
    for side in (-1, 1):
        p.append(box((0.6, L, 1.0), loc=(side * (W / 2 - 0.3), 0, deck_z - 0.6), color="wood_dark", bevel=0.08))   # stringers
    n = int(L / 0.9)
    for k in range(n):                                                      # deck planks across
        y = -L / 2 + 0.45 + k * 0.9
        if k == 17:
            continue
        p.append(box((W + 0.3, 0.82, 0.22), loc=(rnd.uniform(-0.1, 0.1), y, deck_z + 0.11), rot=(0, rnd.uniform(-0.6, 0.6), 0),
                     color="wood" if k % 4 else "driftwood"))
    p.append(box((W - 1.0, 0.82, 0.22), loc=(0.6, -L / 2 + 0.45 + 17 * 0.9, deck_z - 0.15), rot=(8, 4, 0), color="driftwood"))
    for side in (-1, 1):
        x = side * W / 2
        for k in range(9):                                                  # truss posts and X braces
            y = -L / 2 + 1.0 + k * (L - 2.0) / 8
            p.append(box((0.4, 0.4, H), loc=(x, y, deck_z + H / 2), color="wood_dark"))
            if k < 8:
                y2 = y + (L - 2.0) / 8
                p.append(rod((x, y, deck_z + 0.3), (x, y2, deck_z + H - 0.3), 0.14, color="wood_dark"))
                p.append(rod((x, y2, deck_z + 0.3), (x, y, deck_z + H - 0.3), 0.14, color="wood_dark"))
        p.append(box((0.45, L, 0.5), loc=(x, 0, deck_z + H), color="wood_dark"))
        # board siding with a gap near the top
        for k in range(int(L / 0.75)):
            y = -L / 2 + 0.4 + k * 0.75
            if rnd.random() < 0.06:
                continue
            h = H - 2.2 + rnd.uniform(-0.2, 0.1)
            p.append(box((0.12, 0.68, h), loc=(x + side * 0.3, y, deck_z + h / 2), rot=(0, 0, 0), color="driftwood" if rnd.random() < 0.5 else "wood"))
    # roof: gable with wood shingle rows
    pitch = 30
    half = W / 2 + 1.0
    sl = half / math.cos(math.radians(pitch))
    ridge = deck_z + H + math.tan(math.radians(pitch)) * half
    for side in (-1, 1):
        for r in range(7):
            t = (r + 0.5) / 7
            xx = side * half * (1 - t)
            zz = ridge - math.tan(math.radians(pitch)) * half * (1 - t) + 0.1 * r * 0
            p.append(box((sl / 7 + 0.35, L + 1.4, 0.18), loc=(xx, 0, zz + 0.15), rot=(0, side * pitch, 0), color="wood_dark"))
    p.append(box((0.6, L + 1.6, 0.4), loc=(0, 0, ridge + 0.35), color="wood_dark"))
    for side in (-1, 1):                                                    # portal gables
        y = side * (L / 2 + 0.6)
        p.append(slab([(-W / 2 - 0.4, 0), (W / 2 + 0.4, 0), (0, ridge - deck_z - H)], 0.25, color="driftwood", rot=(90, 0, 0),
                      loc=(0, y, deck_z + H)))
        p.append(box((W + 0.8, 0.3, 1.0), loc=(0, y, deck_z + H - 0.4), color="wood_dark"))
    K.export_asset(p, "Covered_Bridge", fcat("The Headless Horseman"), origin="bottom",
                   roblox="Anchored. The rider thunders through at midnight; the chase ends here. Deck at z=1.8.",
                   notes="34 long (Y) x 12 wide, 9.5 clear height.")


@builder
def The_Headless_Horseman():
    H = quadruped(L=7.5, H=5.0, W=0.92, fur="fur_dark", leg_col="fur_dark", paw_col="horn", eyes=SB, head="horse", tail=0.0,
                  hoof=True, leg_t=0.85, chest=1.05, lumpy=0.03, seed=8, neck_up=1.0, stride=0.5)
    s = 5.0 / 3.0
    j = H.j
    rnd = random.Random(3)
    for i in range(12):                                                    # ragged mane
        t = i / 11
        p0 = j["neck0"].lerp(j["head_c"], t) + V(0, 0.15 * s, 0.32 * s)
        H.add(tube([tuple(p0), tuple(p0 + V(rnd.uniform(-0.2, 0.2), 0.45 * s, -0.5 * s))], [0.1 * s, 0.01 * s], color="cloth_black", segs=5, flat=0.4),
              "Neck" if t < 0.8 else "Head")
    t0 = j["hips"] + V(0, 0.9 * s, 0.2 * s)
    H.add(tube([tuple(t0), tuple(t0 + V(0, 0.6 * s, -0.5 * s)), tuple(t0 + V(0.1 * s, 1.0 * s, -1.6 * s)), tuple(t0 + V(0.05 * s, 1.3 * s, -2.6 * s))],
               [0.2 * s, 0.26 * s, 0.2 * s, 0.05 * s], color="cloth_black", segs=8, smooth=3, flat=0.5))
    sz = j["mid"].z + 0.48 * 0.92 * s * 1.05 * 1.0
    seat = V(0, j["mid"].y - 0.25 * s, sz)
    H.add(box((1.5 * s * 0.6, 1.6, 0.35), loc=tuple(seat + V(0, 0, -0.05)), color="leather_dark", bevel=0.12, segments=2), "Spine")
    H.add(box((1.25, 0.35, 0.7), loc=tuple(seat + V(0, -0.85, 0.2)), color="leather_dark", bevel=0.12), "Spine")
    H.add(box((1.25, 0.3, 0.5), loc=tuple(seat + V(0, 0.85, 0.15)), color="leather_dark", bevel=0.1), "Spine")
    blanket = cloth(2.9, 2.4, nx=8, ny=8, color="msn_red_hood", thickness=0.05,
                    shape=lambda u, v: (0, 0, 0))
    for v in blanket.data.vertices:
        x = v.co.x / 1.45
        v.co.y, v.co.z = v.co.z + 1.2, -abs(x) ** 1.6 * 1.5
    move(blanket, rot=(0, 0, 90), loc=tuple(seat + V(0, 0, -0.18)))
    H.add(blanket, "Spine")
    hc = j["head_c"]
    for x in (-1, 1):                                                       # bridle
        H.add(torus(0.3 * s, 0.025 * s, loc=tuple(hc + V(x * 0.2 * s, -0.3 * s, -0.15 * s)), rot=(0, 90, -25), color="leather_dark", seg=14, seg2=4), "Head")
    shift_fig(H, (0, 0, 0), prefix="Horse_")
    # rider astride
    R = humanoid(H=6.0, shoulders=1.1, girth=1.0, skin="cloth_black", shirt="cloth_black", pants="cloth_black", shoes="leather_dark",
                 hand_col="leather_dark", head=None, arm_l=(10, 55, 30), arm_r=(40, 30, -25), leg_l=(32, 60, 85), leg_r=(32, 60, 85),
                 fists=(True, True), seed=9)
    off = seat - R.j["pelvis"] + V(0, 0.15, 0.35)
    shift_fig(R, off)
    rj = R.j
    rs = 1.0
    cloak(R, rs, "cloth_black", length=4.6, width=2.4, flare=1.1, wrap=0.6, seed=4)
    R.add(cone(0.75, 1.2, loc=tuple(rj["neck"] + V(0, 0.08, 0.35)), rot=(180, 0, 0), color="cloth_black", segs=16), "UpperTorso")
    R.add(torus(0.48, 0.12, loc=tuple(rj["neck"] + V(0, 0.05, 0.2)), color="cloth_black", seg=18, seg2=6), "UpperTorso")
    R.add(sphere(0.3, loc=tuple(rj["neck"] + V(0, 0.05, 0.22)), color="ink", segs=12, rings=8, scale=(1, 1, 0.4)), "UpperTorso")
    for k in range(4):                                                     # ink wisps rising from the neck
        a = k * 1.57
        st = rj["neck"] + V(math.cos(a) * 0.12, math.sin(a) * 0.12, 0.25)
        R.add(tube([tuple(st), tuple(st + V(math.cos(a) * 0.15, 0.1, 0.5)), tuple(st + V(math.cos(a) * 0.05, 0.25, 0.95))],
                   [0.05, 0.035, 0.005], color=SB if k % 2 == 0 else "ink", segs=5, smooth=2), "UpperTorso")
    for nm in ("L", "R"):
        R.add(lathe([(0.2, 0.0), (0.24, 0.5), (0.3, 1.0), (0.22, 1.02)], loc=tuple(rj["ankle" + nm] + V(0, 0, 0.1)), color="leather_dark",
                    segs=12), ("Left" if nm == "L" else "Right") + "LowerLeg")
        R.add(lathe([(0.2, 0.0), (0.26, 0.35), (0.2, 0.4)], loc=tuple(rj["wr" + nm] - V(0, 0, 0.15)), color="leather_dark", segs=10),
              ("Left" if nm == "L" else "Right") + "LowerArm")
    belt(R, rs, col="leather_dark", buckle="iron")
    g = grip_point(R, "R")
    sab = blade([(0.0, -0.07), (2.0, -0.14), (3.2, -0.05), (3.45, 0.12), (0.0, 0.07)], thickness=0.06, spine=0.06, flat=0.45, color="rust")
    bend(subdivide(sab, 3), "X", "Y", 12)
    move(sab, rot=(90, -90, 0), loc=(0, 0, 0.3))
    hilt = [sab, box((0.12, 0.7, 0.08), loc=(0, 0, 0.27), color="iron"), cyl(0.06, 0.5, color="leather_dark", segs=8),
            sphere(0.09, loc=(0, 0, -0.28), color="iron", segs=8, rings=6)]
    for o in hilt:
        move(o, rot=(-40, 0, 20), loc=tuple(g))
    R.add(hilt, "RightHand")
    gl = grip_point(R, "L")
    for x in (-1, 1):                                                     # reins to the bit
        R.add(tube([tuple(gl), tuple(gl.lerp(hc + V(x * 0.25 * s, -0.4 * s, -0.25 * s), 0.5) + V(0, 0, -0.3)),
                    tuple(hc + V(x * 0.25 * s, -0.4 * s, -0.25 * s))], 0.03, color="leather_dark", segs=4, smooth=2))
    merge_figs(H, R)
    export_fig(H, "The_Headless_Horseman", fcat("The Headless Horseman"),
               "Rigged mounted boss: horse bones prefixed Horse_, rider uses R15 names (no Head bone needed: rider is "
               "headless). Horse eyes and neck wisps are _Glow (Neon). Mission chase uses the full rig.")


@builder
def Horsemans_Skull():
    p = []
    p.append(sphere(0.42, loc=(0, 0.05, 0.55), color="bone_dark", segs=20, rings=14, scale=(0.85, 1.05, 0.9)))
    p.append(sphere(0.3, loc=(0, -0.22, 0.38), color="bone_dark", segs=14, rings=10, scale=(0.95, 0.85, 0.8)))
    for x in (-0.15, 0.15):
        p.append(sphere(0.12, loc=(x, -0.42, 0.5), color="soot", segs=12, rings=8, scale=(1.0, 0.6, 0.9)))
        p.append(sphere(0.1, loc=(x * 1.9, -0.25, 0.36), color="bone_dark", segs=8, rings=6, scale=(0.8, 1.4, 0.6)))
    p.append(cone(0.06, 0.15, loc=(0, -0.49, 0.36), rot=(180, 0, 0), color="soot", segs=6))
    for k in range(8):
        p.append(box((0.045, 0.05, 0.08), loc=(-0.16 + k * 0.045, -0.47, 0.23), color="tooth"))
    jaw = tube([(-0.25, -0.05, 0.25), (-0.2, -0.38, 0.1), (0.0, -0.48, 0.06), (0.2, -0.38, 0.1), (0.25, -0.05, 0.25)],
               [0.06, 0.06, 0.07, 0.06, 0.06], color="bone_dark", segs=8, smooth=2, flat=0.6)
    move(jaw, rot=(12, 0, 0), loc=(0, 0, -0.04))
    p.append(jaw)
    p.append(tube([(0.1, -0.1, 0.96), (0.2, 0.05, 0.9), (0.18, 0.25, 0.86)], 0.012, color="soot", segs=4))
    for i in range(5):
        p.append(rock(0.1, loc=(math.cos(i) * 0.35, 0.1 + math.sin(i) * 0.3, 0.12 + 0.1 * (i % 2)), color="dirt", seed=i, subdiv=1))
    K.export_asset(p, "Horsemans_Skull", fcat("The Headless Horseman"), origin="bottom", tex=256,
                   roblox="Dig-up pickup (buried in one of nine graves). Return it to the rider to start the final trial.")


@builder
def Churchyard_Grave():
    p = []
    stone = slab([(-0.9, 0), (0.9, 0)] + [(math.cos(a) * 0.9, 1.9 + math.sin(a) * 0.6) for a in [i * math.pi / 8 for i in range(9)]],
                 0.32, color="stone", rot=(90, 0, 0))
    subdivide(stone, 2)
    add_noise(stone, 0.03, 3.0, seed=2)
    move(stone, rot=(-9, 6, 4), loc=(0, 2.6, 0.0))
    p.append(stone)
    p.append(box((2.2, 0.8, 0.4), loc=(0, 2.6, 0.1), color="stone_dark", bevel=0.06))
    p.append(rock(1.0, loc=(0, 0.0, 0.0), color="dirt", seed=4, subdiv=3, jitter=0.12, scale=(1.2, 2.7, 0.42)))
    p.append(rock(0.6, loc=(0.4, -1.3, 0.25), color="moss", seed=6, subdiv=2, scale=(1.1, 1.5, 0.2)))
    # a small wrought-iron cross pushed in at the foot, and a dead wreath on the stone
    p.append(box((0.08, 0.08, 1.6), loc=(-0.6, -2.4, 0.6), rot=(0, 12, 0), color="iron"))
    p.append(box((0.8, 0.08, 0.08), loc=(-0.68, -2.4, 1.0), rot=(0, 12, 0), color="iron"))
    p.append(torus(0.35, 0.08, loc=(0.1, 2.25, 1.2), rot=(80, 0, 0), color="leaf_dead", seg=16, seg2=6))
    for i in range(6):
        p.append(cone(0.05, 0.4, loc=(-0.8 + i * 0.3, 1.9, 0.15), rot=(10 * (i % 3 - 1), 0, 0), color="grass", segs=4))
    K.export_asset(p, "Churchyard_Grave", fcat("The Headless Horseman"), origin="bottom",
                   roblox="Anchored (x9 in the churchyard). Blank headstone. Dig interaction on the mound.")


@builder
def The_Unwritten_Rider():
    s = 7.2 / 6
    F = humanoid(H=7.2, shoulders=1.15, girth=0.95, hunch=10, skin="ink", shirt="ink", pants="ink", shoes="ink", head=None,
                 arm_l=(35, 30, 35), arm_r=(30, 20, 15), fists=(False, True), lumpy=0.04, seed=13)
    j = F.j
    cloak(F, s, "ink", length=5.6 * s, width=2.6, flare=1.0, wrap=0.6, seed=3)
    # nothing inside: a hole through the chest rimmed with silver light
    F.add(sphere(0.55 * s, loc=tuple(j["chest"] + V(0, -0.36 * s, 0.05 * s)), color="void", segs=16, rings=10, scale=(1.0, 0.55, 1.2)), "UpperTorso")
    F.add(torus(0.56 * s, 0.04 * s, loc=tuple(j["chest"] + V(0, -0.52 * s, 0.05 * s)), rot=(90, 0, 0), color=SB, seg=24, seg2=5,
                scale=(1.0, 1.2, 1.0)), "UpperTorso")
    F.add(torus(0.3 * s, 0.03 * s, loc=tuple(j["neck_top"] + V(0, 0, 0.05 * s)), color=SB, seg=18, seg2=4), "UpperTorso")
    F.add(sphere(0.28 * s, loc=tuple(j["neck_top"] + V(0, 0, 0.0)), color="void", segs=12, rings=8, scale=(1, 1, 0.35)), "UpperTorso")
    rnd = random.Random(5)
    for k in range(14):                                                   # torn outline: ink tatters
        base = [j["elL"], j["elR"], j["wrL"], j["wrR"], j["waist"], j["shL"], j["shR"]][k % 7] + V(rnd.uniform(-.2, .2), 0.2 * s, rnd.uniform(-.3, .3))
        F.add(tube([tuple(base), tuple(base + V(rnd.uniform(-.3, .3), 0.5 * s, -0.4 * s)), tuple(base + V(rnd.uniform(-.5, .5), 0.9 * s, -1.2 * s))],
                   [0.12 * s, 0.08 * s, 0.005 * s], color="ink", segs=4, flat=0.25, smooth=2))
    for k in range(8):                                                    # ink dripping from the hands
        nm = "L" if k % 2 else "R"
        F.add(cone(0.05 * s, rnd.uniform(0.3, 0.7) * s, loc=tuple(j["he" + nm] + V(rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), -0.3 * s)),
                   rot=(180, 0, 0), color="ink", segs=5), ("Left" if nm == "L" else "Right") + "Hand")
    g = grip_point(F, "R")
    bl = blade([(0.0, -0.1), (3.6, -0.12), (4.1, 0.05), (0.0, 0.1)], thickness=0.08, spine=0.08, flat=0.45, color="ink")
    move(bl, rot=(90, -90, 0), loc=(0, 0, 0.35))
    sw = [bl, tube([(0, -0.55, 0.32), (0, 0.55, 0.32)], 0.06, color="ink", segs=6), cyl(0.06, 0.6, color="ink", segs=8)]
    for o in sw:
        move(o, rot=(-70, 0, -10), loc=tuple(g))
    F.add(sw, "RightHand")
    export_fig(F, "The_Unwritten_Rider", fcat("The Headless Horseman"),
               "Rigged final-trial boss (R15 bones, no head). The first Unwritten players meet: an ink outline with a "
               "void where he should be. Rim lights are _Glow (Neon).")


@builder
def Broken_Ticket_Machine():
    p = []
    p.append(box((2.3, 1.4, 5.4), loc=(0, 0, 2.9), color="msn_teal_paint", bevel=0.08))
    p.append(box((2.5, 1.6, 0.25), loc=(0, 0, 0.125), color="steel_dark", bevel=0.05))
    p.append(box((2.4, 1.5, 0.3), loc=(0, 0.05, 5.7), color="steel_dark", bevel=0.06))
    p.append(box((1.9, 0.2, 1.3), loc=(0, -0.66, 4.55), color="gunmetal", bevel=0.04))
    p.append(box((1.5, 0.1, 0.95), loc=(0, -0.76, 4.58), color="glass_dark"))
    for (a, b) in (((-0.6, 4.9), (0.1, 4.3)), ((0.1, 4.3), (0.55, 4.75)), ((0.1, 4.3), (-0.2, 4.15))):
        p.append(tube([(a[0], -0.82, a[1]), (b[0], -0.82, b[1])], 0.012, color="glass", segs=4))
    for r in range(4):
        for c in range(3):
            p.append(box((0.26, 0.1, 0.2), loc=(-0.7 + c * 0.32, -0.75, 3.55 - r * 0.28),
                         color="plastic_grey" if (r + c) % 4 else "plastic_black", bevel=0.03))
    p.append(box((0.5, 0.12, 0.9), loc=(0.6, -0.74, 3.25), color="steel", bevel=0.04))
    p.append(box((0.05, 0.14, 0.32), loc=(0.6, -0.8, 3.45), color="soot"))
    p.append(box((0.32, 0.14, 0.18), loc=(0.6, -0.8, 2.95), color="soot"))
    p.append(box((1.3, 0.5, 0.45), loc=(0, -0.85, 1.6), color="steel_dark", bevel=0.05))
    p.append(box((1.1, 0.4, 0.25), loc=(0, -0.95, 1.62), color="soot"))
    p.append(box((0.9, 0.08, 0.3), loc=(0, -0.7, 2.2), color="steel_light"))
    p.append(box((0.75, 0.06, 1.0), loc=(-0.95, -0.69, 2.2), rot=(0, 12, -18), color="msn_teal_paint"))
    p.append(tube([(-0.95, -0.6, 1.8), (-1.15, -0.85, 1.2), (-1.05, -0.95, 0.6), (-0.8, -1.2, 0.3)], 0.04,
                  color="rubber", segs=6, smooth=3))
    for x in (-1.05, 1.05):
        for z in (0.6, 5.2):
            p.append(cyl(0.05, 0.05, loc=(x, -0.72, z), rot=(90, 0, 0), color="steel_dark", segs=6))
    for i in range(3):                                                   # rat droppings of old tickets
        p.append(box((0.3, 0.14, 0.01), loc=(-0.6 + i * 0.5, -1.4 - 0.2 * i, 0.02), rot=(0, 0, 20 * i), color="paper"))
    K.export_asset(p, "Broken_Ticket_Machine", fcat("The Pied Piper"), origin="bottom",
                   roblox="Anchored trigger (ordinary, no glow by design). ProximityPrompt at the coin slot; eats 1,000 "
                          "Star Dust with no reaction.")


@builder
def Pipers_Pipe():
    p = []
    body = lathe([(0.0, 0.0), (0.07, 0.0), (0.09, 0.1), (0.075, 0.25), (0.08, 1.3), (0.09, 1.7), (0.15, 1.95), (0.2, 2.05),
                  (0.17, 2.07), (0.0, 1.95)], color="wood_dark", segs=14)
    p.append(body)
    p.append(box((0.1, 0.08, 0.04), loc=(0, -0.06, 0.32), color="soot"))                     # fipple window
    for k in range(7):
        z = 0.75 + k * 0.14
        p.append(cyl(0.025, 0.04, loc=(0, -0.075, z), rot=(90, 0, 0), color="soot", segs=8))
    for z in (0.55, 1.55):
        p.append(torus(0.085, 0.018, loc=(0, 0, z), color="copper", seg=14, seg2=4))
    for k in range(4):
        p.append(torus(0.083, 0.02, loc=(0, 0, 0.12 + k * 0.05), color="tape_grey", seg=12, seg2=4))
    p.append(torus(0.18, 0.015, loc=(0, 0, 2.02), color=SB, seg=16, seg2=4))
    p.append(tube([(0.06, 0.05, 0.6), (0.25, 0.2, 0.3), (0.3, 0.35, -0.3), (0.2, 0.45, -0.7)], [0.05, 0.05, 0.04, 0.02],
                  color="msn_motley_r", segs=4, flat=0.15, smooth=2))
    p.append(tube([(0.06, 0.05, 0.6), (-0.15, 0.25, 0.25), (-0.1, 0.4, -0.25), (-0.25, 0.5, -0.55)], [0.05, 0.05, 0.04, 0.02],
                  color="msn_motley_y", segs=4, flat=0.15, smooth=2))
    for o in p:
        move(o, loc=(0, 0, -1.0))
    K.export_asset(p, "Pipers_Pipe", fcat("The Pied Piper"), origin=(0, 0, 0), tex=256,
                   roblox="Held prop / Tool (grip at origin, mouthpiece toward -Z). Bell ring is _Glow (Neon): pulse on the beat.")


@builder
def Piper_Echo():
    s = 6.4 / 6
    F = humanoid(H=6.4, shoulders=0.85, girth=0.82, hips=0.9, skin="msn_echo", shirt="msn_motley_r", pants="msn_motley_y",
                 shoes="leather_dark", eyes=SB, nose=1.3, arm_l=(5, 70, 75), arm_r=(5, 62, 85), hunch=5, seed=14, limb=0.9)
    j = F.j
    c = j["head_c"]
    # pied (two-colour) tunic: yellow left half over the red base, long tattered coat-tails
    F.add(cloth(0.9 * s, 2.4 * s, nx=6, ny=10, color="msn_motley_y", thickness=0.04 * s,
                shape=lambda u, v: (0, -0.4 * s * math.sin(u * math.pi * 0.5 + 0.3), 0), loc=tuple(j["uchest"] + V(0.42 * s, -0.05 * s, 0.1 * s))),
          "UpperTorso")
    for x in (-0.35, 0.35):
        F.add(cloth(0.7 * s, 2.0 * s, nx=4, ny=8, color="msn_motley_r" if x < 0 else "msn_motley_y", thickness=0.04 * s,
                    shape=lambda u, v: (0, 0.3 * s * v, 0.0), loc=tuple(V(x * s, j["waist"].y + 0.4 * s, j["waist"].z))), "LowerTorso")
    F.add(cloth_strips([tuple(V(x * s, j["waist"].y + 0.5 * s, j["waist"].z - 1.8 * s)) for x in (-0.5, -0.2, 0.2, 0.5)],
                       length=0.6 * s, width=0.12 * s, color="msn_motley_r", seed=4, dir=(0, 0.3, -1)), "LowerTorso")
    belt(F, s, col="leather", buckle="brass")
    # floppy hat with a long trailing feather
    hat = lathe([(0.0, 0.0), (0.62, 0.0), (0.66, 0.05), (0.35, 0.12), (0.33, 0.45), (0.2, 0.62), (0.0, 0.65)], color="msn_motley_r", segs=20)
    for v in hat.data.vertices:
        if v.co.z < 0.08:
            v.co.z -= 0.12 * max(0.0, -v.co.x) / 0.6 + 0.05 * math.sin(math.atan2(v.co.y, v.co.x) * 3)
    move(hat, rot=(8, -10, 0), loc=tuple(c + V(0, 0.02 * s, 0.24 * s)))
    F.add(hat, "Head")
    for o in feather_vane(1.6, 0.25, "feather", seed=4):
        move(o, rot=(30, 0, 160), loc=tuple(c + V(0.25 * s, 0.1 * s, 0.4 * s)))
        F.add(o, "Head")
    # pipe held to the lips
    mouth = c + V(0, -0.33 * s, -0.12 * s)
    pp = lathe([(0.0, 0.0), (0.06, 0.0), (0.07, 0.3), (0.075, 1.4), (0.13, 1.65), (0.11, 1.68), (0.0, 1.6)], color="wood_dark", segs=10)
    orient(pp, V(0, -0.55, -1.0), mouth)
    F.add(pp, "RightHand")
    F.add(torus(0.12, 0.015, loc=tuple(mouth + V(0, -0.55, -1.0).normalized() * 1.66), color=SB, seg=12, seg2=4), "RightHand")
    for nm in ("L", "R"):
        F.add(cone(0.15 * s, 0.4 * s, loc=tuple(j["toe" + nm] + V(0, -0.15 * s, 0.05 * s)), rot=(-80, 0, 0), color="leather_dark", segs=8),
              ("Left" if nm == "L" else "Right") + "Foot")
    export_fig(F, "Piper_Echo", fcat("The Pied Piper"),
               "Rigged guide NPC (R15 bones). Walks ahead playing; never speaks. Eyes and pipe bell are _Glow (Neon). "
               "Use ~0.25 Transparency for the echo look.")


@builder
def Sealed_Rock_Door():
    p = []
    face = rock(6.5, loc=(0, 2.2, 5.0), color="stone_dark", seed=31, subdiv=3, jitter=0.2, scale=(1.1, 0.5, 0.9), flat_bottom=True)
    p.append(face)
    # arch of dressed voussoirs
    for k in range(11):
        a = math.pi * k / 10
        x, z = math.cos(a) * 3.0, 5.2 + math.sin(a) * 3.0
        b = box((0.9, 1.4, 0.75), color="stone", bevel=0.06)
        move(b, rot=(0, -math.degrees(a) + 90, 0), loc=(x, -0.2, z))
        p.append(b)
    for x in (-3.0, 3.0):
        p.append(box((0.95, 1.4, 5.2), loc=(x, -0.2, 2.6), color="stone", bevel=0.06))
    # the door: banded planks, a heavy ring, chains and wax seals
    door = []
    for k in range(6):
        x = -2.25 + k * 0.9
        top = 5.2 + math.sqrt(max(0.0, 2.55 ** 2 - x ** 2)) - 0.1
        door.append(box((0.86, 0.35, top), loc=(x, 0.0, top / 2), color="wood_dark"))
    p += door
    for z in (1.2, 3.5, 5.8):
        p.append(box((5.0, 0.15, 0.3), loc=(0, -0.25, z), color="iron"))
        for x in (-2.0, -0.7, 0.7, 2.0):
            p.append(sphere(0.08, loc=(x, -0.34, z), color="iron", segs=8, rings=6))
    p.append(torus(0.4, 0.07, loc=(0.9, -0.45, 3.0), rot=(90, 0, 0), color="iron", seg=18, seg2=6))
    p += chain([(-2.8, -0.45, 6.0), (0.0, -0.6, 3.2), (2.8, -0.45, 6.0)], link=0.35, wire=0.06, color="rust")
    p += chain([(-2.8, -0.45, 1.0), (0.0, -0.6, 3.0), (2.8, -0.45, 1.0)], link=0.35, wire=0.06, color="rust")
    p.append(box((0.6, 0.35, 0.75), loc=(0.0, -0.75, 3.1), color="brass", bevel=0.06))
    p.append(torus(0.22, 0.05, loc=(0.0, -0.75, 3.55), rot=(90, 0, 0), color="brass", seg=12, seg2=4, arc=180))
    for (x, z) in ((-1.3, 4.2), (1.5, 1.8), (-0.6, 1.4)):
        p.append(cyl(0.22, 0.08, loc=(x, -0.42, z), rot=(90, 0, 0), color="msn_wax", segs=12))
        p.append(tube([(x, -0.42, z - 0.2), (x + 0.1, -0.44, z - 0.6)], [0.05, 0.01], color="msn_wax", segs=4))
    for i in range(4):                                                     # carved rats chasing round the arch
        a = math.pi * (0.15 + i * 0.23)
        x, z = math.cos(a) * 3.0, 5.2 + math.sin(a) * 3.0
        rt = skin_body([(x - 0.25, -0.92, z), (x + 0.15, -0.95, z + 0.05), (x + 0.35, -0.95, z)], [(0, 1), (1, 2)],
                       [0.1, 0.13, 0.06], color="stone", subdiv=1, name="rat")
        move(rt, loc=(0, 0, 0))
        p.append(rt)
    K.export_asset(p, "Sealed_Rock_Door", fcat("The Pied Piper"), origin="bottom",
                   roblox="Anchored. Opens (chains drop, wax seals crack) when the tune arrives. The Taken wait behind it.")


@builder
def The_Taken():
    s = 4.4 / 6
    F = humanoid(H=4.4, shoulders=0.95, girth=0.95, skin="msn_ghost", shirt="msn_ghost_cloth", pants="cloth_blue", shoes="plastic_white",
                 eyes=SB, hair="cap", hair_col="fur_grey", arm_l=(8, 15, 15), arm_r=(10, 20, 40), head_scale=1.12, seed=15, neck=0.9)
    j = F.j
    F.add(torus(0.45 * s, 0.14 * s, loc=tuple(j["neck"] + V(0, 0.22 * s, 0.0)), rot=(-30, 0, 0), color="msn_ghost_cloth", seg=16, seg2=6,
                scale=(1, 0.8, 1)), "UpperTorso")                      # hoodie hood, down
    F.add(box((0.85 * s, 0.4 * s, 1.0 * s), loc=tuple(j["chest"] + V(0, 0.55 * s, -0.05 * s)), color="cloth_red", bevel=0.12 * s), "UpperTorso")
    for x in (-0.3, 0.3):
        F.add(tube([tuple(j["chest"] + V(x * s, 0.35 * s, 0.55 * s)), tuple(j["chest"] + V(x * 1.3 * s, -0.2 * s, 0.3 * s)),
                    tuple(j["chest"] + V(x * 1.2 * s, -0.3 * s, -0.4 * s)), tuple(j["chest"] + V(x * s, 0.35 * s, -0.5 * s))], 0.04 * s,
                   color="cloth_black", segs=5, smooth=2), "UpperTorso")
    F.add(box((0.5 * s, 0.06 * s, 0.35 * s), loc=tuple(j["chest"] + V(0, -0.48 * s, -0.35 * s)), color="msn_ghost_cloth"), "UpperTorso")
    export_fig(F, "The_Taken", fcat("The Pied Piper"),
               "Rigged NPC echo (R15 bones), child-sized, not hostile. Many instances wait behind the sealed door, then "
               "walk out into the light. Eyes are _Glow (Neon); use ~0.3 Transparency.")


def _rat(loc, d, s=1.0, col="fur_dark"):
    loc = Vector(loc)
    d = Vector(d).normalized()
    side = d.cross(Vector((0, 0, 1))).normalized()
    pts = [loc + d * 0.35 * s, loc, loc - d * 0.35 * s, loc - d * 0.6 * s - Vector((0, 0, 0.05 * s))]
    out = [skin_body([tuple(p) for p in pts[:3]], [(0, 1), (1, 2)], [0.09 * s, 0.15 * s, 0.13 * s], color=col, subdiv=1, name="rat")]
    out.append(tube([tuple(pts[2]), tuple(pts[3]), tuple(pts[3] - d * 0.45 * s + side * 0.15 * s)], [0.03 * s, 0.02 * s, 0.005 * s],
                    color="skin_pale", segs=5))
    for sg in (-1, 1):
        out.append(sphere(0.025 * s, loc=tuple(pts[0] + side * sg * 0.06 * s + Vector((0, 0, 0.05 * s))), color=SB, segs=6, rings=4))
        out.append(sphere(0.05 * s, loc=tuple(pts[0] - d * 0.1 * s + side * sg * 0.08 * s + Vector((0, 0, 0.1 * s))), color="skin_pale",
                          segs=6, rings=4, scale=(1, 0.4, 1)))
    return out


@builder
def The_Debt():
    s = 9.0 / 6
    F = humanoid(H=9.0, shoulders=1.35, hips=1.2, girth=1.5, belly=0.5, hunch=22, skin="msn_coin_dark", shirt="msn_coin_dark",
                 pants="msn_coin_dark", shoes="msn_coin_dark", head=lambda F, nt, s: faceless_head(F, nt, s, col="msn_coin_dark", smear="soot"),
                 arm_l=(22, 20, 15), arm_r=(25, 15, 20), arm_len=1.3, fists=(False, False), lumpy=0.12, seed=16)
    j = F.j
    rnd = random.Random(16)
    # coins: scattered over the body surface, oriented to the skin
    coins = []
    src = [o for o in F.parts if o.get("ak_color") == "msn_coin_dark" and len(o.data.vertices) > 200]
    for o in src:
        me = o.data
        n = len(me.vertices)
        for k in range(max(20, n // 18)):
            v = me.vertices[rnd.randrange(n)]
            r = rnd.uniform(0.09, 0.16) * s
            c = cyl(r, 0.035 * s, color=rnd.choice(["msn_gold_old", "msn_gold_old", "copper", "silver", "brass"]), segs=10)
            move(c, rot=(rnd.uniform(-25, 25), rnd.uniform(-25, 25), 0))
            orient(c, Vector(v.normal) + Vector((rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), rnd.uniform(-.3, .3))), v.co + v.normal * 0.02 * s)
            coins.append(c)
        if len(coins) > 420:
            break
    F.add(coins)
    # a coin-slot mouth and eyes like two dull coins catching light
    c = j["head_c"]
    F.add(box((0.5 * s, 0.1 * s, 0.07 * s), loc=tuple(c + V(0, -0.32 * s, -0.08 * s)), color="void"), "Head")
    for x in (-0.12, 0.12):
        F.add(cyl(0.07 * s, 0.03 * s, loc=tuple(c + V(x * s, -0.33 * s, 0.1 * s)), rot=(90, 0, 0), color=SB, segs=12), "Head")
    # rats crawling over it
    for k in range(9):
        base = [j["shL"], j["shR"], j["chest"], j["elL"], j["elR"], j["waist"], j["kneeL"], j["uchest"], j["hipR"]][k]
        d = V(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.6, 0.6))
        off = V(rnd.uniform(-0.2, 0.2), -0.6 * s if k in (2, 5, 7) else 0.0, 0.45 * s if k < 2 else 0.0)
        F.add(_rat(base + off, d, s * 0.9))
    for k in range(5):                                                      # coins spilling from the hands
        nm = "L" if k % 2 else "R"
        for q in range(4):
            F.add(cyl(0.12 * s, 0.035 * s, loc=tuple(j["he" + nm] + V(rnd.uniform(-.2, .2), rnd.uniform(-.2, .2), -0.2 * s - q * 0.2 * s)),
                      rot=(rnd.uniform(0, 90), rnd.uniform(0, 90), 0), color="msn_gold_old", segs=10), ("Left" if nm == "L" else "Right") + "Hand")
    export_fig(F, "The_Debt", fcat("The Pied Piper"),
               "Rigged final-trial boss (R15 bones), ~9 studs: a Forgotten made of coins and rats. Eye-coins and rat "
               "eyes are _Glow (Neon). Shed coin/rat particles on hits.")


@builder
def Ninepin():
    p = [lathe([(0.0, 0.0), (0.3, 0.0), (0.4, 0.35), (0.44, 0.8), (0.36, 1.25), (0.2, 1.6), (0.17, 1.75), (0.22, 1.95), (0.21, 2.12),
                (0.12, 2.25), (0.0, 2.28)], color="wood_light", segs=20)]
    p.append(torus(0.2, 0.035, loc=(0, 0, 1.68), color="paint_red", seg=18, seg2=5))
    p.append(torus(0.19, 0.03, loc=(0, 0, 1.58), color="paint_red", seg=18, seg2=5))
    p.append(tube([(0.43, -0.05, 0.5), (0.44, 0.02, 0.85), (0.4, 0.1, 1.15)], 0.012, color="soot", segs=4))
    K.export_asset(p, "Ninepin", fcat("Rip Van Winkle"), origin="bottom", tex=256,
                   roblox="Physics part (unanchored), x9 in a diamond. Final trial: the player is the pin.")


@builder
def Ninepin_Ball():
    p = [sphere(0.78, loc=(0, 0, 0.78), color="wood_dark", segs=24, rings=16)]
    for rx in (0, 90):
        p.append(torus(0.79, 0.045, loc=(0, 0, 0.78), rot=(rx, 0, 0 if rx else 90), color="iron", seg=32, seg2=5))
    for (a, b) in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        p.append(sphere(0.05, loc=(a * 0.81, b * 0.0 + 0, 0.78 + b * 0.81) if a == 0 else (a * 0.81, 0, 0.78), color="iron", segs=8, rings=6))
    for i in range(4):
        p.append(tube([(math.cos(i) * 0.5, -0.62, 0.78 + math.sin(i) * 0.3), (math.cos(i) * 0.4 + 0.1, -0.7, 0.78 + math.sin(i) * 0.25 + 0.15)],
                      0.012, color="soot", segs=4))
    K.export_asset(p, "Ninepin_Ball", fcat("Rip Van Winkle"), origin="bottom", tex=256,
                   roblox="Physics ball (unanchored, heavy). Rolls with a thunder SFX. Bowl a strike to start the trigger.")


@builder
def Ghostly_Flagon():
    p = [lathe([(0.0, 0.0), (0.42, 0.0), (0.45, 0.08), (0.4, 0.2), (0.38, 0.9), (0.3, 1.4), (0.27, 1.55), (0.3, 1.6), (0.0, 1.62)],
               color="lead", segs=24)]
    for z in (0.3, 0.85):
        p.append(torus(0.4 - z * 0.04, 0.03, loc=(0, 0, z), color="lead", seg=24, seg2=4))
    lid = lathe([(0.0, 0.0), (0.33, 0.0), (0.32, 0.06), (0.2, 0.14), (0.06, 0.2), (0.08, 0.28), (0.0, 0.32)], color="lead", segs=20)
    move(lid, rot=(0, -8, 0), loc=(0, 0, 1.6))
    p.append(lid)
    p.append(tube([(0.0, 0.3, 1.45), (0.05, 0.72, 1.4), (0.0, 0.75, 0.9), (0.0, 0.42, 0.45)], [0.06, 0.07, 0.07, 0.06],
                  color="lead", segs=8, smooth=3))
    p.append(cyl(0.06, 0.15, loc=(0, 0.35, 1.78), rot=(30, 0, 0), color="lead", segs=8))             # thumb-piece
    p.append(cone(0.1, 0.35, loc=(0, -0.42, 1.45), rot=(-120, 0, 0), color="lead", segs=10))         # spout
    p.append(tube([(0, -0.55, 1.35), (0, -0.62, 1.1), (0, -0.6, 0.8)], [0.035, 0.03, 0.005], color=SB, segs=5, smooth=2))
    K.export_asset(p, "Ghostly_Flagon", fcat("Rip Van Winkle"), origin="bottom", tex=256,
                   roblox="Interactable: drink to fall asleep (trigger part 2). Dripping draught is _Glow (Neon).")


@builder
def Ninepin_Crew_Ghost():
    s = 5.5 / 6
    F = humanoid(H=5.5, shoulders=1.05, hips=1.15, girth=1.15, belly=0.45, skin="msn_ghost", shirt="msn_ghost_cloth", pants="cloth_grey",
                 shoes="leather_dark", eyes=SB, beard=1.3, hair_col="fur_white", arm_l=(15, 5, 15), arm_r=(12, 45, 55), limb=1.1,
                 fists=(False, True), seed=17)
    j = F.j
    c = j["head_c"]
    hat = lathe([(0.0, 0.0), (0.75, 0.0), (0.78, 0.05), (0.38, 0.1), (0.33, 0.75), (0.3, 0.8), (0.0, 0.82)], color="cloth_black", segs=22)
    move(hat, rot=(-6, 5, 0), loc=tuple(c + V(0, 0.02 * s, 0.25 * s)))
    F.add(hat, "Head")
    F.add(torus(0.36, 0.04, loc=tuple(c + V(0, 0.02 * s, 0.38 * s)), color="leather_dark", seg=18, seg2=4), "Head")
    for nm in ("L", "R"):                                                 # wide breeches and stockings
        F.add(sphere(0.48 * s, loc=tuple(j["hip" + nm].lerp(j["knee" + nm], 0.55)), color="cloth_grey", segs=12, rings=8, scale=(1, 1, 1.4)),
              ("Left" if nm == "L" else "Right") + "UpperLeg")
        F.add(box((0.3 * s, 0.08 * s, 0.2 * s), loc=tuple(j["toe" + nm] + V(0, 0.05 * s, 0.18 * s)), color="brass"), ("Left" if nm == "L" else "Right") + "Foot")
    F.add(cloth(1.8 * s, 1.6 * s, nx=8, ny=6, color="msn_ghost_cloth", thickness=0.05 * s,
                shape=lambda u, v: (0, -0.5 * s * (abs(u - 0.5) * 2) ** 2 + 0.2 * s * v, 0), loc=tuple(V(0, j["waist"].y + 0.2 * s, j["waist"].z + 0.1 * s))),
          "LowerTorso")
    belt(F, s, col="leather_dark", buckle="brass", rx=0.75 * s, ry=0.62 * s)
    F.add(torus(0.42 * s, 0.1 * s, loc=tuple(j["neck"] + V(0, -0.05 * s, -0.05 * s)), color="cloth_white", seg=16, seg2=6), "UpperTorso")
    g = grip_point(F, "R")
    F.add(sphere(0.55, loc=tuple(g + V(0, -0.2, 0.15)), color="wood_dark", segs=16, rings=10), "RightHand")
    export_fig(F, "Ninepin_Crew_Ghost", fcat("Rip Van Winkle"),
               "Rigged ghost NPC (R15 bones). The ninepin crew in the glen; final trial bowls at the player. Eyes are "
               "_Glow (Neon); ~0.3 Transparency.")


def _sitting_fox(loc, s=1.0, col="stone", face=1):
    x, y, z = loc
    out = []
    out.append(skin_body([(x, y + 0.1 * s, z + 0.3 * s), (x, y - 0.05 * s, z + 0.75 * s), (x, y - 0.12 * s, z + 1.05 * s)], [(0, 1), (1, 2)],
                         [0.32 * s, 0.24 * s, 0.14 * s], color=col, subdiv=2, name="fox"))
    hc = V(x, y - 0.18 * s, z + 1.2 * s)
    out.append(skin_body([tuple(hc), tuple(hc + V(0, -0.3 * s, -0.08 * s))], [(0, 1)], [0.17 * s, 0.06 * s], color=col, subdiv=2, name="fh"))
    for sx in (-1, 1):
        out.append(cone(0.08 * s, 0.25 * s, loc=tuple(hc + V(sx * 0.1 * s, 0.05 * s, 0.18 * s)), color=col, segs=6))
        out.append(tube([(x + sx * 0.12 * s, y - 0.1 * s, z + 0.75 * s), (x + sx * 0.12 * s, y - 0.2 * s, z + 0.05 * s)], 0.05 * s, color=col, segs=6))
    out.append(tube([(x, y + 0.35 * s, z + 0.2 * s), (x + 0.3 * face * s, y + 0.4 * s, z + 0.3 * s), (x + 0.4 * face * s, y + 0.1 * s, z + 0.6 * s),
                     (x + 0.35 * face * s, y - 0.1 * s, z + 0.95 * s)], [0.1 * s, 0.14 * s, 0.12 * s, 0.03 * s], color=col, segs=8, smooth=3))
    bib = cloth(0.32 * s, 0.25 * s, nx=3, ny=3, thickness=0.02 * s, color="msn_red_hood",
                shape=lambda u, v: (0, -0.06 * s * math.sin(u * math.pi), 0), loc=(x, y - 0.22 * s, z + 0.98 * s))
    out.append(bib)
    return out


@builder
def Fox_Shrine():
    p = []
    for k, (w, h) in enumerate(((2.8, 0.5), (2.3, 0.45), (1.9, 0.4))):
        p.append(box((w, w * 0.85, h), loc=(0, 0, 0.25 + sum(x[1] for x in ((2.8, 0.5), (2.3, 0.45), (1.9, 0.4))[:k])), color="stone", bevel=0.05))
    base_z = 1.35
    p.append(box((1.5, 1.2, 1.3), loc=(0, 0.1, base_z + 0.65), color="wood_dark", bevel=0.04))
    for x in (-0.35, 0.35):
        p.append(box((0.68, 0.06, 1.1), loc=(x, -0.52, base_z + 0.62), color="wood", bevel=0.02))
        p.append(sphere(0.04, loc=(x * 0.2, -0.57, base_z + 0.62), color="brass", segs=6, rings=4))
    for side in (-1, 1):
        r = box((2.1, 1.0, 0.1), color="verdigris", bevel=0.02)
        move(r, rot=(0, side * 28, 0), loc=(side * 0.48, 0.1, base_z + 1.55))
        move(r, rot=(0, 0, 90), loc=(0, 0, 0))
        p.append(r)
    for side in (-1, 1):
        rr = box((1.0, 2.1, 0.1), color="verdigris", bevel=0.02)
        move(rr, rot=(side * -28, 0, 0), loc=(0, side * 0.44 + 0.1, base_z + 1.55))
        p.append(rr)
    p.pop(-3); p.pop(-3)
    p.append(cyl(0.06, 2.2, loc=(0, 0.1, base_z + 1.82), rot=(90, 0, 0), color="wood_dark", segs=8))
    # paper streamer and a rope with a tassel
    p.append(tube([(-0.7, -0.62, base_z + 1.28), (0, -0.7, base_z + 1.18), (0.7, -0.62, base_z + 1.28)], 0.04, color="burlap", segs=6, smooth=2))
    for x in (-0.3, 0.3):
        p.append(slab([(0, 0), (0.1, -0.1), (0.0, -0.2), (0.1, -0.3), (0, -0.4)], 0.01, color="paper", rot=(90, 0, 0),
                      loc=(x, -0.7, base_z + 1.2)))
    # the empty offering plate
    p.append(lathe([(0.0, 0.0), (0.3, 0.0), (0.38, 0.05), (0.4, 0.08), (0.0, 0.03)], color="msn_porcelain", segs=20,
                   loc=(0, -1.0, 1.0)))
    p.append(box((0.9, 0.5, 0.12), loc=(0, -1.0, 0.94), color="wood", bevel=0.02))
    p += _sitting_fox((-1.05, -0.95, 1.4 - 0.45), 0.95, face=-1)
    p += _sitting_fox((1.05, -0.95, 1.4 - 0.45), 0.95, face=1)
    for i in range(3):
        p.append(rock(0.12, loc=(0.6 + i * 0.25, -1.2, 1.0), color="moss", seed=i, subdiv=1, scale=(1, 1, 0.4)))
    K.export_asset(p, "Fox_Shrine", fcat("The Kitsune"), origin="bottom",
                   roblox="Anchored trigger on an Old Babel rooftop (ordinary, no glow). Place fried tofu on the plate "
                          "during a Sunshower.")


def _fox_head(F, nt, s, col="fur_white", glow=SB, bone="Head"):
    c = nt + V(0, -0.25 * s, 0.1 * s)
    tip = c + V(0, -0.65 * s, -0.12 * s)
    F.add(skin_body([tuple(nt), tuple(c), tuple(c.lerp(tip, 0.6)), tuple(tip)], [(0, 1), (1, 2), (2, 3)],
                    [(0.2 * s, 0.22 * s), (0.27 * s, 0.25 * s), (0.13 * s, 0.11 * s), (0.06 * s, 0.05 * s)], color=col, subdiv=2,
                    name="fx"), bone)
    F.add(sphere(0.04 * s, loc=tuple(tip + V(0, -0.03 * s, 0.02 * s)), color="soot", segs=6, rings=4), bone)
    for x in (-1, 1):
        F.add(sphere(0.045 * s, loc=tuple(c + V(x * 0.14 * s, -0.2 * s, 0.1 * s)), color=glow, segs=8, rings=6, scale=(1.4, 0.6, 0.7)), bone)
        e = cone(0.13 * s, 0.42 * s, loc=tuple(c + V(x * 0.15 * s, 0.05 * s, 0.33 * s)), rot=(-8, x * 12, 0), color=col, segs=8)
        scale_xy(e, 1.0, 0.45, cx=c.x + x * 0.15 * s, cy=c.y + 0.05 * s)
        F.add(e, bone)
        F.add(tube([tuple(c + V(x * 0.12 * s, -0.25 * s, 0.14 * s)), tuple(c + V(x * 0.22 * s, -0.05 * s, 0.22 * s))], [0.015 * s, 0.005 * s],
                   color="ink", segs=4), bone)
    F.j["snout"] = tip
    F.j["head_c"] = c


@builder
def Fox_Lantern_Bearer():
    s = 6.0 / 6
    F = humanoid(H=6.0, shoulders=0.85, girth=0.85, hips=0.9, skin="fur_white", shirt="cloth_white", pants="cloth_white", shoes="wood",
                 head=lambda F, nt, s: _fox_head(F, nt, s), robe="cloth_white", robe_flare=1.1, arm_l=(8, 55, 50), arm_r=(8, 50, 40),
                 fists=(True, True), seed=18)
    j = F.j
    for nm in ("L", "R"):                                                  # wide hanging sleeves
        sl = cloth(1.0 * s, 1.3 * s, nx=5, ny=6, color="cloth_white", thickness=0.04 * s,
                   shape=lambda u, v: (0, 0.5 * s * math.sin(u * math.pi) * v, 0))
        move(sl, rot=(0, 0, 90), loc=tuple(j["el" + nm].lerp(j["wr" + nm], 0.4) + V(0, 0, -0.05 * s)))
        F.add(sl, ("Left" if nm == "L" else "Right") + "LowerArm")
    belt(F, s, col="cloth_grey", buckle=None, rx=0.6 * s, ry=0.45 * s)
    F.add(tube([tuple(j["pelvis"] + V(0, 0.4 * s, -0.1 * s)), tuple(j["pelvis"] + V(0.3 * s, 1.1 * s, -0.8 * s)),
                tuple(j["pelvis"] + V(0.4 * s, 1.5 * s, -1.6 * s)), tuple(j["pelvis"] + V(0.2 * s, 1.6 * s, -2.4 * s))],
               [0.18 * s, 0.32 * s, 0.28 * s, 0.05 * s], color="fur_white", segs=10, smooth=3), "LowerTorso")
    # lantern pole held across both hands, paper lantern of foxfire at the top
    g = grip_point(F, "R").lerp(grip_point(F, "L"), 0.5)
    top = g + V(0, -0.6, 3.0)
    pole = [rod(g - V(0, -0.15, 1.2), top, 0.05, color="wood_light")]
    pole.append(rod(top, top + V(0, -0.8, 0.1), 0.04, color="wood_light"))
    lp = top + V(0, -0.8, -0.65)
    pole.append(tube([tuple(top + V(0, -0.8, 0.1)), tuple(lp + V(0, 0, 0.55))], 0.01, color="burlap", segs=4))
    pole.append(lathe([(0.0, -0.45), (0.22, -0.45), (0.33, -0.25), (0.36, 0.0), (0.33, 0.25), (0.22, 0.45), (0.0, 0.45)], color=SB,
                      segs=16, loc=tuple(lp)))
    for k in range(6):
        pole.append(torus(0.36 * math.cos((k - 2.5) / 3.0 * 1.2), 0.012, loc=tuple(lp + V(0, 0, (k - 2.5) * 0.16)), color="wood_dark", seg=16, seg2=4))
    for zz in (-0.47, 0.47):
        pole.append(cyl(0.2, 0.06, loc=tuple(lp + V(0, 0, zz)), color="wood_dark", segs=12))
    F.add(pole, "RightHand")
    export_fig(F, "Fox_Lantern_Bearer", fcat("The Kitsune"),
               "Rigged procession NPC (R15 bones + tail). The wedding procession of fox lanterns crosses the rooftops; "
               "it turns to look back at random moments. Lantern and eyes are _Glow (Neon).")


@builder
def The_Kitsune():
    F = quadruped(L=6.4, H=3.6, W=0.85, fur="fur_white", eyes=SB, head=lambda F, nt, s: _fox_head(F, nt, s * 1.3), tail=0,
                  leg_t=0.8, chest=0.9, lumpy=0.02, seed=19, neck_up=0.8, stride=0.3)
    s = 3.6 / 3.0
    j = F.j
    base = j["hips"] + V(0, 0.75 * s, 0.25 * s)
    for k in range(9):                                                      # nine tails, fanned
        a = math.radians(-70 + k * 17.5)
        d = V(math.sin(a) * 0.9, 0.9, 0.55 + 0.35 * math.cos(a)).normalized()
        L = 3.3 * s * (0.9 + 0.1 * math.cos(a))
        pts = [base, base + d * L * 0.35 + V(0, 0, 0.3 * s), base + d * L * 0.7 + V(0, 0, 0.4 * s), base + d * L + V(0, -0.2 * s, 0.1 * s)]
        tl = tube([tuple(q) for q in pts], [0.18 * s, 0.38 * s, 0.32 * s, 0.05 * s], color="fur_white", segs=10, smooth=3)
        tip = tube([tuple(pts[2].lerp(pts[3], 0.45)), tuple(pts[3] + d * 0.15 * s)], [0.22 * s, 0.02 * s], color=SB, segs=8)
        F.add([tl, tip], "Tail%d" % (k + 1))
        F.bone("Tail%d" % (k + 1), base, pts[3], "Spine")
    hc = j["head_c"]
    for x in (-1, 1):                                                        # ink markings
        F.add(tube([tuple(hc + V(x * 0.25 * s, -0.2 * s, 0.35 * s)), tuple(hc + V(x * 0.15 * s, -0.45 * s, 0.25 * s))], [0.03 * s, 0.005 * s],
                   color="ink", segs=4), "Head")
    for i in range(10):
        t = i / 9
        p0 = j["neck1"].lerp(j["chest"], t)
        F.add(cone(0.15 * s, 0.4 * s, loc=tuple(p0 + V(0, -0.2 * s, -0.25 * s)), rot=(160, 0, 0), color="fur_white", segs=5), "Chest")
    export_fig(F, "The_Kitsune", fcat("The Kitsune"),
               "Rigged true form (quadruped + Tail1-9 bones). Shown as the 'shadow with tails' and on the Living Sky. "
               "In the final trial she wears the player's own avatar (runtime clone). Tail tips and eyes are _Glow (Neon).")


@builder
def Hall_Mirror():
    p = []
    W, H = 3.2, 6.8
    p.append(box((W, 0.12, H), loc=(0, 0, 1.0 + H / 2), color="mirror"))
    for x in (-W / 2 - 0.15, W / 2 + 0.15):
        p.append(lathe([(0.25, 0.0), (0.3, 0.3), (0.18, 0.5), (0.16, H - 0.4), (0.24, H - 0.2), (0.2, H)], loc=(x, 0, 1.0), color="msn_gold_old", segs=12))
    p.append(torus(W / 2 + 0.15, 0.17, loc=(0, 0, 1.0 + H), rot=(90, 0, 0), color="msn_gold_old", seg=22, seg2=8, arc=180))
    p.append(slab([(math.cos(a) * (W / 2), math.sin(a) * (W / 2)) for a in [i * math.pi / 12 for i in range(13)]], 0.1, color="mirror",
                  rot=(90, 0, 0), loc=(0, 0, 1.0 + H)))
    p.append(box((W + 0.6, 0.35, 0.3), loc=(0, 0, 1.0), color="msn_gold_old", bevel=0.05))
    p.append(sphere(0.3, loc=(0, -0.1, 1.0 + H + W / 2 + 0.2), color="msn_gold_old", segs=12, rings=8, scale=(1, 0.5, 1.2)))
    for x in (-1.2, 1.2):                                                   # feet
        p.append(box((0.4, 1.8, 0.3), loc=(x, 0, 0.15), color="msn_gold_old", bevel=0.06))
        p.append(box((0.3, 0.3, 0.9), loc=(x, 0, 0.6), color="msn_gold_old", bevel=0.05))
    p.append(box((W, 0.1, H), loc=(0, 0.12, 1.0 + H / 2), color="wood_dark"))
    for (a, b) in (((-0.9, 5.4), (0.2, 4.1)), ((0.2, 4.1), (1.1, 3.2)), ((0.2, 4.1), (-0.4, 2.6)), ((0.2, 4.1), (0.9, 5.6))):
        p.append(tube([(a[0], -0.08, a[1] + 1.0), (b[0], -0.08, b[1] + 1.0)], 0.015, color="soot", segs=4))
    K.export_asset(p, "Hall_Mirror", fcat("The Kitsune"), origin="bottom",
                   roblox="Anchored, many instances: the hall of mirrors. Use a reflective SurfaceAppearance or "
                          "Reflectance on the glass in Studio.")


@builder
def Candle_Tree():
    p = []
    Ht = 38.0
    p.append(cyl(1.1, Ht * 0.95, loc=(0, 0, Ht * 0.475), r_top=0.2, color="bark_dark", segs=14))
    rnd = random.Random(12)
    tiers = 10
    for t in range(tiers):
        f = t / (tiers - 1)
        z0 = 3.0 + f * (Ht - 6.0)
        R = 9.0 * (1 - f) ** 0.9 + 1.2
        h = 5.5 * (1 - f * 0.5)
        tier = lathe([(0.0, z0 + h), (R * 0.25, z0 + h * 0.75), (R * 0.7, z0 + h * 0.3), (R, z0), (R * 0.92, z0 - 0.25), (R * 0.4, z0 + h * 0.2),
                      (0.0, z0 + h * 0.35)], color="leaf_dark" if t % 2 else "msn_vine", segs=24)
        ripple(tier, n=9 + t % 3, amp=0.14, z0=z0, z1=z0 + h, phase=t)
        add_noise(tier, 0.15, 0.5, seed=t)
        p.append(tier)
        n = max(4, int(R * 0.9))
        for k in range(n):
            a = 2 * math.pi * (k + rnd.uniform(-0.2, 0.2)) / n + t
            rr = R * rnd.uniform(0.82, 0.95)
            zz = z0 + (1 - rr / R) * h * 0.55
            p += candle((math.cos(a) * rr, math.sin(a) * rr, zz), h=0.55, r=0.08, color="msn_wax_white", flame_col="glow_lantern", drip=False)
    star = slab([(math.cos(math.pi / 2 + i * math.pi / 5) * (1.4 if i % 2 == 0 else 0.6), math.sin(math.pi / 2 + i * math.pi / 5) * (1.4 if i % 2 == 0 else 0.6))
                 for i in range(10)], 0.3, color=SB, rot=(90, 0, 0), loc=(0, 0, Ht + 1.0))
    p.append(star)
    p.append(ground_disc(3.5, 0.4, "snow", seed=3))
    K.export_asset(p, "Candle_Tree", fcat("The Little Match Girl"), origin="bottom",
                   roblox="Anchored climbable vision-level set piece (~40 tall). Candle flames (_Glow, warm) detach and "
                          "rise like stars as the player climbs; the top star (_Glow2, silver-blue) is the final light.")


@builder
def Vision_Stove():
    p = []
    p.append(lathe([(0.0, 0.9), (0.9, 0.9), (1.05, 1.1), (1.25, 1.8), (1.3, 2.6), (1.15, 3.3), (0.95, 3.6), (1.05, 3.7), (1.0, 3.85),
                    (0.4, 4.0), (0.0, 4.0)], color="iron", segs=24))
    for z in (1.15, 2.2, 3.65):
        p.append(torus(1.2 if z < 3 else 1.02, 0.06, loc=(0, 0, z), color="brass", seg=28, seg2=5))
    for k in range(4):                                                         # curled cast legs
        a = math.radians(45 + k * 90)
        d = V(math.cos(a), math.sin(a), 0)
        p.append(tube([tuple(d * 0.8 + V(0, 0, 1.0)), tuple(d * 1.1 + V(0, 0, 0.5)), tuple(d * 1.25 + V(0, 0, 0.08))], [0.13, 0.1, 0.12],
                      color="iron", segs=8, smooth=2))
    p.append(box((1.0, 0.25, 0.9), loc=(0, -1.2, 2.4), color="iron", bevel=0.06))
    p.append(box((0.75, 0.15, 0.6), loc=(0, -1.3, 2.4), color="glow_fire"))
    for x in (-0.25, 0.0, 0.25):
        p.append(cyl(0.025, 0.65, loc=(x, -1.38, 2.4), color="iron", segs=5))
    p.append(cyl(0.06, 0.4, loc=(0.6, -1.35, 2.4), rot=(90, 0, 0), color="brass", segs=8))
    p.append(box((1.1, 0.5, 0.25), loc=(0, -1.05, 1.15), color="iron", bevel=0.04))
    p.append(cyl(0.35, 2.4, loc=(0, 0.3, 5.2), color="iron", segs=14))
    p.append(tube([(0, 0.3, 6.3), (0, 0.4, 6.8), (0, 1.0, 7.1), (0, 2.5, 7.1)], 0.35, color="iron", segs=14, smooth=2))
    k = lathe([(0.0, 0.0), (0.4, 0.0), (0.48, 0.25), (0.42, 0.5), (0.15, 0.62), (0.08, 0.75), (0.0, 0.75)], color="copper", segs=16, loc=(-0.6, -0.3, 4.0))
    p.append(k)
    p.append(cone(0.08, 0.45, loc=(-1.05, -0.3, 4.4), rot=(0, -60, 0), color="copper", segs=8))
    p.append(torus(0.3, 0.03, loc=(-0.6, -0.3, 4.9), rot=(90, 0, 0), color="copper", seg=12, seg2=4, arc=180))
    K.export_asset(p, "Vision_Stove", fcat("The Little Match Girl"), origin="bottom",
                   roblox="Anchored vision-level prop (the warm house). Fire window is _Glow (Neon, warm).")


@builder
def Grandmother_of_Light():
    s = 5.4 / 6
    F = humanoid(H=5.4, shoulders=0.92, hips=1.1, girth=1.05, belly=0.2, hunch=8, skin="skin_pale", shirt="cloth_white", pants="cloth_white",
                 shoes="leather", robe="cloth_white", robe_flare=1.1, hair="bun", hair_col="fur_white", eyes="ink",
                 arm_l=(10, 10, 30), arm_r=(10, 65, 5), seed=20)
    j = F.j
    cloak(F, s, "msn_quilt", length=2.0 * s, width=2.1, flare=0.2, wrap=0.9, seed=6)
    F.add(cloth(1.0 * s, 1.8 * s, nx=6, ny=8, color="cloth_grey", thickness=0.04 * s,
                shape=lambda u, v: (0, -0.12 * s * math.sin(u * math.pi) - 0.15 * s * v, 0), loc=tuple(V(0, j["waist"].y - 0.6 * s, j["waist"].z))),
          "LowerTorso")
    c = j["head_c"]
    for x in (-0.12, 0.12):                                                # round spectacles
        F.add(torus(0.07 * s, 0.01 * s, loc=tuple(c + V(x * s, -0.3 * s, 0.03 * s)), rot=(90, 0, 0), color="brass", seg=12, seg2=4), "Head")
    # the outstretched hand holds the light
    F.add(sphere(0.18 * s, loc=tuple(F.j["heR"] + V(0, -0.15 * s, 0.15 * s)), color="glow_lantern", segs=12, rings=8), "RightHand")
    F.add(torus(0.55 * s, 0.025 * s, loc=tuple(c + V(0, 0.3 * s, 0.1 * s)), rot=(80, 0, 0), color="glow_lantern", seg=28, seg2=4), "Head")
    export_fig(F, "Grandmother_of_Light", fcat("The Little Match Girl"),
               "Rigged NPC vision (R15 bones), reaching out a hand. The light in her hand and the faint halo are _Glow "
               "(Neon, warm). Fade out when the last match dies.")


@builder
def The_Cold():
    s = 8.5 / 6
    F = humanoid(H=8.5, shoulders=1.1, girth=0.85, hunch=6, skin="frost", shirt="snow", pants="snow", shoes="ice",
                 head=lambda F, nt, s: faceless_head(F, nt, s, col="frost", smear="ice_dark", glow=SB), robe="snow", robe_flare=1.5,
                 robe_folds=13, arm_l=(40, 25, 20), arm_r=(35, 35, 30), fists=(False, False), lumpy=0.05, seed=21, arm_len=1.15)
    j = F.j
    rnd = random.Random(21)
    for k in range(5):                                                     # blizzard ribbons spiralling round the body
        pts = []
        ph = k * 1.25
        for i in range(14):
            t = i / 13
            a = ph + t * 4.5
            r = (0.9 + 0.6 * math.sin(t * math.pi)) * s
            pts.append((math.cos(a) * r, math.sin(a) * r * 0.8, 0.3 * s + t * 6.8 * s))
        F.add(tube(pts, [0.02 * s] + [0.07 * s] * 12 + [0.005 * s], color="frost" if k % 2 else "snow", segs=4, flat=0.15, smooth=2))
    for k in range(22):                                                    # orbiting ice shards
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(1.4, 2.4) * s
        z = rnd.uniform(1.0, 7.0) * s
        c = cone(rnd.uniform(0.06, 0.14) * s, rnd.uniform(0.3, 0.7) * s, color="ice" if k % 3 else "msn_ice_clear", segs=5)
        move(c, rot=(rnd.uniform(0, 360), rnd.uniform(0, 360), 0), loc=(math.cos(a) * r, math.sin(a) * r, z))
        F.add(c)
    c = j["head_c"]
    for k in range(9):                                                     # icicle crown
        a = math.radians(-160 + k * 40)
        F.add(cone(0.08 * s, (0.6 + 0.3 * (k % 2)) * s, loc=tuple(c + V(math.cos(a) * 0.28 * s, math.sin(a) * 0.28 * s, 0.4 * s)),
                   rot=(math.sin(a) * -25, math.cos(a) * 25, 0), color="ice", segs=5), "Head")
    for nm in ("L", "R"):                                                   # icicle fingers
        for k in range(4):
            F.add(cone(0.05 * s, 0.5 * s, loc=tuple(j["he" + nm] + V((k - 1.5) * 0.06 * s, 0, -0.2 * s)), rot=(180, 0, 0), color="ice", segs=5),
                  ("Left" if nm == "L" else "Right") + "Hand")
    F.add(cloth_strips([tuple(V(math.cos(a) * 1.4 * s, math.sin(a) * 1.2 * s, 0.6 * s)) for a in [i * 0.9 for i in range(7)]],
                       length=1.6 * s, width=0.25 * s, color="snow", seed=3, dir=(0, 1, -0.15)), "LowerTorso")
    export_fig(F, "The_Cold", fcat("The Little Match Girl"),
               "Rigged final-trial boss (R15 bones), ~8.5 studs: a blizzard in the shape of a person. Eyes are _Glow "
               "(Neon). Add a snow ParticleEmitter on UpperTorso.")


K.run_batch(BUILDERS)
