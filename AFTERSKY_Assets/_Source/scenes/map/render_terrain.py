"""
AFTERSKY world map: Blender 4.0 render of the whole world (orthographic, slightly oblique, north up).

    python3 _Source/scenes/map/gen_terrain.py          # bake height + maps first (once)
    xvfb-run -a blender -b --factory-startup --python _Source/scenes/map/render_terrain.py -- [preview|final]

Reads the bake from the scratchpad build dir, writes
  final   -> Location_Designs/00_World_Map/00_World_Map_Terrain.png (3840x2160)
  preview -> <build>/preview.png (1280x720)
Engine: Cycles CPU (glossy glass, emissive crater light and soft moon shadows need a path tracer).
"""
import sys, os, math, time, random
import numpy as np
import bpy, bmesh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
import world_data as W
from scenes import scene_kit as S

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
MODE = argv[0] if argv else "preview"
BUILD = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/mapbuild"
OUT_FINAL = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Location_Designs/00_World_Map/00_World_Map_Terrain.png"
t0 = time.time()
rng = np.random.RandomState(7)


def log(*a):
    print("[MAP %6.1fs]" % (time.time() - t0), *a, flush=True)


# ---------------------------------------------------------------------------------------------
# data
# ---------------------------------------------------------------------------------------------
X0, X1, Y0, Y1 = W.DOMAIN
H = np.load(os.path.join(BUILD, "height.npy"))
NY, NX = H.shape
ST = (X1 - X0) / NX
MK = np.load(os.path.join(BUILD, "masks.npz"))
MST = float(MK["step"])


def hz(x, y):
    """Bilinear terrain height at world x, y (arrays ok)."""
    fx = np.clip((np.asarray(x, np.float64) - X0) / ST - 0.5, 0, NX - 1.001)
    fy = np.clip((np.asarray(y, np.float64) - Y0) / ST - 0.5, 0, NY - 1.001)
    ix, iy = fx.astype(int), fy.astype(int)
    tx, ty = fx - ix, fy - iy
    return (H[iy, ix] * (1 - tx) * (1 - ty) + H[iy, ix + 1] * tx * (1 - ty) +
            H[iy + 1, ix] * (1 - tx) * ty + H[iy + 1, ix + 1] * tx * ty)


def mask(name, x, y):
    m = MK[name]
    ix = np.clip(((np.asarray(x) - X0) / MST).astype(int), 0, m.shape[1] - 1)
    iy = np.clip(((np.asarray(y) - Y0) / MST).astype(int), 0, m.shape[0] - 1)
    return m[iy, ix].astype(np.float32)


S.new_scene()
S._HEIGHT[0] = lambda x, y: float(hz(x, y))
scene = bpy.context.scene
lin = S.hex_rgb


# ---------------------------------------------------------------------------------------------
# mesh helpers (numpy -> one merged mesh per kind of blockout)
# ---------------------------------------------------------------------------------------------
def mk_mesh(name, V, F, fcol=None, mat=None, smooth=False, uv=None):
    me = bpy.data.meshes.new(name)
    V = np.ascontiguousarray(V, np.float32)
    F = np.ascontiguousarray(F, np.int32)
    nf, k = F.shape
    me.vertices.add(len(V))
    me.vertices.foreach_set("co", V.ravel())
    me.loops.add(nf * k)
    me.loops.foreach_set("vertex_index", F.ravel())
    me.polygons.add(nf)
    me.polygons.foreach_set("loop_start", np.arange(0, nf * k, k, dtype=np.int32))
    me.update(calc_edges=True)
    me.polygons.foreach_set("use_smooth", np.full(nf, smooth, bool))
    if fcol is not None:
        ca = me.color_attributes.new("Col", 'FLOAT_COLOR', 'CORNER')
        c = np.repeat(np.concatenate([fcol, np.ones((nf, 1))], 1), k, axis=0).astype(np.float32)
        ca.data.foreach_set("color", c.ravel())
    if uv is not None:
        ul = me.uv_layers.new(name="UVMap")
        ul.data.foreach_set("uv", np.ascontiguousarray(uv[F.ravel()], np.float32).ravel())
    if mat:
        me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    scene.collection.objects.link(ob)
    return ob


def rotmats(rz, rx=None, ry=None):
    n = len(rz)
    rx = np.zeros(n) if rx is None else rx
    ry = np.zeros(n) if ry is None else ry
    cz, sz, cx, sx, cy, sy = np.cos(rz), np.sin(rz), np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry)
    Rz = np.zeros((n, 3, 3)); Rz[:, 0, 0] = cz; Rz[:, 0, 1] = -sz; Rz[:, 1, 0] = sz; Rz[:, 1, 1] = cz; Rz[:, 2, 2] = 1
    Rx = np.zeros((n, 3, 3)); Rx[:, 0, 0] = 1; Rx[:, 1, 1] = cx; Rx[:, 1, 2] = -sx; Rx[:, 2, 1] = sx; Rx[:, 2, 2] = cx
    Ry = np.zeros((n, 3, 3)); Ry[:, 0, 0] = cy; Ry[:, 0, 2] = sy; Ry[:, 1, 1] = 1; Ry[:, 2, 0] = -sy; Ry[:, 2, 2] = cy
    return Rz @ Rx @ Ry


def instances(tV, tF, pos, size, R, cols):
    """tV (v,3) template, tF (f,k); pos (n,3), size (n,3), R (n,3,3), cols (n,3) -> V, F, face colours."""
    n = len(pos)
    V = np.einsum("nij,nvj->nvi", R, tV[None] * size[:, None, :]) + pos[:, None, :]
    F = tF[None] + (np.arange(n) * len(tV))[:, None, None]
    return V.reshape(-1, 3), F.reshape(-1, tF.shape[1]), np.repeat(cols, len(tF), axis=0)


BOX_V = np.array([[-.5, -.5, 0], [.5, -.5, 0], [.5, .5, 0], [-.5, .5, 0],
                  [-.5, -.5, 1], [.5, -.5, 1], [.5, .5, 1], [-.5, .5, 1]], float)
BOX_F = np.array([[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def ico_template(sub=1):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
    V = np.array([v.co[:] for v in bm.verts])
    F = np.array([[v.index for v in f.verts] for f in bm.faces])
    bm.free()
    return V, F


ICO_V, ICO_F = ico_template(1)
ICO2_V, ICO2_F = ico_template(2)


def cone_template(sides=7):
    V, F = [], []
    for tier, (z0, r0, z1) in enumerate([(0.0, 1.0, 0.62), (0.38, 0.72, 1.0)]):
        base = len(V)
        for i in range(sides):
            a = 2 * math.pi * (i + 0.5 * tier) / sides
            V.append((r0 * math.cos(a), r0 * math.sin(a), z0))
        V.append((0, 0, z1))
        for i in range(sides):
            F.append((base + i, base + (i + 1) % sides, base + sides))
    return np.array(V, float), np.array(F)


CONE_V, CONE_F = cone_template()
PYR_V = np.array([[-.5, -.5, 0], [.5, -.5, 0], [.5, .5, 0], [-.5, .5, 0], [0, 0, 1]], float)
PYR_F = np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]])


def cols_from(hexes, n, jitter=0.08, weights=None):
    base = np.array([lin(h) for h in hexes])
    idx = rng.choice(len(hexes), n, p=weights)
    return np.clip(base[idx] * (1 + rng.uniform(-jitter, jitter, (n, 1))), 0, 1)


# ---------------------------------------------------------------------------------------------
# materials
# ---------------------------------------------------------------------------------------------
def img(name, noncolor=True, alpha_packed=False):
    im = bpy.data.images.load(os.path.join(BUILD, name), check_existing=True)
    if noncolor:
        im.colorspace_settings.name = 'Non-Color'
    if alpha_packed:
        im.alpha_mode = 'CHANNEL_PACKED'
    return im


class NT:
    def __init__(self, mat):
        mat.use_nodes = True
        self.m, self.N, self.L = mat, mat.node_tree.nodes, mat.node_tree.links
        self.b = self.N.get("Principled BSDF")

    def node(self, t, **kw):
        n = self.N.new(t)
        for k, v in kw.items():
            setattr(n, k, v)
        return n

    def tex(self, im, interp='Linear'):
        t = self.node("ShaderNodeTexImage", image=im, interpolation=interp, extension='EXTEND')
        return t

    def math(self, op, a, b=None, clamp=False):
        n = self.node("ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, v in enumerate([a, b]):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                self.L.new(v, n.inputs[i])
        return n.outputs[0]

    def vmath(self, op, a, b=None, scale=None):
        n = self.node("ShaderNodeVectorMath", operation=op)
        for i, v in enumerate([a, b]):
            if v is None:
                continue
            if isinstance(v, (tuple, list)):
                n.inputs[i].default_value = v
            else:
                self.L.new(v, n.inputs[i])
        if scale is not None:
            n.inputs[3].default_value = scale
        return n.outputs[1] if op in ("DOT_PRODUCT", "LENGTH", "DISTANCE") else n.outputs[0]

    def link(self, a, b):
        self.L.new(a, b)


def terrain_material():
    m = bpy.data.materials.new("MAP_Terrain")
    g = NT(m)
    b = g.b
    t_alb, t_rough = g.tex(img("albedo.png", False)), g.tex(img("rough.png"))
    t_mask, t_emit = g.tex(img("mask.png")), g.tex(img("emit.png", False))
    t_nrm = g.tex(img("normal.png"), 'Linear')
    g.link(t_alb.outputs[0], b.inputs["Base Color"])
    sep = g.node("ShaderNodeSeparateColor")
    g.link(t_mask.outputs[0], sep.inputs[0])
    glass, snow = sep.outputs[0], sep.outputs[1]
    # object-space normal from the 6-stud heightfield
    nm = g.node("ShaderNodeNormalMap", space='OBJECT')
    g.link(t_nrm.outputs[0], nm.inputs["Color"])
    # glass: faceted fused plates -> each voronoi cell tilts its normal a little (glints)
    tc = g.node("ShaderNodeTexCoord")
    vor = g.node("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 0.022
    g.link(tc.outputs["Object"], vor.inputs["Vector"])
    jit = g.vmath('SUBTRACT', vor.outputs["Color"], (0.5, 0.5, 0.5))
    jit = g.vmath('SCALE', jit, None, 0.0)
    gs = g.math('MULTIPLY', glass, 0.9)
    sc = g.node("ShaderNodeVectorMath", operation='SCALE')
    g.link(g.vmath('SUBTRACT', vor.outputs["Color"], (0.5, 0.5, 0.5)), sc.inputs[0])
    g.link(gs, sc.inputs["Scale"])
    nrm = g.vmath('NORMALIZE', g.vmath('ADD', nm.outputs[0], sc.outputs[0]))
    # fine bump everywhere (ash ripples / rock grain)
    nz = g.node("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.09
    nz.inputs["Detail"].default_value = 6
    g.link(tc.outputs["Object"], nz.inputs["Vector"])
    bp = g.node("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.12
    bp.inputs["Distance"].default_value = 1.0
    g.link(nz.outputs["Fac"], bp.inputs["Height"])
    g.link(nrm, bp.inputs["Normal"])
    g.link(bp.outputs[0], b.inputs["Normal"])
    g.link(t_rough.outputs[0], b.inputs["Roughness"])
    g.link(glass, b.inputs["Coat Weight"])
    b.inputs["Coat Roughness"].default_value = 0.04
    g.link(g.math('ADD', g.math('MULTIPLY', glass, 0.5), 0.5), b.inputs["Specular IOR Level"])
    g.link(t_emit.outputs[0], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = EMIT_STRENGTH
    m.cycles.emission_sampling = 'NONE'     # crater glow is lit by lamps; don't make 2.7M tris lights
    return m


def water_material():
    m = bpy.data.materials.new("MAP_Water")
    g = NT(m)
    b = g.b
    t = g.tex(img("water.png", False, True))
    g.link(t.outputs["Color"], b.inputs["Base Color"])
    g.link(g.math('ADD', g.math('MULTIPLY', t.outputs["Alpha"], 0.8), 0.07), b.inputs["Roughness"])
    b.inputs["IOR"].default_value = 1.33
    b.inputs["Specular IOR Level"].default_value = 0.6
    tc = g.node("ShaderNodeTexCoord")
    nz = g.node("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.03
    nz.inputs["Detail"].default_value = 8
    g.link(tc.outputs["Object"], nz.inputs["Vector"])
    bp = g.node("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.08
    g.link(nz.outputs["Fac"], bp.inputs["Height"])
    g.link(bp.outputs[0], b.inputs["Normal"])
    return m


def attr_material(name, rough=0.85, bump=0.0, bump_scale=0.08, coat=0.0, spec=0.5, emit=None, emit_strength=0.0):
    m = bpy.data.materials.new(name)
    g = NT(m)
    b = g.b
    at = g.node("ShaderNodeAttribute", attribute_name="Col")
    g.link(at.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Specular IOR Level"].default_value = spec
    if bump:
        tc = g.node("ShaderNodeTexCoord")
        nz = g.node("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = bump_scale
        nz.inputs["Detail"].default_value = 5
        g.link(tc.outputs["Object"], nz.inputs["Vector"])
        bp = g.node("ShaderNodeBump")
        bp.inputs["Strength"].default_value = bump
        g.link(nz.outputs["Fac"], bp.inputs["Height"])
        g.link(bp.outputs[0], b.inputs["Normal"])
    if emit:
        b.inputs["Emission Color"].default_value = (*lin(emit), 1)
        b.inputs["Emission Strength"].default_value = emit_strength
    return m


def emit_material(hexcol, strength, name="MAP_Glow"):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N = m.node_tree.nodes
    for n in list(N):
        N.remove(n)
    e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*lin(hexcol), 1)
    e.inputs["Strength"].default_value = strength
    o = N.new("ShaderNodeOutputMaterial")
    m.node_tree.links.new(e.outputs[0], o.inputs[0])
    return m


EMIT_STRENGTH = 7.0
WOUND_POWER = 7.0e8
KINDLE_POWER = 9.0e6
EXPOSURE = 1.1

# ---------------------------------------------------------------------------------------------
# terrain + water
# ---------------------------------------------------------------------------------------------
k = W.MESH_STEP
Hs = H[::k, ::k]
ny, nx = Hs.shape
xs = X0 + (np.arange(NX)[::k] + 0.5) * ST
ys = Y0 + (np.arange(NY)[::k] + 0.5) * ST
GX, GY = np.meshgrid(xs, ys)
V = np.stack([GX, GY, Hs], -1).reshape(-1, 3)
UV = np.stack([(GX - X0) / (X1 - X0), (GY - Y0) / (Y1 - Y0)], -1).reshape(-1, 2)
i = np.arange(ny - 1)[:, None] * nx + np.arange(nx - 1)[None, :]
F = np.stack([i, i + 1, i + nx + 1, i + nx], -1).reshape(-1, 4)
terr = mk_mesh("Terrain", V, F, mat=terrain_material(), smooth=True, uv=UV)
del V, F, UV, GX, GY
log("terrain mesh", nx, ny)

WV = np.array([[X0, Y0, 0], [X1, Y0, 0], [X1, Y1, 0], [X0, Y1, 0]], float)
mk_mesh("AshSea", WV, np.array([[0, 1, 2, 3]]), mat=water_material(),
        uv=np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float))

# ---------------------------------------------------------------------------------------------
# GRAVEYARD OF TRUCKS: thousands of rusted trucks, buses and trains + lines of fallen dominoes
# ---------------------------------------------------------------------------------------------
TRUCK_COLS = ["6b3d26", "7a4a3e", "4f6563", "b5ab98", "9a8a5a", "5a5a5a", "7d5a3c", "8c7f6a", "3f4a4d", "a0522d"]
TRUCK_W = [0.2, 0.12, 0.08, 0.1, 0.08, 0.1, 0.12, 0.08, 0.06, 0.06]
pts = []
while len(pts) < 2600:
    x, y = rng.uniform(-1100, 1100, 4000), rng.uniform(-3400, -500, 4000)
    keep = mask("graveyard", x, y) > rng.uniform(0.25, 1.0, 4000)
    pts += list(zip(x[keep], y[keep]))
pts = np.array(pts[:2600])
n = len(pts)
kind = rng.choice(4, n, p=[0.42, 0.33, 0.13, 0.12])          # trailer, cab, bus, boxcar
sizes = np.array([[10, 42, 14], [11, 24, 15], [9.5, 40, 12], [10.3, 42, 15.5]])[kind] * rng.uniform(0.92, 1.08, (n, 1))
rz = rng.uniform(0, 2 * np.pi, n)
on_side = rng.rand(n) < 0.18
rx = np.where(on_side, np.pi / 2 * rng.choice([-1, 1], n), rng.uniform(-0.08, 0.08, n))
z = hz(pts[:, 0], pts[:, 1]) - 1.0
stack = rng.rand(n) < 0.16
z = z + stack * 14
pos = np.stack([pts[:, 0], pts[:, 1], z], -1)
TV, TF, TC = instances(BOX_V, BOX_F, pos, sizes, rotmats(rz, rx, rng.uniform(-0.06, 0.06, n)), cols_from(TRUCK_COLS, n, 0.12, TRUCK_W))
# domino lines: trucks standing on end, each leaning on the next
dV, dF, dC = [], [], []
for line in range(80):
    while True:
        x0, y0 = rng.uniform(-700, 700), rng.uniform(-3200, -700)
        if mask("graveyard", x0, y0) > 0.5:
            break
    a = rng.uniform(0, 2 * np.pi)
    m_ = rng.randint(6, 15)
    tt = np.arange(m_)
    px = x0 + np.sin(a) * tt * 17
    py = y0 + np.cos(a) * tt * 17
    tilt = np.clip(np.linspace(1.25, 0.0, m_) + rng.uniform(-0.1, 0.1, m_), 0, 1.35)
    sz = np.tile([[11, 15, 40]], (m_, 1)) * rng.uniform(0.9, 1.1, (m_, 1))
    p = np.stack([px, py, hz(px, py) - 0.5], -1)
    v_, f_, c_ = instances(BOX_V, BOX_F, p, sz, rotmats(np.full(m_, -a), -tilt), cols_from(TRUCK_COLS, m_, 0.12, TRUCK_W))
    dF.append(f_ + sum(len(q) for q in dV))
    dV.append(v_)
    dC.append(c_)
TV = np.concatenate([TV] + dV)
TF = np.concatenate([TF] + [f + n * 8 for f in dF])
TC = np.concatenate([TC] + dC)
mk_mesh("Trucks", TV, TF, TC, attr_material("MAP_Trucks", 0.75, 0.3, 0.6))
log("trucks", n, "+ dominoes")

# ---------------------------------------------------------------------------------------------
# THE DROWNED COAST: suburb grid, half-sunk houses
# ---------------------------------------------------------------------------------------------
lx = np.arange(-8200, -4600, 90)
ly = np.arange(-3600, 1100, 90)
LX, LY = np.meshgrid(lx, ly)
LX = (LX[..., None] + np.array([37.5, 82.5, 37.5, 82.5])[None, None]).ravel()
LY = (LY[..., None] + np.array([57.5, 57.5, 102.5, 102.5])[None, None]).ravel()
g_ = hz(LX, LY)
blk = np.random.RandomState(3).rand(len(ly) + 2, len(lx) + 2)
bi = np.clip(((LY - ly[0]) // 90).astype(int), 0, len(ly)), np.clip(((LX - lx[0]) // 90).astype(int), 0, len(lx))
nb_ = np.random.RandomState(4).rand(len(LX))
keep = (mask("coastal", LX, LY) > 0.55) & (g_ > -8) & (g_ < 30) & (blk[bi] < 0.5) & (nb_ < 0.8)
LX, LY, g_ = LX[keep] + rng.uniform(-3, 3, keep.sum()), LY[keep] + rng.uniform(-3, 3, keep.sum()), g_[keep]
n = len(LX)
sink = g_ < 1.5
rz = rng.choice([0, np.pi / 2], n) + rng.uniform(-0.06, 0.06, n)
tx_ = np.where(sink, rng.uniform(-0.25, 0.25, n), 0)
ty_ = np.where(sink, rng.uniform(-0.25, 0.25, n), 0)
sz = np.stack([rng.uniform(18, 24, n), rng.uniform(15, 19, n), rng.uniform(11, 15, n)], -1)
R = rotmats(rz, tx_, ty_)
HOUSE_COLS = ["8a8478", "7d857f", "8c7b6e", "6e6a64", "9a9182", "77706a"]
hv, hf, hc = instances(BOX_V, BOX_F, np.stack([LX, LY, g_ - 2], -1), sz, R, cols_from(HOUSE_COLS, n, 0.08))
roof_pos = np.stack([LX, LY, g_ - 2], -1) + np.einsum("nij,j->ni", R, [0, 0, 1]) * sz[:, 2:3]
rv, rf, rc = instances(PYR_V, PYR_F, roof_pos, sz * [1.08, 1.08, 0.55], R, cols_from(["3b3836", "4a3a33", "33363a"], n, 0.1))
mk_mesh("CoastHouses", hv, hf, hc, attr_material("MAP_Houses", 0.85))
mk_mesh("CoastRoofs", rv, rf, rc, attr_material("MAP_Roofs", 0.7))
log("houses", n)

# lighthouse (dead, casts no light) and broadcast tower: real assets
D = "Environment/Drowned_Coast/Drowned_Coast_"
lhx, lhy = W.LANDMARKS["lighthouse"]["pos"]
gz = float(hz(lhx, lhy)) - 1
sc = 2.3
S.place(D + "Lighthouse_Tower_Base", (lhx, lhy, gz), scale=sc)
S.place(D + "Lighthouse_Tower_Upper", (lhx, lhy, gz + 32 * sc), scale=sc)
S.place(D + "Lighthouse_Lantern_Room", (lhx, lhy, gz + 60 * sc), scale=sc)
bcx, bcy = W.LANDMARKS["broadcast"]["pos"]
gz = float(hz(bcx, bcy)) - 1
sc = 1.45
S.place(D + "Broadcast_Tower_Base", (bcx, bcy, gz), scale=sc)
zz = gz + 32.25 * sc
for s_ in range(6):
    S.place(D + "Broadcast_Tower_Segment", (bcx, bcy, zz), (0, 0, 15 * s_), scale=sc)
    zz += 36.5 * sc
S.place(D + "Broadcast_Tower_Top", (bcx, bcy, zz), scale=sc)
log("coast landmarks")

# ---------------------------------------------------------------------------------------------
# OLD BABEL: tilted skyline towers standing in the drowned bay + flooded blocks
# ---------------------------------------------------------------------------------------------
SKY = "Environment/Skyscrapers/Sky_Skyline_"
kinds = ["Flooded", "Leaning", "Tired_Giants", "Snapped", "Glass", "Glass_Fused", "Deco", "Residential",
         "Skeleton", "Brutalist"]
bx, by = W.BAY["centre"]
rx_, ry_ = W.BAY["radii"]
placed = []
tries = 0
while len(placed) < 46 and tries < 5000:
    tries += 1
    a, r = rng.uniform(0, 2 * np.pi), np.sqrt(rng.uniform(0, 1)) * 1.05
    x, y = bx + np.cos(a) * r * rx_, by + np.sin(a) * r * ry_
    if any((x - p[0]) ** 2 + (y - p[1]) ** 2 < 230 ** 2 for p in placed):
        continue
    g = float(hz(x, y))
    if g > 25:
        continue
    placed.append((x, y))
    kd = kinds[rng.randint(len(kinds))]
    tilt = rng.uniform(3, 19) * (1 if rng.rand() < 0.8 else 0.3)
    td = rng.uniform(0, 2 * np.pi)
    S.place(SKY + kd, (x, y, min(g, 0) - 8), (tilt * math.cos(td), tilt * math.sin(td), rng.uniform(0, 360)),
            scale=rng.uniform(1.0, 1.45))
# filler blocks
pts = []
while len(pts) < 220:
    x, y = rng.uniform(bx - 2100, bx + 2100, 3000), rng.uniform(by - 1600, by + 1600, 3000)
    keep = (mask("babel", x, y) > rng.uniform(0.2, 1.0, 3000)) & (hz(x, y) < 40)
    pts += list(zip(x[keep], y[keep]))
pts = np.array(pts[:220])
n = len(pts)
g_ = hz(pts[:, 0], pts[:, 1])
inwater = g_ < 0
hgt = np.where(inwater, rng.uniform(30, 120, n), rng.uniform(18, 90, n))
sz = np.stack([rng.uniform(30, 70, n), rng.uniform(30, 70, n), hgt], -1)
tilt_a = np.where(rng.rand(n) < 0.6, rng.uniform(0, 0.28, n), 0)
td = rng.uniform(0, 2 * np.pi, n)
R = rotmats(rng.uniform(0, 2 * np.pi, n), tilt_a * np.cos(td), tilt_a * np.sin(td))
bv, bf, bc_ = instances(BOX_V, BOX_F, np.stack([pts[:, 0], pts[:, 1], np.minimum(g_, 0) - 6], -1), sz, R,
                        cols_from(["6a6a6c", "5a5b5f", "7a7670", "4a4b4f", "84807a"], n, 0.1))
mk_mesh("BabelBlocks", bv, bf, bc_, attr_material("MAP_Concrete", 0.8, 0.2, 0.15))
log("babel", len(placed), n)

# ---------------------------------------------------------------------------------------------
# THE ROOTWILD: giant canopy (two layers + trunks), canopy highway at +200, the World Tree
# ---------------------------------------------------------------------------------------------
WTX, WTY = W.LANDMARKS["world_tree"]["pos"]
hw_pts = [(2250, 470), (3300, 700), (3900, 930), (4600, 1050), (5300, 1500), (6300, 2150), (7200, 2600)]


def poly_d(x, y, P):
    best = np.full(np.shape(x), 1e9)
    for (ax, ay), (bx2, by2) in zip(P[:-1], P[1:]):
        dx, dy = bx2 - ax, by2 - ay
        t = np.clip(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy), 0, 1)
        best = np.minimum(best, np.hypot(x - ax - t * dx, y - ay - t * dy))
    return best


def crowns(spacing, rmin, rmax, zmin, zmax, density, seed):
    r2 = np.random.RandomState(seed)
    gx_ = np.arange(1800, 10400, spacing)
    gy_ = np.arange(-4600, 4600, spacing)
    CX, CY = np.meshgrid(gx_, gy_)
    CX = CX.ravel() + r2.uniform(-0.45, 0.45, CX.size) * spacing
    CY = CY.ravel() + r2.uniform(-0.45, 0.45, CY.size) * spacing
    f = mask("forest", CX, CY)
    keep = (f > r2.uniform(0.15, 1.0, CX.size) / density) & (np.hypot(CX - WTX, CY - WTY) > 520)
    keep &= poly_d(CX, CY, hw_pts) > 38
    CX, CY = CX[keep], CY[keep]
    m_ = len(CX)
    rr = r2.uniform(rmin, rmax, m_)
    zc = hz(CX, CY) + r2.uniform(zmin, zmax, m_)
    return CX, CY, rr, zc


cx_, cy_, rr, zc = crowns(78, 42, 82, 185, 290, 1.0, 11)
n1 = len(cx_)
CAN = ["3b4334", "464f3c", "353b2f", "4f5543", "414836", "565a45"]
cv, cf, ccol = instances(ICO_V, ICO_F, np.stack([cx_, cy_, zc], -1), np.stack([rr, rr, rr * 0.62], -1),
                         rotmats(rng.uniform(0, 6.3, n1)), cols_from(CAN, n1, 0.1))
ux, uy, ur, uz = crowns(64, 30, 55, 70, 150, 0.9, 12)
n2 = len(ux)
uv_, uf_, uc_ = instances(ICO_V, ICO_F, np.stack([ux, uy, uz], -1), np.stack([ur, ur, ur * 0.6], -1),
                          rotmats(rng.uniform(0, 6.3, n2)), cols_from(["2f362a", "394130", "2b3027"], n2, 0.1))
mk_mesh("Canopy", np.concatenate([cv, uv_]), np.concatenate([cf, uf_ + len(cv)]), np.concatenate([ccol, uc_]),
        attr_material("MAP_Canopy", 0.9, 0.5, 0.12), smooth=True)
gtr = hz(cx_, cy_)
trv, trf, trc = instances(BOX_V, BOX_F, np.stack([cx_, cy_, gtr - 2], -1),
                          np.stack([rr * 0.16, rr * 0.16, zc - gtr], -1), rotmats(rng.uniform(0, 6.3, n1)),
                          cols_from(["2e2a25", "38322b"], n1, 0.1))
mk_mesh("Trunks", trv, trf, trc, attr_material("MAP_Bark", 0.9))
log("canopy", n1, n2)

# canopy highway ribbon (+205) with broken gaps
segs = []
for (ax, ay), (bx2, by2) in zip(hw_pts[:-1], hw_pts[1:]):
    L_ = math.hypot(bx2 - ax, by2 - ay)
    m_ = max(2, int(L_ / 40))
    for j in range(m_):
        segs.append((ax + (bx2 - ax) * j / m_, ay + (by2 - ay) * j / m_))
segs.append(hw_pts[-1])
segs = np.array(segs)
dirs = np.gradient(segs, axis=0)
nrm = np.stack([-dirs[:, 1], dirs[:, 0]], -1)
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)
zr = hz(segs[:, 0], segs[:, 1]) + 205
L1 = np.concatenate([segs + nrm * 16, zr[:, None]], 1)
L2 = np.concatenate([segs - nrm * 16, zr[:, None]], 1)
Vr = np.concatenate([L1, L2])
m_ = len(segs)
Fr = np.array([[j, j + 1, m_ + j + 1, m_ + j] for j in range(m_ - 1) if not (0.36 < j / m_ < 0.39 or 0.7 < j / m_ < 0.72)])
mk_mesh("CanopyHighway", Vr, Fr, np.tile(lin("4a4b4f"), (len(Fr), 1)), attr_material("MAP_Road", 0.8))

# The World Tree (900 studs)
wg = float(hz(WTX, WTY))
bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=150, radius2=70, depth=760)
for v in bm.verts:
    v.co.z += 380
me = bpy.data.meshes.new("WorldTreeTrunk")
bm.to_mesh(me)
bm.free()
wt = bpy.data.objects.new("WorldTreeTrunk", me)
wt.location = (WTX, WTY, wg - 5)
scene.collection.objects.link(wt)
bark = bpy.data.materials.new("MAP_WTBark")
bark.use_nodes = True
bark.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*lin("3d362f"), 1)
bark.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
me.materials.append(bark)
nb = 70
a = rng.uniform(0, 2 * np.pi, nb)
r = np.sqrt(rng.uniform(0, 1, nb)) * 600
zc = wg + 640 + rng.uniform(0, 1, nb) * 300 * (1 - r / 750)
rr = rng.uniform(120, 215, nb)
wv, wf, wc_ = instances(ICO2_V, ICO2_F, np.stack([WTX + np.cos(a) * r, WTY + np.sin(a) * r, zc], -1),
                        np.stack([rr, rr, rr * 0.6], -1), rotmats(rng.uniform(0, 6.3, nb)),
                        cols_from(["66705f", "5b6655", "707a68", "5f6a5c"], nb, 0.06))
mk_mesh("WorldTreeCanopy", wv, wf, wc_, attr_material("MAP_WTCanopy", 0.85, 0.6, 0.05), smooth=True)
# great roots radiating out
nr_ = 9
a = np.linspace(0, 2 * np.pi, nr_, endpoint=False) + rng.uniform(-0.2, 0.2, nr_)
rv_, rf_, rc_ = instances(BOX_V, BOX_F, np.stack([WTX + np.cos(a) * 150, WTY + np.sin(a) * 150, np.full(nr_, wg - 25)], -1),
                          np.stack([np.full(nr_, 36), np.full(nr_, 260), np.full(nr_, 40)], -1),
                          rotmats(-a + np.pi / 2, np.full(nr_, 0.12)), cols_from(["3d362f"], nr_, 0.05))
mk_mesh("WorldTreeRoots", rv_, rf_, rc_, attr_material("MAP_Bark2", 0.9))
log("world tree")

# ---------------------------------------------------------------------------------------------
# THE GLASSLANDS: glass spires around the star-impact craters
# ---------------------------------------------------------------------------------------------
sp = []
for (ix, iy, ir) in W.IMPACTS:
    m_ = int(ir / 7)
    a = rng.uniform(0, 2 * np.pi, m_)
    r = ir * rng.uniform(0.95, 1.9, m_)
    sp += list(zip(ix + np.cos(a) * r, iy + np.sin(a) * r, rng.uniform(40, 150, m_)))
x, y = rng.uniform(2300, 7800, 900), rng.uniform(4000, 8600, 900)
keep = mask("glass", x, y) > 0.7
sp += list(zip(x[keep][:120], y[keep][:120], rng.uniform(30, 90, 120)))
sp = np.array(sp)
n = len(sp)
w_ = rng.uniform(8, 18, n)
gv, gf, gc = instances(PYR_V, PYR_F, np.stack([sp[:, 0], sp[:, 1], hz(sp[:, 0], sp[:, 1]) - 3], -1),
                       np.stack([w_, w_ * rng.uniform(0.6, 1.0, n), sp[:, 2]], -1),
                       rotmats(rng.uniform(0, 6.3, n), rng.uniform(-0.25, 0.25, n), rng.uniform(-0.25, 0.25, n)),
                       cols_from(["d8dde0", "c4ccd1", "e6e4dc"], n, 0.05))
mk_mesh("GlassSpires", gv, gf, gc, attr_material("MAP_GlassSpire", 0.05, coat=1.0, spec=1.0))
log("glass spires", n)

# ---------------------------------------------------------------------------------------------
# THE FROSTBOUND REACH: pines on the lower slopes, observatory, crashed sky-ship
# ---------------------------------------------------------------------------------------------
gx_ = np.arange(-8600, -1600, 46)
gy_ = np.arange(3600, 11500, 46)
PX, PY = np.meshgrid(gx_, gy_)
PX = PX.ravel() + rng.uniform(-20, 20, PX.size)
PY = PY.ravel() + rng.uniform(-20, 20, PY.size)
pz = hz(PX, PY)
dens = mask("frost", PX, PY) * (1 - mask("snow", PX, PY)) * (mask("slope", PX, PY) < 0.42)
dens *= np.clip((pz - 160) / 120, 0, 1) * np.clip((760 - pz) / 160, 0, 1)
keep = dens > rng.uniform(0.25, 1.0, PX.size)
PX, PY, pz = PX[keep], PY[keep], pz[keep]
n = len(PX)
ph = rng.uniform(32, 62, n)
pv, pf, pc = instances(CONE_V, CONE_F, np.stack([PX, PY, pz - 2], -1), np.stack([ph * 0.3, ph * 0.3, ph], -1),
                       rotmats(rng.uniform(0, 6.3, n)), cols_from(["283028", "2f3830", "333a35", "3c4540"], n, 0.1))
mk_mesh("Pines", pv, pf, pc, attr_material("MAP_Pines", 0.9))
log("pines", n)
FR = "Environment/Frostbound_Reach/Frostbound_"
ox, oy = W.LANDMARKS["observatory"]["pos"]
oz = float(hz(ox, oy))
S.place(FR + "Observatory_Base", (ox, oy, oz - 4), (0, 0, 30), scale=2.6)
S.place(FR + "Observatory_Dome", (ox, oy, oz - 4 + 12.3 * 2.6), (0, 0, 30), scale=2.6)
sx_, sy_ = W.LANDMARKS["sky_ship"]["pos"]
sz_ = float(hz(sx_, sy_))
for part, off in (("Hull_Bow", 110), ("Hull_Midship", 0), ("Hull_Stern", -100)):
    a = math.radians(35)
    S.place(FR + "Sky_Ship_" + part, (sx_ + math.sin(a) * off, sy_ + math.cos(a) * off,
                                       float(hz(sx_ + math.sin(a) * off, sy_ + math.cos(a) * off)) - 6),
            (8, -14, -35 + (8 if part == "Hull_Bow" else 0)), scale=2.8)
S.place(FR + "Sky_Ship_Broken_Mast", (sx_ + 60, sy_ - 40, sz_ - 4), (70, 10, 120), scale=3.0)
log("frost landmarks")

# ---------------------------------------------------------------------------------------------
# THE WOUND + THE SKYFALL ISLES
# ---------------------------------------------------------------------------------------------
wcx, wcy = W.WOUND["centre"]
ISLES = [("Large", 30, 280, 2050, 12.0), ("Large", 160, 640, 1650, 10.5), ("Large", 300, 520, 1900, 9.5),
         ("Medium", 60, 820, 1450, 9.0), ("Medium", 220, 860, 1250, 8.0), ("Medium", 120, 380, 1550, 8.5),
         ("Medium", 260, 900, 1700, 7.0), ("Small", 90, 980, 1150, 8.0), ("Small", 200, 700, 2250, 7.5),
         ("Small", 340, 760, 1350, 7.0), ("Small", 10, 560, 1250, 6.5), ("Floating_Road_Chunk", 130, 760, 1950, 7.0),
         ("Floating_Road_Chunk", 280, 300, 1400, 6.0), ("Small", 175, 120, 1800, 6.0)]
for kd, ang, r, zz, sc in ISLES:
    a = math.radians(ang)
    nm = "Floating_Isle_" + kd if kd != "Floating_Road_Chunk" else kd
    S.place("Environment/Skyfall_Isles/Skyfall_" + nm, (wcx + math.cos(a) * r, wcy + math.sin(a) * r, zz),
            (rng.uniform(-8, 8), rng.uniform(-8, 8), rng.uniform(0, 360)), scale=sc * 1.3)
# the shaft of the Endless Descent: a ring of fused rubble around the glowing mouth
S.glow_orb((wcx, wcy, W.WOUND["pit_z"] + 250), 85, "fff1c1", 14.0)
log("wound / isles")

# ---------------------------------------------------------------------------------------------
# KINDLE: the Lantern on its ridge, the Colosseum of Ash, shanties, a scrap wall
# ---------------------------------------------------------------------------------------------
K = "Environment/Kindle/"
kz = float(hz(0, 0))
S.place(K + "The_Lantern", (0, 0, kz - 0.5), (0, 0, 20), scale=3.0)
for nm_, (x, y, rot, sc) in {"Star_Shop": (-70, 40, 10, 1.6), "Hall_of_Classes": (-60, -75, 95, 1.6),
                             "Ozzie_Forge": (80, -60, 200, 1.6), "Lamplighters_Hall": (20, 85, 180, 1.6),
                             "Noodle_Stall": (45, 30, 30, 1.8), "Bounty_Board": (-25, -30, 0, 2.0)}.items():
    S.place_on_ground(K + nm_, x, y, rot, sc, sink=0.5)
ccx, ccy = W.LANDMARKS["colosseum"]["pos"]
cg = float(hz(ccx, ccy))
for j in range(14):
    a = 2 * math.pi * j / 14
    S.place(K + ("Colosseum_Gate" if j == 0 else "Colosseum_Wall_Curve"),
            (ccx + math.cos(a) * 62, ccy + math.sin(a) * 62, cg - 1), (0, 0, math.degrees(a) + 90), scale=1.7)
# shanties
pts = []
while len(pts) < 230:
    a, r = rng.uniform(0, 2 * np.pi), np.sqrt(rng.uniform(0.04, 1)) * 320
    x, y = math.cos(a) * r, math.sin(a) * r * 0.85
    if math.hypot(x - ccx, y - ccy) < 95 or math.hypot(x, y) < 110:
        continue
    pts.append((x, y))
pts = np.array(pts)
n = len(pts)
sz = np.stack([rng.uniform(9, 20, n), rng.uniform(8, 16, n), rng.uniform(6, 15, n)], -1)
kv, kf, kc = instances(BOX_V, BOX_F, np.stack([pts[:, 0], pts[:, 1], hz(pts[:, 0], pts[:, 1]) - 1], -1), sz,
                       rotmats(rng.uniform(-0.3, 0.3, n) + rng.choice([0, np.pi / 2], n)),
                       cols_from(["6b4a36", "8a7d6a", "5a5550", "7a5a3c", "9a9080"], n, 0.1))
mk_mesh("Shanties", kv, kf, kc, attr_material("MAP_Shanty", 0.85))
# scrap wall ring with gates N / S / E / W
a = np.linspace(0, 2 * np.pi, 120, endpoint=False)
keep = np.min([np.abs(np.angle(np.exp(1j * (a - g)))) for g in (0, np.pi / 2, np.pi, 3 * np.pi / 2)], axis=0) > 0.08
a = a[keep]
wx, wy = np.cos(a) * 345, np.sin(a) * 300
n = len(a)
wv2, wf2, wc2 = instances(BOX_V, BOX_F, np.stack([wx, wy, hz(wx, wy) - 2], -1),
                          np.stack([np.full(n, 6), np.full(n, 19), np.full(n, 14)], -1), rotmats(a),
                          cols_from(["4a4540", "5a4a3a"], n, 0.1))
mk_mesh("KindleWall", wv2, wf2, wc2, attr_material("MAP_Wall", 0.9))
# warm windows (tiny, dim) + the Lantern's light
n = 40
wp = pts[rng.choice(len(pts), n, replace=False)]
win = emit_material("ffb347", 6.0, "MAP_Windows")
ev, ef, ec = instances(BOX_V, BOX_F, np.stack([wp[:, 0], wp[:, 1], hz(wp[:, 0], wp[:, 1]) + 6], -1),
                       np.full((n, 3), 3.0), rotmats(np.zeros(n)), np.ones((n, 3)))
mk_mesh("Windows", ev, ef, None, win)
S.glow_orb((0, 0, kz + 80), 7, "ffd27a", 80.0)
lamp = S.lamp((0, 0, kz + 95), "ffb347", KINDLE_POWER, 25, "LanternLight")
log("kindle")

# ---------------------------------------------------------------------------------------------
# light, sky, camera
# ---------------------------------------------------------------------------------------------
ENGINE = argv[1] if len(argv) > 1 else "cycles"
EEVEE = ENGINE == "eevee"
moon = S.sun(W.MOON_BEARING, W.MOON_ELEV, 2.4, "aebbd0", 1.5, "BrokenMoon")
wl = S.lamp((wcx, wcy, 420), "fff1c1", WOUND_POWER, 420, "WoundLight")
wl2 = S.lamp((wcx, wcy, -700), "fff1c1", WOUND_POWER * 0.08, 90, "WoundShaft")
for L_ in (wl, wl2, lamp):
    L_.data.use_custom_distance = True
    L_.data.cutoff_distance = 9000 if L_ is not lamp else 2500
world = bpy.data.worlds.new("MapSky")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (*lin("232a36"), 1)
bg.inputs["Strength"].default_value = 0.6 if EEVEE else 0.55

el = math.radians(W.CAM_ELEV)
tx, ty, tz = W.CAM_TARGET
D_ = 40000
cam_d = bpy.data.cameras.new("MapCam")
cam_d.type = 'ORTHO'
cam_d.ortho_scale = W.CAM_ORTHO_W
cam_d.clip_start = D_ - 16000
cam_d.clip_end = D_ + 16000
cam = bpy.data.objects.new("MapCam", cam_d)
cam.location = (tx, ty - D_ * math.cos(el), tz + D_ * math.sin(el))
cam.rotation_euler = (math.radians(90) - el, 0, 0)
scene.collection.objects.link(cam)
scene.camera = cam

# ---------------------------------------------------------------------------------------------
# render
# ---------------------------------------------------------------------------------------------
final = MODE == "final"
if EEVEE:
    scene.render.engine = 'BLENDER_EEVEE'
    e = scene.eevee
    e.taa_render_samples = 64 if final else 24
    e.use_gtao = True
    e.gtao_distance = 80.0
    e.gtao_factor = 1.0
    e.use_bloom = True
    e.bloom_threshold = 1.2
    e.bloom_intensity = 0.06
    e.bloom_radius = 5.0
    e.use_ssr = False
    e.use_soft_shadows = True
    e.shadow_cascade_size = '4096'
    e.shadow_cube_size = '2048'
    e.light_threshold = 0.002
    e.use_volumetric_lights = False
    md = moon.data
    md.shadow_cascade_count = 4
    md.shadow_cascade_max_distance = 33000
    md.shadow_cascade_exponent = 0.4
    md.shadow_cascade_fade = 0.1
    md.shadow_buffer_bias = 0.4
    md.angle = math.radians(1.0)
    for L_ in (wl, wl2):
        L_.data.shadow_buffer_clip_start = 20
    # EEVEE needs blend modes for nothing here; all materials are opaque
else:
    scene.render.engine = 'CYCLES'
    cy = scene.cycles
    cy.device = 'CPU'
    cy.samples = 40 if final else 16
    cy.use_denoising = False
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = 0.03
    cy.max_bounces = 4
    cy.diffuse_bounces = 2
    cy.glossy_bounces = 2
    cy.transmission_bounces = 2
    cy.transparent_max_bounces = 4
    cy.caustics_reflective = False
    cy.caustics_refractive = False
    cy.sample_clamp_indirect = 8.0
scene.render.resolution_x, scene.render.resolution_y = (W.RES if final else (1280, 720))
scene.render.resolution_percentage = 100
scene.view_settings.view_transform = 'AgX'
try:
    scene.view_settings.look = 'AgX - Medium High Contrast'
except Exception:
    pass
scene.view_settings.exposure = EXPOSURE
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_depth = '8'
PASSES = ["DiffDir", "DiffInd", "DiffCol", "GlossDir", "GlossInd", "GlossCol", "Emit", "Env", "Normal", "Depth"]
PASS_SOCK = {"DiffDir": "DiffDir", "DiffInd": "DiffInd", "DiffCol": "DiffCol", "GlossDir": "GlossDir",
             "GlossInd": "GlossInd", "GlossCol": "GlossCol", "Emit": "Emit", "Env": "Env", "Normal": "Normal",
             "Depth": "Depth"}
EXR_DIR = os.path.join(BUILD, "passes_" + MODE)
if not EEVEE:
    vl = scene.view_layers[0]
    for p in ("diffuse_direct", "diffuse_indirect", "diffuse_color", "glossy_direct", "glossy_indirect",
              "glossy_color", "emit", "environment", "normal", "z"):
        setattr(vl, "use_pass_" + p, True)
    scene.use_nodes = True
    nt = scene.node_tree
    for nd in list(nt.nodes):
        nt.nodes.remove(nd)
    rl = nt.nodes.new("CompositorNodeRLayers")
    co = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Image"], co.inputs["Image"])
    fo = nt.nodes.new("CompositorNodeOutputFile")
    fo.base_path = EXR_DIR
    fo.format.file_format = 'OPEN_EXR'
    fo.format.color_depth = '32'
    fo.format.exr_codec = 'ZIP'
    fo.file_slots.clear()
    for p in PASSES:
        fo.file_slots.new(p + "_")
        nt.links.new(rl.outputs[PASS_SOCK[p]], fo.inputs[p + "_"])


def load_pass(name, ch=3):
    path = os.path.join(EXR_DIR, name + "_0001.exr")
    im = bpy.data.images.load(path, check_existing=False)
    im.colorspace_settings.name = 'Non-Color'
    buf = np.empty(im.size[0] * im.size[1] * 4, np.float32)
    im.pixels.foreach_get(buf)
    a = buf.reshape(im.size[1], im.size[0], 4)
    bpy.data.images.remove(im)
    return a[..., :ch] if ch > 1 else a[..., 0]


def bloom(img, thr=1.0, k=0.10):
    """Soft multi-scale bloom on linear light (Wound + Lantern)."""
    import denoise as DN
    lum = img.max(-1)
    br = img * (np.clip(lum - thr, 0, None) / np.maximum(lum, 1e-6))[..., None]
    acc = np.zeros_like(img)
    small = br
    for r_, w_ in ((3, 0.5), (8, 0.35), (20, 0.25), (48, 0.2)):
        rr = max(1, int(r_ * img.shape[1] / 3840))
        acc += DN._box(DN._box(small, rr), rr) * w_
    return img + acc * k


def finish_cycles(out):
    import denoise as DN
    t1 = time.time()
    P = {p: load_pass(p, 1 if p == "Depth" else 3) for p in PASSES}
    n_ = P["Normal"] / np.maximum(np.linalg.norm(P["Normal"], axis=-1, keepdims=True), 1e-6)
    band = 360 if final else None
    diff = DN.atrous(P["DiffDir"] + P["DiffInd"], n_, P["Depth"], iters=4, rows=band)
    gl_ = DN.atrous(P["GlossDir"] + P["GlossInd"], n_, P["Depth"], iters=2, sigma_l=2.0, rows=band)
    img = P["DiffCol"] * diff + P["GlossCol"] * gl_ + P["Emit"] + P["Env"]
    img = bloom(img, 1.4, 0.12)
    h_, w_ = img.shape[:2]
    o = bpy.data.images.new("MapOut", w_, h_, alpha=True, float_buffer=True)
    o.pixels.foreach_set(np.concatenate([img, np.ones((h_, w_, 1), np.float32)], -1).ravel())
    o.save_render(out, scene=scene)
    log("denoised + saved in %.1fs" % (time.time() - t1))


out = OUT_FINAL if final else os.path.join(BUILD, "preview_%s.png" % ENGINE)
os.makedirs(os.path.dirname(out), exist_ok=True)
scene.render.filepath = out
log("rendering", MODE, ENGINE, scene.render.resolution_x, scene.render.resolution_y)
bpy.ops.render.render(write_still=EEVEE)
if not EEVEE:
    finish_cycles(out)
log("wrote", out)
