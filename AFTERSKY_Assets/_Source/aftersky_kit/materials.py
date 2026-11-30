"""
AFTERSKY realistic material library (procedural Cycles node trees, later BAKED to PBR maps).

Every builder in core.py takes color="<preset>". A preset = (kind, base hex, params).
Kinds: metal, rust, painted, patina, wood, leather, fabric, stone, concrete, asphalt, ash, sand, soil,
       glass, ice, snow, water, plastic, rubber, enamel, skin, fur, chitin, feather, bone, bark, plant,
       paper, ink, gem, wax, glow, void
Add your own:  materials.define("tow_paint", "painted", "b5651d", rust=0.6)
All texture coordinates are OBJECT space in studs, so detail density is consistent across assets.
Art direction (GDD "Ash and Starlight"): desaturated world - greys, rust, bone, faded paint.
Strong colour only on glow_* parts (constellation light) which export as separate Neon meshes.
"""
import bpy, math

# name: (kind, hex, params)
PRESETS = {}


def define(name, kind, hex_color, **params):
    PRESETS[name] = (kind, hex_color, params)
    return name


def _d(names_hex, kind, **p):
    for n, h in names_hex:
        define(n, kind, h, **p)


# ---- neutrals / ash ----
_d([("ink", "121018")], "ink")
_d([("ash_black", "1c1c1f"), ("ash_dark", "3a3a3e"), ("ash", "6b6b70"), ("ash_light", "a3a3a6"),
    ("soot", "151515"), ("charcoal", "2a2a2a"), ("fog", "c7c9cc"), ("dust", "9a8f7c")], "ash")
_d([("bone_dark", "b0a58e"), ("bone", "d8d0bf"), ("bone_white", "eee8d8"), ("horn", "cbbf9f"),
    ("tooth", "e8e0c8")], "bone")
_d([("paper", "e8e1cf")], "paper")
_d([("concrete", "8c8a84"), ("concrete_dark", "5e5c57")], "concrete")
_d([("asphalt", "34353a")], "asphalt")
# ---- metals ----
_d([("steel_dark", "3d434a")], "metal", rough=0.45)
_d([("steel", "6f7780")], "metal", rough=0.35)
_d([("steel_light", "a9b1b8")], "metal", rough=0.28)
_d([("iron", "4b4b4b")], "metal", rough=0.55, rust=0.15)
_d([("gunmetal", "2e3236")], "metal", rough=0.4)
_d([("lead", "55585c")], "metal", rough=0.6)
_d([("chrome", "c9ced3")], "metal", rough=0.12, wear=0.1)
_d([("silver", "bfc4c9")], "metal", rough=0.22)
_d([("brass", "a8863f")], "metal", rough=0.35, tarnish=0.3)
_d([("bronze", "8c5a2b")], "metal", rough=0.4, tarnish=0.4)
_d([("gold", "d4a62a")], "metal", rough=0.25, tarnish=0.15)
_d([("copper", "b0643a")], "metal", rough=0.35, tarnish=0.35)
_d([("verdigris", "5f8f80")], "patina")
_d([("rust_dark", "5a2e1c")], "rust", rust=0.95)
_d([("rust", "8a4a2a")], "rust", rust=0.8)
_d([("rust_light", "b87a4b")], "rust", rust=0.65)
# ---- wood / leather / cloth ----
_d([("wood_dark", "4a3423"), ("wood", "7a5a3a"), ("wood_light", "a8875e")], "wood")
_d([("driftwood", "9b9385")], "wood", weathered=1.0)
_d([("leather_dark", "3e2a1e"), ("leather", "6b4528")], "leather")
_d([("burlap", "9c8460"), ("canvas", "b5a98c")], "fabric", weave=0.12, coarse=1.0)
_d([("cloth_red", "8e2f2a"), ("cloth_blue", "2f4a6e"), ("cloth_green", "3f5a3a"), ("cloth_grey", "5e5e5a"),
    ("cloth_black", "1f1d22"), ("cloth_white", "d6d2c6"), ("cloth_purple", "4b3460"), ("cloth_brown", "5a4330")],
   "fabric")
_d([("tarp_blue", "2c5d8a")], "fabric", rough=0.55, weave=0.06)
_d([("tape_grey", "8f9192")], "fabric", rough=0.45, weave=0.05)
# ---- paint / plastic ----
_d([("paint_red", "a63a32"), ("paint_yellow", "c9a63a"), ("paint_white", "d9d6cc"), ("paint_blue", "3b5f8a"),
    ("paint_green", "4f6f4a"), ("paint_orange", "c0662f"), ("hivis", "c9d63a"), ("hivis_orange", "e0762a")],
   "painted")
_d([("rubber", "222222")], "rubber")
_d([("plastic_white", "d0cfc8"), ("plastic_grey", "7d7f80"), ("plastic_black", "2b2b2d"), ("pvc", "c9c6bb"),
    ("traffic_cone", "d1602c")], "plastic")
# ---- glass / water / ice ----
_d([("glass", "9fc3c9"), ("glass_dark", "3f5a60"), ("glass_green", "6f9a7a"), ("glass_amber", "a8743a"),
    ("crystal", "b9d6e0"), ("glass_sand", "d9cfae"), ("obsidian", "1a1820")], "glass")
_d([("mirror", "d8e4e8")], "metal", rough=0.04, wear=0.0)
_d([("ice", "cfe8f0"), ("ice_dark", "8fb3c4"), ("frost", "e2eef2")], "ice")
_d([("snow", "eef2f4")], "snow")
_d([("water", "2f5560"), ("water_dark", "1d3a42"), ("brine", "4c6f66")], "water")
_d([("pearl", "e6e1d6")], "gem", rough=0.25)
# ---- nature ----
_d([("bark", "4a3a2c"), ("bark_dark", "2f251c"), ("thorn", "5a4a3a")], "bark")
_d([("moss", "4d6b3a"), ("leaf", "5f7f3f"), ("leaf_dark", "3b5230"), ("leaf_dead", "8a7a4a"), ("grass", "6b7a45"),
    ("kelp", "3d5a3a"), ("mushroom", "b0a080")], "plant")
_d([("dirt", "5c4a36"), ("mud", "3f3328")], "soil")
_d([("sand", "c8b48a")], "sand")
_d([("stone", "7a7670"), ("stone_dark", "4e4b47"), ("coral", "b08070")], "stone")
# ---- creatures ----
_d([("flesh_ash", "8a7f76"), ("skin_pale", "c9b8a6"), ("skin_tan", "a8826a"), ("skin_dark", "6b4b3a"),
    ("hollow_grey", "5a5a5e")], "skin")
_d([("fur_grey", "77736d"), ("fur_dark", "3c3935"), ("fur_white", "dedad2"), ("fur_red", "9a4a2a")], "fur")
_d([("chitin", "4a4038"), ("chitin_red", "7a3a2e")], "chitin")
_d([("feather", "5a5560"), ("feather_white", "e0ddd6")], "feather")
_d([("wax", "e8d6a0")], "wax")
# ---- rarity trims (clean enamel) + gems ----
_d([("r_common", "9a9a9a"), ("r_uncommon", "4caf50"), ("r_rare", "3d7bd9"), ("r_epic", "9b4dd6"),
    ("r_legendary", "ff8c1a"), ("r_mythic", "e0313b"), ("r_celestial", "ffe9a8")], "enamel")
_d([("ruby", "b0182b"), ("sapphire", "1f4fb0"), ("emerald", "1f8f4f"), ("topaz", "e0a42a"), ("amethyst", "7a3fb0"),
    ("onyx", "151318"), ("opal", "d6e4e0"), ("diamond", "e8f4ff"), ("jade", "4f9f7a")], "gem")
# ---- glow (separate Neon mesh in Roblox) ----
_d([("glow_amber", "ffb347"), ("glow_bronze", "cd7f32"), ("glow_silverblue", "9cc7ff"),
    ("glow_whitegold", "fff1c1"), ("glow_star", "fff8e0"), ("glow_void_edge", "ffffff"), ("glow_ember", "ff5a1f"),
    ("glow_fire", "ffa21f"), ("glow_lantern", "ffd27a"), ("glow_cyan", "39e6ff"), ("glow_stardust", "c9d8ff"),
    ("glow_red", "ff3b3b"), ("glow_purple", "b36bff"), ("glow_green", "7dff6b"), ("glow_ice", "bff4ff"),
    ("glow_ink", "6a5acd"), ("glow_gold", "ffd447"), ("glow_pink", "ff8fc8"), ("glow_aurora", "6bffc8"),
    ("glow_white", "f4f4ff")], "glow")
_d([("void", "050505")], "void")


def is_glow(name):
    return name in PRESETS and PRESETS[name][0] == "glow"


def hex_rgb(h):
    """sRGB hex -> linear RGB (Blender colour sockets are linear)."""
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(lin(int(h[i:i + 2], 16) / 255.0) for i in (0, 2, 4))


def _shade(rgb, k):
    return tuple(max(0.0, min(1.0, c * k)) for c in rgb)


def _tint(rgb, other, t):
    return tuple(a * (1 - t) + b * t for a, b in zip(rgb, other))


RUST_DARK = hex_rgb("2e1a12")
RUST_MID = hex_rgb("5a3220")
RUST_ORANGE = hex_rgb("80482a")
DIRT = hex_rgb("2b241c")
BARE_STEEL = hex_rgb("9aa0a6")


# ----------------------------------------------------------------------------------------
# tiny node-graph helpers
# ----------------------------------------------------------------------------------------
class G:
    def __init__(self, mat):
        mat.use_nodes = True
        self.nt = mat.node_tree
        self.N = self.nt.nodes
        self.L = self.nt.links
        for n in list(self.N):
            self.N.remove(n)
        self.out = self.N.new("ShaderNodeOutputMaterial")
        self.bsdf = self.N.new("ShaderNodeBsdfPrincipled")
        self.link(self.bsdf.outputs[0], self.out.inputs["Surface"])
        tc = self.N.new("ShaderNodeTexCoord")
        self.co = tc.outputs["Object"]

    def link(self, a, b):
        self.L.new(a, b)

    def vec(self, scale=(1, 1, 1), rot=(0, 0, 0)):
        m = self.N.new("ShaderNodeMapping")
        m.inputs["Scale"].default_value = scale
        m.inputs["Rotation"].default_value = [math.radians(r) for r in rot]
        self.link(self.co, m.inputs["Vector"])
        return m.outputs[0]

    def noise(self, scale=4.0, detail=6.0, rough=0.55, distort=0.0, vec=None, w=None):
        n = self.N.new("ShaderNodeTexNoise")
        if w is not None:
            n.noise_dimensions = '4D'
            n.inputs["W"].default_value = w
        n.inputs["Scale"].default_value = scale
        n.inputs["Detail"].default_value = detail
        n.inputs["Roughness"].default_value = rough
        n.inputs["Distortion"].default_value = distort
        self.link(vec or self.co, n.inputs["Vector"])
        return n.outputs["Fac"]

    def voronoi(self, scale=5.0, feature="F1", out="Distance", vec=None, rand=1.0):
        n = self.N.new("ShaderNodeTexVoronoi")
        n.feature = feature
        n.inputs["Scale"].default_value = scale
        n.inputs["Randomness"].default_value = rand
        self.link(vec or self.co, n.inputs["Vector"])
        return n.outputs[out]

    def wave(self, scale=4.0, kind="BANDS", direction="Z", distort=4.0, detail=3.0, vec=None, profile="SIN"):
        n = self.N.new("ShaderNodeTexWave")
        n.wave_type = kind
        if kind == "BANDS":
            n.bands_direction = direction
        else:
            n.rings_direction = direction
        n.wave_profile = profile
        n.inputs["Scale"].default_value = scale
        n.inputs["Distortion"].default_value = distort
        n.inputs["Detail"].default_value = detail
        self.link(vec or self.co, n.inputs["Vector"])
        return n.outputs["Fac"]

    def ramp(self, fac, stops):
        """stops: [(pos, (r,g,b)) or (pos, v)]  -> returns Color output."""
        r = self.N.new("ShaderNodeValToRGB")
        els = r.color_ramp.elements
        while len(els) > 1:
            els.remove(els[-1])
        for i, (p, c) in enumerate(stops):
            e = els[0] if i == 0 else els.new(p)
            e.position = p
            if isinstance(c, (int, float)):
                c = (c, c, c)
            e.color = (c[0], c[1], c[2], 1.0)
        self.link(fac, r.inputs["Fac"])
        return r.outputs["Color"]

    def math(self, op, a, b=None, clamp=True):
        m = self.N.new("ShaderNodeMath")
        m.operation = op
        m.use_clamp = clamp
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                m.inputs[i].default_value = v
            else:
                self.link(v, m.inputs[i])
        return m.outputs[0]

    def mix(self, fac, a, b, blend="MIX"):
        """RGBA mix. a/b may be sockets or (r,g,b) tuples; fac socket or float."""
        m = self.N.new("ShaderNodeMix")
        m.data_type = 'RGBA'
        m.blend_type = blend
        m.clamp_result = True
        if isinstance(fac, (int, float)):
            m.inputs[0].default_value = fac
        else:
            self.link(fac, m.inputs[0])
        for idx, v in ((6, a), (7, b)):
            if isinstance(v, tuple):
                m.inputs[idx].default_value = (v[0], v[1], v[2], 1.0)
            else:
                self.link(v, m.inputs[idx])
        return m.outputs[2]

    def mixf(self, fac, a, b):
        m = self.N.new("ShaderNodeMix")
        m.data_type = 'FLOAT'
        m.clamp_result = True
        for idx, v in ((0, fac), (2, a), (3, b)):
            if isinstance(v, (int, float)):
                m.inputs[idx].default_value = v
            else:
                self.link(v, m.inputs[idx])
        return m.outputs[0]

    def edge_mask(self, radius=0.03, lo=0.02, hi=0.12):
        """~1 on convex/sharp edges (bevel-normal trick). Cycles-only -> fine for baking."""
        bev = self.N.new("ShaderNodeBevel")
        bev.samples = 4
        bev.inputs["Radius"].default_value = radius
        geo = self.N.new("ShaderNodeNewGeometry")
        dp = self.N.new("ShaderNodeVectorMath")
        dp.operation = 'DOT_PRODUCT'
        self.link(bev.outputs[0], dp.inputs[0])
        self.link(geo.outputs["Normal"], dp.inputs[1])
        inv = self.math('SUBTRACT', 1.0, dp.outputs["Value"])
        return self.math('MULTIPLY', self.ramp(inv, [(lo, 0.0), (hi, 1.0)]), 1.0)

    def cavity(self, dist=0.25, lo=0.55, hi=1.0):
        """~1 in crevices/occluded areas (AO). Organic kinds use smooth pointiness instead (no faceting)."""
        if getattr(self, "organic", False):
            geo = self.N.new("ShaderNodeNewGeometry")
            return self.math('MULTIPLY', self.ramp(geo.outputs["Pointiness"], [(0.44, 1.0), (0.5, 0.0)]), 1.0)
        ao = self.N.new("ShaderNodeAmbientOcclusion")
        ao.samples = 8
        ao.inputs["Distance"].default_value = dist
        return self.math('MULTIPLY', self.ramp(ao.outputs["AO"], [(lo, 1.0), (hi, 0.0)]), 1.0)

    def bump(self, height, strength=0.3, distance=0.02):
        b = self.N.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = strength
        b.inputs["Distance"].default_value = distance
        self.link(height, b.inputs["Height"])
        self.link(b.outputs[0], self.bsdf.inputs["Normal"])
        return b

    def out_color(self, c):
        if isinstance(c, tuple):
            self.bsdf.inputs["Base Color"].default_value = (c[0], c[1], c[2], 1)
        else:
            self.link(c, self.bsdf.inputs["Base Color"])

    def out_rough(self, r):
        if isinstance(r, (int, float)):
            self.bsdf.inputs["Roughness"].default_value = r
        else:
            self.link(r, self.bsdf.inputs["Roughness"])

    def out_metal(self, m):
        if isinstance(m, (int, float)):
            self.bsdf.inputs["Metallic"].default_value = m
        else:
            self.link(m, self.bsdf.inputs["Metallic"])


def _variation(g, base, amount=0.15, scale=3.0, fine=18.0):
    """Large + fine tonal variation around base colour (socket)."""
    n1 = g.noise(scale, 4, 0.5)
    n2 = g.noise(fine, 6, 0.6)
    lo, hi = _shade(base, 1 - amount), _shade(base, 1 + amount)
    c = g.ramp(n1, [(0.3, lo), (0.7, hi)])
    c2 = g.ramp(n2, [(0.35, _shade(base, 1 - amount * 0.6)), (0.65, _shade(base, 1 + amount * 0.6))])
    return g.mix(0.35, c, c2, "MIX")


def _dirt(g, col, amount=0.6, dist=0.3, color=DIRT):
    if amount <= 0:
        return col
    cav = g.cavity(dist)
    grime = g.noise(6.0, 5, 0.6)
    fac = g.math('MULTIPLY', cav, g.math('MULTIPLY', g.ramp(grime, [(0.3, 0.4), (0.7, 1.0)]), amount))
    return g.mix(fac, col, color, "MIX")


def _rust_mask(g, coverage, scale=1.2):
    """coverage 0..1 -> mask socket (1 = rust). Rust gathers on edges, in crevices and toward the bottom,
    broken up by large + fine noise, with vertical run-off streaks."""
    big = g.noise(scale, 10, 0.68, distort=0.25)
    fine = g.noise(scale * 9, 6, 0.6)
    streak = g.noise(scale * 2.5, 4, 0.6, vec=g.vec((1, 1, 0.12)))
    edge = g.edge_mask(0.05, 0.02, 0.25)
    cav = g.cavity(0.4)
    d = g.math('ADD', g.math('MULTIPLY', big, 0.55), g.math('MULTIPLY', fine, 0.15))
    d = g.math('ADD', d, g.math('MULTIPLY', streak, 0.12), clamp=False)
    d = g.math('ADD', d, g.math('MULTIPLY', edge, 0.22), clamp=False)
    d = g.math('ADD', d, g.math('MULTIPLY', cav, 0.18), clamp=False)
    t = 0.78 - coverage * 0.42
    return g.ramp(d, [(t - 0.015, 0.0), (t + 0.035, 1.0)])


def _rust_color(g):
    n = g.noise(14, 8, 0.65)
    return g.ramp(n, [(0.25, RUST_DARK), (0.5, RUST_MID), (0.75, RUST_ORANGE)])


# ----------------------------------------------------------------------------------------
# kind builders
# ----------------------------------------------------------------------------------------
def _k_metal(g, base, p):
    rough = p.get("rough", 0.35)
    col = _variation(g, base, 0.08, 4, 30)
    tarn = p.get("tarnish", 0.0)
    if tarn:
        tn = g.noise(3, 6, 0.6)
        col = g.mix(g.math('MULTIPLY', g.ramp(tn, [(0.4, 0.0), (0.75, 1.0)]), tarn), col, _shade(base, 0.45))
    # brushed scratches
    scr = g.noise(35, 2, 0.5, vec=g.vec((1, 1, 0.05)))
    scr_m = g.ramp(scr, [(0.62, 0.0), (0.7, 1.0)])
    wear = g.edge_mask(0.02)
    col = g.mix(g.math('MULTIPLY', wear, p.get("wear", 0.45)), col, _tint(base, BARE_STEEL, 0.3), "MIX")
    col = _dirt(g, col, p.get("dirt", 0.55), 0.2)
    r = g.mixf(scr_m, rough, rough * 0.6)
    r = g.mixf(wear, r, rough * 0.7)
    rust = p.get("rust", 0.0)
    metal = 1.0
    if rust:
        rm = _rust_mask(g, rust, 3.0)
        col = g.mix(rm, col, _rust_color(g))
        r = g.mixf(rm, r, 0.9)
        metal = g.math('SUBTRACT', 1.0, rm)
        g.bump(g.math('ADD', g.math('MULTIPLY', rm, 0.6), g.math('MULTIPLY', g.noise(30, 6, 0.6), 0.4)), 0.25, 0.01)
    else:
        g.bump(g.math('ADD', g.math('MULTIPLY', scr_m, 0.3), g.math('MULTIPLY', g.noise(25, 4, 0.5), 0.7)), 0.08, 0.005)
    g.out_color(col); g.out_rough(r); g.out_metal(metal)


def _k_rust(g, base, p):
    cov = p.get("rust", 0.8)
    rm = _rust_mask(g, cov, 2.5)
    metal_col = _variation(g, _tint(base, BARE_STEEL, 0.35), 0.1)
    rust_col = g.mix(0.5, _rust_color(g), _variation(g, base, 0.25, 5, 25), "MIX")
    col = g.mix(rm, metal_col, rust_col)
    col = _dirt(g, col, 0.7, 0.3)
    flake = g.voronoi(18, "F1", "Distance")
    h = g.math('ADD', g.math('MULTIPLY', rm, 0.5), g.math('MULTIPLY', g.noise(35, 8, 0.7), 0.35))
    h = g.math('ADD', h, g.math('MULTIPLY', flake, 0.15))
    g.bump(h, 0.45, 0.02)
    g.out_color(col); g.out_rough(g.mixf(rm, 0.5, 0.92)); g.out_metal(g.math('SUBTRACT', 1.0, rm))


def _k_painted(g, base, p):
    col = _variation(g, base, 0.12, 2.5, 20)
    # sun-faded, chalky
    col = g.mix(g.ramp(g.noise(1.5, 3, 0.5), [(0.3, 0.0), (0.8, 0.3)]), col, _tint(base, hex_rgb("8f877a"), 0.45))
    chips = g.math('MULTIPLY', g.edge_mask(0.03, 0.03, 0.2), g.ramp(g.noise(9, 8, 0.7), [(0.4, 0.0), (0.6, 1.0)]))
    col = g.mix(chips, col, BARE_STEEL)
    rust = p.get("rust", 0.35)
    rm = _rust_mask(g, rust, 2.0)
    col = g.mix(rm, col, _rust_color(g))
    col = _dirt(g, col, 0.65, 0.3)
    r = g.mixf(rm, g.mixf(chips, 0.55, 0.35), 0.9)
    metal = g.math('MULTIPLY', chips, g.math('SUBTRACT', 1.0, rm))
    g.bump(g.math('ADD', g.math('MULTIPLY', rm, 0.5), g.math('MULTIPLY', g.math('SUBTRACT', 1.0, chips), 0.15)), 0.3, 0.015)
    g.out_color(col); g.out_rough(r); g.out_metal(metal)


def _k_patina(g, base, p):
    pm = g.ramp(g.noise(4, 8, 0.65), [(0.35, 0.0), (0.6, 1.0)])
    col = g.mix(pm, _variation(g, hex_rgb("8c5a2b"), 0.1), _variation(g, base, 0.15))
    col = _dirt(g, col, 0.5)
    g.bump(g.math('MULTIPLY', pm, 0.5), 0.2, 0.01)
    g.out_color(col); g.out_rough(g.mixf(pm, 0.35, 0.8)); g.out_metal(g.math('SUBTRACT', 1.0, pm))


def _k_wood(g, base, p):
    weathered = p.get("weathered", 0.0)
    grain = g.wave(3.5, "BANDS", "Z", distort=6.0, detail=4.0, vec=g.vec((1, 1, 0.15)))
    fine = g.noise(40, 6, 0.6, vec=g.vec((1, 1, 0.08)))
    g_dark, g_light = _shade(base, 0.65), _shade(base, 1.2)
    col = g.ramp(g.math('ADD', g.math('MULTIPLY', grain, 0.7), g.math('MULTIPLY', fine, 0.3)),
                 [(0.2, g_dark), (0.55, base), (0.85, g_light)])
    if weathered:
        col = g.mix(0.45 * weathered, col, hex_rgb("a7a39a"))
    col = _dirt(g, col, 0.55, 0.25)
    wear = g.edge_mask(0.03)
    col = g.mix(g.math('MULTIPLY', wear, 0.35), col, _shade(base, 1.35))
    g.bump(g.math('ADD', g.math('MULTIPLY', grain, 0.6), g.math('MULTIPLY', fine, 0.4)), 0.35 + 0.3 * weathered, 0.01)
    g.out_color(col); g.out_rough(0.72 + 0.15 * weathered); g.out_metal(0.0)


def _k_leather(g, base, p):
    col = _variation(g, base, 0.18, 3, 25)
    pebble = g.voronoi(30, "F1", "Distance")
    creases = g.noise(8, 8, 0.7, distort=1.5)
    col = g.mix(g.math('MULTIPLY', g.edge_mask(0.03), 0.4), col, _shade(base, 1.45))
    col = _dirt(g, col, 0.5)
    g.bump(g.math('ADD', g.math('MULTIPLY', pebble, 0.5), g.math('MULTIPLY', creases, 0.5)), 0.3, 0.008)
    g.out_color(col); g.out_rough(g.mixf(g.ramp(creases, [(0.4, 0), (0.6, 1)]), 0.48, 0.65)); g.out_metal(0.0)


def _k_fabric(g, base, p):
    w = 1.0 / max(p.get("weave", 0.03), 0.005)
    coarse = p.get("coarse", 0.0)
    wx = g.wave(w, "BANDS", "X", distort=0.5, detail=1.0, profile="SIN")
    wy = g.wave(w, "BANDS", "Z", distort=0.5, detail=1.0, profile="SIN")
    weave = g.math('MULTIPLY', wx, wy)
    col = _variation(g, base, 0.14 + 0.1 * coarse, 2.5, 30)
    col = g.mix(g.math('MULTIPLY', weave, 0.25), col, _shade(base, 0.7), "MIX")
    fold = g.noise(2.0, 4, 0.5)
    col = g.mix(g.ramp(fold, [(0.3, 0.0), (0.7, 0.25)]), col, _shade(base, 1.25))
    col = _dirt(g, col, 0.55, 0.3)
    g.bump(g.math('ADD', g.math('MULTIPLY', weave, 0.6), g.math('MULTIPLY', g.noise(30, 6, 0.6), 0.4)), 0.25 + 0.2 * coarse, 0.005)
    g.out_color(col); g.out_rough(p.get("rough", 0.88)); g.out_metal(0.0)
    g.bsdf.inputs["Sheen Weight"].default_value = 0.3


def _k_stone(g, base, p, rough=0.85, bump=0.6, cracks=0.4):
    n = g.noise(3, 10, 0.65, distort=0.4)
    col = g.ramp(n, [(0.25, _shade(base, 0.7)), (0.55, base), (0.85, _shade(base, 1.2))])
    speck = g.ramp(g.noise(35, 2, 0.5), [(0.6, 0.0), (0.75, 1.0)])
    col = g.mix(g.math('MULTIPLY', speck, 0.25), col, _shade(base, 0.5))
    crack = g.ramp(g.voronoi(2.5, "DISTANCE_TO_EDGE", "Distance"), [(0.0, 1.0), (0.03, 0.0)])
    col = g.mix(g.math('MULTIPLY', crack, cracks), col, _shade(base, 0.35))
    col = _dirt(g, col, 0.6, 0.5)
    h = g.math('SUBTRACT', g.math('ADD', g.math('MULTIPLY', n, 0.6), g.math('MULTIPLY', g.noise(25, 8, 0.6), 0.4)),
               g.math('MULTIPLY', crack, cracks))
    g.bump(h, bump, 0.05)
    g.out_color(col); g.out_rough(rough); g.out_metal(0.0)


def _k_concrete(g, base, p):
    _k_stone(g, base, p, 0.9, 0.35, 0.25)


def _k_asphalt(g, base, p):
    _k_stone(g, base, p, 0.92, 0.5, 0.5)


def _k_ash(g, base, p):
    n = g.noise(5, 8, 0.6)
    col = g.ramp(n, [(0.3, _shade(base, 0.75)), (0.7, _shade(base, 1.15))])
    col = _dirt(g, col, 0.5, 0.3, _shade(base, 0.4))
    g.bump(g.math('ADD', g.math('MULTIPLY', n, 0.5), g.math('MULTIPLY', g.noise(45, 6, 0.6), 0.5)), 0.25, 0.01)
    g.out_color(col); g.out_rough(0.9); g.out_metal(0.0)


def _k_sand(g, base, p):
    rip = g.wave(1.2, "BANDS", "X", distort=3, detail=2)
    col = _variation(g, base, 0.12, 2, 60)
    g.bump(g.math('ADD', g.math('MULTIPLY', rip, 0.3), g.math('MULTIPLY', g.noise(40, 4, 0.5), 0.7)), 0.3, 0.01)
    g.out_color(col); g.out_rough(0.92); g.out_metal(0.0)


def _k_soil(g, base, p):
    _k_stone(g, base, p, 0.95, 0.7, 0.1)


def _k_glass(g, base, p):
    col = _variation(g, base, 0.06, 2, 10)
    smudge = g.noise(6, 6, 0.6)
    col = _dirt(g, col, 0.35, 0.2)
    scratch = g.ramp(g.noise(50, 2, 0.5, vec=g.vec((1, 0.05, 1))), [(0.64, 0.0), (0.7, 1.0)])
    g.bump(g.math('MULTIPLY', scratch, 0.3), 0.05, 0.002)
    g.out_color(col); g.out_rough(g.mixf(g.ramp(smudge, [(0.4, 0), (0.7, 1)]), p.get("rough", 0.06), 0.25)); g.out_metal(0.0)
    g.bsdf.inputs["Coat Weight"].default_value = 0.5


def _k_ice(g, base, p):
    cr = g.ramp(g.voronoi(3, "DISTANCE_TO_EDGE", "Distance"), [(0.0, 1.0), (0.025, 0.0)])
    n = g.noise(4, 6, 0.6)
    col = g.ramp(n, [(0.3, _shade(base, 0.85)), (0.7, _shade(base, 1.1))])
    col = g.mix(g.math('MULTIPLY', cr, 0.6), col, (0.95, 0.98, 1.0))
    g.bump(g.math('ADD', g.math('MULTIPLY', n, 0.4), g.math('MULTIPLY', cr, 0.4)), 0.25, 0.02)
    g.out_color(col); g.out_rough(g.mixf(cr, 0.12, 0.5)); g.out_metal(0.0)


def _k_snow(g, base, p):
    n = g.noise(3, 8, 0.6)
    col = g.ramp(n, [(0.3, _shade(base, 0.92)), (0.7, base)])
    g.bump(g.math('ADD', g.math('MULTIPLY', n, 0.6), g.math('MULTIPLY', g.noise(35, 3, 0.5), 0.4)), 0.3, 0.02)
    g.out_color(col); g.out_rough(0.75); g.out_metal(0.0)


def _k_water(g, base, p):
    n = g.noise(2, 6, 0.6, distort=1.0)
    col = g.ramp(n, [(0.3, _shade(base, 0.8)), (0.7, _shade(base, 1.15))])
    g.bump(n, 0.2, 0.05)
    g.out_color(col); g.out_rough(0.08); g.out_metal(0.0)


def _k_plastic(g, base, p):
    col = _variation(g, base, 0.06, 3, 20)
    col = _dirt(g, col, 0.6, 0.25)
    sc = g.edge_mask(0.02)
    col = g.mix(g.math('MULTIPLY', sc, 0.3), col, _shade(base, 1.3))
    g.bump(g.noise(50, 3, 0.5), 0.04, 0.003)
    g.out_color(col); g.out_rough(g.mixf(sc, p.get("rough", 0.42), 0.65)); g.out_metal(0.0)


def _k_rubber(g, base, p):
    col = _variation(g, base, 0.1, 3, 25)
    col = _dirt(g, col, 0.5, 0.3, hex_rgb("4a4238"))
    g.bump(g.math('ADD', g.math('MULTIPLY', g.noise(30, 6, 0.6), 0.7), g.math('MULTIPLY', g.voronoi(20), 0.3)), 0.2, 0.01)
    g.out_color(col); g.out_rough(0.88); g.out_metal(0.0)


def _k_enamel(g, base, p):
    col = _variation(g, base, 0.05, 3, 20)
    col = _dirt(g, col, 0.35, 0.2)
    g.out_color(col); g.out_rough(0.28); g.out_metal(0.0)
    g.bsdf.inputs["Coat Weight"].default_value = 0.6


def _k_skin(g, base, p):
    col = _variation(g, base, 0.16, 2.5, 22)
    blot = g.ramp(g.noise(7, 6, 0.6), [(0.45, 0.0), (0.7, 1.0)])
    col = g.mix(g.math('MULTIPLY', blot, 0.3), col, _tint(base, hex_rgb("5a3a3a"), 0.4))
    veins = g.ramp(g.voronoi(6, "DISTANCE_TO_EDGE", "Distance"), [(0.0, 1.0), (0.02, 0.0)])
    col = g.mix(g.math('MULTIPLY', veins, 0.15), col, _shade(base, 0.6))
    col = _dirt(g, col, 0.55, 0.15, _shade(base, 0.35))
    pores = g.noise(40, 3, 0.5)
    g.bump(g.math('ADD', g.math('MULTIPLY', pores, 0.3), g.math('MULTIPLY', g.noise(10, 8, 0.65), 0.7)), 0.3, 0.01)
    g.out_color(col); g.out_rough(0.6); g.out_metal(0.0)
    g.bsdf.inputs["Subsurface Weight"].default_value = 0.0


def _k_fur(g, base, p):
    strands = g.noise(45, 4, 0.6, vec=g.vec((1, 1, 0.08)))
    clumps = g.noise(14, 6, 0.6, distort=0.8)
    col = g.ramp(g.math('ADD', g.math('MULTIPLY', strands, 0.5), g.math('MULTIPLY', clumps, 0.5)),
                 [(0.25, _shade(base, 0.55)), (0.55, base), (0.85, _shade(base, 1.3))])
    col = _dirt(g, col, 0.6, 0.2, _shade(base, 0.3))
    g.bump(g.math('ADD', g.math('MULTIPLY', strands, 0.6), g.math('MULTIPLY', clumps, 0.4)), 0.55, 0.02)
    g.out_color(col); g.out_rough(0.92); g.out_metal(0.0)
    g.bsdf.inputs["Sheen Weight"].default_value = 0.5


def _k_chitin(g, base, p):
    plates = g.voronoi(7, "F1", "Distance")
    edges = g.ramp(g.voronoi(7, "DISTANCE_TO_EDGE", "Distance"), [(0.0, 1.0), (0.05, 0.0)])
    col = g.ramp(plates, [(0.0, _shade(base, 1.25)), (0.6, base), (1.0, _shade(base, 0.6))])
    col = g.mix(g.math('MULTIPLY', edges, 0.6), col, _shade(base, 0.35))
    col = _dirt(g, col, 0.5, 0.2)
    g.bump(g.math('SUBTRACT', g.math('MULTIPLY', plates, -0.5), g.math('MULTIPLY', edges, 0.5)), 0.4, 0.02)
    g.out_color(col); g.out_rough(g.mixf(edges, 0.32, 0.7)); g.out_metal(0.0)
    g.bsdf.inputs["Coat Weight"].default_value = 0.4


def _k_feather(g, base, p):
    barbs = g.wave(40, "BANDS", "X", distort=1, detail=1)
    vane = g.wave(3, "BANDS", "Z", distort=2, detail=2)
    col = g.ramp(g.math('ADD', g.math('MULTIPLY', barbs, 0.3), g.math('MULTIPLY', vane, 0.7)),
                 [(0.2, _shade(base, 0.6)), (0.6, base), (0.9, _shade(base, 1.25))])
    col = _dirt(g, col, 0.4, 0.15)
    g.bump(barbs, 0.3, 0.005)
    g.out_color(col); g.out_rough(0.8); g.out_metal(0.0)
    g.bsdf.inputs["Sheen Weight"].default_value = 0.4


def _k_bone(g, base, p):
    col = _variation(g, base, 0.1, 3, 25)
    rid = g.wave(6, "BANDS", "Z", distort=3, detail=3)
    col = g.mix(g.math('MULTIPLY', rid, 0.15), col, _shade(base, 0.75))
    col = _dirt(g, col, 0.7, 0.2, hex_rgb("5a4a32"))
    g.bump(g.math('ADD', g.math('MULTIPLY', rid, 0.4), g.math('MULTIPLY', g.noise(30, 8, 0.6), 0.6)), 0.25, 0.01)
    g.out_color(col); g.out_rough(0.55); g.out_metal(0.0)


def _k_bark(g, base, p):
    fur = g.voronoi(3, "DISTANCE_TO_EDGE", "Distance", vec=g.vec((1, 1, 0.25)))
    n = g.noise(6, 8, 0.65, vec=g.vec((1, 1, 0.3)))
    h = g.math('ADD', g.math('MULTIPLY', g.ramp(fur, [(0.0, 0.0), (0.12, 1.0)]), 0.6), g.math('MULTIPLY', n, 0.4))
    col = g.ramp(h, [(0.1, _shade(base, 0.4)), (0.6, base), (1.0, _shade(base, 1.3))])
    moss = g.ramp(g.noise(2.5, 6, 0.6), [(0.6, 0.0), (0.75, 1.0)])
    col = g.mix(g.math('MULTIPLY', moss, 0.6), col, hex_rgb("4d6b3a"))
    col = _dirt(g, col, 0.5, 0.3)
    g.bump(h, 0.8, 0.06)
    g.out_color(col); g.out_rough(0.9); g.out_metal(0.0)


def _k_plant(g, base, p):
    veins = g.ramp(g.voronoi(5, "DISTANCE_TO_EDGE", "Distance"), [(0.0, 1.0), (0.03, 0.0)])
    col = _variation(g, base, 0.2, 3, 20)
    col = g.mix(g.math('MULTIPLY', veins, 0.25), col, _shade(base, 1.3))
    dead = g.ramp(g.noise(2, 5, 0.6), [(0.6, 0.0), (0.8, 1.0)])
    col = g.mix(g.math('MULTIPLY', dead, 0.4), col, hex_rgb("6b6040"))
    col = _dirt(g, col, 0.5, 0.2)
    g.bump(g.math('ADD', g.math('MULTIPLY', veins, 0.4), g.math('MULTIPLY', g.noise(30, 6, 0.6), 0.6)), 0.2, 0.01)
    g.out_color(col); g.out_rough(0.6); g.out_metal(0.0)
    g.bsdf.inputs["Sheen Weight"].default_value = 0.2


def _k_paper(g, base, p):
    fib = g.noise(40, 5, 0.6, vec=g.vec((1, 1, 0.3)))
    stains = g.ramp(g.noise(3, 6, 0.6), [(0.55, 0.0), (0.8, 1.0)])
    col = _variation(g, base, 0.06, 3, 40)
    col = g.mix(g.math('MULTIPLY', stains, 0.45), col, hex_rgb("a08a60"))
    ink = g.ramp(g.noise(5, 8, 0.7, distort=2.0), [(0.68, 0.0), (0.72, 1.0)])
    col = g.mix(g.math('MULTIPLY', ink, p.get("ink", 0.35)), col, hex_rgb("1a1820"))
    col = _dirt(g, col, 0.45, 0.2)
    g.bump(g.math('ADD', g.math('MULTIPLY', fib, 0.6), g.math('MULTIPLY', g.noise(4, 4, 0.5), 0.4)), 0.25, 0.01)
    g.out_color(col); g.out_rough(0.9); g.out_metal(0.0)


def _k_ink(g, base, p):
    n = g.noise(4, 8, 0.7, distort=2.5)
    col = g.ramp(n, [(0.3, base), (0.6, hex_rgb("2a2338")), (0.8, base)])
    g.bump(n, 0.2, 0.02)
    g.out_color(col); g.out_rough(g.mixf(g.ramp(n, [(0.4, 0), (0.6, 1)]), 0.15, 0.5)); g.out_metal(0.0)


def _k_gem(g, base, p):
    facets = g.voronoi(8, "F1", "Color")
    lum = g.voronoi(8, "F1", "Distance")
    col = g.ramp(lum, [(0.0, _shade(base, 1.4)), (0.5, base), (1.0, _shade(base, 0.5))])
    g.out_color(col); g.out_rough(p.get("rough", 0.05)); g.out_metal(0.0)
    g.bsdf.inputs["Coat Weight"].default_value = 1.0


def _k_wax(g, base, p):
    col = _variation(g, base, 0.1, 3, 15)
    drips = g.wave(2, "BANDS", "Z", distort=6, detail=2)
    g.bump(drips, 0.3, 0.02)
    g.out_color(col); g.out_rough(0.45); g.out_metal(0.0)


def _k_glow(g, base, p):
    g.out_color(base); g.out_rough(0.5); g.out_metal(0.0)
    g.bsdf.inputs["Emission Color"].default_value = (base[0], base[1], base[2], 1)
    g.bsdf.inputs["Emission Strength"].default_value = 6.0


def _k_void(g, base, p):
    g.out_color(base); g.out_rough(1.0); g.out_metal(0.0)


KINDS = {k[3:]: v for k, v in globals().items() if k.startswith("_k_")}


def material(name):
    """Get/create the procedural material for preset `name`."""
    if name not in PRESETS:
        raise ValueError(f"Unknown material preset '{name}'. Define it with materials.define(name, kind, hex, ...)")
    mname = "AKM_" + name
    m = bpy.data.materials.get(mname)
    if m is not None:
        return m
    kind, hx, params = PRESETS[name]
    m = bpy.data.materials.new(mname)
    m["ak_color"] = name
    m["ak_kind"] = kind
    base = hex_rgb(hx)
    m.diffuse_color = (base[0], base[1], base[2], 1)
    g = G(m)
    g.organic = kind in ("skin", "fur", "chitin", "feather", "plant", "bark", "wax", "ink")
    KINDS[kind](g, base, params)
    return m
