"""
Grow a Mutant: Mutant Reveal v3 props as FBX for Roblox (plus a preview PNG of each).

    python export_props.py OUT_DIR

Same rules as every other kit in the repo (blender/sam/core.py): 1 unit = 1 stud, the front faces Blender -Y (Roblox -Z),
pivot at the bottom centre (z = 0), one palette texture, glowing parts named `<Part>__Neon_<Colour>`, glass parts named
`<Part>__Glass_<Colour>_<NN>`. Parts the code tints per tier use `NeonWhite` (set Color to the tier colour in code).
"""
import math
import os
import random
import sys
import tempfile

import bpy  # noqa: F401  (must come before bmesh)
import bmesh
from mathutils import Vector

REPO_BLENDER = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "blender"))
sys.path.insert(0, REPO_BLENDER)
from sam import core  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "Fredoka-Bold.ttf")


def torus_arc(R, r, a0, a1, nu, nv):
    bm = bmesh.new()
    rows = []
    for i in range(nu + 1):
        a = a0 + (a1 - a0) * i / nu
        c, s = math.cos(a), math.sin(a)
        rows.append([bm.verts.new(((R + r * math.cos(2 * math.pi * j / nv)) * c,
                                   (R + r * math.cos(2 * math.pi * j / nv)) * s,
                                   r * math.sin(2 * math.pi * j / nv))) for j in range(nv)])
    for i in range(nu):
        for j in range(nv):
            bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][(j + 1) % nv], rows[i][(j + 1) % nv]))
    bm.faces.new(list(reversed(rows[0])))
    bm.faces.new(rows[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def lift(bm, dz):
    bmesh.ops.translate(bm, vec=Vector((0, 0, dz)), verts=bm.verts)
    return bm


def annulus_slab(r0, r1, h, n=64):
    """A flat ring with a little thickness (MeshParts need some)."""
    return core._bm_lathe([(r0, 0), (r1, 0), (r1, h), (r0, h)], n, False, False)


# ------------------------------------------------------------------ the props
def gate_ring(m):
    """16 segments: each one a metal arc with a glowing strip on the inside. They fly apart when the core hits."""
    n = 16
    for j in range(n):
        a0 = 2 * math.pi * j / n + 0.02
        a1 = 2 * math.pi * (j + 1) / n - 0.02
        m.set_group("Reveal_GateRing_Seg%02d" % (j + 1))
        m._emit(lift(torus_arc(6.0, 0.55, a0, a1, 4, 8), 0.55), "NightDark", "paint", smooth=True)
        m._emit(lift(torus_arc(5.42, 0.2, a0 + 0.01, a1 - 0.01, 4, 6), 0.55), "NeonWhite", "neon", smooth=True)
        if j % 2 == 0:
            am = (a0 + a1) / 2
            m.box((6.55 * math.cos(am), 6.55 * math.sin(am), 0.55), (0.5, 0.5, 1.4), "NightDark",
                  rot=(0, 0, math.degrees(am)), bevel=0.08, bseg=1)


def gate_skin(m):
    """The thin dome the core pushes against before it breaks through (Glass, tinted per tier)."""
    m.set_group("Reveal_GateSkin")
    prof = [(5.5 * math.cos(math.radians(a)), 1.6 * math.sin(math.radians(a))) for a in range(0, 91, 10)]
    prof[-1] = (0.0, prof[-1][1])
    m.lathe(prof, "EyeWhite", segs=32, cls="glass", alpha=0.25, cap_bottom=False, cap_top=False)


def gate_chunk(m):
    m.set_group("Reveal_GateChunk")
    m.ico((0, 0, 0.585), (0.45, 0.45, 0.585), "NightDark", subdiv=0)


def core_pod(m):
    """The core: a shell in 14 shards around a glowing heart, in a cage of 3 rings."""
    rnd = random.Random(7)
    seeds = [Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1.1))).normalized() for _ in range(14)]
    src = bmesh.new()
    bmesh.ops.create_icosphere(src, subdivisions=2, radius=0.85)
    for v in src.verts:
        v.co.z *= 1.28
    src.faces.ensure_lookup_table()
    groups = {}
    for f in src.faces:
        c = f.calc_center_median().normalized()
        k = max(range(14), key=lambda i: c.dot(seeds[i]))
        groups.setdefault(k, []).append(f)
    h0 = 0.85 * 1.28
    for k in sorted(groups):
        bm = bmesh.new()
        vm = {}
        for f in groups[k]:
            vs = []
            for v in f.verts:
                if v.index not in vm:
                    vm[v.index] = bm.verts.new(v.co + Vector((0, 0, h0)))
                vs.append(vm[v.index])
            bm.faces.new(vs)
        # give the shard thickness: an inner copy pushed inward
        ret = bmesh.ops.extrude_face_region(bm, geom=list(bm.faces))
        for v in [e for e in ret["geom"] if isinstance(e, bmesh.types.BMVert)]:
            d = (v.co - Vector((0, 0, h0))).normalized()
            v.co -= d * 0.09
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        m.set_group("Reveal_Core_Shard%02d" % (k + 1))
        m._emit(bm, "Night", "paint", smooth=False)
    src.free()
    m.set_group("Reveal_Core_Heart")
    m.ico((0, 0, h0), 0.6, "NeonWhite", subdiv=2, cls="neon", smooth=True)
    m.set_group("Reveal_Core_Cage")
    for i in range(3):
        m.torus((0, 0, h0), 1.25, 0.045, "NeonWhite", rot=(60 * i, 70, 0), segs=40, rsegs=6, cls="neon")
        m.ico((1.25 * math.cos(i * 2.1), 1.25 * math.sin(i * 2.1), h0), 0.09, "NeonWhite", subdiv=1, cls="neon")


def shockwave(m):
    m.set_group("Reveal_Shockwave")
    m._emit(annulus_slab(0.9, 1.0, 0.04, 72), "NeonWhite", "neon", smooth=True)


def launch_pad(m):
    m.set_group("Reveal_LaunchPad")
    m.cyl((0, 0, 3.0), 3.8, 0.7, "NightDark", r2=3.4, segs=32, bevel=0.1, bseg=1)
    m.cyl((0, 0, 0), 0.8, 3.0, "Night", r2=3.4, segs=24)
    for i, (r0, r1) in enumerate(((3.1, 3.3), (2.2, 2.35), (1.2, 1.32))):
        m.set_group("Reveal_LaunchPad")
        m._emit(lift(annulus_slab(r0, r1, 0.04, 64), 3.7), "NeonWhite", "neon", smooth=True)


def summit_platform(m):
    m.set_group("Reveal_Platform")
    m.cyl((0, 0, 5.0), 5.4, 0.9, "NightDark", r2=5.0, segs=48, bevel=0.12, bseg=1)
    m.cyl((0, 0, 0), 0.9, 5.0, "Night", r2=5.0, segs=32)
    for i in range(12):
        a = 2 * math.pi * i / 12
        m.box((5.25 * math.cos(a), 5.25 * math.sin(a), 5.45), (0.35, 0.35, 0.5), "NeonWhite", cls="neon",
              rot=(0, 0, math.degrees(a)), bevel=0.05, bseg=1)
    for r0, r1 in ((4.3, 4.55), (3.0, 3.15), (1.6, 1.7)):
        m._emit(lift(annulus_slab(r0, r1, 0.04, 72), 5.9), "NeonWhite", "neon", smooth=True)


def beam(m):
    m.set_group("Reveal_Beam")
    m.cyl((0, 0, 0), 0.22, 1.0, "NeonWhite", segs=12, cap=False, cls="neon")


def sunburst_blade(m):
    """One blade of the 3D sunburst behind the mutant (20 of them, Neon at 75-85 % transparency)."""
    m.set_group("Reveal_SunburstBlade")
    poly = [(-0.12, 0), (0.12, 0), (2.2, 22.0), (-2.2, 22.0)]
    m.extrude(poly, 0.05, "NeonWhite", rot=(90, 0, 0), cls="neon")


def shaft_bits(m):
    """The shaft: a rail (4 per zone), a hoop (one every 5.5 studs), a floating rock and a crystal."""
    m.set_group("Reveal_ShaftRail")
    m.cyl((-6, 0, 0), 0.16, 17.0, "NeonWhite", segs=8, cls="neon")
    m.set_group("Reveal_ShaftHoop")
    m._emit(lift(core._bm_torus(8.6, 0.07, 48, 6), 0.07), "NeonWhite", "neon", smooth=True)
    m.set_group("Reveal_Rock")
    m.ico((12, 0, 0.9), (1.1, 0.9, 0.9), "NightDark", subdiv=1)
    m.set_group("Reveal_Crystal")
    m.crystal((15, 0, 0), 0.5, 2.2, "NeonWhite", cls="neon")


def counter_plate(m):
    """The 1-in-X plate: dark plate, glowing rim, and a flat Screen face on the front for the SurfaceGui text."""
    w, h, d = 4.4, 1.6, 0.3
    m.set_group("Reveal_CounterPlate")
    m.extrude(core.rounded_rect_poly(w, h, 0.32), d, "NightDark", loc=(0, 0, h / 2 + 0.1), rot=(90, 0, 0),
              bevel=0.06, bseg=1)
    ring = core.rounded_rect_poly(w + 0.2, h + 0.2, 0.4)
    m.extrude(ring, 0.12, "NeonWhite", loc=(0, 0.1, h / 2 + 0.1), rot=(90, 0, 0), cls="neon")
    m.set_group("Reveal_CounterPlate_Screen")
    m.box((0, -d / 2 - 0.02, h / 2 + 0.1), (w - 0.3, 0.02, h - 0.3), "NightDark", bevel=0.0, bseg=1)


GLYPHS = ([(c, c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"] +
          [("Low_a", "a"), ("Low_d", "d"), ("Low_g", "g"), ("Low_k", "k"), ("Low_n", "n"), ("Low_x", "x"),
           ("Excl", "!"), ("Question", "?"), ("At", "@"), ("Dollar", "$"), ("Dot", "."), ("Hash", "#"),
           ("Percent", "%"), ("Amp", "&")])


def glyphs(m):
    """3D letters for the title (and digits, if the counter is built from meshes): Fredoka Bold, 2 studs tall."""
    f = bpy.data.fonts.load(FONT, check_existing=True)
    cols = 10
    for i, (nm, ch) in enumerate(GLYPHS):
        x, z = (i % cols) * 2.2, -(i // cols) * 2.8
        m.set_group("Reveal_Glyph_" + nm)
        m.text(ch, (x, 0, z), 2.6, 0.45, "NeonWhite", align_y="BOTTOM_BASELINE", font=f, bevel=0.0, cls="neon")


PROPS = [
    ("Reveal_GateRing", gate_ring, (0.35, -1.0, 0.9)),
    ("Reveal_GateSkin", gate_skin, (0.4, -1.0, 0.6)),
    ("Reveal_GateChunk", gate_chunk, (0.55, -1.0, 0.5)),
    ("Reveal_Core", core_pod, (0.55, -1.0, 0.35)),
    ("Reveal_Shockwave", shockwave, (0.3, -1.0, 0.9)),
    ("Reveal_LaunchPad", launch_pad, (0.55, -1.0, 0.45)),
    ("Reveal_Platform", summit_platform, (0.55, -1.0, 0.45)),
    ("Reveal_Beam", beam, (0.55, -1.0, 0.3)),
    ("Reveal_SunburstBlade", sunburst_blade, (0.15, -1.0, 0.2)),
    ("Reveal_ShaftBits", shaft_bits, (0.3, -1.0, 0.45)),
    ("Reveal_CounterPlate", counter_plate, (0.2, -1.0, 0.15)),
    ("Reveal_Glyphs", glyphs, (0.0, -1.0, 0.12)),
]


def main():
    out = sys.argv[-1]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    tmp = tempfile.mkdtemp()
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(tmp)["Normal"]
    core.setup_render(res=640, samples=12)
    coll = core.ensure_collection("RevealProps")
    rows = []
    x = 0.0
    only = os.environ.get("ONLY", "").split(",") if os.environ.get("ONLY") else None
    for name, fn, view in PROPS:
        if only and name not in only:
            continue
        sub = core.ensure_collection(name, coll)
        b = core.Builder(name, sub)
        fn(b)
        objs = b.finalize()
        # bake the triangulate modifier so the tri counts are real
        tris = sum(core.tri_count(o) for o in objs)
        mn, mx = core.bbox(objs)
        dims = "x".join("%.1f" % d for d in (mx - mn))
        core.export_fbx(objs, os.path.join(out, name + ".fbx"))
        core.render_objects(objs, os.path.join(out, "previews", name + ".png"), view=view)
        rows.append((name, len(objs), tris, dims))
        print("%-24s %3d parts %6d tris %s studs" % (name, len(objs), tris, dims))
        for o in objs:      # out of the way of the next preview
            o.hide_render = True
            o.name = "done." + o.name
    with open(os.path.join(out, "props.txt"), "a" if only else "w") as f:
        for r in rows:
            f.write("%-24s %3d parts %6d tris  %s studs\n" % r)


if __name__ == "__main__":
    main()
