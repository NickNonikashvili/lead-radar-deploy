"""AFTERSKY - Grade ??? final mission props.  Category: Missions/Grade_Unknown
The Last Night (Section 18): the Firmament Engine (a chair wired into a machine of brass and glass, in the reserved
Firmament Observatory), the note left on the empty chair for Worthy players, and the Unwritten (final boss).
The truck and its horn belong to the environment builders and are not built here.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/constellations_historical_npcs_unknown.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from constellations_historical_npcs_lib import *          # noqa
from constellations_historical_npcs_lib import _grid_mesh, _head_deform
from mathutils import Vector, Matrix

CAT = "Missions/Grade_Unknown"


def _archivist_chair(base_z):
    P = [box((2.2, 2.0, 0.3), loc=(0, 0.1, base_z + 1.9), color="leather_dark", bevel=0.1),
         box((2.2, 0.35, 3.4), loc=(0, 1.05, base_z + 3.6), rot=(-8, 0, 0), color="leather_dark", bevel=0.12),
         box((1.4, 0.5, 0.9), loc=(0, 1.3, base_z + 5.6), rot=(-8, 0, 0), color="leather_dark", bevel=0.15)]
    for sx in (-1, 1):
        P.append(box((0.3, 1.8, 0.2), loc=(sx * 1.2, -0.05, base_z + 2.7), color="chn_brass_bright", bevel=0.04))
        P.append(tube([(sx * 1.2, -0.8, base_z + 1.9), (sx * 1.2, -0.85, base_z + 2.6)], 0.07, color="chn_brass_bright",
                      segs=8))
        P.append(tube([(sx * 1.05, 0.95, base_z + 1.9), (sx * 1.1, 1.3, base_z + 5.4)], 0.08, color="chn_brass_bright",
                      segs=8))
    P.append(lathe([(0.0, 0.0), (0.9, 0.0), (0.6, 0.25), (0.25, 0.4), (0.22, 1.6), (0.4, 1.75), (0.0, 1.78)],
                   loc=(0, 0.1, base_z), color="chn_brass_bright", segs=18))
    return P


def firmament_engine():
    rnd = random.Random(1)
    P = [lathe([(0.0, 0.0), (8.0, 0.0), (8.0, 0.5), (6.6, 0.5), (6.6, 1.0), (5.2, 1.0), (5.2, 1.5), (0.0, 1.5)],
               color="stone_dark", segs=48)]
    for r, z in ((8.0, 0.5), (6.6, 1.0), (5.2, 1.5)):
        P.append(torus(r, 0.08, loc=(0, 0, z), color="chn_brass_bright", seg=56, seg2=5))
    P += _archivist_chair(1.5)
    # four brass pillars carrying the overhead crown ring
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        c = Vector((math.cos(a) * 5.6, math.sin(a) * 5.6, 0))
        P.append(lathe([(0.0, 1.0), (0.6, 1.0), (0.5, 1.4), (0.3, 1.6), (0.3, 11.0), (0.55, 11.3), (0.0, 11.4)], loc=c,
                       color="chn_brass_bright", segs=16))
    P.append(torus(5.6, 0.35, loc=(0, 0, 11.4), color="chn_brass_bright", seg=56, seg2=8))
    P.append(torus(5.6, 0.12, loc=(0, 0, 11.0), color="steel_dark", seg=56, seg2=5))
    # armillary rings round the chair
    for k, (R, rx, ry) in enumerate(((4.4, 90, 0), (4.0, 90, 60), (3.6, 30, 0))):
        P.append(torus(R, 0.1, loc=(0, 0, 5.8), rot=(rx, ry, 0), color="chn_brass_bright", seg=56, seg2=6))
    # ring of tall glass storage tubes, each holding a few stars
    stars = []
    for k in range(10):
        a = 2 * math.pi * k / 10
        c = Vector((math.cos(a) * 6.9, math.sin(a) * 6.9, 0.5))
        if -0.35 < math.cos(a - (-math.pi / 2)) - 1.0 + 0.35 and math.sin(a) < -0.9:
            continue
        P.append(cyl(0.55, 0.35, loc=c + Vector((0, 0, 0.18)), color="chn_brass_bright", segs=16))
        P.append(cyl(0.45, 4.0, loc=c + Vector((0, 0, 2.35)), color="glass", segs=16))
        P.append(cyl(0.55, 0.35, loc=c + Vector((0, 0, 4.5)), color="chn_brass_bright", segs=16))
        for j in range(rnd.randint(1, 3)):
            stars.append(ico(rnd.uniform(0.08, 0.16), loc=c + Vector((rnd.uniform(-0.2, 0.2), rnd.uniform(-0.2, 0.2),
                                                                     rnd.uniform(1.0, 3.8))),
                             color="glow_star", subdiv=1))
        P.append(tube([c + Vector((0, 0, 4.7)), c * 0.8 + Vector((0, 0, 7.0)), Vector((math.cos(a) * 1.0,
                                                                                      math.sin(a) * 1.0 + 1.2, 7.2))],
                      0.07, color="rubber", smooth=3, segs=6))
    # the wiring: cables from the crown and tubes down into the headrest and arms
    for k in range(7):
        a = rnd.uniform(0, 2 * math.pi)
        top = Vector((math.cos(a) * 5.4, math.sin(a) * 5.4, 11.1))
        end = Vector((rnd.uniform(-0.6, 0.6), 1.5, 7.1 + rnd.uniform(-0.2, 0.2)))
        P.append(tube([top, (top + end) / 2 + Vector((0, 0, -1.8)), end], rnd.uniform(0.06, 0.1),
                      color=rnd.choice(("rubber", "copper", "plastic_black")), smooth=4, segs=6))
    for sx in (-1, 1):
        P.append(tube([(sx * 1.2, -0.2, 2.85), (sx * 2.4, 0.4, 3.0), (sx * 4.2, 1.5, 4.0), (sx * 5.4, 2.5, 6.0)], 0.07,
                      color="copper", smooth=3, segs=6))
    # crown lattice: a sky of small stars round the ring
    for k in range(24):
        a = 2 * math.pi * k / 24
        stars.append(ico(0.14, loc=(math.cos(a) * 5.6, math.sin(a) * 5.6, 11.85), color="glow_star", subdiv=1))
    P += stars
    K.export_asset(P, "Firmament_Engine", CAT, origin="bottom",
                   notes="Centre of the Firmament Observatory (reserved place): the archivist's chair wired into a machine "
                         "of brass and glass on a stepped dais (~16 studs across, ~12 tall): armillary rings, glass star "
                         "tubes, cable crown. The domed hall itself is environment.",
                   roblox="Anchored. Wren sits in the chair (NPCs/Wren). _Glow = stored stars (Neon); dim them in waves "
                          "during the Recital and the Erasure phase.")


def witness_note():
    P = []
    for sx in (-1, 1):
        pg = box((0.5, 0.7, 0.012), color="paper")
        move(pg, rot=(0, sx * 18, 0), loc=(sx * 0.24, 0, 0.08))
        P.append(pg)
        for k in range(4):
            pts = [(sx * (0.08 + 0.32 * t), -0.25 + 0.13 * k + 0.02 * math.sin(t * 17 + k), 0.0) for t in
                   [i / 8 for i in range(9)]]
            ln = tube(pts, 0.006, color="ink", segs=4)
            move(ln, rot=(0, sx * 18, 0), loc=(0, 0, 0.088 + 0.0))
            P.append(ln)
    K.export_asset(P, "Witness_Note", CAT, origin="bottom",
                   notes="The folded note left on the empty chair for every Worthy player after the first ('Someone "
                         "else is remembering...'). Ink lines only, no legible text (~1 stud).",
                   roblox="Readable prop: show the note text in UI on interact.")


def the_unwritten():
    B = Body(H=13.0, sex="m", build=1.2, arm_out=22)
    s = B.s
    rnd = random.Random(42)
    hp = forgotten(B, "chn_paper_ash")
    P = list(hp)
    P += torso(B, "chn_paper_grey", fit=1.1, collar=False)
    P += arms_bare(B, "chn_paper_grey", from_="shoulder")
    P.append(skirt(B, "chn_paper_dark", z_top=B.waist_z + 0.3 * s, z_bot=0.05 * s, top_r=0.6 * s, flare=2.3, ry=0.8,
                   ragged=0.6 * s, seed=4))
    P += legs_bare(B, "chn_paper_dark")
    # blank shapes pouring off it: faceless masks, knight-helm and horse-head outlines, torn pages
    masks = []
    for k in range(9):
        z = rnd.uniform(B.waist_z, 4.5 * s)
        a = rnd.uniform(-1.4, 1.4) + (math.pi if k % 3 == 0 else 0)
        c = Vector((math.sin(a) * 0.62 * s, -math.cos(a) * 0.4 * s, z))
        m = sphere(0.24 * s, color="chn_paper_ash", segs=12, rings=8, scale=(0.8, 0.35, 1.0))
        n = Vector((math.sin(a), -math.cos(a), 0))
        m.data.transform(n.to_track_quat('Y', 'Z').to_matrix().to_4x4())
        m.data.transform(Matrix.Rotation(math.radians(180), 4, 'Z'))
        move(m, loc=c)
        masks.append(m)
    P += masks
    outl = []
    for k in range(6):
        c = Vector((rnd.uniform(-0.9, 0.9) * s, -0.5 * s, rnd.uniform(2.0, 4.5) * s))
        if k % 2 == 0:      # knight helm outline
            pts = [c + Vector((x * s, 0, z * s)) for x, z in ((-0.25, -0.35), (-0.3, 0.1), (-0.15, 0.35), (0.15, 0.35),
                                                              (0.3, 0.1), (0.25, -0.35), (-0.25, -0.35))]
            outl.append(tube(pts, 0.025 * s, color="chn_ink_smudge", smooth=2, segs=5))
            outl.append(tube([c + Vector((-0.2 * s, -0.01 * s, 0.05 * s)), c + Vector((0.2 * s, -0.01 * s, 0.05 * s))],
                             0.02 * s, color="chn_ink_smudge", segs=4))
        else:               # horse head outline
            pts = [c + Vector((x * s, 0, z * s)) for x, z in ((0.2, -0.4), (0.25, 0.1), (0.1, 0.4), (-0.05, 0.3),
                                                              (-0.4, 0.05), (-0.35, -0.08), (0.0, -0.05), (0.0, -0.4))]
            outl.append(tube(pts, 0.025 * s, color="chn_ink_smudge", smooth=2, segs=5))
    P += outl
    P += tatters(B, "chn_paper_ash", [Vector((rnd.uniform(-0.7, 0.7) * s, rnd.uniform(-0.4, 0.4) * s,
                                             rnd.uniform(2.6, 4.6) * s)) for _ in range(14)], seed=5, length=0.9,
                 width=0.3)
    for side in ("Left", "Right"):
        j = B.L[side]
        P += tatters(B, "chn_paper_grey", [j["elbow"], (j["elbow"] + j["wrist"]) / 2, j["wrist"]], seed=7, length=0.8,
                     width=0.25)
    for k in range(10):
        p = Vector((rnd.uniform(-0.8, 0.8) * s, rnd.uniform(-0.5, 0.5) * s, rnd.uniform(2.0, 4.0) * s))
        P.append(tube([p, p + Vector((0, 0, -0.4 * s)), p + Vector((0, -0.02 * s, -0.9 * s))],
                      [0.04 * s, 0.03 * s, 0.0], color="chn_ink_smudge", smooth=2, segs=5))
    lh = hand(B, "Left", "chn_paper_grey", grip=0.2)
    rh = hand(B, "Right", "chn_paper_grey", grip=0.2)
    P += lh + rh
    # the centre: a hole cut in the world with a thin white edge
    core_c = Vector((0, -0.42 * s, B.chest_z))
    core = [sphere(0.42 * s, loc=core_c, color="void", segs=16, rings=10, scale=(1, 0.5, 1)),
            torus(0.44 * s, 0.03 * s, loc=core_c + Vector((0, -0.05 * s, 0)), rot=(90, 0, 0), color="glow_void_edge",
                  seg=32, seg2=5)]
    P += core
    export_human(B, P, "The_Unwritten", CAT, head_parts=hp, rhand=rh, lhand=lh, utorso=core,
                 notes="Final boss of the Last Night: the Unwritten pulled into a single towering figure (~13 studs), "
                       "a tide of blank shapes: faceless masks, knight and horse outlines in ink, torn pages and drips. "
                       "Its centre is a black hole with a thin white edge (strike it to end the fight). Phase 1 uses "
                       "blank versions of other monsters; Phase 2 mirrors the player's own avatar at runtime.",
                 roblox="Rigged boss (R15 bone names). _Glow = the core's white edge (Neon). Fade parts out for "
                        "the Erasure phase.")


BUILDERS = [("Firmament_Engine", firmament_engine), ("Witness_Note", witness_note),
            ("The_Unwritten", the_unwritten)]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
