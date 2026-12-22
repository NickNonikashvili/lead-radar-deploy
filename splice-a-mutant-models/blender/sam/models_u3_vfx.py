"""Update 3: small VFX meshes. Projectiles, boss weak points, the enrage shell and the four Essence orbs.

Pivots (they differ from the kit rule on purpose, see Update_3/4_VFX/VFX.md):
* Proj_* and Orb_* are centred on the origin (they fly or float). Projectiles point forward: -Y here, -Z in Roblox;
  their tails trail back (+Y here).
* WeakPoint_* stand on z = 0 with the glowing part up (+Z): weld them so that up points out of the boss's surface.
* Aura_Enrage is centred on the origin, 10 studs across: scale it to the boss (about 1.2 x the boss's size).
Sizes in studs."""
import math
import random

import bpy
from mathutils import Vector

from .core import model, align

CAT_P, CAT_B, CAT_O = "VFX_Projectiles", "VFX_Boss", "VFX_Orbs"
BACK = (0, 1, 0)      # +Y = back (tails)
FWD = (0, -1, 0)      # -Y = front (direction of travel)


def _one_thread(b):
    """Renders share 4 CPUs with other jobs: 1 thread, fewer segments."""
    try:
        sc = bpy.context.scene
        sc.render.threads_mode = "FIXED"
        sc.render.threads = 1
    except Exception:
        pass
    b.max_bseg = 1


def _sph(th, ph, r):
    return Vector((r * math.sin(th) * math.cos(ph), r * math.sin(th) * math.sin(ph), r * math.cos(th)))


def _arc_on_sphere(rng, R, n=9, span=1.2):
    th = rng.uniform(0.5, 2.6)
    ph = rng.uniform(0, 2 * math.pi)
    dth, dph = rng.uniform(-0.5, 0.5), rng.uniform(0.4, 0.9)
    pts = []
    for k in range(n):
        u = k / (n - 1) * span
        pts.append(_sph(th + dth * u + 0.12 * math.sin(u * 7), ph + dph * u, R))
    return pts


# ------------------------------------------------------------------ projectiles
@model("Proj_Fireball", CAT_P, "Blaze Shot / Blaze Barrage fireball: hot yellow core inside an orange flame drop with "
                               "three flame licks trailing back. About 0.9 x 1.6, centred, flies -Z.")
def proj_fireball(b):
    _one_thread(b)
    prof = [(0.0, -0.5), (0.3, -0.42), (0.46, -0.2), (0.47, 0.05), (0.38, 0.35), (0.22, 0.7), (0.0, 1.05)]
    b.lathe(prof, "NeonOrange", rot=align(BACK), segs=16, cls="neon")
    b.sphere((0, -0.2, 0), 0.3, "NeonYellow", segs=14, rings=8, cls="neon")
    for k in range(3):
        a = math.radians(90 + k * 120)
        base = Vector((0.26 * math.cos(a), 0.45, 0.26 * math.sin(a)))
        d = Vector((0.35 * math.cos(a), 1.0, 0.35 * math.sin(a))).normalized()
        b.cone(base, 0.13, 0.55, "NeonOrange", rot=align(d), segs=8, cls="neon")
    b.meta["render"] = dict(view=(0.9, -0.6, 0.35))


@model("Proj_Meteor", CAT_P, "Inferno Meteor: a lumpy dark rock with glowing lava cracks and a hot leading face. "
                             "About 6 studs across, centred; it falls -Z first (tilt it along its path).")
def proj_meteor(b):
    _one_thread(b)
    rng = random.Random(4)
    R = 2.6
    b.ico((0, 0, 0), (R, R * 0.95, R * 0.92), "ObsidianLight", subdiv=2)
    for _ in range(6):
        d = Vector((rng.uniform(-1, 1), rng.uniform(0.0, 1), rng.uniform(-1, 1))).normalized()
        b.ico(d * R * 0.78, rng.uniform(0.75, 1.05), rng.choice(["Ash", "Obsidian"]), subdiv=1)
    for _ in range(9):
        b.tube(_arc_on_sphere(rng, R * 1.07), [0.14, 0.19, 0.22, 0.2, 0.17, 0.14, 0.11, 0.08, 0.05],
               "NeonOrange", sides=5, cls="neon")
    # hot leading face (front, -Y): a glowing cap that shows through the rock
    b.sphere((0, -R * 0.78, 0), (R * 0.62, R * 0.32, R * 0.6), "NeonOrange", segs=16, rings=8, cls="neon")
    b.sphere((0, -R * 0.96, 0), (R * 0.36, R * 0.18, R * 0.34), "NeonYellow", segs=12, rings=6, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


@model("Proj_IceSpike", CAT_P, "Ice Spikes / Frost pistol bolts: a long ice crystal with a cyan glowing core and two "
                               "small side shards. About 0.6 x 2.6, centred, points -Z.")
def proj_icespike(b):
    _one_thread(b)
    b.crystal((0, 1.2, 0), 0.3, 2.5, "Ice", rot=align(FWD), sides=6, tip=0.4)
    b.crystal((0, 1.1, 0), 0.12, 2.35, "NeonCyan", rot=align(FWD), sides=6, tip=0.45, cls="neon")
    for s in (-1, 1):
        b.crystal((0.12 * s, 0.9, 0.05), 0.13, 0.85, "IceBlue", rot=align((0.5 * s, -1, 0.25)), sides=5)
    b.meta["render"] = dict(view=(1.0, -0.4, 0.45))


@model("Proj_AcidOrb", CAT_P, "Acid Spit / acid pistols: a see-through green orb with a glowing core, bubbles and a "
                              "drip tail. About 1.1 across, centred, flies -Z.")
def proj_acidorb(b):
    _one_thread(b)
    b.sphere((0, 0, 0), 0.52, "ToxicGreen", segs=18, rings=10, cls="glass", alpha=0.45)
    b.sphere((0, 0, 0), 0.26, "NeonGreen", segs=12, rings=8, cls="neon")
    for p, r in (((0.22, -0.1, 0.2), 0.08), ((-0.18, 0.12, 0.25), 0.06), ((0.05, 0.2, -0.28), 0.07),
                 ((-0.25, -0.15, -0.12), 0.05)):
        b.sphere(p, r, "Lime", segs=8, rings=5)
    prof = [(0.0, 0.0), (0.28, 0.08), (0.2, 0.4), (0.0, 0.85)]
    b.lathe(prof, "ToxicGreen", loc=(0, 0.35, 0), rot=align(BACK), segs=12, cls="glass", alpha=0.45)
    b.meta["render"] = dict(view=(0.8, -0.8, 0.4))


@model("Proj_WaterOrb", CAT_P, "Water Orbs / Water Whip tip / bubble pistols: a clear blue water orb with a white "
                               "foam ring and a bright core. About 1.2 across, centred.")
def proj_waterorb(b):
    _one_thread(b)
    b.sphere((0, 0, 0), 0.58, "Water", segs=18, rings=10, cls="glass", alpha=0.4)
    b.sphere((0, 0, 0), 0.3, "NeonCyan", segs=12, rings=8, cls="neon")
    b.torus((0, 0, 0), 0.6, 0.07, "Snow", rot=(70, 20, 0), segs=24, rsegs=6)
    b.sphere((-0.2, -0.38, 0.25), 0.1, "Snow", segs=8, rings=5)
    b.meta["render"] = dict(view=(0.7, -1.0, 0.4))


@model("Proj_Spike", CAT_P, "Spike volley (Porcupine, Manticore, Shardback, boss barrages): a long bone quill with a "
                            "dark tip and a collar. About 0.3 x 1.6, centred, points -Z.")
def proj_spike(b):
    _one_thread(b)
    b.cone((0, 0.7, 0), 0.13, 1.5, "Bone", rot=align(FWD), segs=8)
    b.cone((0, -0.35, 0), 0.06, 0.45, "Claw", rot=align(FWD), segs=8)
    b.torus((0, 0.62, 0), 0.13, 0.04, "BoneDark", rot=(90, 0, 0), segs=12, rsegs=5)
    b.meta["render"] = dict(view=(1.0, -0.3, 0.4))


@model("Proj_WebBall", CAT_P, "Web shot (Spider, Orbweaver): a ball of sticky white strands with short loose threads. "
                              "About 1.3 across, centred.")
def proj_webball(b):
    _one_thread(b)
    b.sphere((0, 0, 0), 0.42, "Snow", segs=14, rings=8, cls="glass", alpha=0.45)
    for k, rot in enumerate(((0, 0, 0), (90, 0, 0), (0, 90, 0), (45, 45, 0), (-45, 30, 60), (60, -40, 20))):
        b.torus((0, 0, 0), 0.5, 0.035, "OffWhite", rot=rot, segs=20, rsegs=4)
    rng = random.Random(9)
    for _ in range(7):
        d = Vector((rng.uniform(-1, 1), rng.uniform(-0.3, 1), rng.uniform(-1, 1))).normalized()
        p0 = d * 0.48
        p1 = d * 0.72 + Vector((0, 0.18, 0))
        b.tube([p0, (p0 + p1) / 2 + Vector((0, 0.05, -0.04)), p1], [0.03, 0.022, 0.012], "OffWhite", sides=4)
    b.meta["render"] = dict(view=(0.7, -1.0, 0.5))


# ------------------------------------------------------------------ boss weak points
@model("WeakPoint_Feral", CAT_B, "Feral Wilds boss weak point: a glowing orange pustule bulging out of a cracked rock "
                                 "socket, with glowing cracks. 2.6 across, 1.9 tall. Bottom on the boss's skin, "
                                 "glow up (+Z).")
def wp_feral(b):
    _one_thread(b)
    prof = [(0.0, 0.0), (1.3, 0.0), (1.28, 0.25), (1.05, 0.55), (0.8, 0.62), (0.72, 0.5), (0.0, 0.5)]
    b.lathe(prof, "ObsidianLight", segs=14)
    b.sphere((0, 0, 0.85), (0.78, 0.78, 0.95), "NeonOrange", segs=16, rings=10, cls="neon")
    b.sphere((0, 0, 1.15), 0.42, "NeonYellow", segs=12, rings=8, cls="neon")
    rng = random.Random(3)
    for k in range(6):
        a = 2 * math.pi * k / 6 + rng.uniform(-0.2, 0.2)
        pts = []
        for j in range(5):
            r = 0.78 + j * 0.13
            pts.append(Vector((r * math.cos(a + 0.12 * math.sin(j * 2.1)), r * math.sin(a + 0.12 * math.sin(j * 2.1)),
                               0.62 - j * 0.12)))
        b.tube(pts, [0.07, 0.06, 0.05, 0.04, 0.025], "NeonOrange", sides=4, cls="neon")
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3
        b.cone((1.05 * math.cos(a), 1.05 * math.sin(a), 0.45), 0.14, 0.45, "Ash", rot=align((math.cos(a), math.sin(a), 1.4)),
               segs=6)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.7))


@model("WeakPoint_Frozen", CAT_B, "Frozen Wild boss weak point: a cluster of ice crystals round a glowing cyan heart "
                                  "crystal on a frost base. 2.6 across, 3.0 tall. Bottom on the boss, glow up (+Z).")
def wp_frozen(b):
    _one_thread(b)
    b.cyl((0, 0, 0), 1.25, 0.25, "FrostDark", r2=1.05, segs=12, bevel=0.06)
    b.crystal((0, 0, 0.15), 0.42, 2.8, "NeonCyan", sides=6, tip=0.35, cls="neon")
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.25
        h = 1.3 + 0.5 * ((k * 7) % 3) / 2
        b.crystal((0.62 * math.cos(a), 0.62 * math.sin(a), 0.1), 0.26, h, "Ice" if k % 2 else "IceBlue",
                  rot=align((0.45 * math.cos(a), 0.45 * math.sin(a), 1)), sides=5)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.55))


@model("WeakPoint_Abyss", CAT_B, "Abyss Wild boss weak point: a glowing mint lure bulb on a short stalk, rising from a "
                                 "fleshy socket ringed with small fangs. 2.4 across, 2.4 tall. Bottom on the boss, "
                                 "glow up (+Z).")
def wp_abyss(b):
    _one_thread(b)
    prof = [(0.0, 0.0), (1.2, 0.0), (1.15, 0.3), (0.85, 0.55), (0.55, 0.5), (0.0, 0.42)]
    b.lathe(prof, "AbyssDark", segs=14)
    b.torus((0, 0, 0.48), 0.68, 0.14, "Abyss", segs=16, rsegs=6)
    b.tube([Vector((0, 0, 0.4)), Vector((0.08, 0, 0.9)), Vector((0.0, 0.05, 1.4))], [0.16, 0.13, 0.11], "AbyssLight",
           sides=8)
    b.sphere((0, 0.05, 1.82), 0.5, "NeonMint", segs=16, rings=10, cls="neon")
    b.sphere((0, 0.05, 1.82), 0.66, "Teal", segs=16, rings=10, cls="glass", alpha=0.5)
    for k in range(8):
        a = 2 * math.pi * k / 8
        b.cone((0.82 * math.cos(a), 0.82 * math.sin(a), 0.42), 0.08, 0.32, "Bone",
               rot=align((-0.5 * math.cos(a), -0.5 * math.sin(a), 1)), segs=6)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.45))


@model("Aura_Enrage", CAT_B, "Enrage shell (boss phase 3 and Monster Arena enraged mini-bosses): a see-through red "
                             "spiky shell, 10 across, centred. Scale it to about 1.2 x the boss; set Material to "
                             "ForceField in Roblox for a moving shimmer.")
def aura_enrage(b):
    _one_thread(b)
    R = 4.2
    b.ico((0, 0, 0), R, "NeonRed", subdiv=2, cls="glass", alpha=0.65)
    phi = math.pi * (3 - math.sqrt(5))
    n = 42
    for k in range(n):
        yv = 1 - 2 * (k + 0.5) / n
        rr = math.sqrt(1 - yv * yv)
        th = phi * k
        d = Vector((math.cos(th) * rr, math.sin(th) * rr, yv))
        b.cone(d * (R - 0.1), 0.42, 0.95 + 0.25 * ((k * 5) % 3), "NeonRed", rot=align(d), segs=6, cls="glass",
               alpha=0.65)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


# ------------------------------------------------------------------ Essence orbs
def _orb_shell(b, glass_col, ring_rot):
    b.sphere((0, 0, 0), 0.6, glass_col, segs=20, rings=12, cls="glass", alpha=0.45)
    b.torus((0, 0, 0), 0.66, 0.045, "Aurum", rot=ring_rot, segs=28, rsegs=6)
    b.sphere((-0.22, -0.42, 0.26), 0.08, "Snow", segs=8, rings=5)


@model("Orb_Fire", CAT_O, "Fire Essence orb: a see-through orange orb holding a living flame, a gold ring round it. "
                          "1.3 across, centred. Shop display and the orb that floats by the player's hand.")
def orb_fire(b):
    _one_thread(b)
    _orb_shell(b, "Orange", (70, 15, 0))
    prof = [(0.0, -0.32), (0.27, -0.22), (0.3, -0.02), (0.18, 0.2), (0.0, 0.42)]
    b.lathe(prof, "NeonOrange", segs=14, cls="neon")
    b.sphere((0, 0, -0.14), 0.15, "NeonYellow", segs=10, rings=6, cls="neon")
    b.meta["render"] = dict(view=(0.6, -1.0, 0.3))


@model("Orb_Lightning", CAT_O, "Lightning Essence orb: a see-through yellow orb with a glowing bolt inside, a gold "
                               "ring round it. 1.3 across, centred.")
def orb_lightning(b):
    _one_thread(b)
    _orb_shell(b, "Yellow", (70, -20, 0))
    bolt = [(-0.08, 0.42), (0.16, 0.42), (0.04, 0.08), (0.2, 0.08), (-0.12, -0.42), (-0.02, -0.04), (-0.18, -0.04)]
    b.extrude(bolt, 0.12, "NeonYellow", rot=(90, 0, 0), cls="neon")
    for p in ((0.28, -0.1, 0.25), (-0.3, 0.1, -0.2), (0.2, 0.15, -0.32)):
        b.sphere(p, 0.04, "NeonCyan", segs=6, rings=4, cls="neon")
    b.meta["render"] = dict(view=(0.35, -1.0, 0.2))


@model("Orb_Water", CAT_O, "Water Essence orb: a see-through blue orb with a glowing spiral of water inside, a gold "
                           "ring round it. 1.3 across, centred.")
def orb_water(b):
    _one_thread(b)
    _orb_shell(b, "Water", (60, 30, 0))
    pts = []
    for k in range(22):
        u = k / 21
        a = u * 3.2 * math.pi
        r = 0.08 + 0.3 * u
        pts.append(Vector((r * math.cos(a), r * math.sin(a), -0.35 + 0.7 * u)))
    b.tube(pts, [0.05 + 0.05 * math.sin(math.pi * k / 21) for k in range(22)], "NeonCyan", sides=6, cls="neon")
    b.sphere((0, 0, -0.05), 0.14, "Blue", segs=10, rings=6)
    b.meta["render"] = dict(view=(0.6, -1.0, 0.3))


@model("Orb_Acid", CAT_O, "Acid Essence orb: a see-through green orb full of glowing bubbles and a drip, a gold ring "
                          "round it. 1.3 across, centred.")
def orb_acid(b):
    _one_thread(b)
    _orb_shell(b, "ToxicGreen", (75, -35, 0))
    rng = random.Random(6)
    for _ in range(9):
        d = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1)))
        if d.length > 1:
            d.normalize()
        b.sphere(d * 0.34, rng.uniform(0.06, 0.14), "NeonGreen", segs=10, rings=6, cls="neon")
    b.sphere((0, 0, 0), 0.18, "NeonGreen", segs=10, rings=6, cls="neon")
    b.meta["render"] = dict(view=(0.6, -1.0, 0.3))
