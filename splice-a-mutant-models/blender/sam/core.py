"""
Grow a Mutant - model kit core library.

Everything is built procedurally with bmesh so the whole kit can be rebuilt
from this source in any Blender 4.2+ / 5.x.

Conventions
-----------
* 1 Blender unit = 1 Roblox stud.
* Z is up, the FRONT of every model faces -Y (Blender's Front view).
* Every model stands on the ground plane (z = 0), centred on the origin.
* Colours come from ONE shared palette texture (palette texturing): every
  face's UVs point at the centre of a flat colour swatch. In Roblox that means
  one tiny texture for the whole game, and aura variants are a texture swap.
* Parts that need a special Roblox material are split into their own mesh and
  named with a suffix the Roblox fix-up script understands:
      <Group>                       palette-textured, SmoothPlastic
      <Group>__Neon_<Colour>        Material = Neon, Colour = palette colour
      <Group>__Glass_<Colour>_<NN>  Material = Glass, Transparency = NN / 100
"""
import bpy
import bmesh
import math
import os
import colorsys
from mathutils import Vector, Matrix, Euler, Quaternion
from mathutils.bvhtree import BVHTree

# --------------------------------------------------------------------------
# Palette
# --------------------------------------------------------------------------
PALETTE = [
    # neutrals / faces
    ("EyeWhite", "#FFFFFF"), ("Pupil", "#231A30"), ("Cream", "#FFF4DC"), ("OffWhite", "#F3F0E8"),
    ("LightGrey", "#D8DEE6"), ("Grey", "#A9B3C1"), ("DarkGrey", "#5E6778"), ("Charcoal", "#363C4A"),
    ("Mouth", "#5B2338"), ("Tongue", "#FF7B93"), ("Blush", "#FF9DB5"), ("Black", "#1A1A22"),
    # lab
    ("LabWhite", "#EEF4F7"), ("LabTeal", "#46C2C6"), ("LabTealDark", "#2A8E9B"), ("LabTealLight", "#9FE6E6"),
    ("Steel", "#B9C6D2"), ("SteelDark", "#7F8E9E"), ("Hazard", "#FFD23F"), ("Screen", "#1F2B3A"),
    ("ScreenGlow", "#6BFFB8"), ("Rubber", "#4A4F5C"),
    # wood
    ("WoodLight", "#E2AE72"), ("Wood", "#C2844C"), ("WoodDark", "#8C5A33"),
    # nature
    ("Grass", "#7FD35B"), ("GrassDark", "#55AE3F"), ("Leaf", "#62C653"), ("LeafDark", "#3E9442"),
    ("LeafLight", "#A6E66F"), ("Dirt", "#B07A4C"), ("DirtDark", "#8A5B36"), ("Path", "#EBD7A9"),
    ("Stone", "#C2BDB1"), ("StoneDark", "#959084"), ("Water", "#6CCBFF"), ("Sand", "#F4DFA6"),
    # creatures
    ("SlimeMint", "#7BE8B3"), ("SlimeMintDark", "#4FCB92"), ("SlimeMintLight", "#C2F9DF"),
    ("Lilac", "#C7A6F7"), ("LilacDark", "#9F7CE6"), ("LilacLight", "#E8DAFF"),
    ("Coral", "#FF8B6A"), ("CoralDark", "#E9634B"), ("Peach", "#FFD3B4"),
    ("Frog", "#8EDB5C"), ("FrogDark", "#5FB942"), ("FrogBelly", "#EEF9BC"),
    ("Plum", "#9A86DA"), ("PlumDark", "#6E59B4"), ("PlumLight", "#D7CAF7"),
    ("Worm", "#FFB0BE"), ("WormDark", "#F07C96"), ("WormLight", "#FFDCE2"),
    ("Axo", "#FFC6DC"), ("AxoDark", "#FF8CBA"), ("Gill", "#FF5FA8"),
    # accents
    ("Yellow", "#FFD84A"), ("Gold", "#F7BC2F"), ("GoldDark", "#D8901C"), ("GoldLight", "#FFE58A"),
    ("Orange", "#FF9E40"), ("OrangeDark", "#E57A14"), ("Red", "#FF5B5B"), ("RedDark", "#D63C46"),
    ("Pink", "#FF8CC6"), ("HotPink", "#FF4FA0"), ("Blue", "#5BB8FF"), ("BlueDark", "#3A82DB"),
    ("Sky", "#AEE3FF"), ("Cyan", "#5CF2F2"), ("Purple", "#A86BFF"), ("PurpleDark", "#6B3FC2"),
    ("Violet", "#C79BFF"), ("Magenta", "#E44BFF"), ("Lime", "#B5F23D"), ("Green", "#4CD66A"),
    ("GreenDark", "#2FA352"), ("Teal", "#2EC4B6"), ("Brown", "#9B6A43"), ("Tan", "#E8C99B"),
    # special / trait / aura
    ("VoidBlack", "#231536"), ("VoidPurple", "#4B2380"), ("ToxicGreen", "#86FF3D"), ("ToxicDark", "#3FA81E"),
    ("IceBlue", "#9ADFFF"), ("Ice", "#DDF6FF"), ("Snow", "#F7FCFF"), ("Pumpkin", "#FF9530"),
    ("PumpkinDark", "#E0700E"), ("Stem", "#5E9E3A"), ("Crystal", "#7FF0FF"), ("CrystalDark", "#39C3E6"),
    ("CrystalPink", "#F7A8FF"), ("MushroomRed", "#FF5C61"), ("Bronze", "#D58B4A"), ("Silver", "#D3DCE6"),
    ("Navy", "#2A3670"), ("NavyDark", "#151B3D"), ("Star", "#FFF3A6"), ("Bubble", "#A8FF7A"),
    ("GlassTint", "#D6F7FF"), ("SlimeGreen", "#9DF26B"), ("Biomass", "#7DFF6A"), ("BiomassDark", "#3CC24A"),
    ("DNA", "#6FE7FF"), ("DNAPink", "#FF7AD9"), ("Velvet", "#D2304F"), ("VelvetDark", "#9E1F3A"),
    # v0.3 cool-creature style: deep body colours (main / dark / light) + bone, claw and neon accents
    ("Bone", "#E9E2CF"), ("BoneDark", "#B8AC8E"), ("Claw", "#2B2633"), ("Gum", "#7A1F35"),
    ("Maw", "#2A0D18"), ("Obsidian", "#17151C"), ("ObsidianLight", "#34303D"), ("Ash", "#4A4552"),
    ("NeonGreen", "#39FF88"), ("NeonCyan", "#2EF2FF"), ("NeonPink", "#FF3DB8"), ("NeonOrange", "#FF7A1A"),
    ("NeonPurple", "#B04DFF"), ("NeonRed", "#FF2846"), ("NeonYellow", "#FFE83D"), ("NeonBlue", "#3D7BFF"),
    ("NeonMint", "#3DFFB5"), ("NeonGold", "#FFC93D"), ("NeonWhite", "#F4F7FF"), ("NeonMagenta", "#FF00D4"),
    ("Ooze", "#1E8A50"), ("OozeDark", "#0E4A2B"), ("OozeLight", "#58C98B"),
    ("Carapace", "#2C3D70"), ("CarapaceDark", "#161F40"), ("CarapaceLight", "#5673BE"),
    ("Rat", "#6E6574"), ("RatDark", "#3F3946"), ("RatLight", "#A89DAB"), ("RatSkin", "#C98D96"),
    ("Nudi", "#40287F"), ("NudiDark", "#231552"), ("NudiLight", "#7C5DE0"),
    ("Sandstone", "#B96A2C"), ("SandstoneDark", "#743C15"), ("SandstoneLight", "#E4A563"),
    ("Crimson", "#B8302C"), ("CrimsonDark", "#741B1A"), ("CrimsonLight", "#E46B55"),
    ("Rose", "#D9467C"), ("RoseDark", "#952352"), ("RoseLight", "#FF8DB6"),
    ("Widow", "#221D2E"), ("WidowDark", "#110E18"), ("WidowLight", "#463E5C"),
    ("Dart", "#1F6FD0"), ("DartDark", "#103F7C"), ("DartLight", "#63A6FF"),
    ("Mantis", "#5BA62F"), ("MantisDark", "#33681A"), ("MantisLight", "#A3DA5E"),
    ("Shark", "#4A6683"), ("SharkDark", "#2B3E55"), ("SharkLight", "#C7D3DD"),
    ("Vamp", "#3B2C52"), ("VampDark", "#211832"), ("VampLight", "#6C5592"), ("Membrane", "#7B2C4C"),
    ("Dire", "#3B414F"), ("DireDark", "#20242E"), ("DireLight", "#8891A4"),
    ("Dune", "#C49556"), ("DuneDark", "#855E31"), ("DuneLight", "#EBD09E"),
    ("Frost", "#DCE6EE"), ("FrostDark", "#93A7BA"), ("FrostLight", "#F7FBFF"),
    ("Abyss", "#5A2B70"), ("AbyssDark", "#331840"), ("AbyssLight", "#9D5CBA"),
    ("Talon", "#B98439"), ("TalonDark", "#77511F"), ("TalonLight", "#F1E4C6"),
    ("Hydra", "#2C7B5A"), ("HydraDark", "#174835"), ("HydraLight", "#7CC8A0"),
    ("Spirit", "#F1F1F6"), ("SpiritDark", "#B1B1C5"), ("SpiritRed", "#D92E3C"),
    ("Steed", "#E9EBF4"), ("SteedDark", "#A6ADC6"), ("Royal", "#2A44A8"), ("RoyalDark", "#16266B"),
    ("RoyalLight", "#6D8CFF"), ("Wraith", "#16131F"), ("WraithDark", "#0A0910"), ("WraithLight", "#2C2639"),
    ("Infernal", "#A21C2A"), ("InfernalDark", "#5E0E18"), ("InfernalLight", "#D84B4B"),
    ("Seraph", "#F3F0E4"), ("SeraphDark", "#C8BE9F"), ("Blaze", "#DF4A1B"), ("BlazeDark", "#992510"),
    ("BlazeLight", "#FF9C3E"), ("Lunar", "#D8DBEF"), ("LunarDark", "#8A8EB6"), ("Night", "#1E2558"),
    ("NightDark", "#111638"), ("Starwhale", "#1E2B6C"), ("StarwhaleDark", "#101845"),
    ("StarwhaleLight", "#3E58B8"), ("Nebula", "#2C1352"), ("NebulaDark", "#170A2E"),
    ("NebulaLight", "#6A2DB8"), ("Titan", "#262A38"), ("TitanDark", "#14161F"), ("TitanLight", "#454B63"),
    ("Aurum", "#D9A21E"), ("AurumDark", "#8A5F0C"), ("AurumLight", "#FFE08A"),
    ("Glitch", "#101014"), ("GlitchGrey", "#2A2A33"),
    # --- world redesign (v0.4 world): an overgrown bio-lab outpost. Mid values so the creatures and
    # the neon accents stand out; appended at the end so no older swatch moves.
    ("Slab", "#B5AFA4"), ("SlabDark", "#8B857B"), ("SlabLight", "#D3CEC3"),
    ("Graphite", "#3C4351"), ("GraphiteDark", "#272C36"),
    ("Panel", "#DED8CA"), ("PanelDark", "#B5AD9C"),
    ("Verdigris", "#2E7D78"), ("VerdigrisLight", "#5BA89F"),
    ("Moss", "#4E8A44"), ("MossDark", "#34642F"), ("MossLight", "#7BAF5B"),
    ("Basalt", "#464B55"), ("BasaltDark", "#2D3139"), ("BasaltLight", "#6B717C"),
    ("Shore", "#CFBD90"), ("ShoreDark", "#A6936A"),
    ("Timber", "#7B5B41"), ("TimberDark", "#523C2B"),
    ("Frond", "#3F7B54"), ("FrondDark", "#285339"),
    ("Cap", "#5B3E7C"), ("CapLight", "#9C72C9"), ("Stalk", "#CFC6AE"),
    ("Rust", "#9A5A3A"), ("Brass", "#B8913F"), ("BrassDark", "#7E6127"),
    ("GlassGreen", "#7FE0B0"),
]
PALETTE_INDEX = {n: i for i, (n, _) in enumerate(PALETTE)}
GRID = 16          # 16 x 16 swatches
TEX_SIZE = 512     # 32 px per swatch
assert len(PALETTE) <= GRID * GRID

# swatches that keep their colour in every aura variant (faces stay readable)
AURA_KEEP = {"EyeWhite", "Pupil", "Mouth", "Tongue", "Black"}


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def color_rgb(name):
    return hex_rgb(PALETTE[PALETTE_INDEX[name]][1])


def swatch_uv(name):
    if name not in PALETTE_INDEX:
        raise KeyError("Unknown palette colour: %s" % name)
    i = PALETTE_INDEX[name]
    cx, cy = i % GRID, i // GRID
    return ((cx + 0.5) / GRID, 1.0 - (cy + 0.5) / GRID)


def srgb_to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


# ---- aura palette variants -------------------------------------------------
def _lum(rgb):
    return 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]


def _ramp(stops, t):
    t = max(0.0, min(1.0, t))
    n = len(stops) - 1
    i = min(int(t * n), n - 1)
    f = t * n - i
    a, b = stops[i], stops[i + 1]
    return tuple(a[k] + (b[k] - a[k]) * f for k in range(3))


AURA_RAMPS = {
    "Gold":   [(0.55, 0.32, 0.05), (0.97, 0.73, 0.16), (1.00, 0.94, 0.58)],
    "Toxic":  [(0.10, 0.36, 0.06), (0.46, 0.96, 0.22), (0.86, 1.00, 0.56)],
    "Void":   [(0.10, 0.04, 0.18), (0.38, 0.14, 0.64), (0.88, 0.50, 1.00)],
    "Cosmic": [(0.08, 0.08, 0.30), (0.40, 0.32, 0.95), (0.62, 0.95, 1.00)],
    "Diamond": [(0.16, 0.40, 0.58), (0.52, 0.86, 1.00), (0.94, 1.00, 1.00)],
    "Shadow": [(0.05, 0.04, 0.11), (0.29, 0.20, 0.50), (0.72, 0.60, 0.95)],
}


def aura_color(rgb, aura, frame=0, name=""):
    if aura == "Normal" or name in AURA_KEEP:
        return rgb
    L = _lum(rgb)
    if aura == "Rainbow":
        h, s, v = colorsys.rgb_to_hsv(*rgb)
        return colorsys.hsv_to_rgb((frame / 6.0 + 0.12 * h) % 1.0, 0.62, 0.62 + 0.38 * L)
    return _ramp(AURA_RAMPS[aura], 0.18 + 0.82 * L)


AURA_TEXTURES = ["Normal", "Gold", "Diamond", "Shadow", "Toxic", "Void", "Cosmic"] + ["Rainbow%d" % i for i in range(1, 7)]


def palette_pixels(aura="Normal"):
    frame = 0
    if aura.startswith("Rainbow"):
        frame = int(aura[7:]) - 1
        aura = "Rainbow"
    px = [0.0] * (TEX_SIZE * TEX_SIZE * 4)
    cell = TEX_SIZE // GRID
    for i in range(GRID * GRID):
        if i < len(PALETTE):
            name, hx = PALETTE[i]
            rgb = aura_color(hex_rgb(hx), aura, frame, name)
        else:
            rgb = (1.0, 0.0, 1.0)  # unused = magenta
        cx, cy = i % GRID, i // GRID
        # Blender image rows start at the bottom
        y0 = TEX_SIZE - (cy + 1) * cell
        for y in range(y0, y0 + cell):
            row = y * TEX_SIZE
            for x in range(cx * cell, cx * cell + cell):
                o = (row + x) * 4
                px[o] = rgb[0]; px[o + 1] = rgb[1]; px[o + 2] = rgb[2]; px[o + 3] = 1.0
    return px


def save_palette_textures(folder):
    os.makedirs(folder, exist_ok=True)
    paths = {}
    for aura in AURA_TEXTURES:
        img = bpy.data.images.new("Palette_%s" % aura, TEX_SIZE, TEX_SIZE, alpha=False)
        img.pixels.foreach_set(palette_pixels(aura))
        path = os.path.join(folder, "Palette_%s.png" % aura)
        img.filepath_raw = path
        img.file_format = "PNG"
        img.save()
        paths[aura] = path
        if aura != "Normal":
            bpy.data.images.remove(img)
    return paths


# --------------------------------------------------------------------------
# Materials
# --------------------------------------------------------------------------
_MATS = {}
PALETTE_IMAGE_PATH = None


def _bsdf(mat):
    try:
        mat.use_nodes = True
    except Exception:
        pass
    nt = mat.node_tree
    for n in nt.nodes:
        if n.type == "BSDF_PRINCIPLED":
            return nt, n
    return nt, nt.nodes.new("ShaderNodeBsdfPrincipled")


def _set_in(node, name, value):
    if name in node.inputs:
        node.inputs[name].default_value = value


def get_material(cls, color=None, alpha=1.0):
    key = (cls, color, round(alpha, 2))
    if key in _MATS:
        return _MATS[key]
    if cls == "paint":
        mat = bpy.data.materials.new("SAM_Palette")
        nt, b = _bsdf(mat)
        tex = nt.nodes.new("ShaderNodeTexImage")
        img = bpy.data.images.get("Palette_Normal")
        if img is None and PALETTE_IMAGE_PATH and os.path.exists(PALETTE_IMAGE_PATH):
            img = bpy.data.images.load(PALETTE_IMAGE_PATH)
        tex.image = img
        tex.interpolation = "Closest"
        tex.location = (-400, 200)
        nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
        _set_in(b, "Roughness", 0.55)
        _set_in(b, "Specular IOR Level", 0.35)
    elif cls == "neon":
        mat = bpy.data.materials.new("SAM_Neon_%s" % color)
        nt, b = _bsdf(mat)
        rgb = color_rgb(color)
        lin = tuple(srgb_to_linear(c) for c in rgb) + (1.0,)
        _set_in(b, "Base Color", lin)
        _set_in(b, "Emission Color", lin)
        _set_in(b, "Emission Strength", 2.2)
        mat.diffuse_color = lin
    elif cls == "glass":
        mat = bpy.data.materials.new("SAM_Glass_%s_%02d" % (color, int(round(alpha * 100))))
        nt, b = _bsdf(mat)
        rgb = color_rgb(color)
        lin = tuple(srgb_to_linear(c) for c in rgb) + (1.0,)
        _set_in(b, "Base Color", lin)
        _set_in(b, "Alpha", alpha)
        _set_in(b, "Roughness", 0.08)
        _set_in(b, "Specular IOR Level", 0.8)
        mat.diffuse_color = lin[:3] + (alpha,)
        for attr, val in (("surface_render_method", "BLENDED"), ("blend_method", "BLEND")):
            if hasattr(mat, attr):
                try:
                    setattr(mat, attr, val)
                except Exception:
                    pass
    else:
        raise ValueError(cls)
    _MATS[key] = mat
    return mat


# --------------------------------------------------------------------------
# Math helpers
# --------------------------------------------------------------------------
def V(*a):
    if len(a) == 1:
        return Vector(a[0])
    return Vector(a)


def as_mat3(rot):
    """rot: None | (rx, ry, rz) degrees XYZ euler | Matrix | Quaternion"""
    if rot is None:
        return Matrix.Identity(3)
    if isinstance(rot, Matrix):
        return rot.to_3x3()
    if isinstance(rot, Quaternion):
        return rot.to_matrix()
    return Euler(tuple(math.radians(a) for a in rot), "XYZ").to_matrix()


def align(direction, roll=0.0):
    """Rotation that maps +Z onto `direction` (optional roll in degrees about it)."""
    d = Vector(direction).normalized()
    m = Vector((0, 0, 1)).rotation_difference(d).to_matrix()
    if roll:
        m = Matrix.Rotation(math.radians(roll), 3, d) @ m
    return m


def look_rot(forward, up=(0, 0, 1)):
    """Rotation whose local -Y points along `forward` and +Z roughly along `up`
    (i.e. orient something modelled facing front)."""
    f = Vector(forward).normalized()
    u = Vector(up)
    x = (-f).cross(u)
    if x.length < 1e-6:
        x = Vector((1, 0, 0))
    x.normalize()
    y = -f
    z = x.cross(y).normalized()
    return Matrix((x, y, z)).transposed()


def bezier(p0, p1, p2, p3, n=12):
    p0, p1, p2, p3 = map(Vector, (p0, p1, p2, p3))
    out = []
    for i in range(n + 1):
        t = i / n
        a = (1 - t)
        out.append(a * a * a * p0 + 3 * a * a * t * p1 + 3 * a * t * t * p2 + t * t * t * p3)
    return out


def catmull(points, n=6):
    """Smooth curve through all control points."""
    pts = [Vector(p) for p in points]
    if len(pts) < 3:
        return pts
    ext = [pts[0] + (pts[0] - pts[1])] + pts + [pts[-1] + (pts[-1] - pts[-2])]
    out = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(pts[-1])
    return out


def lerp(a, b, t):
    return a + (b - a) * t


def smoothstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def star_poly(r_out, r_in, n=5, rot=90.0):
    pts = []
    for i in range(n * 2):
        a = math.radians(rot) + math.pi * i / n
        r = r_out if i % 2 == 0 else r_in
        pts.append((math.cos(a) * r, math.sin(a) * r))
    return pts


def circle_poly(r, n=24, sx=1.0, sy=1.0):
    return [(math.cos(2 * math.pi * i / n) * r * sx, math.sin(2 * math.pi * i / n) * r * sy) for i in range(n)]


def rounded_rect_poly(w, h, r, seg=5):
    r = min(r, w / 2 - 1e-4, h / 2 - 1e-4)
    pts = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90),
                       (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for i in range(seg + 1):
            a = math.radians(a0 + 90 * i / seg)
            pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    return pts


def heart_poly(s=1.0, n=28):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((x / 17.0 * s, y / 17.0 * s))
    return pts


# --------------------------------------------------------------------------
# Raw bmesh generators (geometry around the origin)
# --------------------------------------------------------------------------
def _bm_lathe(profile, segs, cap_bottom=True, cap_top=True):
    bm = bmesh.new()
    rings = []
    for r, z in profile:
        if r < 1e-6:
            rings.append([bm.verts.new((0, 0, z))])
        else:
            rings.append([bm.verts.new((math.cos(2 * math.pi * i / segs) * r,
                                        math.sin(2 * math.pi * i / segs) * r, z)) for i in range(segs)])
    for a, b in zip(rings[:-1], rings[1:]):
        if len(a) == 1 and len(b) == 1:
            continue
        if len(a) == 1:
            for i in range(segs):
                bm.faces.new((a[0], b[i], b[(i + 1) % segs]))
        elif len(b) == 1:
            for i in range(segs):
                bm.faces.new((a[i], a[(i + 1) % segs], b[0]))
        else:
            for i in range(segs):
                bm.faces.new((a[i], a[(i + 1) % segs], b[(i + 1) % segs], b[i]))
    if cap_bottom and len(rings[0]) > 1:
        bm.faces.new(list(reversed(rings[0])))
    if cap_top and len(rings[-1]) > 1:
        bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def _bm_tube(points, radii, sides=12, caps=True, sx=1.0, sy=1.0, twist=0.0):
    pts = [Vector(p) for p in points]
    n = len(pts)
    if not hasattr(radii, "__len__"):
        radii = [radii] * n
    tangents = []
    for i in range(n):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == n - 1:
            t = pts[-1] - pts[-2]
        else:
            t = (pts[i + 1] - pts[i - 1])
        tangents.append(t.normalized())
    # parallel-transport frame
    t0 = tangents[0]
    ref = Vector((0, 0, 1)) if abs(t0.z) < 0.9 else Vector((1, 0, 0))
    nrm = t0.cross(ref).normalized()
    frames = []
    for i in range(n):
        if i > 0:
            q = tangents[i - 1].rotation_difference(tangents[i])
            nrm = (q @ nrm)
            nrm = (nrm - tangents[i] * nrm.dot(tangents[i])).normalized()
        frames.append((nrm.copy(), tangents[i].cross(nrm).normalized()))
    bm = bmesh.new()
    rings = []
    for i in range(n):
        r = radii[i]
        if r < 1e-5:
            rings.append([bm.verts.new(pts[i])])
            continue
        nx, ny = frames[i]
        ring = []
        tw = math.radians(twist) * i / max(1, n - 1)
        for s in range(sides):
            a = 2 * math.pi * s / sides + tw
            ring.append(bm.verts.new(pts[i] + (nx * math.cos(a) * sx + ny * math.sin(a) * sy) * r))
        rings.append(ring)
    for a, b in zip(rings[:-1], rings[1:]):
        if len(a) == 1 and len(b) == 1:
            continue
        if len(a) == 1:
            for s in range(sides):
                bm.faces.new((a[0], b[(s + 1) % sides], b[s]))
        elif len(b) == 1:
            for s in range(sides):
                bm.faces.new((a[s], a[(s + 1) % sides], b[0]))
        else:
            for s in range(sides):
                bm.faces.new((a[s], a[(s + 1) % sides], b[(s + 1) % sides], b[s]))
    if caps:
        if len(rings[0]) > 1:
            bm.faces.new(list(reversed(rings[0])))
        if len(rings[-1]) > 1:
            bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def _bm_torus(R, r, segs=32, rsegs=12):
    bm = bmesh.new()
    rings = []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        c, s = math.cos(a), math.sin(a)
        ring = []
        for j in range(rsegs):
            b = 2 * math.pi * j / rsegs
            rr = R + r * math.cos(b)
            ring.append(bm.verts.new((c * rr, s * rr, r * math.sin(b))))
        rings.append(ring)
    for i in range(segs):
        a, b = rings[i], rings[(i + 1) % segs]
        for j in range(rsegs):
            bm.faces.new((a[j], b[j], b[(j + 1) % rsegs], a[(j + 1) % rsegs]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def _bm_extrude(poly, depth):
    bm = bmesh.new()
    bot = [bm.verts.new((x, y, -depth / 2)) for x, y in poly]
    top = [bm.verts.new((x, y, depth / 2)) for x, y in poly]
    n = len(poly)
    # ensure CCW
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
    if area < 0:
        bot.reverse(); top.reverse()
    f_top = bm.faces.new(top)
    f_bot = bm.faces.new(list(reversed(bot)))
    for i in range(n):
        bm.faces.new((bot[i], bot[(i + 1) % n], top[(i + 1) % n], top[i]))
    bm.normal_update()
    bmesh.ops.triangulate(bm, faces=[f_top, f_bot], quad_method="BEAUTY", ngon_method="EAR_CLIP")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def _bevel_edges(bm, edges, offset, segments):
    if offset <= 0 or not edges:
        return
    bmesh.ops.bevel(bm, geom=list(edges), offset=offset, offset_type="OFFSET", segments=segments,
                    profile=0.5, affect="EDGES", clamp_overlap=True)


# --------------------------------------------------------------------------
# Model registry
# --------------------------------------------------------------------------
MODELS = {}       # name -> spec
ORDER = []


def model(name, category, desc=""):
    """Decorator: register a model builder  fn(m: Builder)."""
    def deco(fn):
        if name not in MODELS:
            ORDER.append(name)
        MODELS[name] = dict(name=name, fn=fn, category=category, desc=desc, module=fn.__module__)
        return fn
    return deco


def clear_registry(module_prefix=None):
    for n in list(MODELS):
        if module_prefix is None or MODELS[n]["module"].startswith(module_prefix):
            del MODELS[n]
            ORDER.remove(n)


# --------------------------------------------------------------------------
# Builder
# --------------------------------------------------------------------------
class Builder:
    """Collects primitive parts for one model, then joins them per group and
    material class. All primitives are baked into world space (identity
    object transforms)."""

    def __init__(self, name, collection):
        self.name = name
        self.coll = collection
        self.parts = []
        self.group = name
        self.objects = []      # final joined objects
        self.meta = {}
        self.max_bseg = None   # world models cap bevel segments at 1 (lighter meshes, same chunky look)

    # -- bookkeeping -----------------------------------------------------
    def set_group(self, group):
        self.group = group

    def _emit(self, bm, color, cls="paint", alpha=1.0, smooth=True, sharp=None, name=None):
        for key in list(bm.loops.layers.uv.keys()):
            bm.loops.layers.uv.remove(bm.loops.layers.uv[key])
        uvl = bm.loops.layers.uv.new("UVMap")
        u, v = swatch_uv(color)
        for f in bm.faces:
            f.smooth = smooth
            for l in f.loops:
                l[uvl].uv = (u, v)
        if smooth and sharp is not None:
            lim = math.radians(sharp)
            for e in bm.edges:
                if len(e.link_faces) == 2 and e.calc_face_angle(0.0) > lim:
                    e.smooth = False
        nm = name or "%s_part" % self.group
        me = bpy.data.meshes.new(nm)
        bm.to_mesh(me)
        bm.free()
        ob = bpy.data.objects.new(nm, me)
        self.coll.objects.link(ob)
        ob["sam_group"] = self.group
        ob["sam_cls"] = cls
        ob["sam_color"] = color
        ob["sam_alpha"] = float(alpha)
        self.parts.append(ob)
        return ob

    @staticmethod
    def _xf(bm, loc=(0, 0, 0), rot=None, scale=None):
        M = Matrix.Translation(Vector(loc)) @ as_mat3(rot).to_4x4()
        if scale is not None:
            if not hasattr(scale, "__len__"):
                scale = (scale, scale, scale)
            S = Matrix.Diagonal(Vector(scale)).to_4x4()
            M = M @ S
        bmesh.ops.transform(bm, matrix=M, verts=bm.verts)

    # -- primitives ------------------------------------------------------
    def sphere(self, loc, r, color, rot=None, segs=24, rings=14, cls="paint", alpha=1.0,
               smooth=True, cut_below=None):
        """Sphere / ellipsoid centred on loc. r = radius or (rx, ry, rz)."""
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0)
        sc = r if hasattr(r, "__len__") else (r, r, r)
        self._xf(bm, loc, rot, sc)
        if cut_below is not None:
            self._cut_below(bm, cut_below)
        return self._emit(bm, color, cls, alpha, smooth)

    def ico(self, loc, r, color, rot=None, subdiv=1, cls="paint", alpha=1.0, smooth=False):
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1.0)
        sc = r if hasattr(r, "__len__") else (r, r, r)
        self._xf(bm, loc, rot, sc)
        return self._emit(bm, color, cls, alpha, smooth, sharp=None if smooth else None)

    def box(self, loc, size, color, rot=None, bevel=0.12, bseg=2, cls="paint", alpha=1.0, sharp=50):
        """Box centred on loc with size (x, y, z); rounded edges by default."""
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
        b = min(bevel, min(size) * 0.45)
        if self.max_bseg:
            bseg = min(bseg, self.max_bseg)
        _bevel_edges(bm, bm.edges, b, bseg)
        self._xf(bm, loc, rot)
        return self._emit(bm, color, cls, alpha, True, sharp=sharp)

    def cyl(self, loc, r, h, color, r2=None, rot=None, segs=24, bevel=0.0, bseg=2, cap=True,
            cls="paint", alpha=1.0, sharp=50, smooth=True):
        """Cylinder/cone whose BASE centre is loc, extending h along local +Z."""
        bm = bmesh.new()
        r2 = r if r2 is None else r2
        bmesh.ops.create_cone(bm, cap_ends=cap, cap_tris=False, segments=segs, radius1=r,
                              radius2=max(r2, 0.0), depth=h)
        bmesh.ops.translate(bm, vec=Vector((0, 0, h / 2)), verts=bm.verts)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
        if bevel > 0 and cap:
            bm.normal_update()
            edges = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_length() > 1e-5
                     and any(abs(f.normal.z) > 0.99 for f in e.link_faces)
                     and any(abs(f.normal.z) < 0.99 for f in e.link_faces)]
            _bevel_edges(bm, edges, min(bevel, h * 0.45, max(r, r2) * 0.45),
                         min(bseg, self.max_bseg) if self.max_bseg else bseg)
        self._xf(bm, loc, rot)
        return self._emit(bm, color, cls, alpha, smooth, sharp=sharp)

    def cone(self, loc, r, h, color, **kw):
        kw.setdefault("segs", 16)
        return self.cyl(loc, r, h, color, r2=0.0, **kw)

    def torus(self, loc, R, r, color, rot=None, segs=32, rsegs=12, scale=None, cls="paint",
              alpha=1.0, smooth=True):
        bm = _bm_torus(R, r, segs, rsegs)
        self._xf(bm, loc, rot, scale)
        return self._emit(bm, color, cls, alpha, smooth)

    def lathe(self, profile, color, loc=(0, 0, 0), rot=None, segs=24, cls="paint", alpha=1.0,
              smooth=True, sharp=None, scale=None, cap_bottom=True, cap_top=True):
        """Revolve a (radius, z) profile (bottom -> top) around local Z."""
        bm = _bm_lathe(profile, segs, cap_bottom, cap_top)
        self._xf(bm, loc, rot, scale)
        return self._emit(bm, color, cls, alpha, smooth, sharp=sharp)

    def tube(self, points, radius, color, sides=12, caps=True, sx=1.0, sy=1.0, cls="paint",
             alpha=1.0, smooth=True, sharp=None, twist=0.0):
        """Sweep a circle along points (world space). radius: scalar or per point."""
        bm = _bm_tube(points, radius, sides, caps, sx, sy, twist)
        return self._emit(bm, color, cls, alpha, smooth, sharp=sharp)

    def extrude(self, poly, depth, color, loc=(0, 0, 0), rot=None, bevel=0.0, bseg=1,
                cls="paint", alpha=1.0, sharp=40, scale=None):
        """Extrude a 2D polygon (local XY) by depth along local Z (centred)."""
        bm = _bm_extrude(poly, depth)
        if bevel > 0:
            edges = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-6
                     and len(e.link_faces) == 2
                     and any(abs(f.normal.z) > 0.9 for f in e.link_faces)
                     and any(abs(f.normal.z) < 0.1 for f in e.link_faces)]
            _bevel_edges(bm, edges, min(bevel, depth * 0.45), bseg)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        self._xf(bm, loc, rot, scale)
        return self._emit(bm, color, cls, alpha, bevel > 0, sharp=sharp)

    def star(self, loc, r_out, depth, color, r_in=None, n=5, rot=None, bevel=0.0, **kw):
        return self.extrude(star_poly(r_out, r_in or r_out * 0.48, n), depth, color, loc, rot,
                            bevel=bevel, **kw)

    def crystal(self, loc, r, h, color, rot=None, sides=6, tip=0.32, cls="paint", alpha=1.0):
        prof = [(r * 0.75, -0.05 * h), (r, h * 0.12), (r * 0.92, h * (1 - tip)), (0, h)]
        bm = _bm_lathe(prof, sides, True, False)
        self._xf(bm, loc, rot)
        return self._emit(bm, color, cls, alpha, smooth=False)

    def text(self, string, loc, size, depth, color, rot=(90, 0, 0), bevel=0.03, align_x="CENTER",
             align_y="CENTER", font=None, offset=0.0, cls="paint", alpha=1.0):
        """Chunky 3D text. Default rot stands the text up facing the front (-Y)."""
        cu = bpy.data.curves.new("txt", "FONT")
        cu.body = string
        cu.size = size
        cu.extrude = depth / 2
        cu.bevel_depth = bevel
        cu.bevel_resolution = 1
        cu.offset = offset
        cu.resolution_u = 4
        cu.align_x = align_x
        cu.align_y = align_y
        f = font or _default_font()
        if f:
            cu.font = f
        ob = bpy.data.objects.new("txt", cu)
        self.coll.objects.link(ob)
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
        bpy.data.objects.remove(ob)
        bpy.data.curves.remove(cu)
        bm = bmesh.new()
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        bm.normal_update()
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4],
                              quad_method="BEAUTY", ngon_method="EAR_CLIP")
        self._xf(bm, loc, rot)
        return self._emit(bm, color, cls, alpha, smooth=False)

    # -- composites --------------------------------------------------------
    def eye(self, center, r, look=(0, -1, 0), up=(0, 0, 1), pupil="Pupil", pupil_size=0.62,
            shine=True, sclera="EyeWhite", lid=None, style="cute", iris="NeonYellow", tilt=0.0,
            lid_color=None):
        """style="cute": big round eye (white sclera, large pupil, two highlights).
        style="slit": small almond eye, glowing (Neon) iris, thin vertical slit pupil, one glint.
        style="glow": small almond eye that is all glow (Neon), with a hot white core.
        tilt (degrees) turns the almond about the look axis: + raises the outer corner
        (pass sx * tilt so both eyes slant toward the nose = a fierce look).
        lid_color: palette colour of a heavy upper lid that cuts the top of the eye."""
        c = Vector(center)
        d = Vector(look).normalized()
        u = Vector(up)
        side = d.cross(u).normalized()
        u = side.cross(d).normalized()
        if style in ("slit", "glow"):
            R = Matrix.Rotation(math.radians(tilt), 3, d)
            sd, uu = R @ side, R @ u
            M = Matrix((sd, uu, d)).transposed()        # local X = side, Y = up, Z = look
            self.sphere(c, (r * 1.22, r * 0.66, r * 0.62), "Pupil", rot=M, segs=18, rings=10)
            self.sphere(c + d * (r * 0.1), (r * 1.08, r * 0.54, r * 0.56), iris, rot=M, cls="neon",
                        segs=18, rings=10)
            if style == "slit":
                self.sphere(c + d * (r * 0.5), (r * 0.12, r * 0.46, r * 0.14), "Pupil", rot=M,
                            segs=10, rings=8)
            else:
                self.sphere(c + d * (r * 0.42), (r * 0.5, r * 0.2, r * 0.24), "NeonWhite", rot=M,
                            cls="neon", segs=12, rings=8)
            if shine:
                self.sphere(c + d * (r * 0.58) + uu * (r * 0.2) - sd * (r * 0.42), r * 0.11, "EyeWhite",
                            segs=8, rings=4)
            if lid_color:
                # heavy lid: a flattened lens over the top half, pushed down at the inner corner
                self.sphere(c + uu * (r * 0.42) + d * (r * 0.06), (r * 1.4, r * 0.42, r * 0.72), lid_color,
                            rot=M, segs=16, rings=8)
            return c
        self.sphere(c, r, sclera, segs=18, rings=10)
        rp = r * pupil_size
        self.sphere(c + d * (r * 0.86), (rp, rp, rp * 0.36), pupil, rot=align(d), segs=16, rings=8)
        if shine:
            self.sphere(c + d * (r * 1.02) + u * (r * 0.26) - side * (r * 0.22), r * 0.19, "EyeWhite",
                        segs=10, rings=6)
            self.sphere(c + d * (r * 0.99) - u * (r * 0.2) + side * (r * 0.2), r * 0.09, "EyeWhite",
                        segs=8, rings=4)
        if lid:
            # half-dome eyelid over the top (sleepy / cute)
            pass
        return c

    # -- helpers -------------------------------------------------------------
    @staticmethod
    def _cut_below(bm, z):
        for v in bm.verts:
            if v.co.z < z:
                v.co.z = z

    def bvh(self, objs=None):
        objs = objs if objs is not None else self.parts
        bm = bmesh.new()
        for o in objs:
            bm.from_mesh(o.data)
        tree = BVHTree.FromBMesh(bm)
        bm.free()
        return tree

    # -- finalise ----------------------------------------------------------
    def finalize(self):
        buckets = {}
        for ob in self.parts:
            key = (ob["sam_group"], ob["sam_cls"],
                   ob["sam_color"] if ob["sam_cls"] != "paint" else None,
                   round(ob["sam_alpha"], 2) if ob["sam_cls"] == "glass" else None)
            buckets.setdefault(key, []).append(ob)
        result = []
        for (group, cls, color, alpha), obs in buckets.items():
            if cls == "paint":
                nm = group
            elif cls == "neon":
                nm = "%s__Neon_%s" % (group, color)
            else:
                nm = "%s__Glass_%s_%02d" % (group, color, int(round(alpha * 100)))
            ob = _join(obs)
            ob.name = nm
            ob.data.name = nm
            ob.data.materials.clear()
            ob.data.materials.append(get_material(cls, color, alpha if alpha is not None else 1.0))
            for k in ("sam_color", "sam_alpha"):
                if k in ob:
                    del ob[k]
            ob["sam_group"] = group
            ob["sam_cls"] = cls
            ob["sam_model"] = self.name
            mod = ob.modifiers.new("Triangulate", "TRIANGULATE")
            mod.quad_method = "BEAUTY"
            result.append(ob)
        bake = self.meta.get("bake_scale")
        if bake and bake != 1.0:          # shrink / grow the whole model about its origin (on z = 0)
            M = Matrix.Scale(bake, 4)
            for ob in result:
                ob.data.transform(M)
                ob.data.update()
            bpy.context.view_layer.update()      # refresh the cached bounding boxes
        self.objects = result
        self.parts = []
        return result


def _join(obs):
    if len(obs) == 1:
        return obs[0]
    target = obs[0]
    with bpy.context.temp_override(active_object=target, object=target,
                                   selected_objects=obs, selected_editable_objects=obs):
        bpy.ops.object.join()
    return target


_FONT = []


def _default_font():
    if _FONT:
        return _FONT[0]
    cands = [
        "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
        "/usr/share/fonts/opentype/inter/Inter-Black.otf",
        "C:/Windows/Fonts/ariblk.ttf",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf",
        "/Library/Fonts/Arial Black.ttf",
    ]
    f = None
    for p in cands:
        if os.path.exists(p):
            try:
                f = bpy.data.fonts.load(p, check_existing=True)
                break
            except Exception:
                f = None
    _FONT.append(f)
    return f


# --------------------------------------------------------------------------
# Scene / export / render utilities
# --------------------------------------------------------------------------
def tri_count(ob):
    me = ob.data
    me.calc_loop_triangles()
    return len(me.loop_triangles)


def bbox(objs):
    mn = Vector((1e9, 1e9, 1e9)); mx = Vector((-1e9, -1e9, -1e9))
    for o in objs:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c)
            mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    return mn, mx


def ensure_collection(name, parent=None):
    parent = parent or bpy.context.scene.collection
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
    if c.name not in [ch.name for ch in parent.children]:
        parent.children.link(c)
    return c


def export_fbx(objs, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.fbx(
        filepath=path, use_selection=True, object_types={"MESH"}, use_mesh_modifiers=True,
        mesh_smooth_type="FACE", use_tspace=False, path_mode="COPY", embed_textures=True,
        axis_forward="-Z", axis_up="Y", apply_unit_scale=True, apply_scale_options="FBX_SCALE_NONE",
        bake_space_transform=False, add_leaf_bones=False, bake_anim=False, use_custom_props=False)
    for o in objs:
        o.select_set(False)


# ---- preview rendering (Cycles, transparent background) -------------------
_RIG = {}


def setup_render(res=512, samples=24):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    try:
        sc.cycles.use_denoising = True
    except Exception:
        pass
    sc.cycles.max_bounces = 4
    sc.cycles.transparent_max_bounces = 12
    sc.render.film_transparent = True
    sc.render.resolution_x = res
    sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    try:
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
    except Exception:
        pass
    world = sc.world or bpy.data.worlds.new("World")
    sc.world = world
    try:
        world.use_nodes = True
    except Exception:
        pass
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.78, 0.88, 1.0, 1.0)
        bg.inputs[1].default_value = 0.85
    if "cam" not in _RIG:
        cam = bpy.data.objects.new("SAM_PreviewCam", bpy.data.cameras.new("SAM_PreviewCam"))
        sc.collection.objects.link(cam)
        cam.data.lens = 50
        sun = bpy.data.objects.new("SAM_Sun", bpy.data.lights.new("SAM_Sun", "SUN"))
        sc.collection.objects.link(sun)
        sun.data.energy = 3.2
        sun.data.angle = math.radians(18)
        sun.rotation_euler = Euler((math.radians(48), math.radians(-8), math.radians(-38)))
        fill = bpy.data.objects.new("SAM_Fill", bpy.data.lights.new("SAM_Fill", "SUN"))
        sc.collection.objects.link(fill)
        fill.data.energy = 0.9
        fill.data.angle = math.radians(40)
        fill.rotation_euler = Euler((math.radians(70), 0, math.radians(150)))
        bpy.ops.mesh.primitive_plane_add(size=1)
        ground = bpy.context.active_object
        ground.name = "SAM_ShadowCatcher"
        ground.is_shadow_catcher = True
        for o in (cam, sun, fill, ground):
            o["sam_rig"] = True
        _RIG.update(cam=cam, sun=sun, fill=fill, ground=ground)
    sc.camera = _RIG["cam"]


def render_objects(objs, path, view=(0.55, -1.0, 0.5), margin=1.06, res=None):
    sc = bpy.context.scene
    if res:
        sc.render.resolution_x = sc.render.resolution_y = res
    keep = set(o.name for o in objs)
    hidden = []
    for o in sc.objects:
        if o.get("sam_rig"):
            continue
        if o.name not in keep and not o.hide_render:
            o.hide_render = True
            hidden.append(o)
    mn, mx = bbox(objs)
    c = (mn + mx) / 2
    R = max((mx - mn).length / 2, 0.5)
    cam = _RIG["cam"]
    d = Vector(view).normalized()
    fov = 2 * math.atan(18.0 / cam.data.lens)
    dist = R / math.sin(fov / 2) * margin * 0.92
    cam.location = c + d * dist
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    cam.data.clip_end = dist * 4
    g = _RIG["ground"]
    g.location = (c.x, c.y, mn.z - 0.001)
    g.scale = (R * 8, R * 8, 1)
    sc.render.filepath = path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.render.render(write_still=True)
    for o in hidden:
        o.hide_render = False
