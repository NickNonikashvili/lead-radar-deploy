"""
Shared setup for the mutant walk animations (blender/anim).

Coordinates
  Blender body space: front = -Y, up = +Z, the body stands on z = 0, the creature's right = -X.
  Creature frame (what the Roblox joints use): X = right, Y = up, Z = back (LookVector = forward = -Z).
      creature = (-bx, bz, by)        blender = (-cx, cz, cy)
"""
import importlib
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
BLENDER_DIR = os.path.dirname(HERE)
ROOT = os.path.dirname(BLENDER_DIR)
for p in (BLENDER_DIR, HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

# Blender -> creature frame (a proper rotation: det = +1)
B2C = Matrix(((-1, 0, 0), (0, 0, 1), (0, 1, 0)))
C2B = B2C.transposed()


def to_c(v):
    return B2C @ Vector(v)


def to_b(v):
    return C2B @ Vector(v)


def fresh_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    sc.unit_settings.scale_length = 1.0
    return sc


def load_mutants():
    """Import the model registry with only the mutant module; returns (core, models_mutants)."""
    from sam import core
    importlib.reload(core)
    core.clear_registry()
    full = "sam.models_mutants"
    mm = importlib.reload(sys.modules[full]) if full in sys.modules else importlib.import_module(full)
    tex_dir = os.path.join("/tmp", "sam_anim_tex")
    paths = core.save_palette_textures(tex_dir)
    core.PALETTE_IMAGE_PATH = paths["Normal"]
    return core, mm


def build_kit(core, mm, body, coll, traits=True):
    """Build Kit_<body> but stop before the join: returns (builder, ctx). Primitives are in b.parts,
    each with ob['sam_group'] (Body, BodySlot_<slot>, Feral, Trait_*, Aura_*, Element_*, Mutation_*).
    Mirrors models_mutants make_kit (same parts in the same order, so the rigged kit matches the game kit)."""
    from sam.models_mutants import (BODIES, TRAITS, TRAIT_ORDER, AURAS, KIT_AURAS, ELEMENTS, MUTATIONS,
                                    MUTATION_ORDER, eye_recorder, feral_brows, element_badge)
    b = core.Builder("Kit_" + body, coll)
    b.set_group("Body")
    with eye_recorder(b) as rec:
        ctx = BODIES[body](b)
    ctx["name"] = body
    ctx["prims"] = [o for o in b.parts if o["sam_group"] == "Body"]
    if traits:
        b.set_group("Feral")
        feral_brows(b, ctx, rec.eyes)
        for t in TRAIT_ORDER:
            b.set_group("Trait_" + t)
            TRAITS[t](b, ctx)
        for a in KIT_AURAS:
            b.set_group("Aura_" + a)
            AURAS[a](b, ctx)
        for e in ELEMENTS:
            b.set_group("Element_" + e)
            element_badge(b, ctx, e)
        for mu in MUTATION_ORDER:
            b.set_group("Mutation_" + mu)
            MUTATIONS[mu](b, ctx)
    return b, ctx


def body_order():
    from sam.models_mutants import BODY_ORDER
    return list(BODY_ORDER)


def centroid(ob):
    me = ob.data
    n = len(me.vertices)
    if n == 0:
        return Vector((0, 0, 0))
    s = Vector((0, 0, 0))
    for v in me.vertices:
        s += v.co
    return ob.matrix_world @ (s / n)


def bounds(ob):
    mw = ob.matrix_world
    pts = [mw @ v.co for v in ob.data.vertices]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return mn, mx


def bbox_all(obs):
    mn = Vector((1e9, 1e9, 1e9))
    mx = Vector((-1e9, -1e9, -1e9))
    for o in obs:
        a, b = bounds(o)
        mn = Vector((min(mn.x, a.x), min(mn.y, a.y), min(mn.z, a.z)))
        mx = Vector((max(mx.x, b.x), max(mx.y, b.y), max(mx.z, b.z)))
    return mn, mx


def setup_cycles(res_x, res_y, samples=8, transparent=True):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    try:
        sc.cycles.use_denoising = True
    except Exception:
        pass
    sc.cycles.max_bounces = 3
    sc.render.film_transparent = transparent
    sc.render.resolution_x = res_x
    sc.render.resolution_y = res_y
    sc.render.resolution_percentage = 100
    return sc


def add_lights():
    w = bpy.data.worlds.new("W")
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.82, 0.87, 0.95, 1)
    bg.inputs[1].default_value = 0.9
    bpy.context.scene.world = w
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 3.2
    so = bpy.data.objects.new("Sun", sun)
    so.rotation_euler = (math.radians(40), math.radians(-25), math.radians(35))
    bpy.context.scene.collection.objects.link(so)
    return so


def ortho_cam(name, loc, look, up, scale):
    """Orthographic camera at loc looking along `look`, `up` roughly up in the image."""
    cam = bpy.data.cameras.new(name)
    cam.type = "ORTHO"
    cam.ortho_scale = scale
    cam.clip_end = 200
    ob = bpy.data.objects.new(name, cam)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = loc
    look = Vector(look).normalized()
    right = look.cross(Vector(up)).normalized()
    up = right.cross(look).normalized()
    M = Matrix((right, up, -look)).transposed()      # columns = camera X, Y, Z
    ob.rotation_euler = M.to_euler()
    return ob
