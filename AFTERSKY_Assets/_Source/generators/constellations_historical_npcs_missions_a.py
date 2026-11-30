"""AFTERSKY - Historical mission props, part A (Musashi .. Spartacus).  Category: Missions/Historical/<Name>
Key physical props named in each mission's TRIGGER / MISSION text, plus unique mission figures (rigged).
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/constellations_historical_npcs_missions_a.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from constellations_historical_npcs_lib import *          # noqa
from constellations_historical_npcs_lib import _grid_mesh, _head_deform
from mathutils import Vector, Matrix

D("chn_straw", "fabric", "a8945e", weave=0.2, coarse=1.0)
D("chn_wicker", "fabric", "7d6a48", weave=0.25, coarse=1.0)
D("chn_robe_red", "fabric", "6b2b26", weave=0.06)
D("chn_ceramic", "enamel", "cfc6b0")
D("chn_porcelain", "enamel", "e2ddd2")
D("chn_hull_paint", "painted", "4a5560", rust=0.3)


def cat(m):
    return "Missions/Historical/" + m


def xf(parts, M):
    for o in parts:
        o.data.transform(M)
    return parts


def rotm(rx=0, ry=0, rz=0):
    from mathutils import Euler
    return Euler([math.radians(a) for a in (rx, ry, rz)], 'XYZ').to_matrix().to_4x4()


def place(parts, loc=(0, 0, 0), rot=(0, 0, 0)):
    return xf(parts, Matrix.Translation(Vector(loc)) @ rotm(*rot))


def ink_patch(loc, size, rot=(0, 0, 0), seed=0):
    p = sphere(size, loc=loc, rot=rot, color="chn_ink_smudge", segs=12, rings=6, scale=(1.0, 0.08, 0.6))
    add_noise(p, size * 0.15, scale=3.0, seed=seed)
    return p


# ================================================================================================
# MUSASHI - The Late Duel
# ================================================================================================
def _hull_pt(L, beam, depth, t, th, sheer, transom, bow_curve=1.0, flat_floor=0.0):
    y = -L / 2 + L * t
    if t > 0.5:
        wf = math.cos((t - 0.5) / 0.5 * math.pi / 2) ** (0.75 * bow_curve)
    else:
        wf = transom + (1 - transom) * math.sin(t / 0.5 * math.pi / 2) ** 0.6
    w = max(0.015, beam / 2 * wf)
    dd = depth * (0.55 + 0.45 * (wf ** 0.5)) if t > 0.5 else depth * (0.7 + 0.3 * wf)
    zt = sheer * (2 * t - 1) ** 2
    sn = math.sin(th)
    return Vector((w * math.cos(th), y, zt - (dd + zt) * (sn ** (0.6 + flat_floor))))


def oar(length=7.5, color="driftwood"):
    P = [cyl(0.11, length * 0.7, loc=(0, 0, length * 0.35), color=color, segs=12),
         lathe([(0.0, -0.02), (0.13, 0.0), (0.12, 0.25), (0.1, 0.3)], color=color, segs=12)]
    b2 = slab([(-0.12, 0.0), (0.12, 0.0), (0.36, 0.6), (0.38, length * 0.32), (0.0, length * 0.34),
               (-0.38, length * 0.32), (-0.36, 0.6)], 0.075, color=color)
    b2.data.transform(Matrix.Rotation(math.radians(90), 4, 'X'))
    move(b2, loc=(0, 0, length * 0.66))
    P.append(b2)
    P.append(torus(0.115, 0.04, loc=(0, 0, length * 0.42), color="leather_dark", seg=14, seg2=5))
    return P


def beached_rowboat():
    L, Bm, Dp, sheer, tr = 11.0, 4.0, 1.45, 0.42, 0.5
    P = [hull(L, Bm, Dp, color="driftwood", stations=20, sec=12, sheer=sheer, transom=tr, thick=0.12)]
    # strakes (lapped planks) outside, both sides
    for side in (0, 1):
        for fr in (0.16, 0.32, 0.5, 0.7):
            th = math.pi * (fr if side == 0 else 1 - fr)
            pts = []
            for i in range(21):
                t = i / 20
                p = _hull_pt(L, Bm, Dp, t, th, sheer, tr)
                n = Vector((p.x, 0, p.z + Dp * 0.4)).normalized()
                pts.append(p + n * 0.07)
            P.append(tube(pts, 0.04, color="wood_dark", segs=6, flat=0.45))
    # gunwale rails
    for th in (0.0, math.pi):
        P.append(tube([_hull_pt(L, Bm, Dp, i / 20, th, sheer, tr) + Vector((0, 0, 0.03)) for i in range(21)],
                      0.08, color="wood_dark", segs=8))
    # ribs inside
    for t in (0.2, 0.32, 0.44, 0.56, 0.68, 0.8):
        P.append(tube([_hull_pt(L, Bm, Dp, t, math.pi * k / 10, sheer, tr) * 0.96 + Vector((0, 0, 0.02))
                       for k in range(11)], 0.06, color="wood", segs=6, flat=0.6))
    # thwarts
    for t in (0.3, 0.52, 0.72):
        w = hull_width(L, Bm, -L / 2 + L * t, tr)
        P.append(box((2 * w - 0.15, 0.7, 0.12), loc=(0, -L / 2 + L * t, -0.42), color="wood", bevel=0.03))
    # transom board and stern knee
    P.append(box((Bm * tr - 0.1, 0.14, Dp * 0.9), loc=(0, -L / 2 + 0.05, -Dp * 0.45 + sheer * 0.6), color="wood"))
    # oarlocks
    for sx in (-1, 1):
        y = -L / 2 + L * 0.55
        w = hull_width(L, Bm, y, tr)
        P.append(torus(0.12, 0.03, loc=(sx * w, y, 0.18), rot=(90, 0, 0), color="iron", arc=200, seg=10, seg2=5))
    # bow ring + painter rope coiling onto the sand
    bow = _hull_pt(L, Bm, Dp, 1.0, math.pi / 2, sheer, tr)
    P.append(torus(0.12, 0.03, loc=(0, L / 2 - 0.15, sheer * 0.7), rot=(0, 90, 0), color="iron", seg=10, seg2=5))
    P.append(tube([(0, L / 2 - 0.1, sheer * 0.65), (0.3, L / 2 + 0.4, 0.0), (0.6, L / 2 + 1.0, -Dp - 0.05),
                   (1.2, L / 2 + 1.4, -Dp - 0.08)], 0.05, color="burlap", smooth=4, segs=6))
    for k in range(3):
        P.append(torus(0.35 - k * 0.07, 0.05, loc=(1.6, L / 2 + 1.5, -Dp - 0.05 + 0.08 * k), color="burlap", seg=18,
                       seg2=5))
    # bilge water + sand inside
    P.append(sphere(1.3, loc=(0, -0.8, -Dp + 0.12), color="water", segs=16, rings=6, scale=(0.9, 2.4, 0.06)))
    # the oar, lying across a thwart and over the side
    o = oar(7.6)
    place(o, loc=(0.0, 0.0, 0.0), rot=(0, 0, 0))
    xf(o, rotm(0, 72, 18))
    xf(o, Matrix.Translation((-1.8, 0.4, -0.2)))
    P += o
    xf(P, rotm(0, 9, 0) @ rotm(4, 0, 0))
    K.export_asset(P, "Beached_Rowboat", cat("Musashi"), origin="bottom",
                   notes="Trigger: the beached rowboat in the Rootwild's flooded clearing, ~11 studs long, its oar "
                         "lying across the thwart. Rowed to the island at dawn.",
                   roblox="Anchored prop (or unanchor + VehicleSeat for the row). Oar is part of this mesh; the "
                          "carved sword is the separate Carved_Oar_Sword tool.")


def carved_oar_sword():
    P = [cyl(0.125, 1.75, loc=(0, 0, -0.18), color="driftwood", segs=14)]
    for i in range(10):
        P.append(torus(0.13, 0.03, loc=(0, 0, -0.92 + i * 0.15), rot=(10 if i % 2 else -10, 0, 0), color="burlap",
                       seg=14, seg2=5))
    P.append(lathe([(0.0, -1.32), (0.12, -1.3), (0.16, -1.2), (0.15, -1.08), (0.12, -1.02)], color="driftwood",
                   segs=14))
    # lashed driftwood crosspiece as a crude guard
    P.append(box((0.95, 0.2, 0.16), loc=(0, 0, 0.72), color="wood_dark", bevel=0.04))
    for sx in (-1, 1):
        P.append(torus(0.16, 0.025, loc=(sx * 0.16, 0, 0.72), rot=(0, 90, 45 * sx), color="burlap", seg=12, seg2=4))
    # carved blade: the old oar blade whittled to an edge (edge toward -Y)
    edge = [(0.0, -0.22), (1.2, -0.3), (2.4, -0.3), (3.3, -0.2), (3.85, -0.04), (4.0, 0.08), (3.4, 0.2), (1.0, 0.2),
            (0.0, 0.17)]
    b = blade(edge, thickness=0.22, spine=0.12, flat=0.55, color="driftwood", name="blade")
    K.move(b, rot=(90, -90, 0), loc=(0, 0, 0.78))
    P.append(b)
    # knife-cut facets and a band of the oar's old paint
    for i, z in enumerate((1.4, 2.1, 2.9, 3.6)):
        P.append(box((0.03, 0.18, 0.3), loc=(0.1, -0.03, z), rot=(0, 0, 0), color="wood_light", bevel=0.01))
    P.append(box((0.235, 0.52, 0.22), loc=(0, -0.03, 1.0), color="paint_blue", bevel=0.01))
    K.export_asset(P, "Carved_Oar_Sword", cat("Musashi"), origin=(0, 0, 0),
                   notes="The oar carved into a wooden sword (hold interact 5 s with a bladed weapon). ~5.3 studs.",
                   roblox="Tool Handle. Grip at pivot, blade +Z (along +Y in Roblox), edge -Y. Mission-only weapon.")


def _long_blade_parts():
    P = []
    Lb = 9.4
    curv = lambda x: 0.42 * (x / Lb) ** 2
    n = 18
    edge = [(Lb * i / n, -0.21 + curv(Lb * i / n)) for i in range(n)]
    edge += [(Lb * 0.985, curv(Lb) - 0.08), (Lb, curv(Lb) + 0.1)]
    spine = [(Lb * i / n, 0.15 + curv(Lb * i / n)) for i in range(n, -1, -1)]
    b = blade(edge + spine[1:], thickness=0.1, spine=lambda x: 0.13 + curv(x), flat=0.42, color="steel_dark",
              name="nodachi")
    K.move(b, rot=(90, -90, 0), loc=(0, 0, 1.45))
    P.append(b)
    P.append(box((0.14, 0.4, 0.22), loc=(0, -0.02, 1.48), color="brass", bevel=0.02))          # habaki
    P.append(cyl(0.48, 0.07, loc=(0, 0, 1.3), color="iron", segs=24, scale=(0.85, 1.0, 1.0)))   # tsuba
    P.append(cyl(0.14, 2.6, loc=(0, 0, 0.0), color="paper", segs=12, scale=(0.8, 1.0, 1.0)))      # paper grip
    for i in range(14):
        P.append(torus(0.135, 0.028, loc=(0, 0, -1.15 + i * 0.17), rot=(0, 25 if i % 2 else -25, 0),
                       color="chn_ink_smudge", seg=12, seg2=4, scale=(0.8, 1.0, 1.0)))
    P.append(cyl(0.155, 0.12, loc=(0, 0, -1.33), color="iron", segs=12, scale=(0.8, 1.0, 1.0)))
    for k, z in enumerate((3.2, 5.4, 7.6)):
        P.append(ink_patch((0.06, 0.0 - 0.02, z), 0.28 + 0.06 * k, rot=(0, 0, 90), seed=k))
    return P


def forgotten_long_blade():
    K.export_asset(_long_blade_parts(), "Forgotten_Long_Blade", cat("Musashi"), origin=(0, 0, 0),
                   notes="The Forgotten swordsman's impossibly long blade (~12 studs): twice a player's reach.",
                   roblox="Tool/weapon for the Forgotten swordsman boss. Grip at pivot, blade +Z, edge -Y.")


def forgotten_swordsman():
    B = Body(H=6.3, sex="m", build=0.75, arm_out=14)
    s = B.s
    set_arm(B, "Right", (-0.88 * s, 0.1 * s, 3.55 * s), (-0.9 * s, -0.32 * s, 2.92 * s))
    skin = "chn_paper_ash"
    hp = forgotten(B, skin)
    # ragged straw hat (kasa)
    hat = lathe([(0.0, 0.42 * s), (0.25 * s, 0.32 * s), (0.62 * s, 0.1 * s), (0.66 * s, 0.06 * s),
                 (0.6 * s, 0.07 * s), (0.25 * s, 0.25 * s), (0.0, 0.34 * s)], loc=B.head_c + Vector((0, 0, 0.12 * s)),
                color="chn_straw", segs=28)
    add_noise(hat, 0.015 * s, scale=6, seed=2)
    hp.append(hat)
    P = list(hp)
    P += torso(B, "cloth_black", fit=1.05, collar=False)
    P += sleeves(B, "cloth_black", "long", fit=1.45)
    P.append(skirt(B, "cloth_grey", z_top=B.waist_z, z_bot=0.25 * s, top_r=0.5 * s, flare=1.7, ry=0.75,
                   ragged=0.25 * s, seed=4))
    P += belt(B, "cloth_white", None, r=0.52 * s)
    lh = hand(B, "Left", skin, grip=0.3)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    for side in ("Left", "Right"):
        P += shoe(B, side, "chn_straw", sole="wood_dark")
    P += tatters(B, "chn_paper_ash", [B.L[sd]["wrist"] + Vector((0, 0.05 * s, 0.15 * s)) for sd in ("Left",)] +
                 [Vector((x * s, 0.3 * s, 0.6 * s)) for x in (-0.4, 0.1, 0.5)], seed=3)
    # the long blade, held low and trailing behind
    g = grip_point(B, "Right")
    bl = _long_blade_parts()
    d = Vector((0.05, 0.88, -0.24)).normalized()
    M = Matrix.Translation(g + d * 0.6 * s) @ d.to_track_quat('Z', 'X').to_matrix().to_4x4()
    xf(bl, M)
    P += bl
    export_human(B, P, "Forgotten_Swordsman", cat("Musashi"), head_parts=hp, rhand=rh + bl, lhand=lh,
                 notes="Unique Forgotten: the long-reach swordsman pacing on the island. Paper-thin, ink-smudged face, "
                       "ragged straw hat, trailing ~12-stud blade bound to RightHand.",
                 roblox="Rigged boss (R15 bone names). The blade is bound to RightHand; Forgotten_Long_Blade is the "
                        "same blade as a separate Tool.")


# ================================================================================================
# LEONIDAS - The Hot Gates
# ================================================================================================
def _loose_helmet(seed=0, crest=False, res=(24, 16)):
    B0 = Body(H=5.7)
    s = B0.s

    def msk(u):
        face = smoothstep((0.2 - abs(u[0])) / 0.07) * smoothstep((-u[1] - 0.55) / 0.1) * \
            smoothstep((-0.05 - u[2]) / 0.06)
        eyes = smoothstep((0.6 - abs(u[0])) / 0.08) * smoothstep((0.16 - abs(u[2] - 0.04)) / 0.05) * \
            smoothstep((-u[1] - 0.45) / 0.12)
        bottom = smoothstep((u[2] + 0.82) / 0.08)
        m = max(0.0, min(1.0, (1 - face - eyes))) * bottom
        return 1.0 if m > 0.5 else 0.0       # cut real openings (no head inside a loose helmet)
    sh = _grid_mesh(B0, msk, 1.14, "chn_bronze_old", "helm", segs=res[0], rings=res[1], thick=0.035, inner=0.99)
    add_noise(sh, 0.025, scale=4.0, seed=seed)
    P = [sh]
    if crest:
        P.append(tube([B0.head_c + Vector((0, -0.22, 0.34)), B0.head_c + Vector((0, 0.0, 0.5)),
                       B0.head_c + Vector((0, 0.28, 0.42)), B0.head_c + Vector((0, 0.38, 0.15))], [0.05, 0.08, 0.07, 0.03],
                      color="chn_robe_red", smooth=3, segs=8, flat=0.3))
    xf(P, Matrix.Translation(-B0.head_c))
    return P


def frozen_broken_helmets():
    rnd = random.Random(5)
    P = []
    ice = box((20, 14, 1.4), loc=(0, 0, 0.7), color="ice")
    subdivide(ice, 6)
    for v in ice.data.vertices:
        if v.co.z > 1.0:
            v.co.z += rnd.uniform(-0.12, 0.12)
    ice["ak_nobevel"] = True
    P.append(ice)
    for k in range(5):
        P.append(rock(rnd.uniform(1.2, 2.2), loc=(rnd.uniform(-9, 9), rnd.uniform(-6, 6), 1.3), color="snow", seed=k,
                      scale=(1.6, 1.2, 0.25), subdiv=2))
    for k in range(12):
        h = _loose_helmet(seed=k, crest=(k % 4 == 0), res=(20, 14))
        rx, ry, rz = rnd.uniform(-70, 70), rnd.uniform(-60, 60), rnd.uniform(0, 360)
        place(h, loc=(rnd.uniform(-8.5, 8.5), rnd.uniform(-6, 6), 1.3 + rnd.uniform(-0.15, 0.2)), rot=(rx, ry, rz))
        P += h
    for k in range(4):     # broken spear shafts frozen at angles
        x, y = rnd.uniform(-8, 8), rnd.uniform(-5, 5)
        P.append(tube([(x, y, 0.8), (x + rnd.uniform(-1, 1), y + rnd.uniform(-1, 1), 3.2)], 0.07, color="wood_dark",
                      segs=8))
        P.append(cone(0.08, 0.3, loc=(x + rnd.uniform(-0.3, 0.3), y, 3.25), rot=(rnd.uniform(-30, 30), 0, 0),
                      color="frost", segs=6))
    K.export_asset(P, "Frozen_Broken_Helmets", cat("Leonidas"), origin="bottom",
                   notes="Trigger set dressing for the narrowest point of the Frostbound pass: a 20x14 stud ice sheet "
                         "with broken bronze helmets frozen in. Tile several along the pass ('hundreds').",
                   roblox="Anchored static module, snaps on a 2-stud grid. Place the unmarked crack separately.")


def broken_helmet():
    P = _loose_helmet(seed=21, crest=True, res=(32, 22))
    xf(P, rotm(-8, 0, -30))
    K.export_asset(P, "Broken_Helmet", cat("Leonidas"), origin="bottom",
                   notes="Single loose dented bronze helmet for scattering around the pass.",
                   roblox="Anchored decoration (or physics debris).")


def forgotten_king():
    B = Body(H=7.4, sex="m", build=1.15, arm_out=13)
    s = B.s
    set_arm(B, "Right", (-0.95 * s, -0.05 * s, 3.6 * s), (-0.95 * s, -0.45 * s, 3.05 * s))
    skin = "chn_paper_ash"
    hp = forgotten(B, skin, beard="long", hair_col="chn_paper_dark")
    # tall fluted crown
    c = B.head_c + Vector((0, 0.0, 0.22 * s))
    crown = loft([(c.z, B.head_r.x * 1.1, B.head_r.y * 1.05), (c.z + 0.55 * s, B.head_r.x * 1.25, B.head_r.y * 1.2),
                  (c.z + 0.6 * s, B.head_r.x * 1.28, B.head_r.y * 1.23)], "chn_gold_leaf", segs=24)
    hp.append(crown)
    for k in range(12):
        a = 2 * math.pi * k / 12
        hp.append(box((0.08 * s, 0.05 * s, 0.16 * s), loc=(math.cos(a) * B.head_r.x * 1.27, math.sin(a) * B.head_r.y
                                                            * 1.22, c.z + 0.68 * s), rot=(0, 0, math.degrees(a) + 90),
                      color="chn_gold_leaf"))
    P = list(hp)
    P += torso(B, "cloth_purple", fit=1.1, collar=False)
    P += cuirass(B, "chn_bronze_old", fit=1.2, rim="chn_gold_leaf")
    P += sleeves(B, "cloth_purple", "long", fit=1.35, cuff="chn_gold_leaf")
    P += pauldrons(B, "chn_bronze_old", size=1.1)
    P.append(skirt(B, "cloth_purple", z_top=B.waist_z - 0.2 * s, z_bot=0.08 * s, top_r=0.58 * s, flare=1.45,
                   ry=0.72, ragged=0.2 * s, seed=2))
    P += plate_skirt(B, "chn_bronze_old", B.waist_z - 0.25 * s, 2.4 * s, n=12, r=0.6)
    P += belt(B, "chn_gold_leaf", "chn_gold_leaf", r=0.62 * s, z=B.waist_z - 0.22 * s)
    P += cape(B, "chn_robe_red", length=4.4, width=1.7, ragged=0.4, seed=3)
    lh = hand(B, "Left", skin, grip=0.4)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    g = grip_point(B, "Right")
    sc = [cyl(0.05 * s, 5.2 * s, loc=g + Vector((0, 0, 0.6 * s)), color="chn_gold_leaf", segs=10),
          lathe([(0.0, 0.0), (0.12 * s, 0.05 * s), (0.16 * s, 0.2 * s), (0.08 * s, 0.35 * s), (0.0, 0.42 * s)],
                loc=g + Vector((0, 0, 3.2 * s)), color="chn_gold_leaf", segs=12)]
    P += sc
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark", boot=0.3 * s)
    P += tatters(B, skin, [Vector((x * s, -0.5 * s, 0.4 * s)) for x in (-0.5, 0.0, 0.45)], seed=8)
    export_human(B, P, "Forgotten_King", cat("Leonidas"), head_parts=hp, rhand=rh + sc, lhand=lh,
                 notes="Final trial boss: a Forgotten King in armour (~7.4 studs), tall gold crown, ragged purple robes, "
                       "bronze scale cuirass, sceptre.")


def forgotten_whip_guard():
    B = Body(H=6.2, sex="m", build=0.95, arm_out=14)
    s = B.s
    set_arm(B, "Right", (-0.9 * s, 0.0, 3.55 * s), (-0.95 * s, -0.4 * s, 3.0 * s))
    skin = "chn_paper_grey"
    hp = forgotten(B, skin)
    hp += helm(B, "cloth_black", "dome")
    # face wrap
    hp.append(_grid_mesh(B, lambda u: smoothstep((-0.05 - u[2]) / 0.1) * smoothstep((0.4 - u[1]) / 0.2), 1.08,
                         "cloth_black", "wrap", segs=32, rings=20, inner=0.97))
    P = list(hp)
    P += torso(B, "cloth_brown", fit=1.05, collar=False)
    P += cuirass(B, "chn_bronze_old", fit=1.15)
    P += sleeves(B, "cloth_brown", "short", fit=1.15)
    P += arms_bare(B, skin)
    P.append(skirt(B, "cloth_brown", z_top=B.waist_z, z_bot=1.85 * s, top_r=0.52 * s, flare=1.3, ragged=0.15 * s,
                   seed=5))
    P += trousers(B, "cloth_black", fit=0.95, tuck=True)
    P += belt(B, "leather_dark", "brass", r=0.56 * s)
    lh = hand(B, "Left", skin, grip=0.3)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark", boot=0.5 * s)
    # the whip: handle in the fist, a few coils and a long trailing lash
    g = grip_point(B, "Right")
    wh = [tube([g + Vector((0, 0.05 * s, 0.25 * s)), g + Vector((0, -0.08 * s, -0.4 * s))], [0.045 * s, 0.035 * s],
               color="leather_dark", segs=8)]
    pts = []
    for k in range(40):
        t = k / 39
        a = t * 3 * 2 * math.pi
        pts.append(g + Vector((math.cos(a) * 0.28 * s - 0.05 * s, math.sin(a) * 0.22 * s - 0.2 * s, -0.55 * s - t * 0.9 * s)))
    pts += [g + Vector((-0.1 * s, -0.6 * s, -2.3 * s)), g + Vector((0.2 * s, -1.4 * s, -2.85 * s)),
            g + Vector((0.6 * s, -2.6 * s, -2.9 * s))]
    wh.append(tube([g + Vector((0, -0.08 * s, -0.4 * s))] + pts, 0.022 * s, color="leather", smooth=2, segs=6))
    P += wh
    export_human(B, P, "Forgotten_Whip_Guard", cat("Leonidas"), head_parts=hp, rhand=rh + wh, lhand=lh,
                 notes="The Forgotten King's whip-wielding guard: wrapped face, bronze scale cuirass, coiled whip.")


# ================================================================================================
# JOAN OF ARC - The Siege Bell
# ================================================================================================
def sunken_siege_bell():
    rnd = random.Random(3)
    prof = [(0.0, 3.45), (0.55, 3.38), (0.95, 3.15), (1.05, 2.6), (1.12, 1.8), (1.4, 0.95), (1.78, 0.25),
            (1.86, 0.06), (2.0, 0.0), (2.05, 0.18), (1.65, 0.92), (1.32, 1.8), (1.2, 2.6), (1.13, 3.2), (0.95, 3.55),
            (0.55, 3.75), (0.0, 3.8)]
    bell = lathe(prof, color="chn_bronze_old", segs=40)
    P = [bell]
    P.append(torus(1.98, 0.08, loc=(0, 0, 0.18), color="chn_bronze_old", seg=40, seg2=6))
    P.append(torus(1.16, 0.05, loc=(0, 0, 2.7), color="chn_bronze_old", seg=36, seg2=5))
    P.append(torus(0.4, 0.12, loc=(0, 0, 3.95), rot=(90, 0, 0), color="chn_bronze_old", seg=18, seg2=8))
    # clapper inside
    P.append(tube([(0, 0, 3.3), (0, 0.1, 1.2)], 0.09, color="iron", segs=8))
    P.append(sphere(0.32, loc=(0, 0.12, 1.05), color="iron", segs=14, rings=8))
    # crack up the side
    P.append(box((0.07, 0.06, 1.6), loc=(1.62, -0.6, 0.85), rot=(0, -22, -20), color="soot"))
    # verdigris crust and barnacles
    for k in range(14):
        a = rnd.uniform(0, 2 * math.pi); z = rnd.uniform(0.3, 3.2)
        r = 1.85 - 0.25 * z if z < 1.5 else 1.15
        P.append(sphere(rnd.uniform(0.25, 0.5), loc=(math.cos(a) * r, math.sin(a) * r, z), color="verdigris", segs=10,
                        rings=6, scale=(1, 1, 0.5), rot=(0, 90, math.degrees(a))))
    for k in range(26):
        a = rnd.uniform(0, 2 * math.pi); z = rnd.uniform(0.1, 3.0)
        r = (1.95 - 0.28 * z if z < 1.5 else 1.18) + 0.02
        n = Vector((math.cos(a), math.sin(a), 0.25))
        c = cyl(rnd.uniform(0.05, 0.1), 0.1, r_top=0.03, segs=8, color="bone_dark")
        along(c, Vector((math.cos(a) * r, math.sin(a) * r, z)), Vector((math.cos(a) * r, math.sin(a) * r, z)) + n)
        P.append(c)
    xf(P, rotm(0, 82, 12))
    xf(P, Matrix.Translation((0, 0, 2.0)))
    # broken headstock beam and iron straps, silt mound
    P.append(box((0.7, 4.8, 0.7), loc=(-1.8, 2.6, 0.4), rot=(8, 4, 30), color="wood_dark", bevel=0.06))
    for y in (1.0, 3.0):
        P.append(torus(0.5, 0.05, loc=(-1.45 + (y - 2) * 0.5, 1.4 + y, 0.45), rot=(0, 90, 30), color="rust", seg=16,
                       seg2=4, scale=(1.0, 1.0, 0.9)))
    P.append(rock(2.6, loc=(0.4, 0.4, -0.3), color="mud", seed=4, scale=(1.6, 1.3, 0.28)))
    for k in range(6):
        kp = Vector((rnd.uniform(-2.2, 2.2), rnd.uniform(-2.0, 2.0), 0.15))
        P.append(tube([kp, kp + Vector((rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), 1.2)),
                       kp + Vector((rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 2.2))], [0.08, 0.05, 0.02],
                      color="kelp", smooth=3, segs=6, flat=0.3))
    K.export_asset(P, "Sunken_Siege_Bell", cat("Joan_of_Arc"), origin="bottom",
                   notes="Trigger: the cathedral's fallen bell lying in the flooded nave. Strike it underwater and it "
                         "rings. Bell ~4 studs tall, cracked, crusted with verdigris and barnacles.",
                   roblox="Anchored. Give it a hit-detection part; play the bell sound underwater.")


def banner_of_orleans():
    P = [cyl(0.09, 10.4, loc=(0, 0, 5.4), color="wood_dark", segs=12),
         cone(0.1, 0.55, loc=(0, 0, 0.0), rot=(180, 0, 0), color="iron", segs=8),
         cyl(0.11, 0.3, loc=(0, 0, 0.35), color="iron", segs=10)]
    P[1].data.transform(Matrix.Translation((0, 0, 0.25)))
    tip = blade([(0.0, -0.14), (0.45, -0.2), (1.1, 0.0), (0.45, 0.2), (0.0, 0.14)], thickness=0.06, color="steel",
                flat=0.3)
    K.move(tip, rot=(90, -90, 0), loc=(0, 0, 10.6))
    P.append(tip)
    P.append(cyl(0.12, 0.3, loc=(0, 0, 10.55), color="iron", segs=10))
    P.append(tube([(-1.45, 0, 9.4), (1.45, 0, 9.4)], 0.06, color="wood_dark", segs=8))
    for sx in (-1, 1):
        P.append(sphere(0.1, loc=(sx * 1.48, 0, 9.4), color="brass", segs=10, rings=6))
        P.append(tube([(sx * 1.4, 0, 9.35), (sx * 1.45, -0.05, 8.7)], 0.04, color="chn_gold_leaf", segs=6))
        P.append(cone(0.08, 0.3, loc=(sx * 1.45, -0.05, 8.55), rot=(180, 0, 0), color="chn_gold_leaf", segs=8))

    def shp(u, v):
        notch = max(0.0, 1 - abs(u - 0.5) * 4) * max(0.0, (v - 0.75) / 0.25) * 1.1
        return (0.0, 0.18 * math.sin(u * 5 + v * 3) * v + 0.1 * v, notch)
    flag = sheet(2.8, 4.6, nx=14, ny=18, shape=shp, thickness=0.04, color="cloth_white")
    move(flag, loc=(0, 0.06, 9.35))
    P.append(flag)
    # appliqued star device (no text), border stripes
    st = slab([(math.cos(math.radians(90 + 36 * k)) * (0.6 if k % 2 == 0 else 0.25),
                math.sin(math.radians(90 + 36 * k)) * (0.6 if k % 2 == 0 else 0.25)) for k in range(10)], 0.03,
              color="cloth_blue")
    move(st, rot=(90, 0, 0), loc=(0, 0.01, 7.4))
    P.append(st)
    P.append(box((2.8, 0.05, 0.18), loc=(0, 0.02, 9.15), color="cloth_blue"))
    K.export_asset(P, "Banner_of_Orleans", cat("Joan_of_Arc"), origin="bottom",
                   notes="The banner given for the Siege Bell mission, planted in the plaza. ~11 studs; iron butt "
                         "spike at the base, lance head on top.",
                   roblox="Plantable mission object with health (enemies try to take it). Pivot at the spike tip.")


def forgotten_siege_engine():
    P, arm_p, cw_p, sl_p = [], [], [], []
    for sx in (-1, 1):
        x = sx * 2.2
        P.append(box((0.6, 13, 0.6), loc=(x, 0, 0.3), color="wood_dark", bevel=0.05))
        P.append(plank((x, -4.6, 0.5), (x, 0, 9.3), 0.55, 0.55, "wood_dark"))
        P.append(plank((x, 4.6, 0.5), (x, 0, 9.3), 0.55, 0.55, "wood_dark"))
        P.append(plank((x, -2.6, 4.6), (x, 2.6, 4.6), 0.45, 0.45, "wood"))
        for y in (-4.8, 4.8):
            P.append(box((0.5, 0.5, 0.5), loc=(x, y, 0.75), color="wood"))
        for z in (1.5, 3.0, 6.0):
            P += [box((0.62, 0.62, 0.12), loc=(x, -4.6 * (9.3 - z) / 8.8, z), color="iron")]
    for y in (-5.6, 0.0, 5.6):
        P.append(box((5.0, 0.5, 0.5), loc=(0, y, 0.55), color="wood_dark", bevel=0.04))
    P.append(cyl(0.3, 5.2, loc=(0, 0, 9.3), rot=(0, 90, 0), color="iron", segs=14))
    for sx in (-1, 1):
        P.append(cyl(0.45, 0.4, loc=(sx * 2.55, 0, 9.3), rot=(0, 90, 0), color="iron", segs=12))
    # throwing arm (long end trailing back and down)
    piv = Vector((0, 0, 9.3))
    d = Vector((0, math.cos(math.radians(38)), -math.sin(math.radians(38))))
    tip = piv + d * 11.0
    short = piv - d * 3.4
    arm_p.append(plank(short, tip, 0.55, 0.6, "wood_dark"))
    for t in (0.15, 0.5, 0.8):
        q = short + (tip - short) * t
        arm_p.append(box((0.62, 0.3, 0.67), loc=q, rot=(-38, 0, 0), color="iron"))
    # counterweight box of stone, hinged below the short end
    cw_p.append(box((3.0, 2.6, 2.8), loc=short + Vector((0, 0, -2.3)), color="wood", bevel=0.06))
    for k in range(5):
        cw_p.append(rock(0.6, loc=short + Vector((random.Random(k).uniform(-1, 1), random.Random(k + 9).uniform(-0.8, 0.8),
                                                   -0.8)), color="stone", seed=k))
    cw_p.append(tube([short + Vector((-1.2, 0, -0.9)), short + Vector((0, 0, 0.05)), short + Vector((1.2, 0, -0.9))],
                     0.06, color="iron", segs=6))
    # sling and pouch on the ground
    pouch = tip + Vector((0, 1.2, -tip.z + 0.25))
    sl_p.append(tube([tip, tip + Vector((0, 0.8, -1.0)), pouch + Vector((-0.4, 0, 0.1))], 0.04, color="burlap",
                     smooth=3, segs=6))
    sl_p.append(tube([tip, tip + Vector((0, 1.0, -1.1)), pouch + Vector((0.4, 0, 0.1))], 0.04, color="burlap",
                     smooth=3, segs=6))
    sl_p.append(sphere(0.55, loc=pouch, color="leather", segs=14, rings=8, scale=(1.0, 0.8, 0.45)))
    # Forgotten: everything wrapped in torn paper and ink
    rnd = random.Random(9)
    pap = []
    for k in range(14):
        a = Vector((rnd.choice((-2.2, 2.2)), rnd.uniform(-4, 4), rnd.uniform(1.0, 8.0)))
        pap.append(sheet(rnd.uniform(0.5, 1.0), rnd.uniform(0.8, 1.6), nx=2, ny=3, thickness=0.02,
                         color="chn_paper_ash", shape=lambda u, v: (0, 0.1 * v, 0)))
        move(pap[-1], rot=(0, 0, 90 + rnd.uniform(-20, 20)), loc=a + Vector((0.33 * (1 if a.x > 0 else -1), 0, 0)))
    for k in range(6):
        q = short + (tip - short) * rnd.uniform(0.1, 0.95)
        pap.append(ink_patch(q + Vector((0.3, 0, 0)), 0.4, rot=(0, 0, 90), seed=k))
    P += pap
    rig = [make_bone("Frame", (0, 0, 0), (0, 0, 9.3)),
           make_bone("Arm", tuple(piv), tuple(tip), parent="Frame", parts=arm_p),
           make_bone("Counterweight", tuple(short), tuple(short + Vector((0, 0, -2.3))), parent="Arm", parts=cw_p),
           make_bone("Sling", tuple(tip), tuple(pouch), parent="Arm", parts=sl_p)]
    P += arm_p + cw_p + sl_p
    K.export_asset(P, "Forgotten_Siege_Engine", cat("Joan_of_Arc"), origin="bottom", rig=rig,
                   notes="One of the four Forgotten siege engines bombarding the plaza: a paper-wrapped counterweight "
                         "trebuchet (~13 studs tall). Destructible mission target.",
                   roblox="Rigged prop: rotate bone 'Arm' about X to throw; 'Counterweight' and 'Sling' hang from it. "
                          "Anchor the frame.")


# ================================================================================================
# TESLA - Wardenclyffe
# ================================================================================================
def torn_lamp_machinery():
    rnd = random.Random(4)
    P = [cyl(2.3, 0.2, loc=(0, 0, 0.1), color="iron", segs=40)]
    P.append(lathe([(0.0, 0.2), (0.9, 0.2), (0.85, 0.5), (0.55, 0.8), (0.5, 2.4), (0.75, 2.75), (1.1, 2.9),
                    (1.1, 3.05), (0.0, 3.05)], color="iron", segs=28))
    P.append(torus(1.3, 0.1, loc=(0, 0, 3.1), color="brass", seg=40, seg2=6))
    # Fresnel lens drum, partly smashed
    for k, z in enumerate((3.3, 3.65, 4.0, 4.35, 4.7, 5.05, 5.4)):
        arc = 360 if k in (0, 1, 6) else rnd.choice((210, 250, 290))
        r = 1.25 - 0.08 * abs(k - 3)
        P.append(torus(r, 0.13, loc=(0, 0, z), rot=(0, 0, rnd.uniform(0, 360)), color="glass", arc=arc, seg=36,
                       seg2=6, scale=(1, 1, 1.25)))
    for k in range(8):
        a = 2 * math.pi * k / 8
        if k == 3:
            continue
        P.append(tube([(math.cos(a) * 1.3, math.sin(a) * 1.3, 3.15), (math.cos(a) * 1.4, math.sin(a) * 1.4, 4.35),
                       (math.cos(a) * 1.2, math.sin(a) * 1.2, 5.6)], 0.05, color="brass", smooth=3, segs=6))
    P.append(lathe([(0.0, 5.55), (1.15, 5.55), (0.9, 5.85), (0.25, 6.1), (0.0, 6.15)], color="brass", segs=28))
    P.append(cyl(0.06, 1.2, loc=(0, 0, 3.6), color="brass", segs=8))
    P.append(sphere(0.32, loc=(0, 0, 4.3), color="glass_dark", segs=16, rings=10))
    # shards on the floor
    for k in range(12):
        sh = slab([(0, 0), (rnd.uniform(0.2, 0.5), rnd.uniform(-0.1, 0.1)), (rnd.uniform(0.1, 0.3), rnd.uniform(0.2, 0.45))],
                  0.04, color="glass", loc=(rnd.uniform(-2, 2), rnd.uniform(-2, 2), 0.23), rot=(0, 0, rnd.uniform(0, 360)))
        P.append(sh)
    # ring of contacts on porcelain insulators, with torn leads
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.3
        c = Vector((math.cos(a) * 1.85, math.sin(a) * 1.85, 0.2))
        P.append(lathe([(0.0, 0.0), (0.18, 0.0), (0.2, 0.1), (0.13, 0.15), (0.17, 0.25), (0.11, 0.32), (0.14, 0.42),
                        (0.06, 0.48), (0.0, 0.48)], loc=c, color="chn_porcelain", segs=14))
        P.append(cyl(0.06, 0.3, loc=c + Vector((0, 0, 0.6)), color="brass", segs=10))
        P.append(cyl(0.11, 0.06, loc=c + Vector((0, 0, 0.68)), color="brass", segs=10))
        if k % 2 == 0:
            P.append(tube([c + Vector((0, 0, 0.65)), c + Vector((math.cos(a) * 0.3, math.sin(a) * 0.3, 0.9)),
                           c + Vector((math.cos(a) * 0.7, math.sin(a) * 0.7, 0.3)),
                           c + Vector((math.cos(a) * 1.0, math.sin(a) * 1.0 + 0.3, 0.05))], 0.05, color="rubber",
                          smooth=3, segs=6))
    # scorch marks (where the pattern flashes in lightning)
    for k in range(5):
        P.append(sphere(rnd.uniform(0.4, 0.7), loc=(rnd.uniform(-1.8, 1.8), rnd.uniform(-1.8, 1.8), 0.2),
                        color="soot", segs=10, rings=4, scale=(1, 1, 0.03)))
    K.export_asset(P, "Torn_Lamp_Machinery", cat("Tesla"), origin="bottom",
                   notes="The lighthouse lamp room's torn-apart lamp: smashed Fresnel drum, dead bulb, six brass contacts "
                         "on porcelain insulators for the cable puzzle, scorch marks on the floor plate.",
                   roblox="Anchored. The six contact tops are the puzzle sockets; the lamp lights when wired right.")


def loose_cable():
    P = [box((0.8, 0.8, 0.25), loc=(0, 0, 9.2), color="iron", bevel=0.04),
         torus(0.15, 0.05, loc=(0, 0, 8.95), rot=(90, 0, 0), color="iron", seg=12, seg2=5)]
    pts = [(0, 0, 8.85), (0.1, -0.2, 7.0), (0.0, -0.3, 4.5), (-0.2, -0.5, 2.2), (-0.1, -0.9, 0.9), (0.4, -1.4, 0.35),
           (1.2, -1.5, 0.18), (1.8, -1.1, 0.17), (1.5, -0.6, 0.18)]
    P.append(tube(pts, 0.1, color="rubber", smooth=4, segs=10))
    end = Vector(pts[-1])
    P.append(cyl(0.13, 0.35, loc=end + Vector((-0.15, 0.25, 0.0)), rot=(90, 0, 35), color="brass", segs=10))
    P.append(box((0.3, 0.06, 0.2), loc=end + Vector((-0.3, 0.5, 0.0)), rot=(0, 0, 35), color="copper", bevel=0.02))
    K.export_asset(P, "Loose_Cable", cat("Tesla"), origin="bottom",
                   notes="One of the loose cables hanging from the lamp-room ceiling (~9 studs) with a brass clamp lug "
                         "on the free end.",
                   roblox="Visual for a physics rope: hang a RopeConstraint chain along it; the lug end is dragged to the "
                          "contacts. Wrong connections shock.")


def white_pigeon():
    nodes = [(0, 0.05, 0.5), (0, -0.22, 0.58), (0, -0.34, 0.75), (0, -0.4, 0.9), (0, 0.32, 0.5), (0, 0.55, 0.44)]
    edges = [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5)]
    radii = [0.2, 0.19, 0.095, 0.1, 0.1, 0.05]
    body = skin_body(nodes, edges, radii, color="feather_white", subdiv=2)
    P = [body]
    head_p = [cone(0.035, 0.12, loc=(0, -0.53, 0.88), rot=(90, 0, 0), color="chn_lip_dark", segs=8),
              sphere(0.035, loc=(0, -0.48, 0.92), color="bone_white", segs=8, rings=5, scale=(1, 1.2, 0.7))]
    for sx in (-1, 1):
        head_p.append(sphere(0.026, loc=(sx * 0.075, -0.42, 0.94), color="onyx", segs=10, rings=6))
        head_p.append(torus(0.028, 0.007, loc=(sx * 0.078, -0.42, 0.94), rot=(0, 90, 0), color="chn_lip", seg=10,
                            seg2=4))
    P += head_p
    wings = {}
    for sx in (-1, 1):
        w = sheet(0.62, 0.32, nx=8, ny=4, thickness=0.03, color="feather_white",
                  shape=lambda u, v: (0.0, 0.0, -0.06 * math.sin(u * math.pi)))
        move(w, rot=(0, 0, 90))
        move(w, rot=(0, sx * 10, 0), loc=(sx * 0.19, 0.14, 0.74))
        tips = sheet(0.22, 0.25, nx=3, ny=3, thickness=0.025, color="feather")
        move(tips, rot=(0, 0, 90))
        move(tips, rot=(0, sx * 10, 0), loc=(sx * 0.15, 0.5, 0.66))
        wings[sx] = [w, tips]
        P += wings[sx]
    tail = slab([(-0.09, 0.0), (0.09, 0.0), (0.13, 0.3), (-0.13, 0.3)], 0.025, color="feather_white")
    move(tail, rot=(8, 0, 0), loc=(0, 0.45, 0.45))
    P.append(tail)
    P.append(box((0.24, 0.035, 0.03), loc=(0, 0.74, 0.47), color="feather"))
    legs = {}
    for sx in (-1, 1):
        L = [tube([(sx * 0.06, 0.02, 0.36), (sx * 0.07, 0.0, 0.05)], 0.018, color="chn_lip", segs=6)]
        for a in (-30, 0, 30):
            L.append(tube([(sx * 0.07, 0.0, 0.03), (sx * 0.07 + math.sin(math.radians(a)) * 0.1,
                                                   -math.cos(math.radians(a)) * 0.1, 0.02)], 0.012, color="chn_lip",
                          segs=5))
        L.append(tube([(sx * 0.07, 0.0, 0.03), (sx * 0.07, 0.08, 0.02)], 0.012, color="chn_lip", segs=5))
        legs[sx] = L
        P += L
    rig = [make_bone("Body", (0, 0.3, 0.5), (0, -0.22, 0.6)),
           make_bone("Neck", (0, -0.22, 0.6), (0, -0.36, 0.8), parent="Body"),
           make_bone("Head", (0, -0.36, 0.8), (0, -0.55, 0.9), parent="Neck", parts=head_p),
           make_bone("WingL", (0.17, -0.15, 0.68), (0.18, 0.5, 0.58), parent="Body", parts=wings[1]),
           make_bone("WingR", (-0.17, -0.15, 0.68), (-0.18, 0.5, 0.58), parent="Body", parts=wings[-1]),
           make_bone("Tail", (0, 0.35, 0.5), (0, 0.75, 0.46), parent="Body", parts=[tail, P[-1 - len(legs[1]) * 2]]),
           make_bone("LegL", (0.06, 0.02, 0.38), (0.07, 0.0, 0.03), parent="Body", parts=legs[1]),
           make_bone("LegR", (-0.06, 0.02, 0.38), (-0.07, 0.0, 0.03), parent="Body", parts=legs[-1])]
    K.export_asset(P, "White_Pigeon", cat("Tesla"), origin="bottom", rig=rig, view=(1.0, -1.0, 0.5),
                   notes="The white pigeon that lands on the lamp-room railing and leads the player across the "
                         "drowned rooftops. ~1.2 studs long.",
                   roblox="Rigged bird (Body, Neck, Head, WingL/R, Tail, LegL/R). Animate a flap loop on WingL/R; path "
                          "it with TweenService. Keep it visible: losing sight fails the chase.")


def cable_forgotten():
    B = Body(H=7.6, sex="m", build=1.0, arm_out=22)
    s = B.s
    rnd = random.Random(12)
    cols = ["rubber", "rubber", "plastic_black", "copper", "plastic_grey", "rubber", "hivis_orange"]
    P = []
    chains = []
    for side in ("Left", "Right"):
        j = B.L[side]
        chains.append(([j["shoulder"], j["elbow"], j["wrist"], j["hand"] + (j["hand"] - j["wrist"]) * 0.8], 0.17))
        chains.append(([j["hip"], j["knee"], j["ankle"], j["toe"]], 0.2))
    chains.append(([Vector((0, 0, B.pelvis_z)), Vector((0, 0, B.waist_z)), Vector((0, -0.05 * s, B.chest_z)),
                    B.neck_b, B.neck_t], 0.42))
    for pts, rad in chains:
        for k in range(7 if rad > 0.3 else 5):
            ph = rnd.uniform(0, 2 * math.pi)
            turns = rnd.uniform(0.5, 1.6)
            path = []
            for i in range(len(pts) - 1):
                a, b = pts[i], pts[i + 1]
                d = (b - a)
                n1 = d.orthogonal().normalized()
                n2 = d.cross(n1).normalized()
                for t in [x / 4 for x in range(4)]:
                    ang = ph + turns * 2 * math.pi * (i + t) / len(pts)
                    rr = rad * s * rnd.uniform(0.4, 1.0)
                    path.append(a + d * t + n1 * math.cos(ang) * rr + n2 * math.sin(ang) * rr)
            path.append(pts[-1] + Vector((rnd.uniform(-0.1, 0.1), rnd.uniform(-0.1, 0.1), 0)) * s)
            P.append(tube(path, rnd.uniform(0.045, 0.08) * s, color=rnd.choice(cols), smooth=2, segs=6))
    # tangled loops round the chest and a head knot with a cracked bulb
    for k in range(8):
        c = Vector((0, 0, B.chest_z + rnd.uniform(-0.6, 0.5) * s))
        t = torus(rnd.uniform(0.35, 0.55) * s, rnd.uniform(0.04, 0.07) * s, loc=c,
                  rot=(rnd.uniform(-40, 40), rnd.uniform(-40, 40), rnd.uniform(0, 180)), color=rnd.choice(cols),
                  seg=20, seg2=5, scale=(1.0, 0.65, 1.0))
        P.append(t)
    hp = []
    for k in range(7):
        hp.append(torus(rnd.uniform(0.18, 0.3) * s, 0.05 * s, loc=B.head_c + Vector((0, 0, rnd.uniform(-0.1, 0.1))),
                        rot=(rnd.uniform(0, 180), rnd.uniform(0, 180), 0), color=rnd.choice(cols), seg=16, seg2=5))
    hp.append(sphere(0.2 * s, loc=B.head_c + Vector((0, -0.12 * s, 0.05 * s)), color="glass", segs=14, rings=10))
    hp.append(ico(0.07 * s, loc=B.head_c + Vector((0, -0.14 * s, 0.05 * s)), color="glow_cyan", subdiv=1))
    # frayed live ends
    sparks = []
    for side in ("Left", "Right"):
        j = B.L[side]
        tipp = j["hand"] + (j["hand"] - j["wrist"]) * 0.8
        for k in range(5):
            dd = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 0.2))).normalized()
            sparks.append(tube([tipp, tipp + dd * 0.25 * s], [0.012 * s, 0.0], color="copper", segs=4))
        sparks.append(ico(0.06 * s, loc=tipp, color="glow_cyan", subdiv=1))
    P += hp + sparks
    export_human(B, P, "Cable_Forgotten", cat("Tesla"), head_parts=hp,
                 lhand=[o for o in sparks[:6]], rhand=[o for o in sparks[6:]],
                 notes="Final trial: a Forgotten made of tangled cable (~7.6 studs) in the flooded power station. "
                       "Cracked bulb head and frayed live ends (cyan glow).",
                 roblox="Rigged enemy (R15 bone names). _Glow = live sparks (Neon, cyan); pulse them with the "
                        "lightning strikes.")


# ================================================================================================
# ARCHIMEDES - Do Not Disturb My Circles
# ================================================================================================
def glass_ring_puzzle():
    P = [lathe([(0.0, 0.0), (1.5, 0.0), (1.55, 0.15), (1.3, 0.3), (1.2, 0.9), (1.35, 1.05), (0.0, 1.05)],
               color="stone", segs=32)]
    for sx in (-1, 1):
        P.append(tube([(sx * 0.9, 0, 1.0), (sx * 2.15, 0, 1.6), (sx * 2.35, 0, 3.4), (sx * 2.2, 0, 4.0)], 0.12,
                      color="chn_bronze_old", smooth=3, segs=10))
        P.append(sphere(0.2, loc=(sx * 2.22, 0, 4.05), color="chn_bronze_old", segs=12, rings=8))
    c = Vector((0, 0, 3.4))
    rings = []
    for k, (R, ang) in enumerate(((2.0, 0), (1.55, 55), (1.1, -35))):
        rp = [torus(R, 0.13, color="glass", seg=48, seg2=8), torus(R + 0.13, 0.035, color="chn_bronze_old", seg=48,
                                                                     seg2=5),
              torus(R - 0.13, 0.035, color="chn_bronze_old", seg=48, seg2=5)]
        for sx in (-1, 1):
            rp.append(cyl(0.05, 0.5, loc=(sx * (R + 0.15), 0, 0), rot=(0, 90, 0), color="chn_bronze_old", segs=8))
        for a in range(0, 360, 30):
            rp.append(box((0.04, 0.3, 0.02), loc=(math.cos(math.radians(a)) * R, math.sin(math.radians(a)) * R, 0.135),
                          rot=(0, 0, a), color="chn_bronze_old"))
        xf(rp, rotm(90, 0, 0))
        xf(rp, rotm(ang, 0, 0))
        xf(rp, Matrix.Translation(c))
        rings.append(rp)
        P += rp
    rig = [make_bone("Ring_Outer", tuple(c), tuple(c + Vector((2.2, 0, 0))), parts=rings[0]),
           make_bone("Ring_Middle", tuple(c), tuple(c + Vector((1.7, 0, 0))), parent="Ring_Outer", parts=rings[1]),
           make_bone("Ring_Inner", tuple(c), tuple(c + Vector((1.2, 0, 0))), parent="Ring_Middle", parts=rings[2])]
    K.export_asset(P, "Glass_Ring_Puzzle", cat("Archimedes"), origin="bottom", rig=rig, view=(0.6, -1.3, 0.4),
                   notes="Seated geometry puzzle at the centre of the circles: three nested glass rings in a bronze "
                         "yoke. Rotate until their shadows form a perfect circle.",
                   roblox="Rigged prop: rotate bones Ring_Outer/Middle/Inner about local X (the pivot pins).")


def paper_sail_ship():
    L, Bm, Dp = 26.0, 6.2, 2.6
    P = [hull(L, Bm, Dp, color="wood_dark", stations=22, sec=12, sheer=1.2, transom=0.25, thick=0.18, bow_curve=0.8)]
    P.append(box((Bm * 0.8, L * 0.7, 0.15), loc=(0, -0.5, -0.5), color="chn_paper_grey"))
    for th in (0.0, math.pi):
        P.append(tube([_hull_pt(L, Bm, Dp, i / 22, th, 1.2, 0.25, 0.8) + Vector((0, 0, 0.05)) for i in range(23)],
                      0.14, color="wood", segs=8))
    # bronze ram at the bow, curled stern post
    P.append(cone(0.55, 2.6, loc=(0, L / 2 + 0.9, -Dp + 0.6), rot=(-90, 0, 0), color="chn_bronze_old", segs=10))
    P.append(tube([(0, -L / 2 + 0.3, 0.9), (0, -L / 2 - 0.8, 2.6), (0, -L / 2 - 0.2, 4.2), (0, -L / 2 + 0.6, 3.6),
                   (0, -L / 2 + 0.3, 3.0)], [0.35, 0.3, 0.22, 0.15, 0.1], color="wood_dark", smooth=4, segs=10))
    # oars, 9 a side
    for sx in (-1, 1):
        for k in range(9):
            y = -7.5 + k * 1.8
            w = hull_width(L, Bm, y, 0.25, 0.8)
            P.append(tube([(sx * (w - 0.6), y, 0.6), (sx * (w + 4.5), y - 0.8, -3.0)], 0.07, color="wood", segs=6))
            P.append(box((0.08, 0.5, 1.4), loc=(sx * (w + 4.5), y - 0.8, -3.4), rot=(0, sx * 40, 0),
                          color="chn_paper_ash"))
    # mast, yard and a square paper sail daubed with ink
    P.append(cyl(0.3, 15.0, loc=(0, 1.0, 7.0), color="wood_dark", segs=12))
    P.append(tube([(-6.0, 1.0, 13.6), (6.0, 1.0, 13.6)], 0.2, color="wood_dark", segs=10))

    def shp(u, v):
        return (0.0, -1.6 * math.sin(u * math.pi) * math.sin(v * math.pi * 0.9) - 0.05 * math.sin(u * 17),
                -0.3 * max(0.0, math.sin(u * 23)) * v ** 6)
    sail = sheet(11.6, 9.0, nx=16, ny=14, shape=shp, thickness=0.05, color="chn_paper_sail")
    move(sail, loc=(0, 0.7, 13.5))
    P.append(sail)
    for k in range(5):
        P.append(ink_patch((random.Random(k).uniform(-4, 4), -0.95, random.Random(k + 3).uniform(6.0, 12.0)),
                           random.Random(k).uniform(0.7, 1.4), seed=k))
    for sx in (-1, 1):
        P.append(tube([(0, 1.0, 14.4), (sx * 6.0, 1.0, 13.6)], 0.035, color="burlap", segs=4))
        P.append(tube([(sx * 5.8, 0.5, 4.6), (sx * 2.6, 9.0, 0.6)], 0.035, color="burlap", segs=4))
    P.append(tube([(0, 1.0, 14.4), (0, L / 2 - 0.5, 1.6)], 0.035, color="burlap", segs=4))
    # painted ink eye on each side of the bow
    for sx in (-1, 1):
        y = L / 2 - 3.0
        w = hull_width(L, Bm, y, 0.25, 0.8)
        e = cyl(0.55, 0.05, loc=(sx * (w + 0.05), y, -0.6), rot=(0, 90, 0), color="chn_ink_smudge", segs=16)
        P.append(e)
        P.append(cyl(0.25, 0.06, loc=(sx * (w + 0.08), y, -0.6), rot=(0, 90, 0), color="chn_paper_ash", segs=12))
    K.export_asset(P, "Paper_Sail_Ship", cat("Archimedes"), origin="bottom",
                   notes="Forgotten fleet ship (~26 studs) rising from the glass sea: a galley with a bronze ram, oars "
                         "and an ink-daubed paper sail. Sink every ship before sunset.",
                   roblox="Unanchored/pathed ship model; destructible target for the harbour claw and mirrors.")


def harbor_claw():
    P = [box((4.5, 4.5, 3.0), loc=(0, 0, 1.5), color="stone", bevel=0.1)]
    post = [box((1.2, 1.2, 12.0), loc=(0, 0, 9.0), color="wood_dark", bevel=0.06)]
    for z in (4.0, 8.0, 12.0, 14.6):
        post.append(box((1.32, 1.32, 0.25), loc=(0, 0, z), color="iron"))
    post.append(box((1.0, 1.0, 4.0), loc=(0, 0, 17.0), color="wood_dark"))
    piv = Vector((0, 0, 14.8))
    tip = piv + Vector((0, -17.5, 7.0))
    tail = piv + Vector((0, 5.0, -1.8))
    boom = [plank(tail, tip, 0.9, 1.0, "wood_dark")]
    for t in (0.1, 0.4, 0.7, 0.95):
        q = tail + (tip - tail) * t
        boom.append(box((1.05, 0.35, 1.15), loc=q, rot=(-21.8, 0, 0), color="iron"))
    boom.append(box((2.4, 2.2, 2.2), loc=tail + Vector((0, 0.6, -1.4)), color="stone", bevel=0.1))
    boom.append(cyl(0.35, 1.6, loc=piv, rot=(0, 90, 0), color="iron", segs=12))
    boom.append(tube([Vector((0, 0, 19.0)), tip], 0.07, color="burlap", segs=6))
    boom.append(tube([Vector((0, 0, 19.0)), tail + Vector((0, 0.6, -0.3))], 0.07, color="burlap", segs=6))
    boom.append(torus(0.35, 0.08, loc=tip + Vector((0, -0.3, -0.4)), rot=(0, 90, 0), color="iron", seg=14, seg2=6))
    ch_top = tip + Vector((0, -0.3, -0.75))
    ch_bot = Vector((ch_top.x, ch_top.y, 9.0))
    chn = chain([ch_top, ch_bot], link=0.5, wire=0.08, color="iron")
    claw_c = ch_bot + Vector((0, 0, -0.6))
    claw = [sphere(0.7, loc=claw_c, color="rust_dark", segs=16, rings=10), cyl(0.3, 0.6, loc=claw_c + Vector((0, 0, 0.6)),
                                                                                color="iron", segs=10)]
    for k in range(4):
        a = math.pi / 2 * k + math.pi / 4
        dvec = Vector((math.cos(a), math.sin(a), 0))
        claw.append(tube([claw_c + dvec * 0.5, claw_c + dvec * 1.6 + Vector((0, 0, -0.6)),
                          claw_c + dvec * 1.7 + Vector((0, 0, -2.2)), claw_c + dvec * 0.9 + Vector((0, 0, -3.1)),
                          claw_c + dvec * 0.45 + Vector((0, 0, -2.7))], [0.3, 0.26, 0.22, 0.14, 0.04], color="rust",
                         smooth=3, segs=10))
    P += post + boom + chn + claw
    rig = [make_bone("Post", (0, 0, 0), tuple(piv), parts=post),
           make_bone("Boom", tuple(piv), tuple(tip), parent="Post", parts=boom),
           make_bone("Chain", tuple(ch_top), tuple(ch_bot), parent="Boom", parts=chn),
           make_bone("Claw", tuple(claw_c), tuple(claw_c + Vector((0, 0, -3.0))), parent="Chain", parts=claw)]
    K.export_asset(P, "Harbor_Claw", cat("Archimedes"), origin="bottom", rig=rig, view=(1.3, -1.0, 0.45),
                   notes="The Claw of Archimedes built into the glass harbour wall: timber boom on a stone footing, "
                         "chain and four-fingered iron claw. ~25 studs long.",
                   roblox="Rigged prop: rotate 'Boom' (pitch/yaw) to swing, lengthen by moving 'Chain', grab with "
                          "'Claw'. Footing anchored to the harbour wall.")


def burning_mirror():
    dish = lathe([(0.0, -0.05), (1.3, 0.14), (2.5, 0.68), (2.65, 0.74), (2.7, 0.62), (2.55, 0.48), (1.3, -0.12),
                  (0.0, -0.3)], color="chn_bronze_old", segs=44)
    face = lathe([(0.0, 0.0), (1.3, 0.2), (2.5, 0.74), (2.5, 0.72), (1.3, 0.18), (0.0, -0.02)], color="mirror",
                 segs=44)
    rimr = torus(2.62, 0.08, loc=(0, 0, 0.72), color="chn_bronze_old", seg=48, seg2=6)
    D_ = [dish, face, rimr]
    for k in range(8):
        a = 2 * math.pi * k / 8
        D_.append(tube([(math.cos(a) * 0.3, math.sin(a) * 0.3, -0.3), (math.cos(a) * 2.5, math.sin(a) * 2.5, 0.5)],
                       0.05, color="chn_bronze_old", segs=6))
    D_.append(cyl(0.35, 0.4, loc=(0, 0, -0.45), color="chn_bronze_old", segs=12))
    xf(D_, rotm(70, 0, 0))
    xf(D_, Matrix.Translation((0, 0, 4.4)))
    P = D_
    for sx in (-1, 1):
        P.append(tube([(0, 0.2, 1.6), (sx * 1.8, 0.2, 2.2), (sx * 2.85, 0.1, 3.4), (sx * 2.85, 0.05, 4.4)], 0.13,
                      color="chn_bronze_old", smooth=3, segs=10))
        P.append(cyl(0.2, 0.4, loc=(sx * 2.85, 0.05, 4.4), rot=(0, 90, 0), color="iron", segs=10))
    P.append(cyl(0.3, 1.4, loc=(0, 0.2, 1.0), color="chn_bronze_old", segs=12))
    P.append(lathe([(0.0, 0.0), (1.4, 0.0), (1.4, 0.35), (1.1, 0.5), (0.0, 0.5)], color="stone", segs=28))
    K.export_asset(P, "Burning_Mirror", cat("Archimedes"), origin="bottom",
                   notes="One of the burning mirrors built into the harbour walls: a polished bronze dish (~5.4 studs) "
                         "on a yoke mount. Focuses sunlight; useless after sunset.",
                   roblox="Anchored. Turret: rotate the whole model about Z and tilt the dish; beam = separate VFX.")


# ================================================================================================
# BOUDICA - The Chariot Wheel
# ================================================================================================
def chariot_wheel():
    P = spoked_wheel(R=2.3, width=0.36, spokes=12, wood="wood", tyre="rust", hub="wood_dark")
    rnd = random.Random(6)
    for k in range(10):
        a = rnd.uniform(0, 2 * math.pi)
        P.append(sphere(rnd.uniform(0.2, 0.35), loc=(rnd.uniform(-0.2, 0.2), math.cos(a) * 2.2, math.sin(a) * 2.2),
                        color="mud", segs=8, rings=5, scale=(0.8, 1.0, 0.6)))
    P.append(tube([(-0.5, 0.2, 0.2), (0.6, -0.1, -0.3)], 0.12, color="wood_dark", segs=8))
    K.export_asset(P, "Chariot_Wheel", cat("Boudica"), origin="center",
                   notes="Trigger: the chariot wheel half-buried on the Rootwild's old main road (~4.6 studs across). "
                         "Knock it loose, then roll it downhill to the ruined gate with hits and kicks.",
                   roblox="Unanchored physics wheel (cylinder collision along X). Start it anchored and partly sunk "
                          "into terrain; unanchor after enough heavy hits.")


def iceni_war_chariot():
    P = []
    P.append(box((3.4, 3.0, 0.22), loc=(0, 0, 2.2), color="wood", bevel=0.04))
    for y in (-1.3, -0.4, 0.5, 1.4):
        P.append(box((3.45, 0.12, 0.08), loc=(0, y, 2.33), color="leather_dark"))
    P.append(tube([(-2.4, 0, 1.9), (2.4, 0, 1.9)], 0.13, color="wood_dark", segs=10))
    for sx in (-1, 1):
        w = spoked_wheel(R=1.85, width=0.3, spokes=10, wood="wood", tyre="iron", hub="chn_bronze_old",
                         scythe=None)
        place(w, loc=(sx * 2.05, 0, 1.9))
        P += w
        sc = blade([(0.0, -0.1), (1.4, -0.22), (2.2, 0.0), (1.4, 0.1), (0.0, 0.1)], thickness=0.06, color="steel",
                   spine=0.08, flat=0.4)
        move(sc, rot=(0, 0, 0 if sx > 0 else 180), loc=(sx * 2.35, 0, 1.9))
        P.append(sc)
        # bent-wood side hoops filled with wicker
        P.append(tube([(sx * 1.6, -1.4, 2.3), (sx * 1.65, -1.2, 3.6), (sx * 1.65, 0.0, 4.0), (sx * 1.65, 1.2, 3.6),
                       (sx * 1.6, 1.4, 2.3)], 0.08, color="wood_dark", smooth=3, segs=8))
        wk = sheet(2.6, 1.4, nx=6, ny=4, thickness=0.06, color="chn_wicker",
                   shape=lambda u, v: (0, 0, 0.45 * math.sin(u * math.pi) * (1 - v)))
        move(wk, rot=(0, 0, 90), loc=(sx * 1.63, 0, 3.6))
        P.append(wk)
    P.append(tube([(-1.5, -1.45, 3.3), (0, -1.55, 3.45), (1.5, -1.45, 3.3)], 0.07, color="wood_dark", smooth=3,
                  segs=8))
    for x in (-1.5, -0.5, 0.5, 1.5):
        P.append(tube([(x, -1.45, 2.3), (x, -1.5, 3.3)], 0.05, color="wood_dark", segs=6))
    # draught pole and yoke
    P.append(tube([(0, -1.4, 2.15), (0, -4.0, 2.5), (0, -7.0, 2.9)], 0.12, color="wood_dark", smooth=3, segs=10))
    P.append(tube([(-1.8, -7.0, 2.4), (-1.0, -7.0, 3.1), (0, -7.0, 2.9), (1.0, -7.0, 3.1), (1.8, -7.0, 2.4)], 0.1,
                  color="wood", smooth=3, segs=8))
    for x in (-1.4, 1.4):
        P.append(torus(0.18, 0.05, loc=(x, -7.0, 3.05), rot=(0, 90, 0), color="chn_bronze_old", seg=12, seg2=5))
    # faded red streamers
    for k, x in enumerate((-1.6, 1.6)):
        st = sheet(0.2, 1.4, nx=1, ny=5, thickness=0.02, color="chn_robe_red",
                   shape=lambda u, v: (0, 0.3 * v * v, 0))
        move(st, loc=(x, -1.3, 3.9))
        P.append(st)
    K.export_asset(P, "Iceni_War_Chariot", cat("Boudica"), origin="bottom",
                   notes="The chariot the wheel rebuilds into at the gate: wicker-sided Iceni war chariot with bronze "
                         "hubs and scythe blades (~11 studs incl. pole). Ridden through the burning gauntlet.",
                   roblox="Vehicle body: add a VehicleSeat on the platform and HingeConstraints at the two hubs. "
                          "No horses in the GDD text; pull it with an invisible mover or add echo horses.")


def forgotten_legionary():
    B = Body(H=6.0, sex="m", build=1.05, arm_out=14)
    s = B.s
    set_arm(B, "Left", (0.85 * s, -0.4 * s, 3.55 * s), (0.5 * s, -0.95 * s, 3.4 * s))
    set_arm(B, "Right", (-0.9 * s, -0.1 * s, 3.55 * s), (-0.8 * s, -0.6 * s, 3.05 * s))
    skin = "chn_paper_ash"
    hp = forgotten(B, skin)
    hp += helm(B, "steel_dark", "dome", crest="chn_robe_red")
    for sx in (-1, 1):
        ch = slab([(0, 0), (0.12 * s, 0.0), (0.1 * s, -0.36 * s), (0.0, -0.4 * s)], 0.025 * s, color="steel_dark")
        move(ch, rot=(90, 0, 90))
        move(ch, rot=(0, 0, sx * 12), loc=(sx * 0.29 * s, -0.12 * s, B.head_c.z + 0.02 * s))
        hp.append(ch)
    ng = slab([(-0.3 * s, 0), (0.3 * s, 0), (0.34 * s, -0.12 * s), (-0.34 * s, -0.12 * s)], 0.025 * s,
              color="steel_dark")
    move(ng, rot=(-25, 0, 0), loc=(0, 0.33 * s, B.head_c.z - 0.12 * s))
    hp.append(ng)
    P = list(hp)
    P += torso(B, "chn_robe_red", fit=1.05, collar=False)
    P += cuirass(B, "steel_dark", fit=1.17, z_bot=B.waist_z - 0.1 * s)
    for k in range(6):
        z = B.waist_z + 0.05 * s + k * 0.17 * s
        P.append(torus(0.56 * s * (1.0 + 0.06 * min(k, 3)), 0.025 * s, loc=(0, -0.01 * s, z), color="steel",
                       seg=28, seg2=4, scale=(1.0, 0.6, 1.0)))
    P += pauldrons(B, "steel_dark", size=1.0, layers=3)
    P += sleeves(B, "chn_robe_red", "short", fit=1.05)
    P += arms_bare(B, skin)
    P.append(skirt(B, "chn_robe_red", z_top=B.waist_z, z_bot=2.05 * s, top_r=0.52 * s, flare=1.25, ragged=0.12 * s,
                   seed=2))
    P += belt(B, "leather_dark", "brass", r=0.58 * s)
    for k in range(6):
        P.append(box((0.06 * s, 0.03 * s, 0.6 * s), loc=((-0.25 + 0.1 * k) * s, -0.37 * s, B.waist_z - 0.38 * s),
                     color="leather_dark"))
    P += legs_bare(B, skin)
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather", boot=0.25 * s)
    lh = hand(B, "Left", skin, grip=1.0)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    # scutum on the left arm, curved
    sh = box((1.75 * s, 0.07 * s, 2.5 * s), color="chn_robe_red")
    subdivide(sh, 6)
    bend(sh, "X", "Y", 0.0)
    for v in sh.data.vertices:
        v.co.y += 0.45 * s * (v.co.x / (0.875 * s)) ** 2
    sh["ak_nobevel"] = True
    shield = [sh, cyl(0.25 * s, 0.12 * s, loc=(0, -0.06 * s, 0), rot=(90, 0, 0), color="chn_bronze_old", segs=16)]
    g = grip_point(B, "Left")
    place(shield, loc=g + Vector((-0.2 * s, -0.22 * s, -0.15 * s)), rot=(0, 0, -12))
    P += shield
    gl = _gladius()
    xf(gl, rotm(-80, 0, 0))
    xf(gl, Matrix.Translation(grip_point(B, "Right")))
    P += gl
    export_human(B, P, "Forgotten_Legionary", cat("Boudica"), head_parts=hp, lhand=lh + shield, rhand=rh + gl,
                 notes="The Forgotten legion that blocks the road in a shield wall: segmented armour, crested helmet, "
                       "curved scutum (unbreakable from the front), gladius.",
                 roblox="Rigged enemy (R15 bone names). Shield bound to LeftHand; spawn in lines for the shield wall.")


def _gladius():
    P = []
    b = blade([(0.0, -0.16), (1.4, -0.17), (1.75, -0.08), (1.95, 0.0), (1.75, 0.08), (1.4, 0.17), (0.0, 0.16)],
              thickness=0.07, color="steel", flat=0.4)
    K.move(b, rot=(90, -90, 0), loc=(0, 0, 0.32))
    P.append(b)
    P.append(box((0.18, 0.5, 0.12), loc=(0, 0, 0.27), color="chn_bronze_old", bevel=0.02))
    P.append(cyl(0.07, 0.42, loc=(0, 0, 0.0), color="bone", segs=10))
    P.append(sphere(0.11, loc=(0, 0, -0.26), color="chn_bronze_old", segs=10, rings=6))
    return P


# ================================================================================================
# SUN TZU - The Thirteen Chambers
# ================================================================================================
def strategy_board_floor():
    rnd = random.Random(13)
    P = [box((16, 16, 0.4), loc=(0, 0, 0.2), color="concrete_dark", bevel=0.05)]
    n = 8
    t = 16 / n
    for i in range(n):
        for j in range(n):
            if (i, j) in ((2, 5), (6, 1)):
                continue
            tilt = (rnd.uniform(-3, 3), rnd.uniform(-3, 3), 0) if rnd.random() < 0.12 else (0, 0, 0)
            P.append(box((t - 0.08, t - 0.08, 0.16), loc=(-8 + t * (i + 0.5), -8 + t * (j + 0.5), 0.48), rot=tilt,
                         color="chn_ceramic", bevel=0.03))
    for k in range(n):
        c = -8 + t * (k + 0.5)
        P.append(box((15.0, 0.07, 0.04), loc=(0, c, 0.57), color="brass"))
        P.append(box((0.07, 15.0, 0.04), loc=(c, 0, 0.57), color="brass"))
    for k in range(9):
        i, j = rnd.randrange(n), rnd.randrange(n)
        c = (-8 + t * (i + 0.5), -8 + t * (j + 0.5))
        P.append(lathe([(0.0, 0.0), (0.55, 0.03), (0.6, 0.1), (0.5, 0.2), (0.0, 0.25)], loc=(c[0], c[1], 0.57),
                       color="onyx" if k % 2 else "bone_white", segs=20))
    for k in range(3):
        P.append(rock(rnd.uniform(0.3, 0.6), loc=(rnd.uniform(-7, 7), rnd.uniform(-7, 7), 0.55), color="concrete",
                      seed=k, scale=(1, 1, 0.5)))
    K.export_asset(P, "Strategy_Board_Floor", cat("Sun_Tzu"), origin="bottom",
                   notes="Dead-station platform module tiled like a strategy board: 16x16 stud ceramic tiles with brass "
                         "grid inlay and a few round stones. Tile it along the platform.",
                   roblox="Anchored floor module, 16x16x0.7 studs, snaps on the stud grid.")


def chamber_door():
    P = [box((5.6, 1.2, 0.6), loc=(0, 0, 8.3), color="concrete", bevel=0.05),
         box((0.8, 1.2, 8.0), loc=(-2.4, 0, 4.0), color="concrete", bevel=0.05),
         box((0.8, 1.2, 8.0), loc=(2.4, 0, 4.0), color="concrete", bevel=0.05),
         box((4.2, 0.3, 0.2), loc=(0, -0.5, 7.85), color="steel_dark")]
    P.append(box((3.9, 0.22, 7.6), loc=(0, -0.25, 3.85), color="chn_hull_paint", bevel=0.04))
    P += [cyl(0.05, 0.06, loc=(x, -0.37, z), rot=(90, 0, 0), color="steel_dark", segs=8)
          for x in (-1.75, 1.75) for z in (0.5, 1.8, 3.1, 4.4, 5.7, 7.0)]
    P.append(box((1.2, 0.26, 1.0), loc=(0, -0.26, 5.9), color="steel_dark", bevel=0.03))
    P.append(box((1.0, 0.27, 0.8), loc=(0, -0.27, 5.9), color="glass_dark"))
    for k in range(4):
        P.append(box((0.02, 0.29, 0.8), loc=(-0.3 + 0.2 * k, -0.27, 5.9), color="steel"))
    P.append(box((3.0, 0.15, 0.2), loc=(0, -0.48, 3.5), color="steel"))
    for x in (-1.4, 1.4):
        P.append(box((0.15, 0.25, 0.3), loc=(x, -0.4, 3.5), color="steel_dark"))
    P.append(box((1.4, 0.05, 0.9), loc=(0, -0.38, 4.8), color="steel_light", bevel=0.02))
    for k in range(4):
        P.append(box((0.07, 0.06, 0.6), loc=(-0.45 + 0.22 * k, -0.42, 4.8), color="paint_white"))
    P.append(box((0.07, 0.06, 1.0), loc=(-0.1, -0.43, 4.8), rot=(0, 55, 0), color="paint_white"))
    K.export_asset(P, "Chamber_Door", cat("Sun_Tzu"), origin="bottom",
                   notes="One of the 13 chamber doors along the dead-station platform: riveted steel service door with "
                         "a wired-glass window and a painted tally plate (repaint the tally per chamber).",
                   roblox="Anchored frame; split the door slab into its own part with a HingeConstraint if it opens.")


def forgotten_general():
    B = Body(H=6.7, sex="m", build=1.1, arm_out=13)
    s = B.s
    set_arm(B, "Right", (-0.85 * s, -0.25 * s, 3.65 * s), (-0.55 * s, -0.75 * s, 3.85 * s))
    skin = "chn_paper_ash"
    hp = forgotten(B, skin, beard="goatee", hair_col="chn_paper_dark")
    hp += helm(B, "chn_bronze_old", "dome")
    hp.append(tube([B.head_c + Vector((0, 0, 0.42 * s)), B.head_c + Vector((0, 0.05 * s, 0.75 * s)),
                    B.head_c + Vector((0, 0.25 * s, 0.85 * s)), B.head_c + Vector((0, 0.45 * s, 0.6 * s))],
                   [0.03 * s, 0.09 * s, 0.08 * s, 0.02 * s], color="chn_robe_red", smooth=3, segs=8))
    hp.append(skirt(B, "chn_bronze_old", z_top=B.head_c.z + 0.05 * s, z_bot=B.head_c.z - 0.42 * s, top_r=0.31 * s,
                    flare=1.35, ry=1.0, front_open=60))
    P = list(hp)
    P += torso(B, "chn_robe_red", fit=1.05, collar=False)
    P += cuirass(B, "chn_bronze_old", fit=1.18, z_bot=B.waist_z - 0.15 * s, rim="chn_gold_leaf")
    rnd = random.Random(3)
    for row in range(6):
        z = B.waist_z + row * 0.16 * s
        for k in range(22):
            a = 2 * math.pi * (k + 0.5 * (row % 2)) / 22
            rr, ry = 0.6 * s * (1 + 0.05 * min(row, 3)), 0.37 * s
            n = Vector((math.cos(a) / rr, math.sin(a) / ry, 0)).normalized()
            pl = box((0.11 * s, 0.02 * s, 0.17 * s), color="chn_bronze_old")
            pl.data.transform(n.to_track_quat('Y', 'Z').to_matrix().to_4x4())
            move(pl, loc=Vector((math.cos(a) * rr, math.sin(a) * ry, z)) + n * 0.02 * s)
            pl["ak_nobevel"] = True
            P.append(pl)
    P += pauldrons(B, "chn_bronze_old", size=1.1, layers=3)
    P += sleeves(B, "chn_robe_red", "long", fit=1.2)
    P.append(skirt(B, "chn_robe_red", z_top=B.waist_z - 0.1 * s, z_bot=0.5 * s, top_r=0.56 * s, flare=1.4, ry=0.72,
                   ragged=0.18 * s, seed=6, front_open=10))
    P += plate_skirt(B, "chn_bronze_old", B.waist_z - 0.15 * s, 1.95 * s, n=10, r=0.62, width=0.3)
    P += cape(B, "chn_robe_red", length=4.6, width=1.6, ragged=0.35, seed=7)
    P += trousers(B, "cloth_black", fit=0.95, tuck=True)
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark", boot=0.55 * s)
    lh = hand(B, "Left", skin, grip=0.5)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    g = grip_point(B, "Right")
    fan = [cyl(0.035 * s, 0.4 * s, loc=g, color="wood_dark", segs=8)]
    pts = [(0, 0)] + [(math.cos(math.radians(a)) * 0.75 * s, math.sin(math.radians(a)) * 0.75 * s)
                      for a in range(30, 151, 15)]
    fs = slab(pts, 0.015 * s, color="chn_paper_sail")
    move(fs, rot=(90, 0, 0))
    move(fs, rot=(-15, 0, 20), loc=g + Vector((0, 0, 0.15 * s)))
    fan.append(fs)
    for a in range(30, 151, 15):
        r = tube([(0, 0, 0), (math.cos(math.radians(a)) * 0.75 * s, 0, math.sin(math.radians(a)) * 0.75 * s)],
                 0.012 * s, color="wood_dark", segs=4)
        move(r, rot=(-15, 0, 20), loc=g + Vector((0, -0.012 * s, 0.15 * s)))
        fan.append(r)
    P += fan
    export_human(B, P, "Forgotten_General", cat("Sun_Tzu"), head_parts=hp, rhand=rh + fan, lhand=lh,
                 notes="Thirteenth-chamber boss: a Forgotten general in bronze lamellar with a plumed helmet, red robes "
                       "and a war fan. You win by making its army destroy itself.")


# ================================================================================================
# HANNIBAL - The Crossing
# ================================================================================================
def frozen_elephant_skeleton():
    rnd = random.Random(8)
    P = []
    ice = box((12, 22, 4.2), loc=(0, 0.5, 2.1), color="ice", bevel=0.6, segments=2)
    subdivide(ice, 4)
    add_noise(ice, 0.35, scale=0.3, seed=2)
    ice["ak_nobevel"] = True
    ice["ak_hard"] = False
    P.append(ice)
    spine = [Vector((0, -6.2, 9.2)), Vector((0, -4.0, 10.3)), Vector((0, -1.0, 10.6)), Vector((0, 2.0, 10.1)),
             Vector((0, 4.5, 9.0)), Vector((0, 6.0, 8.0)), Vector((0, 7.2, 6.6)), Vector((0, 7.8, 5.0))]
    sp = K.smooth_path(spine, 4)
    for i, p in enumerate(sp[:-1]):
        q = Vector(sp[i + 1])
        p = Vector(p)
        d = (q - p)
        P.append(along(cyl(0.38 - 0.012 * i, d.length * 0.7, color="bone_dark", segs=10), p + d * 0.5, q + d * 0.5))
        if i < 22:
            P.append(cone(0.14, 1.4 - 0.03 * i, loc=p + Vector((0, 0, 0.9 - 0.02 * i)), rot=(15, 0, 0), color="bone",
                          segs=6, scale=(0.4, 1.0, 1.0)))
    for k in range(11):
        y = -4.6 + k * 0.9
        z0 = 10.2 - 0.04 * (k - 5) ** 2
        for sx in (-1, 1):
            P.append(tube([(sx * 0.3, y, z0), (sx * 2.3, y + 0.2, z0 - 1.0), (sx * 2.8, y + 0.4, z0 - 3.6),
                           (sx * 2.0, y + 0.6, z0 - 5.4)], [0.16, 0.15, 0.13, 0.08], color="bone", smooth=3, segs=7))
    skull = skin_body([(0, -7.6, 8.6), (0, -8.6, 9.4), (0, -9.0, 7.4), (0, -7.0, 9.8)], [(0, 1), (0, 2), (0, 3)],
                      [1.5, 1.2, 0.8, 1.0], color="bone", subdiv=2, lumpy=0.06)
    P.append(skull)
    for sx in (-1, 1):
        P.append(sphere(0.38, loc=(sx * 0.95, -8.6, 9.0), color="soot", segs=10, rings=6))
        P.append(tube([(sx * 0.6, -9.0, 7.0), (sx * 0.9, -10.6, 5.6), (sx * 0.75, -12.3, 6.0), (sx * 0.4, -13.0, 7.2)],
                      [0.32, 0.28, 0.2, 0.08], color="bone_white", smooth=4, segs=10))
    P.append(sphere(0.7, loc=(0, -9.3, 6.9), color="soot", segs=10, rings=6, scale=(1, 0.6, 1)))
    pelvis = skin_body([(0, 5.6, 8.4), (1.6, 5.8, 8.0), (-1.6, 5.8, 8.0), (0, 5.6, 7.0)], [(0, 1), (0, 2), (0, 3)],
                       [0.7, 0.6, 0.6, 0.5], color="bone", subdiv=2)
    P.append(pelvis)
    for sx in (-1, 1):
        for (y0, z0) in ((-4.6, 8.0), (5.0, 7.8)):
            kn = Vector((sx * 1.9, y0 + (0.4 if y0 > 0 else -0.2), 4.3))
            ft = Vector((sx * 1.9, y0, 0.6))
            top = Vector((sx * 1.7, y0, z0))
            P.append(tube([top, kn], [0.38, 0.3], color="bone", segs=10))
            P.append(tube([kn, ft], [0.3, 0.25], color="bone", segs=10))
            P.append(sphere(0.42, loc=kn, color="bone_dark", segs=10, rings=8))
    for k in range(7):
        P.append(rock(rnd.uniform(1.0, 1.8), loc=(rnd.uniform(-5, 5), rnd.uniform(-10, 10), rnd.uniform(4.0, 4.4)),
                      color="snow", seed=k + 3, scale=(1.4, 1.2, 0.3)))
    for k in range(5):
        P.append(rock(rnd.uniform(0.8, 1.3), loc=(rnd.uniform(-5.5, 5.5), rnd.uniform(-11, 11), 0.6), color="ice",
                      seed=k + 20, scale=(1, 1, 0.8)))
    K.export_asset(P, "Frozen_Elephant_Skeleton", cat("Hannibal"), origin="bottom",
                   notes="Trigger: the enormous elephant skeleton frozen in the ice at the base of the Reach (~23 studs "
                         "long, ~11 tall). Hold fire to it until the ice melts.",
                   roblox="Anchored. Fade/shrink the ice block part (or swap to the skeleton-only state) as it melts.")


def war_elephant_echo():
    nodes = [(0, 0.0, 8.0), (0, -3.0, 8.4), (0, 3.2, 8.0), (0, -5.0, 9.4), (0, -6.3, 8.9), (0, -7.0, 7.4),
             (0, -7.4, 4.6), (0, -7.1, 2.1), (0, -6.6, 1.2),
             (-1.9, -3.0, 6.0), (-1.95, -3.1, 2.6), (-1.95, -3.1, 0.5), (1.9, -3.0, 6.0), (1.95, -3.1, 2.6),
             (1.95, -3.1, 0.5), (-1.9, 3.2, 6.0), (-1.95, 3.3, 2.6), (-1.95, 3.2, 0.5), (1.9, 3.2, 6.0),
             (1.95, 3.3, 2.6), (1.95, 3.2, 0.5), (0, 4.6, 8.0), (0, 5.3, 5.2)]
    edges = [(0, 1), (0, 2), (1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (1, 9), (9, 10), (10, 11), (1, 12),
             (12, 13), (13, 14), (2, 15), (15, 16), (16, 17), (2, 18), (18, 19), (19, 20), (2, 21), (21, 22)]
    radii = [3.1, 2.9, 2.8, 2.0, 1.55, 0.75, 0.55, 0.42, 0.32, 1.1, 0.92, 1.0, 1.1, 0.92, 1.0, 1.15, 0.95, 1.0, 1.15,
             0.95, 1.0, 0.3, 0.12]
    body = skin_body(nodes, edges, radii, color="hollow_grey", subdiv=2, lumpy=0.1)
    P = [body]
    head_p = []
    for sx in (-1, 1):
        ear = sphere(1.0, color="hollow_grey", segs=16, rings=10, scale=(0.12, 1.6, 2.0))
        move(ear, rot=(0, 0, sx * -25), loc=(sx * 1.85, -4.4, 9.4))
        head_p.append(ear)
        head_p.append(tube([(sx * 0.7, -6.5, 7.6), (sx * 1.0, -8.2, 6.6), (sx * 0.9, -9.6, 7.4), (sx * 0.6, -10.2, 8.4)],
                           [0.3, 0.26, 0.18, 0.06], color="bone_white", smooth=3, segs=10))
        head_p.append(sphere(0.18, loc=(sx * 1.15, -6.3, 9.6), color="glow_amber", segs=10, rings=6))
        head_p.append(cone(0.18, 0.5, loc=(sx * 0.6, -10.25, 8.55), rot=(-30, 0, 0), color="chn_bronze_old", segs=8))
    # armour: brow plate, flank plates, saddle blanket with amber trim
    head_p.append(sphere(1.7, loc=(0, -5.7, 9.8), color="chn_bronze_old", segs=18, rings=10, scale=(1.0, 0.7, 0.75)))
    flank = []
    for sx in (-1, 1):
        fp = box((0.15, 4.8, 2.6), color="chn_bronze_old", bevel=0.04)
        move(fp, rot=(0, sx * 14, 0), loc=(sx * 3.12, 0.0, 7.2))
        flank.append(fp)
        flank.append(torus(1.0, 0.05, loc=(sx * 3.24, 0.0, 7.2), rot=(0, 90 + sx * 14, 0), color="glow_amber",
                           seg=24, seg2=4))
    bm = box((6.6, 3.6, 0.08), color="chn_robe_red")
    subdivide(bm, 10)
    for v in bm.data.vertices:
        r = 3.25 + v.co.z
        ph = v.co.x / 3.25
        v.co.x, v.co.z = r * math.sin(ph), 8.0 + r * math.cos(ph)
    bm["ak_nobevel"] = True
    move(bm, loc=(0, 0.4, 0.0))
    P += head_p + flank + [bm]
    for k in range(4):
        P.append(torus(0.5 + 0.05 * k, 0.07, loc=(0, -6.95, 6.6 - 1.2 * k), rot=(10, 0, 0), color="chn_bronze_old",
                       seg=14, seg2=5))
    rig = [make_bone("Spine", (0, 3.2, 8.0), (0, -3.0, 8.4)),
           make_bone("Neck", (0, -3.0, 8.4), (0, -5.0, 9.4), parent="Spine"),
           make_bone("Head", (0, -5.0, 9.4), (0, -6.6, 8.9), parent="Neck", parts=head_p),
           make_bone("Trunk1", (0, -6.6, 8.6), (0, -7.4, 4.6), parent="Head"),
           make_bone("Trunk2", (0, -7.4, 4.6), (0, -7.1, 2.1), parent="Trunk1"),
           make_bone("Trunk3", (0, -7.1, 2.1), (0, -6.6, 1.0), parent="Trunk2"),
           make_bone("Tail", (0, 4.6, 8.0), (0, 5.3, 5.2), parent="Spine")]
    for nm, a, b, c in (("FL", 9, 10, 11), ("FR", 12, 13, 14), ("BL", 15, 16, 17), ("BR", 18, 19, 20)):
        par = "Spine"
        rig += [make_bone(f"Leg{nm}_Upper", nodes[a], nodes[b], parent=par),
                make_bone(f"Leg{nm}_Lower", nodes[b], nodes[c], parent=f"Leg{nm}_Upper")]
    K.export_asset(P, "War_Elephant_Echo", cat("Hannibal"), origin="bottom", rig=rig, view=(1.2, -1.2, 0.5),
                   notes="The elephant's echo that rises from the ice and kneels to be mounted: armoured war elephant "
                         "(~13 studs tall) with amber-lit eyes and runes. Ridden to the summit.",
                   roblox="Rigged mount (Spine, Neck, Head, Trunk1-3, Tail, Leg??_Upper/Lower). Add a Seat on the "
                          "blanket. _Glow = amber eyes and flank runes (Neon).")


# ================================================================================================
# SPARTACUS - The Unchained
# ================================================================================================
def rusted_shackles():
    P = []
    for sx in (-1, 1):
        c = Vector((sx * 1.0, 0, 0.12))
        P.append(torus(0.33, 0.075, loc=c, rot=(0, 0, 0), color="rust", seg=24, seg2=8, scale=(1, 1, 1.4)))
        P.append(box((0.3, 0.2, 0.26), loc=c + Vector((0, -0.38, 0.02)), color="rust_dark", bevel=0.03))
        P.append(cyl(0.06, 0.28, loc=c + Vector((0, 0.36, 0.02)), color="iron", segs=8))
        P.append(torus(0.1, 0.035, loc=c + Vector((-sx * 0.4, 0, 0.12)), rot=(90, 0, 0), color="rust", seg=10,
                       seg2=5))
    P += chain([(-0.6, 0, 0.12), (-0.2, 0.25, 0.05), (0.2, 0.25, 0.05), (0.6, 0, 0.12)], link=0.22, wire=0.04,
               color="rust_dark")
    K.export_asset(P, "Rusted_Shackles", cat("Spartacus"), origin="bottom",
                   notes="Trigger: rusted shackles on the drowned stadium floor (~2.8 studs). Pick up and wear "
                         "(slow 20%). Broken in the final round when the chains snap.",
                   roblox="Pickup item. Worn version: weld one cuff to each wrist (LeftWristRigAttachment / Right).")


def forgotten_champion():
    B = Body(H=6.9, sex="m", build=1.35, arm_out=14)
    s = B.s
    set_arm(B, "Left", (0.95 * s, -0.35 * s, 3.55 * s), (0.6 * s, -0.9 * s, 3.45 * s))
    set_arm(B, "Right", (-0.95 * s, 0.0, 3.55 * s), (-0.9 * s, -0.5 * s, 3.05 * s))
    skin = "chn_paper_ash"
    hp = forgotten(B, skin)
    hp += helm(B, "chn_bronze_old", "dome", crest="chn_robe_red")
    brim = cyl(0.48 * s, 0.03 * s, loc=B.head_c + Vector((0, 0, 0.02 * s)), color="chn_bronze_old", segs=28,
               scale=(1.0, 1.1, 1.0))
    hp.append(brim)
    for k in range(7):
        hp.append(tube([B.head_c + Vector(((k - 3) * 0.06 * s, -0.36 * s, 0.03 * s)),
                        B.head_c + Vector(((k - 3) * 0.055 * s, -0.34 * s, -0.4 * s))], 0.012 * s, color="iron",
                       segs=4))
    for z in (-0.1, -0.25):
        hp.append(tube([B.head_c + Vector((-0.2 * s, -0.33 * s, z * s)), B.head_c + Vector((0, -0.37 * s, z * s)),
                        B.head_c + Vector((0.2 * s, -0.33 * s, z * s))], 0.012 * s, color="iron", smooth=2, segs=4))
    P = list(hp)
    P += torso(B, skin, fit=1.05, collar=False)
    P += arms_bare(B, skin, from_="shoulder")
    # manica (banded arm guard) on the sword arm
    j = B.L["Right"]
    for k in range(8):
        if k < 3:
            p = j["shoulder"] + (j["elbow"] - j["shoulder"]) * (0.3 + 0.3 * k)
            dd = (j["elbow"] - j["shoulder"]).normalized()
        else:
            p = j["elbow"] + (j["wrist"] - j["elbow"]) * (0.05 + 0.2 * (k - 3))
            dd = (j["wrist"] - j["elbow"]).normalized()
        b = torus((0.16 if k < 3 else 0.12) * s, 0.035 * s, color="steel_dark", seg=16, seg2=5)
        b.data.transform(dd.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        move(b, loc=p)
        P.append(b)
    P.append(skirt(B, "cloth_white", z_top=B.waist_z - 0.1 * s, z_bot=2.3 * s, top_r=0.5 * s, flare=1.15, ry=0.7))
    P.append(loft([(B.waist_z - 0.3 * s, 0.53 * s, 0.34 * s), (B.waist_z + 0.15 * s, 0.53 * s, 0.34 * s)],
                  "chn_bronze_old", segs=24))
    P += legs_bare(B, skin)
    jl = B.L["Left"]
    P.append(tube([jl["knee"] + Vector((0, -0.05 * s, 0.25 * s)), jl["ankle"] + Vector((0, -0.04 * s, 0.15 * s))],
                  [0.19 * s, 0.15 * s], color="chn_bronze_old", segs=14))
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather", boot=0.1 * s)
    lh = hand(B, "Left", skin, grip=1.0)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    sh = box((1.5 * s, 0.07 * s, 2.3 * s), color="chn_robe_red")
    subdivide(sh, 6)
    for v in sh.data.vertices:
        v.co.y += 0.38 * s * (v.co.x / (0.75 * s)) ** 2
    sh["ak_nobevel"] = True
    shield = [sh, cyl(0.22 * s, 0.12 * s, loc=(0, -0.06 * s, 0), rot=(90, 0, 0), color="chn_bronze_old", segs=16)]
    place(shield, loc=grip_point(B, "Left") + Vector((-0.15 * s, -0.2 * s, -0.1 * s)), rot=(0, 0, -15))
    P += shield
    gl = _gladius()
    xf(gl, rotm(-75, 0, 0))
    xf(gl, Matrix.Translation(grip_point(B, "Right")))
    P += gl
    export_human(B, P, "Forgotten_Champion", cat("Spartacus"), head_parts=hp, lhand=lh + shield, rhand=rh + gl,
                 notes="The arena champion of the final round (~6.9 studs): crested grille helmet, banded manica, "
                       "greave, tall shield and gladius. Bait its heavy into your chains.")


BUILDERS = [
    ("Beached_Rowboat", beached_rowboat), ("Carved_Oar_Sword", carved_oar_sword),
    ("Forgotten_Long_Blade", forgotten_long_blade), ("Forgotten_Swordsman", forgotten_swordsman),
    ("Frozen_Broken_Helmets", frozen_broken_helmets), ("Broken_Helmet", broken_helmet),
    ("Forgotten_King", forgotten_king), ("Forgotten_Whip_Guard", forgotten_whip_guard),
    ("Sunken_Siege_Bell", sunken_siege_bell), ("Banner_of_Orleans", banner_of_orleans),
    ("Forgotten_Siege_Engine", forgotten_siege_engine),
    ("Torn_Lamp_Machinery", torn_lamp_machinery), ("Loose_Cable", loose_cable), ("White_Pigeon", white_pigeon),
    ("Cable_Forgotten", cable_forgotten),
    ("Glass_Ring_Puzzle", glass_ring_puzzle), ("Paper_Sail_Ship", paper_sail_ship), ("Harbor_Claw", harbor_claw),
    ("Burning_Mirror", burning_mirror),
    ("Chariot_Wheel", chariot_wheel), ("Iceni_War_Chariot", iceni_war_chariot),
    ("Forgotten_Legionary", forgotten_legionary),
    ("Strategy_Board_Floor", strategy_board_floor), ("Chamber_Door", chamber_door),
    ("Forgotten_General", forgotten_general),
    ("Frozen_Elephant_Skeleton", frozen_elephant_skeleton), ("War_Elephant_Echo", war_elephant_echo),
    ("Rusted_Shackles", rusted_shackles), ("Forgotten_Champion", forgotten_champion),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
