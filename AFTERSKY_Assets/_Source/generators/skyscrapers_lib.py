"""Shared helpers + material presets for the skyscrapers_*.py generators (Environment/Skyscrapers).

Grid (matches Old Babel): storeys are 13 studs (slab z 0-1, clear height 12), facade bays are multiples of 4.
Modular segments are built around the origin (footprint centred on X/Y, bottom at z=0) and snap vertically.

Runtime-only material kinds registered here (this process only, materials.py is untouched):
  sky_wall    - concrete / plaster / limestone / board-formed walls with rain streaks, grime, optional
                waterline, moss, soot and frost (object-space, so streaks follow gravity).
  sky_facade  - a whole tower facade (window grid, mullions, spandrels, broken panes, streaks, waterline...)
                driven by the per-vertex attribute "sky_fc" = (u along the perimeter, v up the facade, 0)
                stored in the REST pose, so the baked normal/colour facade stays aligned when a tower is
                tilted, twisted or toppled after it is built. Used by the low-poly "Skyline" towers.
"""
import sys, os, math, random, json
GEN = os.path.dirname(os.path.abspath(__file__))
if GEN not in sys.path:
    sys.path.insert(0, GEN)
from environment_a_common import *            # noqa: F401,F403  (bx, cy, nob, xf, mesh, sweep, rebar, moss...)
from environment_a_common import K, bx, cy, nob, xf, mesh, crack_web, shards, report, cleanup_scene
import environment_a_common as EA
import environment_a_babel as EB               # office_desk, office_chair, ceiling_grid, paper_scatter
import bpy, bmesh
from mathutils import Vector, Matrix, Euler, noise as mnoise
from aftersky_kit import materials as MAT
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, slab, lathe, torus, rock, wedge, smooth,
                               subdivide, move, dup)

CAT = "Environment/Skyscrapers"
ST = 13.0                     # storey height
TAU = math.pi * 2


# =====================================================================================================
# runtime material kinds
# =====================================================================================================
def _sh(rgb, k):
    return MAT._shade(rgb, k)


def _m(g, op, a, b=None):
    return g.math(op, a, b, clamp=False)


def _f(g, col):
    """colour socket -> float socket"""
    return g.math('MULTIPLY', col, 1.0, clamp=False)


def _ramp_f(g, x, stops):
    return _f(g, g.ramp(x, stops))


def _wn(g, a, b, seed):
    """white-noise random value per integer cell (a, b)."""
    c = g.N.new("ShaderNodeCombineXYZ")
    g.link(a, c.inputs[0])
    g.link(b, c.inputs[1])
    c.inputs[2].default_value = seed
    w = g.N.new("ShaderNodeTexWhiteNoise")
    w.noise_dimensions = '3D'
    g.link(c.outputs[0], w.inputs["Vector"])
    return w.outputs["Value"]


def _map(g, vec, scale, loc=(0, 0, 0)):
    m = g.N.new("ShaderNodeMapping")
    m.inputs["Scale"].default_value = scale
    m.inputs["Location"].default_value = loc
    g.link(vec, m.inputs["Vector"])
    return m.outputs[0]


def _overlays(g, col, rough, h, base, p, vec, zsock, scale=1.0):
    """Shared weathering: rain streaks, soot, moss, frost and a waterline/tide stain.
    vec = coordinate vector with height on its Z (wall) or Y (facade); zsock = height socket."""
    k = scale
    # vertical rain / rust streaks
    sv = _map(g, vec, p.get("_streakmap", (1.1 * k, 1.1 * k, 0.045 * k)))
    st = g.ramp(g.noise(1.0, 4, 0.55, vec=sv), [(0.5, 0.0), (0.68, 1.0)])
    col = g.mix(g.math('MULTIPLY', st, p.get("streak", 0.45)), col, _sh(base, 0.45))
    # soot (fire)
    if p.get("soot", 0) > 0:
        sn = g.noise(0.09 * k, 6, 0.62, vec=vec)
        sm = g.ramp(sn, [(0.62 - p["soot"] * 0.3, 0.0), (0.72 - p["soot"] * 0.25, 1.0)])
        col = g.mix(g.math('MULTIPLY', sm, 0.85), col, MAT.hex_rgb("161513"))
        rough = g.mixf(sm, rough, 0.95)
    # moss / lichen patches
    if p.get("moss", 0) > 0:
        mo = g.noise(0.22 * k, 6, 0.65, vec=vec)
        mm = g.ramp(mo, [(0.66 - p["moss"] * 0.18, 0.0), (0.72 - p["moss"] * 0.15, 1.0)])
        col = g.mix(mm, col, MAT.hex_rgb("4a5c34"))
        lich = g.ramp(g.noise(1.4 * k, 4, 0.6, vec=vec), [(0.7, 0.0), (0.74, 1.0)])
        col = g.mix(g.math('MULTIPLY', lich, 0.4 * p["moss"]), col, MAT.hex_rgb("8a8f6c"))
        rough = g.mixf(mm, rough, 0.95)
    # frost crust
    if p.get("frost", 0) > 0:
        fr = g.noise(0.3 * k, 6, 0.6, vec=vec)
        fm = g.ramp(fr, [(0.58 - p["frost"] * 0.2, 0.0), (0.66 - p["frost"] * 0.2, 1.0)])
        col = g.mix(fm, col, MAT.hex_rgb("dfe9ee"))
        rough = g.mixf(fm, rough, 0.55)
        h = _m(g, 'ADD', h, g.math('MULTIPLY', fm, 0.3))
    # waterline: algae-dark below, a pale salt tide band just above, brown stain fading upward
    if "water" in p:
        wl = p["water"]
        wob = _m(g, 'MULTIPLY', g.noise(0.3 * k, 3, 0.5, vec=vec), 1.6)
        d = _m(g, 'SUBTRACT', _m(g, 'ADD', zsock, wob), wl + 0.8)       # <0 below the line
        below = g.ramp(d, [(-0.4, 1.0), (0.0, 0.0)])
        tide = g.ramp(d, [(0.0, 0.0), (0.25, 1.0), (1.4, 1.0), (1.8, 0.0)])
        stain = g.ramp(d, [(0.0, 1.0), (7.0, 0.0)])
        col = g.mix(g.math('MULTIPLY', stain, 0.45), col, MAT.hex_rgb("4f4636"))
        col = g.mix(g.math('MULTIPLY', tide, 0.75), col, MAT.hex_rgb("b9b4a0"))
        alg = g.ramp(g.noise(0.8 * k, 5, 0.6, vec=vec), [(0.3, MAT.hex_rgb("1f2a1e")), (0.7, MAT.hex_rgb("3a4a2c"))])
        col = g.mix(_f(g, below), col, alg)
        rough = g.mixf(_f(g, below), rough, 0.5)
    return col, rough, h


def _k_wall(g, base, p):
    """Weathered wall (object space). style: concrete | plaster | board | ashlar | brick."""
    style = p.get("style", "concrete")
    sep = g.N.new("ShaderNodeSeparateXYZ")
    g.link(g.co, sep.inputs[0])
    x, y, z = sep.outputs[0], sep.outputs[1], sep.outputs[2]
    n = g.noise(p.get("blot", 0.22), 6, 0.6)
    col = g.ramp(n, [(0.3, _sh(base, 0.8)), (0.7, _sh(base, 1.13))])
    fine = g.noise(7, 8, 0.6)
    col = g.mix(0.35, col, g.ramp(fine, [(0.3, _sh(base, 0.86)), (0.7, _sh(base, 1.1))]))
    h = _m(g, 'ADD', g.math('MULTIPLY', n, 0.25), g.math('MULTIPLY', fine, 0.45))
    xy = _m(g, 'ADD', x, y)
    if style == "board":                       # board-formed concrete: plank lines + tie holes
        fz = _m(g, 'FRACT', _m(g, 'DIVIDE', z, 0.75))
        ln = _ramp_f(g, fz, [(0.0, 1.0), (0.05, 0.0), (0.95, 0.0), (1.0, 1.0)])
        grain = g.noise(3, 4, 0.5, vec=g.vec((0.15, 0.15, 3.0)))
        col = g.mix(g.math('MULTIPLY', ln, 0.5), col, _sh(base, 0.6))
        col = g.mix(0.25, col, g.ramp(grain, [(0.3, _sh(base, 0.9)), (0.7, _sh(base, 1.06))]))
        h = _m(g, 'SUBTRACT', h, _m(g, 'MULTIPLY', ln, 0.6))
    elif style in ("ashlar", "brick"):         # stone blocks / bricks: joints on axis-aligned walls
        bh, bw = (2.0, 4.0) if style == "ashlar" else (0.33, 0.8)
        fz = _m(g, 'FRACT', _m(g, 'DIVIDE', z, bh))
        row = _m(g, 'FLOOR', _m(g, 'DIVIDE', z, bh))
        fx = _m(g, 'FRACT', _m(g, 'ADD', _m(g, 'DIVIDE', xy, bw), _m(g, 'MULTIPLY', row, 0.5)))
        j1 = _ramp_f(g, fz, [(0.0, 1.0), (0.035, 0.0), (0.965, 0.0), (1.0, 1.0)])
        j2 = _ramp_f(g, fx, [(0.0, 1.0), (0.02, 0.0), (0.98, 0.0), (1.0, 1.0)])
        jt = g.math('MAXIMUM', j1, j2)
        cell = _wn(g, row, _m(g, 'FLOOR', _m(g, 'ADD', _m(g, 'DIVIDE', xy, bw), _m(g, 'MULTIPLY', row, 0.5))), 5.0)
        col = g.mix(g.math('MULTIPLY', cell, 0.25), col, _sh(base, 0.78 if style == "ashlar" else 0.7))
        col = g.mix(g.math('MULTIPLY', jt, 0.7), col, _sh(base, 0.5))
        h = _m(g, 'SUBTRACT', h, jt)
    elif style == "plaster":                   # render with patches fallen off to show the block behind
        pat = g.ramp(g.noise(0.6, 6, 0.65), [(0.66, 0.0), (0.69, 1.0)])
        col = g.mix(g.math('MULTIPLY', pat, 0.8), col, MAT.hex_rgb("6e6a62"))
        h = _m(g, 'SUBTRACT', h, _m(g, 'MULTIPLY', _f(g, pat), 0.5))
    col = MAT._dirt(g, col, p.get("dirt", 0.55), 0.4)
    rough = p.get("rough", 0.9)
    col, rough, h = _overlays(g, col, rough, h, base, p, g.co, z, 1.0)
    g.bump(h, p.get("bump", 0.35), 0.05)
    g.out_color(col); g.out_rough(rough); g.out_metal(0.0)


FSTYLE = {"curtain": dict(bay=4.0), "resi": dict(bay=6.0), "deco": dict(bay=4.0), "brut": dict(bay=8.0),
          "spire": dict(bay=3.0), "plain": dict(bay=8.0)}


def _k_facade(g, base, p):
    """Whole-facade material for skyline towers (reads the rest-pose attribute sky_fc)."""
    style = p.get("style", "curtain")
    bay = p.get("bay", FSTYLE[style]["bay"])
    sto = p.get("storey", ST)
    at = g.N.new("ShaderNodeAttribute")
    at.attribute_type = 'GEOMETRY'
    at.attribute_name = "sky_fc"
    vec = at.outputs["Vector"]
    sep = g.N.new("ShaderNodeSeparateXYZ")
    g.link(vec, sep.inputs[0])
    u, v = sep.outputs[0], sep.outputs[1]
    fu = _m(g, 'FRACT', _m(g, 'DIVIDE', u, bay))
    fv = _m(g, 'FRACT', _m(g, 'DIVIDE', v, sto))
    cu = _m(g, 'FLOOR', _m(g, 'DIVIDE', u, bay))
    cv = _m(g, 'FLOOR', _m(g, 'DIVIDE', v, sto))
    r1, r2, r3 = _wn(g, cu, cv, 1.0), _wn(g, cu, cv, 2.0), _wn(g, cu, cv, 3.0)
    big = g.noise(0.6, 4, 0.5, vec=_map(g, vec, (0.06, 0.06, 0.06)))
    broken = _f(g, g.ramp(r1, [(p.get("broken", 0.08) - 0.001, 1.0), (p.get("broken", 0.08), 0.0)]))
    DARK = MAT.hex_rgb("121212")
    metal = 0.0
    if style in ("curtain", "spire"):
        mw = 0.42 if style == "curtain" else 0.3
        a = mw / bay / 2
        mull = _ramp_f(g, fu, [(0.0, 1.0), (a, 1.0), (a + 0.025, 0.0), (1 - a - 0.025, 0.0), (1 - a, 1.0), (1.0, 1.0)])
        sp = (2.4 if style == "curtain" else 1.3) / sto
        spand = _ramp_f(g, fv, [(0.0, 1.0), (sp, 1.0), (sp + 0.012, 0.0), (0.81, 0.0), (0.815, 0.6), (0.83, 0.6),
                                 (0.835, 0.0), (0.975, 0.0), (0.985, 1.0), (1.0, 1.0)])
        if style == "spire":
            spand = _ramp_f(g, fv, [(0.0, 1.0), (sp, 1.0), (sp + 0.015, 0.0), (0.955, 0.0), (0.965, 1.0), (1.0, 1.0)])
        frame = g.math('MAXIMUM', mull, spand)
        gA, gB = (_sh(base, 0.85), _sh(base, 1.25)) if style == "curtain" else (_sh(base, 0.9), _sh(base, 1.35))
        glass = g.ramp(r2, [(0.0, gA), (1.0, gB)])
        glass = g.mix(_ramp_f(g, fv, [(0.2, 0.0), (0.95, 0.3)]), glass, _sh(base, 1.6))
        glass = g.mix(broken, glass, DARK)
        spc = MAT.hex_rgb(p.get("spandrel", "4b524f" if style == "curtain" else "8d9599"))
        mc = MAT.hex_rgb(p.get("mullion", "3b3f42" if style == "curtain" else "a0a6aa"))
        fcol = g.mix(mull, spc, mc)
        col = g.mix(frame, glass, fcol)
        rough = g.mixf(frame, g.mixf(broken, 0.1, 0.95), 0.5)
        h = _m(g, 'ADD', _m(g, 'MULTIPLY', frame, 0.7), _m(g, 'MULTIPLY', mull, 0.3))
        h = _m(g, 'SUBTRACT', h, _m(g, 'MULTIPLY', broken, 0.4))
        metal = g.math('MULTIPLY', mull, 0.35)
    elif style == "resi":
        win = g.math('MULTIPLY', _ramp_f(g, fu, [(0.18, 0.0), (0.2, 1.0), (0.8, 1.0), (0.82, 0.0)]),
                     _ramp_f(g, fv, [(0.26, 0.0), (0.28, 1.0), (0.8, 1.0), (0.82, 0.0)]))
        frm = g.math('MULTIPLY', _ramp_f(g, fu, [(0.15, 0.0), (0.16, 1.0), (0.84, 1.0), (0.85, 0.0)]),
                     _ramp_f(g, fv, [(0.22, 0.0), (0.235, 1.0), (0.83, 1.0), (0.845, 0.0)]))
        slabb = _ramp_f(g, fv, [(0.0, 1.0), (0.075, 1.0), (0.085, 0.0), (1.0, 0.0)])
        ac = g.math('MULTIPLY', _f(g, g.ramp(r3, [(0.3, 1.0), (0.301, 0.0)])),
                    g.math('MULTIPLY', _ramp_f(g, fu, [(0.6, 0.0), (0.61, 1.0), (0.9, 1.0), (0.91, 0.0)]),
                           _ramp_f(g, fv, [(0.1, 0.0), (0.11, 1.0), (0.22, 1.0), (0.23, 0.0)])))
        wall = g.ramp(big, [(0.3, _sh(base, 0.85)), (0.7, _sh(base, 1.08))])
        wall = g.mix(0.25, wall, g.ramp(r2, [(0.0, _sh(base, 0.9)), (1.0, _sh(base, 1.05))]))
        gl = g.ramp(r2, [(0.0, MAT.hex_rgb("2a3134")), (0.55, MAT.hex_rgb("3b4446")), (0.56, MAT.hex_rgb("8a7c64")),
                         (0.7, MAT.hex_rgb("6e5f4c")), (0.71, MAT.hex_rgb("33393a")), (1.0, MAT.hex_rgb("2d3436"))])
        boarded = _f(g, g.ramp(r1, [(0.14, 0.0), (0.141, 1.0), (0.24, 1.0), (0.241, 0.0)]))
        gl = g.mix(boarded, gl, MAT.hex_rgb("5a4a38"))
        gl = g.mix(broken, gl, DARK)
        col = g.mix(frm, wall, MAT.hex_rgb("9c968a"))
        col = g.mix(win, col, gl)
        col = g.mix(slabb, col, _sh(base, 1.12))
        col = g.mix(ac, col, MAT.hex_rgb("a7a397"))
        rough = g.mixf(win, 0.9, g.mixf(broken, 0.2, 0.95))
        h = _m(g, 'SUBTRACT', 0.7, _m(g, 'MULTIPLY', win, 0.7))
        h = _m(g, 'ADD', h, _m(g, 'MULTIPLY', slabb, 0.3))
        h = _m(g, 'ADD', h, _m(g, 'MULTIPLY', ac, 0.6))
    elif style == "deco":
        pier = _ramp_f(g, fu, [(0.0, 1.0), (0.15, 1.0), (0.175, 0.0), (0.825, 0.0), (0.85, 1.0), (1.0, 1.0)])
        spd = g.math('MULTIPLY', _ramp_f(g, fv, [(0.0, 1.0), (0.22, 1.0), (0.235, 0.0), (1.0, 0.0)]), g.math('SUBTRACT', 1.0, pier))
        mul2 = _ramp_f(g, fu, [(0.48, 0.0), (0.49, 1.0), (0.51, 1.0), (0.52, 0.0)])
        tr = _ramp_f(g, fv, [(0.6, 0.0), (0.61, 1.0), (0.625, 1.0), (0.635, 0.0)])
        hd = _ramp_f(g, fv, [(0.94, 0.0), (0.95, 1.0), (1.0, 1.0)])
        win = g.math('MULTIPLY', g.math('SUBTRACT', 1.0, pier), g.math('SUBTRACT', 1.0, g.math('MAXIMUM', spd, hd)))
        stone = g.ramp(big, [(0.3, _sh(base, 0.82)), (0.7, _sh(base, 1.1))])
        chev = _m(g, 'FRACT', _m(g, 'ADD', _m(g, 'MULTIPLY', g.math('ABSOLUTE', _m(g, 'SUBTRACT', fu, 0.5)), 4.0),
                                   _m(g, 'MULTIPLY', fv, 13.0)))
        chv = _ramp_f(g, chev, [(0.0, 0.0), (0.5, 1.0), (1.0, 0.0)])
        spc = g.mix(g.math('MULTIPLY', chv, 0.5), MAT.hex_rgb("4b3d30"), MAT.hex_rgb("6b5840"))
        gl = g.ramp(r2, [(0.0, MAT.hex_rgb("262d30")), (1.0, MAT.hex_rgb("3a4447"))])
        gl = g.mix(broken, gl, DARK)
        gl = g.mix(g.math('MAXIMUM', mul2, tr), gl, MAT.hex_rgb("2b2a28"))
        col = g.mix(win, stone, gl)
        col = g.mix(spd, col, spc)
        col = g.mix(g.math('MULTIPLY', hd, g.math('SUBTRACT', 1.0, pier)), col, _sh(base, 0.95))
        rough = g.mixf(win, 0.85, 0.15)
        h = _m(g, 'ADD', _m(g, 'MULTIPLY', pier, 1.0), _m(g, 'MULTIPLY', spd, _m(g, 'ADD', 0.35, _m(g, 'MULTIPLY', chv, 0.15))))
        h = _m(g, 'ADD', h, _m(g, 'MULTIPLY', hd, 0.55))
    elif style == "brut":
        x0, x1, y0, y1 = 0.17, 0.83, 0.24, 0.86
        ax = g.math('MINIMUM', _m(g, 'SUBTRACT', fu, x0), _m(g, 'SUBTRACT', x1, fu))
        ay = _m(g, 'MULTIPLY', g.math('MINIMUM', _m(g, 'SUBTRACT', fv, y0), _m(g, 'SUBTRACT', y1, fv)), sto / bay)
        d = g.math('MINIMUM', ax, ay)
        rev = _ramp_f(g, d, [(0.0, 0.0), (0.1, 1.0)])                  # 0 at frame, 1 at the glass
        inside = _ramp_f(g, d, [(0.0, 0.0), (0.004, 1.0)])
        boards = _ramp_f(g, _m(g, 'FRACT', _m(g, 'DIVIDE', v, 0.75)), [(0.0, 1.0), (0.06, 0.0), (0.94, 0.0), (1.0, 1.0)])
        conc = g.ramp(big, [(0.3, _sh(base, 0.8)), (0.7, _sh(base, 1.1))])
        conc = g.mix(g.math('MULTIPLY', boards, 0.4), conc, _sh(base, 0.6))
        shade = g.mix(g.math('MULTIPLY', inside, 0.5), conc, _sh(base, 0.55))
        gl = g.ramp(r2, [(0.0, MAT.hex_rgb("1c2224")), (1.0, MAT.hex_rgb("30383a"))])
        gl = g.mix(broken, gl, DARK)
        glm = _ramp_f(g, rev, [(0.97, 0.0), (0.99, 1.0)])
        col = g.mix(glm, shade, gl)
        rough = g.mixf(glm, 0.92, 0.2)
        h = _m(g, 'SUBTRACT', 1.0, _m(g, 'MULTIPLY', rev, 1.0))
        h = _m(g, 'SUBTRACT', h, _m(g, 'MULTIPLY', boards, 0.08))
    else:   # plain concrete
        col = g.ramp(big, [(0.3, _sh(base, 0.8)), (0.7, _sh(base, 1.1))])
        rough = 0.9
        h = _m(g, 'MULTIPLY', big, 0.3)
    # fine noise + weathering overlays in facade (u, v) space: v is height
    fine = g.noise(1.5, 6, 0.6, vec=vec)
    h = _m(g, 'ADD', h, _m(g, 'MULTIPLY', fine, 0.08))
    p = dict(p)
    p["_streakmap"] = (0.9, 0.035, 0.9)
    zs = v
    if "water_z" in p:                      # waterline level in OBJECT space (stays horizontal on tilted towers)
        so = g.N.new("ShaderNodeSeparateXYZ")
        g.link(g.co, so.inputs[0])
        zs = so.outputs[2]
        p["water"] = p["water_z"]
    col, rough, h = _overlays(g, col, rough, h, base, p, vec, zs, 1.0)
    g.bump(h, p.get("bump", 0.9), 0.3)
    g.out_color(col); g.out_rough(rough); g.out_metal(metal)


MAT.KINDS["sky_wall"] = _k_wall
MAT.KINDS["sky_facade"] = _k_facade
K.HARD_KINDS.add("sky_wall")

# =====================================================================================================
# presets (all prefixed sky_)
# =====================================================================================================
D = K.define_material
# walls / concrete
D("sky_concrete", "sky_wall", "8a877f", streak=0.5)
D("sky_concrete_old", "sky_wall", "74716a", streak=0.6)
D("sky_concrete_dark", "sky_wall", "5c5a55", streak=0.5)
D("sky_slab", "sky_wall", "7f7c75", streak=0.25)
D("sky_rubble", "sky_wall", "77736b", streak=0.2, blot=0.6)
D("sky_plaster", "sky_wall", "b0a690", style="plaster", streak=0.65)
D("sky_plaster_b", "sky_wall", "9c8f7c", style="plaster", streak=0.6)
D("sky_limestone", "sky_wall", "b6ab92", style="ashlar", streak=0.55)
D("sky_limestone_plain", "sky_wall", "aba088", streak=0.6)
D("sky_brut", "sky_wall", "7c7970", style="board", streak=0.8)
D("sky_brut_dark", "sky_wall", "65625b", style="board", streak=0.75)
D("sky_brick", "sky_wall", "6b4537", style="brick", streak=0.4)
D("sky_concrete_burnt", "sky_wall", "605b55", streak=0.5, soot=0.8)
D("sky_granite", "stone", "44413e")
D("sky_granite_light", "stone", "77716a")
D("sky_waterline", "sky_wall", "6e6b63", streak=0.5, water=7.0)
# metal / glass
D("sky_mullion", "metal", "3c4144", rough=0.45, rust=0.3)
D("sky_mullion_light", "metal", "8e9498", rough=0.38, rust=0.12)
D("sky_spandrel", "painted", "4b524f", rust=0.35)
D("sky_glass", "glass", "30434a")
D("sky_glass_b", "glass", "3e5052")
D("sky_glass_grime", "glass", "5c6256", rough=0.3)
D("sky_glass_deco", "glass", "2c3436")
D("sky_glass_spire", "glass", "566a72")
D("sky_rail", "metal", "5b5f60", rough=0.55, rust=0.55)
D("sky_frame_white", "painted", "b4ae9f", rust=0.25)
D("sky_frame_dark", "painted", "34312d", rust=0.4)
D("sky_shutter", "painted", "7a7464", rust=0.7)
D("sky_ac", "painted", "b3afa3", rust=0.45)
D("sky_deco_bronze", "metal", "6b5233", rough=0.5, tarnish=0.7)
D("sky_deco_spandrel", "painted", "4a3f35", rust=0.3)
D("sky_verdigris", "patina", "5f8a7a")
D("sky_steel_burnt", "rust", "3a2a22", rust=0.75)
D("sky_steel_char", "metal", "2c2b2a", rough=0.8, rust=0.45)
D("sky_deck", "metal", "4a4640", rough=0.6, rust=0.6)
D("sky_char", "ash", "26231f")
D("sky_spire_frame", "metal", "9aa0a4", rough=0.35, rust=0.15)
D("sky_spire_fin", "metal", "7f878c", rough=0.4, rust=0.2)
D("sky_rebar", "rust", "5a2e1c", rust=0.95)
# organics / weather
D("sky_algae", "plant", "3e4a2e")
D("sky_moss", "plant", "4a5e34")
D("sky_kelp", "plant", "3d5238")
D("sky_root", "bark", "4f4032")
D("sky_vine", "bark", "3a3226")
D("sky_leaf", "plant", "3f5530")
D("sky_ash", "ash", "6a665f")
D("sky_fused", "glass", "56756c", rough=0.08)
D("sky_fused_dark", "glass", "2f4440", rough=0.06)
D("sky_roof", "sky_wall", "5f5d58", streak=0.2, blot=0.3)
D("sky_tarmac", "asphalt", "38393c")
# whole-facade presets for skyline towers
D("skyf_curtain", "sky_facade", "33444b", style="curtain", broken=0.06)
D("skyf_curtain_dmg", "sky_facade", "33444b", style="curtain", broken=0.45, soot=0.35)
D("skyf_curtain_teal", "sky_facade", "34494a", style="curtain", broken=0.12, spandrel="55605a")
D("skyf_resi", "sky_facade", "ada38d", style="resi", broken=0.1, streak=0.6)
D("skyf_deco", "sky_facade", "b4a98f", style="deco", broken=0.08, streak=0.55)
D("skyf_brut", "sky_facade", "7c7970", style="brut", broken=0.1, streak=0.8)
D("skyf_spire", "sky_facade", "56666e", style="spire", broken=0.04)
D("skyf_plain", "sky_facade", "6e6b64", style="plain", streak=0.6)


# =====================================================================================================
# geometry helpers
# =====================================================================================================
def set_fc(ob, fn):
    """Store the rest-pose facade coordinate attribute sky_fc = fn(co) -> (u, v, w) on every vertex."""
    me = ob.data
    at = me.attributes.get("sky_fc") or me.attributes.new("sky_fc", 'FLOAT_VECTOR', 'POINT')
    vals = []
    for v in me.vertices:
        vals += list(fn(v.co))
    at.data.foreach_set("vector", vals)
    return ob


def plan_rect(w, d, notch=0.0, chamfer=0.0):
    """Closed CCW plan (x, y), starting at the -X,-Y corner (seam there). notch: re-entrant corner size;
    chamfer: 45-degree cut corners."""
    hw, hd = w / 2, d / 2
    if notch > 0:
        n = notch
        return [(-hw + n, -hd), (hw - n, -hd), (hw - n, -hd + n), (hw, -hd + n), (hw, hd - n), (hw - n, hd - n),
                (hw - n, hd), (-hw + n, hd), (-hw + n, hd - n), (-hw, hd - n), (-hw, -hd + n), (-hw + n, -hd + n)]
    if chamfer > 0:
        c = chamfer
        return [(-hw + c, -hd), (hw - c, -hd), (hw, -hd + c), (hw, hd - c), (hw - c, hd), (-hw + c, hd),
                (-hw, hd - c), (-hw, -hd + c)]
    return [(-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)]


def plan_super(r, n=28, e=4.0, rot=45.0):
    """Superellipse ('rounded square') plan of half-size r, n points, CCW. The seam sits at a corner."""
    pts = []
    for i in range(n):
        a = math.radians(rot) + TAU * i / n
        c, s = math.cos(a), math.sin(a)
        x = math.copysign(abs(c) ** (2 / e), c) * r
        y = math.copysign(abs(s) ** (2 / e), s) * r
        pts.append((x, y))
    return pts


def perim(plan):
    us = [0.0]
    for i in range(len(plan)):
        a, b = plan[i], plan[(i + 1) % len(plan)]
        us.append(us[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return us


def shaft(plan, z0, z1, color, nz=1, twist=0.0, tw0=0.0, scale_fn=None, u0=0.0, v0=None, caps=(True, True),
          name="shaft", jag_top=0.0, seed=0, cap_color=None, jag_bot=0.0):
    """Prism / loft of a closed CCW plan between z0 and z1 with nz rings. twist = degrees per stud above
    z0 (+tw0 at z0); scale_fn(z) -> plan scale. Stores sky_fc = (u along perimeter, rest height, 0).
    jag_top > 0 makes the top ring a jagged break (heights drop by up to jag_top). Caps use cap_color."""
    us = perim(plan)
    P = list(plan) + [plan[0]]
    rnd = random.Random(seed)
    bm = bmesh.new()
    rings, fc = [], []
    for k in range(nz + 1):
        z = z0 + (z1 - z0) * k / nz
        a = math.radians(tw0 + twist * (z - z0))
        s = scale_fn(z) if scale_fn else 1.0
        ca, sa = math.cos(a), math.sin(a)
        ring = []
        drops = None
        if k == nz and jag_top > 0:
            drops = [rnd.uniform(0, jag_top) for _ in plan]
            drops.append(drops[0])
        if k == 0 and jag_bot > 0:
            drops = [-rnd.uniform(0, jag_bot) for _ in plan]
            drops.append(drops[0])
        for i, (x, y) in enumerate(P):
            zz = z - (drops[i] if drops else 0.0)
            ring.append(bm.verts.new((s * (x * ca - y * sa), s * (x * sa + y * ca), zz)))
            fc.append((u0 + us[i], (v0 if v0 is not None else 0.0) + zz, 0.0))
        rings.append(ring)
    n = len(plan)
    side_faces = []
    for a, b in zip(rings[:-1], rings[1:]):
        for i in range(n):
            side_faces.append(bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])))
    capf = []
    if caps[0]:
        capf.append(bm.faces.new(list(reversed(rings[0][:-1]))))
    if caps[1]:
        capf.append(bm.faces.new(rings[-1][:-1]))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob["ak_hard"] = False
    K.set_color(ob, color)
    if capf and cap_color:
        ob.data.materials.append(MAT.material(cap_color))
        for poly in ob.data.polygons[len(side_faces):]:
            poly.material_index = 1
    at = me.attributes.new("sky_fc", 'FLOAT_VECTOR', 'POINT')
    flat = []
    for t in fc:
        flat += t
    at.data.foreach_set("vector", flat)
    return ob


def plan_slab(plan, z, thick, color, grow=1.0, twist_deg=0.0, name="pslab"):
    a = math.radians(twist_deg)
    ca, sa = math.cos(a), math.sin(a)
    pts = [(grow * (x * ca - y * sa), grow * (x * sa + y * ca)) for x, y in plan]
    return slab(pts, thickness=thick, loc=(0, 0, z), color=color, name=name)


def beam(p1, p2, w=0.3, h=0.3, color="steel", up=(0, 0, 1), b=0.0, name="beam", ext=0.0):
    """Box whose length runs p1 -> p2 (width w across, height h along `up`)."""
    p1, p2 = Vector(p1), Vector(p2)
    d = p2 - p1
    L = d.length + 2 * ext
    ob = bx((w, L, h), color=color, b=b, name=name)
    dn = d.normalized()
    u = Vector(up)
    if abs(dn.dot(u)) > 0.98:
        u = Vector((1, 0, 0)) if abs(dn.x) < 0.9 else Vector((0, 1, 0))
    x = dn.cross(u).normalized()
    z = x.cross(dn).normalized()
    M = Matrix(((x.x, dn.x, z.x, 0), (x.y, dn.y, z.y, 0), (x.z, dn.z, z.z, 0), (0, 0, 0, 1)))
    ob.data.transform(M)
    ob.data.transform(Matrix.Translation((p1 + p2) / 2))
    ob.data.update()
    return ob


def quad_panel(a, b, c, d, thick, color, name="panel"):
    """Thin panel through 4 corner points (a,b,c,d in order), extruded along its normal both ways."""
    A = [Vector(q) for q in (a, b, c, d)]
    n = (A[1] - A[0]).cross(A[3] - A[0]).normalized() * (thick / 2)
    verts = [tuple(q - n) for q in A] + [tuple(q + n) for q in A]
    faces = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    return nob(mesh(verts, faces, color, name=name))


def rubble(loc, r, color="sky_rubble", seed=0, flat=0.6):
    rnd = random.Random(seed)
    o = rock(r, loc=loc, color=color, seed=seed, subdiv=1, jitter=0.35,
             scale=(rnd.uniform(0.8, 1.3), rnd.uniform(0.8, 1.3), flat), rot=(0, 0, rnd.uniform(0, 360)))
    return nob(o)


def rubble_pile(cx, cy_, z, spread, n, seed=0, rmin=0.4, rmax=1.2, colors=("sky_rubble", "sky_concrete_old")):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        r = rnd.uniform(rmin, rmax)
        out.append(rubble((cx + rnd.uniform(-spread, spread), cy_ + rnd.uniform(-spread, spread), z + r * 0.3), r,
                          color=rnd.choice(colors), seed=seed * 13 + i))
    return out


def rebar_fan(p0, dirn, n, seed=0, length=(0.8, 2.2), spread=0.6, r=0.06):
    rnd = random.Random(seed)
    d = Vector(dirn).normalized()
    side = d.orthogonal().normalized()
    up = d.cross(side).normalized()
    out = []
    for i in range(n):
        q = Vector(p0) + side * rnd.uniform(-spread, spread) + up * rnd.uniform(-spread * 0.4, spread * 0.4)
        out.append(EA.rebar(tuple(q), tuple(d + side * rnd.uniform(-0.3, 0.3) + up * rnd.uniform(-0.3, 0.3)),
                            rnd.uniform(*length), seed=seed * 7 + i, r=r, color="sky_rebar", kink=0.25))
    return out


def moss_pad(loc, size, seed=0, rot=(0, 0, 0), color="sky_moss"):
    """Low flat moss pad (subdiv 1 rock, cheap)."""
    o = rock(1.0, color=color, seed=seed + 50, subdiv=1, jitter=0.45, flat_bottom=True)
    K.move(o, loc=(0, 0, 0.3))
    K.move(o, scale=(size[0] / 2, size[1] / 2, size[2] / 1.3))
    K.move(o, rot=rot, loc=loc)
    o["ak_hard"] = False
    return o


def drip(top, length, r=0.18, color="sky_algae", seed=0):
    """Hanging strand (kelp, vine, cable) falling from `top`."""
    rnd = random.Random(seed)
    n = 4
    pts = [(top[0] + rnd.uniform(-0.3, 0.3) * i / n, top[1] - 0.05 * i, top[2] - length * i / n) for i in range(n + 1)]
    return nob(tube(pts, [r * (1 - 0.75 * i / n) + 0.02 for i in range(n + 1)], color=color, segs=5, smooth=2))


def icicles(p0, p1, n, seed=0, Lmax=2.5, r=0.22, color="ice"):
    rnd = random.Random(seed)
    a, b = Vector(p0), Vector(p1)
    out = []
    for i in range(n):
        q = a.lerp(b, rnd.random())
        L = rnd.uniform(0.3, 1.0) * Lmax
        out.append(nob(cone(r * rnd.uniform(0.6, 1.2), L, loc=(q.x, q.y, q.z - L / 2), rot=(180, 0, 0), color=color, segs=6)))
    return out


def snow_cap(x0, x1, y0, y1, z, seed=0, h=0.5, color="snow"):
    """Snow drift lying on a flat surface rectangle (rounded rock pad)."""
    o = rock(1.0, color=color, seed=seed + 90, subdiv=2, jitter=0.25, flat_bottom=True)
    K.move(o, loc=(0, 0, 0.3))
    K.move(o, scale=((x1 - x0) / 2 * 1.02, (y1 - y0) / 2 * 1.02, h / 1.3))
    K.move(o, loc=((x0 + x1) / 2, (y0 + y1) / 2, z - 0.05))
    o["ak_hard"] = False
    return o


def root(points, r0, r1, color="sky_root", segs=8, smooth_n=3, seed=0, flat=0.85):
    n = len(points)
    rads = [r0 + (r1 - r0) * (i / (n - 1)) ** 0.8 for i in range(n)]
    o = tube(points, rads, color=color, segs=segs, smooth=smooth_n, flat=flat)
    K.add_noise(o, min(r0 * 0.12, 0.4), scale=0.4, seed=seed)
    return nob(o)


def leaf_clump(loc, r, seed=0, color="sky_leaf", subdiv=2):
    rnd = random.Random(seed)
    o = ico(r, loc=loc, color=color, subdiv=subdiv, scale=(1.0, rnd.uniform(0.8, 1.1), rnd.uniform(0.55, 0.8)))
    K.add_noise(o, r * 0.22, scale=1.6 / r, seed=seed)
    return o


# ---- polygon utilities for damaged slabs ----
def rect_ring(W, Dp, step=2.0):
    """Dense CCW ring of points along a rectangle (so a bite can deform it)."""
    pts = []
    corners = [(-W / 2, -Dp / 2), (W / 2, -Dp / 2), (W / 2, Dp / 2), (-W / 2, Dp / 2)]
    for i in range(4):
        a, b = corners[i], corners[(i + 1) % 4]
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        n = max(1, int(L / step))
        for k in range(n):
            t = k / n
            pts.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return pts


class Bite:
    """Ellipsoid of missing structure (a blown-out corner / hole). inside(x,y,z) with ragged noise."""

    def __init__(self, c, r, seed=0, rag=0.25):
        self.c, self.r, self.seed, self.rag = Vector(c), Vector(r), seed, rag

    def val(self, x, y, z):
        d = Vector(((x - self.c.x) / self.r.x, (y - self.c.y) / self.r.y, (z - self.c.z) / self.r.z))
        nz = mnoise.noise(Vector((x, y, z)) * 0.25 + Vector((self.seed * 3.1, 1.7, 0.3)))
        return d.length - 1.0 + self.rag * nz

    def inside(self, x, y, z):
        return self.val(x, y, z) < 0


class Shear:
    """Sloped jagged shear plane: everything above zf(x, y) is gone."""

    def __init__(self, z0, gx=0.0, gy=0.0, amp=1.2, seed=0):
        self.z0, self.gx, self.gy, self.amp, self.seed = z0, gx, gy, amp, seed

    def zf(self, x, y):
        return self.z0 + self.gx * x + self.gy * y + self.amp * mnoise.noise(Vector((x * 0.21, y * 0.21, self.seed * 1.3)))

    def inside(self, x, y, z):
        return z > self.zf(x, y)


class Damage:
    def __init__(self, items=()):
        self.items = list(items)

    def gone(self, x, y, z):
        return any(it.inside(x, y, z) for it in self.items)

    def top(self, x, y, z0, z1, step=0.5):
        """Highest z in [z0, z1] reached from z0 upward before hitting damage (None if z0 is gone)."""
        if self.gone(x, y, z0):
            return None
        z = z0
        while z < z1:
            if self.gone(x, y, min(z + step, z1)):
                return z
            z += step
        return z1


def bitten_outline(pts, dmg, z, cx=0.0, cy_=0.0, seed=0):
    """Push outline points that fall inside the damage toward (cx, cy) until outside; returns new pts and
    the list of points that were moved (broken edge)."""
    rnd = random.Random(seed)
    out, moved = [], []
    for (x, y) in pts:
        if not dmg.gone(x, y, z):
            out.append((x, y))
            continue
        t = 1.0
        while t > 0.05 and dmg.gone(cx + (x - cx) * t, cy_ + (y - cy_) * t, z):
            t -= 0.04
        if t <= 0.05:
            continue
        t = max(0.05, t - rnd.uniform(0.0, 0.06))
        q = (cx + (x - cx) * t, cy_ + (y - cy_) * t)
        out.append(q)
        moved.append(q)
    return out, moved


def clip_halfplane(pts, fn):
    """Sutherland-Hodgman: keep the part of polygon pts where fn(x, y) >= 0 (fn linear)."""
    out = []
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        fa, fb = fn(*a), fn(*b)
        if fa >= 0:
            out.append(a)
        if (fa >= 0) != (fb >= 0):
            t = fa / (fa - fb)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def jag_poly(pts, amt, seed=0, step=1.5, only=None):
    """Subdivide edges and jitter the new points perpendicular to the edge (broken slab edges).
    only(a, b) -> bool limits jagging to some edges."""
    rnd = random.Random(seed)
    out = []
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        out.append(a)
        if only and not only(a, b):
            continue
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        k = int(L / step)
        if k < 1:
            continue
        nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L
        for j in range(1, k + 1):
            t = j / (k + 1)
            o = rnd.uniform(-amt, amt)
            out.append((a[0] + (b[0] - a[0]) * t + nx * o, a[1] + (b[1] - a[1]) * t + ny * o))
    return out


# =====================================================================================================
# facade side frames (modular segments)
# =====================================================================================================
def sides(W, Dp):
    """The four facades of a W x Dp footprint. Local frame per side: x along the facade (-L/2..L/2),
    y = 0 on the facade plane with the exterior toward -y, z up."""
    return [dict(k="S", rot=0, loc=(0, -Dp / 2, 0), L=W), dict(k="E", rot=90, loc=(W / 2, 0, 0), L=Dp),
            dict(k="N", rot=180, loc=(0, Dp / 2, 0), L=W), dict(k="W", rot=270, loc=(-W / 2, 0, 0), L=Dp)]


def to_world(sd, x, y, z):
    a = math.radians(sd["rot"])
    return (sd["loc"][0] + x * math.cos(a) - y * math.sin(a), sd["loc"][1] + x * math.sin(a) + y * math.cos(a), z)


def place(sd, parts):
    return xf(parts, rot=(0, 0, sd["rot"]), loc=sd["loc"])


def pane(p, sd, x, z, w, h, state, color="sky_glass", y=0.0, seed=0, t=0.06):
    """A glass pane in side-local coords (centre x,z) in one of the states ok/crack/gone/shard."""
    out = []
    if state in ("ok", "crack"):
        out.append(bx((w, t, h), loc=(x, y, z), color=color, b=0))
        if state == "crack":
            out += xf(crack_web((random.Random(seed).uniform(-w * 0.25, w * 0.25), random.Random(seed + 1).uniform(-h * 0.25, h * 0.2)),
                                w, h, rays=7, rings=2, seed=seed, thick=0.03), loc=(x, y - 0.02, z))
    elif state == "shard":
        out += xf(shards(-w / 2, w / 2, -h / 2, h / 2, 0.0, color=color, n=3, seed=seed), loc=(x, y, z))
    p += place(sd, out)


def pane_states(n, level, rnd):
    """level 0 intact .. 1 wrecked."""
    out = []
    for _ in range(n):
        r = rnd.random()
        if level < 0.3:
            out.append("ok" if r < 0.82 else ("crack" if r < 0.9 else ("gone" if r < 0.97 else "shard")))
        else:
            out.append("ok" if r < 0.2 else ("crack" if r < 0.3 else ("gone" if r < 0.8 else "shard")))
    return out


def floor_plate(p, W, Dp, z, dmg=None, color="sky_slab", thick=1.0, seed=0, rebar_n=10, edge=None, cx=0.0, cy_=0.0):
    """Floor slab (top at z+thick). With damage the outline is bitten and rebar sticks out of the break."""
    rnd = random.Random(seed)
    ring = rect_ring(W, Dp, 1.6) if dmg else plan_rect(W, Dp)
    moved = []
    if dmg:
        ring, moved = bitten_outline(ring, dmg, z + thick / 2, cx, cy_, seed)
    if len(ring) < 3:
        return []
    o = slab(ring, thickness=thick, loc=(0, 0, z + thick / 2), color=color, name="floor")
    p.append(o)
    out = [o]
    if moved:
        for i, q in enumerate(rnd.sample(moved, min(rebar_n, len(moved)))):
            d = Vector((q[0] - cx, q[1] - cy_, 0)).normalized()
            p.append(EA.rebar((q[0], q[1], z + thick * rnd.uniform(0.3, 0.7)), (d.x, d.y, rnd.uniform(-0.6, 0.1)),
                              rnd.uniform(0.7, 2.0), seed=seed * 11 + i, r=0.06, color="sky_rebar", kink=0.25))
    return out


def ex(p, name, notes, roblox="Anchored static environment module.", origin="bottom", view=None, tex=None):
    p = [o for o in p if o is not None]
    cleanup_scene(p)
    report(p, name)
    return K.export_asset(p, name, CAT, origin=origin, notes=notes, roblox=roblox, view=view, tex=tex)


# =====================================================================================================
# manifest hygiene: remove stale rows for builders about to run (prevents duplicates on re-runs)
# =====================================================================================================
def prune_manifest(builders):
    path = os.path.join(K.OUT_ROOT, "_Source", "manifest_parts", CAT.replace("/", "__") + ".jsonl")
    if not os.path.exists(path):
        return
    only = os.environ.get("AK_ONLY")
    names = set(n for n, _ in builders)
    if only:
        names &= set(x.strip() for x in only.split(","))
    keep, seen = [], {}
    with open(path) as f:
        rows = [ln for ln in f.read().splitlines() if ln.strip()]
    for ln in rows:
        try:
            nm = json.loads(ln)["name"]
        except Exception:
            continue
        if nm in names:
            continue
        seen[nm] = ln          # keep only the last row per name
    with open(path, "w") as f:
        for ln in seen.values():
            f.write(ln + "\n")


# =====================================================================================================
# damage-aware members for the modular segments
# =====================================================================================================
def ob_center(o):
    vs = o.data.vertices
    c = Vector((0, 0, 0))
    for v in vs:
        c += v.co
    return c / max(1, len(vs))


def gone_at(sd, dmg, x, y, z):
    if dmg is None:
        return False
    if sd is None:
        return dmg.gone(x, y, z)
    return dmg.gone(*to_world(sd, x, y, z))


def hrun(out, sd, dmg, x0, x1, z, sy, sz, y, color, step=4.0, b=0.0, bent=0.35, seed=0):
    """Horizontal member along a side (local coords) from x0 to x1 at height z, split around damage.
    Ends next to damage get a short bent stub."""
    rnd = random.Random(seed + int(z * 7) + int(x0 * 3))
    n = max(1, int(round((x1 - x0) / step)))
    q = (x1 - x0) / n
    alive = [not gone_at(sd, dmg, x0 + (i + 0.5) * q, y, z) for i in range(n)]
    i = 0
    while i < n:
        if not alive[i]:
            i += 1
            continue
        j = i
        while j + 1 < n and alive[j + 1]:
            j += 1
        a, c = x0 + i * q, x0 + (j + 1) * q
        out.append(bx((c - a, sy, sz), loc=((a + c) / 2, y, z), color=color, b=b))
        for end, sgn in ((a, -1), (c, 1)):
            if (sgn < 0 and i > 0) or (sgn > 0 and j < n - 1):
                if rnd.random() < bent:
                    Ls = rnd.uniform(0.8, 2.0)
                    s = bx((Ls, sy * 0.9, sz * 0.9), loc=(Ls / 2, 0, 0), color=color, b=0)
                    K.move(s, rot=(rnd.uniform(-25, 25), rnd.uniform(-40, 40), 0 if sgn > 0 else 180))
                    K.move(s, loc=(end, y, z))
                    out.append(s)
        i = j + 1


def vmember(out, sd, dmg, x, y, z0, z1, sx, sy, color, b=0.0, seed=0, bent=0.5, rebar_n=0):
    """Vertical member (local side coords, or world coords if sd is None) cut where damage begins."""
    rnd = random.Random(seed)
    if dmg is None:
        out.append(bx((sx, sy, z1 - z0), loc=(x, y, (z0 + z1) / 2), color=color, b=b))
        return z1
    W = (lambda xx, yy, zz: to_world(sd, xx, yy, zz)) if sd else (lambda xx, yy, zz: (xx, yy, zz))
    wx, wy, _ = W(x, y, 0)
    zt = dmg.top(wx, wy, z0, z1)
    if zt is None or zt - z0 < 0.3:
        return None
    out.append(bx((sx, sy, zt - z0), loc=(x, y, (z0 + zt) / 2), color=color, b=b))
    if zt < z1 - 0.2:
        if rnd.random() < bent:
            Ls = rnd.uniform(1.0, 2.6)
            s = bx((sx * 0.9, sy * 0.9, Ls), loc=(0, 0, Ls / 2), color=color, b=0)
            K.move(s, rot=(rnd.uniform(-45, 25), rnd.uniform(-30, 30), 0))
            K.move(s, loc=(x, y, zt))
            out.append(s)
        for i in range(rebar_n):
            out.append(EA.rebar((x + rnd.uniform(-sx, sx) * 0.35, y + rnd.uniform(-sy, sy) * 0.35, zt),
                                (rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), 1), rnd.uniform(0.8, 2.0),
                                seed=seed * 5 + i, r=0.06, color="sky_rebar", kink=0.3))
    return zt


def pane_local(out, x, z, w, h, state, color="sky_glass", y=0.0, seed=0, t=0.06):
    """Glass pane in side-local coords (centre x, z): ok / crack / gone / shard."""
    if state in ("ok", "crack"):
        out.append(bx((w, t, h), loc=(x, y, z), color=color, b=0))
        if state == "crack":
            r = random.Random(seed)
            out += xf(crack_web((r.uniform(-w * 0.25, w * 0.25), r.uniform(-h * 0.25, h * 0.2)), w, h, rays=6, rings=2,
                                seed=seed, thick=0.028), loc=(x, y - 0.035, z))
    elif state == "shard":
        out += xf(shards(-w / 2, w / 2, -h / 2, h / 2, 0.0, color=color, n=3, seed=seed), loc=(x, y, z))


def frame4(out, x, z, w, h, bar, depth, y, color):
    """Four-bar rectangular frame (local XZ plane, centred)."""
    out += [bx((w, depth, bar), loc=(x, y, z + h / 2 - bar / 2), color=color, b=0),
            bx((w, depth, bar), loc=(x, y, z - h / 2 + bar / 2), color=color, b=0),
            bx((bar, depth, h - 2 * bar), loc=(x - w / 2 + bar / 2, y, z), color=color, b=0),
            bx((bar, depth, h - 2 * bar), loc=(x + w / 2 - bar / 2, y, z), color=color, b=0)]


def column(p, dmg, x, y, z0, h, s=1.6, color="sky_concrete", seed=0, rebar_n=4):
    vmember(p, None, dmg, x, y, z0, z0 + h, s, s, color, b=0.06, seed=seed, bent=0.0, rebar_n=rebar_n)


def core_walls(p, dmg, cx, cy_, w, d, z0, h, color="sky_concrete_old", door=(0, -1), t=0.8, seed=0, door_w=3.6):
    """Stair/lift core: four walls with a doorway on the `door` side (0,-1 = -Y)."""
    walls = [((cx, cy_ - d / 2 + t / 2), (w, t), (0, -1)), ((cx, cy_ + d / 2 - t / 2), (w, t), (0, 1)),
             ((cx - w / 2 + t / 2, cy_), (t, d - 2 * t), (-1, 0)), ((cx + w / 2 - t / 2, cy_), (t, d - 2 * t), (1, 0))]
    for (wx, wy), (sx, sy), nrm in walls:
        if nrm == tuple(door):
            # split around a door opening
            if sx > sy:
                seg = (sx - door_w) / 2
                for k in (-1, 1):
                    xx = wx + k * (door_w / 2 + seg / 2)
                    vmember(p, None, dmg, xx, wy, z0, z0 + h, seg, sy, color, b=0.04, seed=seed + k)
                if not (dmg and dmg.gone(wx, wy, z0 + h - 1)):
                    p.append(bx((door_w, sy, 3.0), loc=(wx, wy, z0 + h - 1.5), color=color, b=0.03))
            else:
                seg = (sy - door_w) / 2
                for k in (-1, 1):
                    yy = wy + k * (door_w / 2 + seg / 2)
                    vmember(p, None, dmg, wx, yy, z0, z0 + h, sx, seg, color, b=0.04, seed=seed + k)
                if not (dmg and dmg.gone(wx, wy, z0 + h - 1)):
                    p.append(bx((sx, door_w, 3.0), loc=(wx, wy, z0 + h - 1.5), color=color, b=0.03))
            continue
        vmember(p, None, dmg, wx, wy, z0, z0 + h, sx, sy, color, b=0.04, seed=seed + 3, rebar_n=2)


def office_props(p, z, seed=0, n_desk=2, area=10.0, dmg=None):
    """A few overturned desks and chairs + paper and ash on a floor at height z."""
    rnd = random.Random(seed)
    for i in range(n_desk):
        x, y = rnd.uniform(-area, area), rnd.uniform(-area, area)
        if dmg and dmg.gone(x, y, z + 1):
            continue
        p += EB.office_desk((x, y, z), rot=rnd.uniform(0, 360), tipped=rnd.random() < 0.5, seed=seed + i)
        if rnd.random() < 0.7:
            p += EB.office_chair((x + rnd.uniform(-3, 3), y + rnd.uniform(-3, 3), z), rot=rnd.uniform(0, 360),
                                 fallen=rnd.random() < 0.5)
    for o in EB.paper_scatter(-area, area, -area, area, z, seed=seed, n=6):
        c = ob_center(o)
        if dmg and dmg.gone(c.x, c.y, z + 1):
            K.delete(o)
        else:
            p.append(o)
    x, y = rnd.uniform(-area, area), rnd.uniform(-area, area)
    if not (dmg and dmg.gone(x, y, z + 1)):
        p.append(EA.ash_drift((x, y, z), (rnd.uniform(4, 7), rnd.uniform(3, 5), 0.3), seed=seed + 5, color="sky_ash"))


def hanging_cables(p, x0, x1, y0, y1, z, n, seed=0, color="plastic_black"):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        L = rnd.uniform(2.5, 6)
        p.append(nob(tube([(x, y, z), (x + 0.3, y + 0.2, z - L * 0.5), (x + rnd.uniform(-0.5, 0.5), y + 0.4, z - L)],
                          radius=0.05, color=color, segs=4, smooth=2)))


def moss_on(p, pts, seed=0, size=(2.5, 1.0, 0.18), color="sky_moss"):
    rnd = random.Random(seed)
    for i, q in enumerate(pts):
        p.append(moss_pad(q, (size[0] * rnd.uniform(0.6, 1.3), size[1] * rnd.uniform(0.7, 1.2), size[2]), seed=seed + i,
                          rot=(0, 0, rnd.uniform(0, 180)), color=color))


def ac_unit(out, x, y, z, rot=0.0, color="sky_ac", fan=True):
    """Window/split AC condenser (1.8 x 0.9 x 1.3) with a round fan grille facing -y and a wall bracket."""
    o = [bx((1.8, 0.9, 1.3), loc=(0, 0, 0), color=color, b=0.04)]
    if fan:
        o.append(nob(cyl(0.5, 0.06, loc=(-0.25, -0.47, 0.0), rot=(90, 0, 0), color="plastic_black", segs=12)))
        for k in range(3):
            o.append(bx((1.0, 0.05, 0.04), loc=(-0.25, -0.5, -0.3 + k * 0.3), color="sky_rail", b=0))
    o.append(bx((0.08, 1.0, 0.08), loc=(-0.6, 0.1, -0.7), color="sky_rail", b=0))
    o.append(bx((0.08, 1.0, 0.08), loc=(0.6, 0.1, -0.7), color="sky_rail", b=0))
    out += xf(o, rot=(0, 0, rot), loc=(x, y, z))


def ring_sector(r0, r1, z0, z1, a0, a1, color, segs=2, name="ring"):
    """Solid annular sector between radii r0..r1, heights z0..z1 and angles a0..a1 (degrees)."""
    full = (a1 - a0) >= 359.99
    n = segs if full else segs + 1
    verts, faces = [], []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / segs)
        c, s = math.cos(a), math.sin(a)
        verts += [(c * r0, s * r0, z0), (c * r1, s * r1, z0), (c * r1, s * r1, z1), (c * r0, s * r0, z1)]
    for i in range(n if full else n - 1):
        j = (i + 1) % n
        A, B = i * 4, j * 4
        for k in range(4):
            k2 = (k + 1) % 4
            faces.append((A + k, B + k, B + k2, A + k2))
    if not full:
        faces.append((0, 1, 2, 3)[::-1])
        L = (n - 1) * 4
        faces.append((L, L + 1, L + 2, L + 3))
    return nob(mesh(verts, faces, color, name=name))
