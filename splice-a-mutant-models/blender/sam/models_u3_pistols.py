"""Update 3: the 15 pistols (3 Pistol Stands, one per Feral Wild, x 5 rarities).

Grip centre at the origin, barrel forward (-Y = Roblox -Z), up +Z. Markers: _Att_Grip, _Att_Muzzle.
Pistols are 1.2 (Common) to 1.8 studs long; the Leviathan Cannon is bigger (about 2.2)."""
import math
import random

from mathutils import Vector

from .core import model, align, catmull, star_poly
from .kit_u3 import RY, ycyl, yring, marker, p_grip, p_trigger

CAT = "Pistols"


def finish(b, y_tip, z):
    marker(b, "Grip", (0, 0, 0))
    marker(b, "Muzzle", (0, y_tip - 0.03, z))


def drum(b, y, z, color, vial_glass, vial_core, n=6, R=0.16, L=0.26, vial_r=0.035):
    """Revolver cylinder along Y from y (back) forward, with n glowing vials around it."""
    ycyl(b, y, L, R, color, z=z, segs=12, bevel=0.03)
    for k in range(n):
        a = 2 * math.pi * k / n + math.pi / n
        x, zz = 0.105 * math.cos(a), z + 0.105 * math.sin(a)
        ycyl(b, y + 0.01, L + 0.02, vial_r + 0.012, vial_glass, x=x, z=zz, segs=8, cls="glass", alpha=0.45)
        ycyl(b, y, L + 0.03, vial_r, vial_core, x=x, z=zz, segs=8, cls="neon")


# ====================================================================== Feral Wilds I: toxic lab
@model("Pistol_SlimePistol", CAT, "Common. A chunky grey toy-like blaster with a green slime tank on top.")
def slime_pistol(b):
    p_grip(b, "Graphite", lines="GraphiteDark")
    b.box((0, -0.02, 0.36), (0.2, 0.62, 0.26), "Grey", bevel=0.07)
    zb = 0.38
    ycyl(b, -0.3, 0.5, 0.075, "DarkGrey", z=zb, segs=10)
    yring(b, -0.78, 0.08, 0.03, "Graphite", z=zb, segs=10)
    ycyl(b, 0.14, 0.32, 0.085, "GlassGreen", z=0.56, segs=10, cls="glass", alpha=0.45)
    ycyl(b, 0.12, 0.28, 0.065, "SlimeGreen", z=0.545, segs=10)
    for y in (0.16, -0.2):
        ycyl(b, y, 0.05, 0.095, "SteelDark", z=0.56, segs=10)
    b.box((0, 0.02, 0.51), (0.1, 0.3, 0.06), "DarkGrey", bevel=0.02)
    p_trigger(b)
    finish(b, -0.82, zb)


@model("Pistol_SporeShooter", CAT, "Uncommon. A mushroom blaster: a red spotted cap on a stalk-coloured body, a flared "
                                   "purple barrel with spore holes and a few spores on top.")
def spore_shooter(b):
    p_grip(b, "Stalk", lines="DirtDark")
    b.box((0, 0.0, 0.33), (0.2, 0.55, 0.22), "Stalk", bevel=0.06)
    b.sphere((0, 0.0, 0.43), (0.25, 0.42, 0.2), "MushroomRed", segs=14, rings=8, cut_below=0.43)
    for k, (x, y) in enumerate(((-0.12, 0.15), (0.08, 0.2), (-0.05, -0.08), (0.14, -0.15), (-0.16, -0.22),
                                (0.0, 0.3))):
        b.sphere((x, y, 0.58 - 0.6 * (x * x + (y * 0.55) ** 2)), 0.04, "OffWhite", segs=6, rings=4)
    zb = 0.34
    ycyl(b, -0.25, 0.62, 0.08, "Cap", z=zb, r2=0.12, segs=12)
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.5
        ycyl(b, -0.86, 0.02, 0.028, "Black", x=0.055 * math.cos(a), z=zb + 0.055 * math.sin(a), segs=6)
    for k in range(4):
        b.sphere((0.07 * math.cos(k * 1.7), 0.05 - k * 0.1, 0.63 + 0.04 * math.sin(k)), 0.03, "Bubble", segs=6,
                 rings=4)
    p_trigger(b, guard="DirtDark")
    finish(b, -0.87, zb)


@model("Pistol_AcidBlaster", CAT, "Rare. A boxy dark blaster with hazard stripes, a glowing acid canister on its side "
                                  "and a flared green muzzle.")
def acid_blaster(b):
    p_grip(b, "GraphiteDark", lines="ToxicDark")
    b.box((0, 0.0, 0.36), (0.22, 0.7, 0.28), "Graphite", bevel=0.06)
    b.box((0, 0.0, 0.52), (0.18, 0.6, 0.05), "ToxicDark", bevel=0.02)
    for k in range(5):
        b.box((-0.112, 0.2 - k * 0.09, 0.3), (0.012, 0.045, 0.1), ("Hazard", "Black")[k % 2], rot=(30, 0, 0),
              bevel=0.0)
    # canister on the left
    ycyl(b, 0.18, 0.42, 0.09, "GlassGreen", x=-0.19, z=0.38, segs=10, cls="glass", alpha=0.35)
    ycyl(b, 0.16, 0.38, 0.065, "NeonGreen", x=-0.19, z=0.38, segs=10, cls="neon")
    for y in (0.2, -0.24):
        ycyl(b, y, 0.04, 0.1, "SteelDark", x=-0.19, z=0.38, segs=10)
    zb = 0.37
    ycyl(b, -0.34, 0.5, 0.08, "Graphite", z=zb, segs=10)
    ycyl(b, -0.82, 0.18, 0.08, "ToxicDark", z=zb, r2=0.14, segs=10)
    yring(b, -0.99, 0.13, 0.025, "NeonGreen", z=zb, cls="neon", segs=12)
    b.box((0, 0.1, 0.57), (0.05, 0.12, 0.05), "NeonGreen", cls="neon", bevel=0.01)
    p_trigger(b)
    finish(b, -1.0, zb)


@model("Pistol_ToxinRevolver", CAT, "Epic. A long-barrel revolver whose cylinder holds six glowing toxin vials, with a "
                                    "green stripe along the barrel.")
def toxin_revolver(b):
    p_grip(b, "OozeDark", lines="Ooze", tilt=22)
    b.box((0, 0.06, 0.34), (0.18, 0.42, 0.22), "Charcoal", bevel=0.05)
    zb = 0.38
    drum(b, 0.0, 0.33, "Ooze", "GlassGreen", "NeonGreen")
    ycyl(b, -0.22, 0.9, 0.065, "Charcoal", z=zb + 0.02, segs=10)
    b.box((0, -0.62, zb + 0.09), (0.03, 0.74, 0.02), "NeonGreen", cls="neon", bevel=0.0)
    b.box((0, -1.07, zb + 0.1), (0.04, 0.05, 0.07), "Charcoal", bevel=0.01)
    b.box((0, 0.3, 0.47), (0.06, 0.1, 0.12), "Charcoal", rot=(-25, 0, 0), bevel=0.02)
    p_trigger(b, y=-0.12, z=0.18)
    finish(b, -1.12, zb + 0.02)


@model("Pistol_GeneGun", CAT, "Legendary. A white lab gun with a see-through barrel holding a glowing DNA helix, teal "
                              "rings, an energy cell at the back and a three-prong emitter.")
def gene_gun(b):
    p_grip(b, "LabWhite", lines="LabTeal")
    b.box((0, 0.05, 0.37), (0.24, 0.7, 0.3), "LabWhite", bevel=0.09)
    b.box((0, 0.1, 0.55), (0.06, 0.5, 0.1), "LabTeal", bevel=0.03)
    ycyl(b, 0.52, 0.16, 0.1, "GlassTint", z=0.4, segs=10, cls="glass", alpha=0.35)
    ycyl(b, 0.5, 0.12, 0.07, "NeonCyan", z=0.4, segs=10, cls="neon")
    zb = 0.39
    ycyl(b, -0.28, 0.82, 0.1, "GlassTint", z=zb, segs=12, cls="glass", alpha=0.3)
    n = 14
    for i in range(n):
        y = -0.33 - i * 0.055
        a = i * 0.75
        pa = Vector((0.055 * math.cos(a), y, zb + 0.055 * math.sin(a)))
        pb = Vector((-0.055 * math.cos(a), y, zb - 0.055 * math.sin(a)))
        b.sphere(pa, 0.025, "NeonCyan", cls="neon", segs=6, rings=4)
        b.sphere(pb, 0.025, "NeonPink", cls="neon", segs=6, rings=4)
        if i % 2 == 0:
            b.tube([pa, pb], 0.01, "LabTealLight", sides=4)
    for y in (-0.42, -0.68, -0.94):
        yring(b, y, 0.125, 0.035, "LabTeal", z=zb, segs=14)
        yring(b, y - 0.03, 0.12, 0.012, "NeonCyan", z=zb, segs=14, cls="neon")
    yring(b, -1.1, 0.11, 0.035, "LabWhite", z=zb, segs=14)
    for k in range(3):
        a = 2 * math.pi * k / 3 + math.pi / 2
        p = Vector((0.11 * math.cos(a), -1.12, zb + 0.11 * math.sin(a)))
        b.cone(p, 0.035, 0.16, "LabWhite", rot=RY, segs=6)
    b.sphere((0, -1.16, zb), 0.045, "NeonCyan", cls="neon", segs=8, rings=6)
    p_trigger(b, guard="LabTealDark")
    finish(b, -1.24, zb)


# ====================================================================== Feral Wild II: frozen
@model("Pistol_FrostPistol", CAT, "Common. A blocky icy-blue pistol with a frosted barrel and a few frost bumps.")
def frost_pistol(b):
    p_grip(b, "FrostDark", lines="Navy")
    b.box((0, 0.0, 0.36), (0.2, 0.6, 0.26), "IceBlue", bevel=0.06)
    b.box((0, 0.02, 0.5), (0.16, 0.5, 0.05), "Frost", bevel=0.02)
    zb = 0.37
    ycyl(b, -0.3, 0.46, 0.075, "Frost", z=zb, segs=10)
    yring(b, -0.74, 0.08, 0.03, "Snow", z=zb, segs=10)
    for x, y, z in ((-0.1, 0.12, 0.45), (0.06, -0.18, 0.5), (-0.08, -0.5, 0.42)):
        b.sphere((x, y, z), 0.045, "Ice", segs=6, rings=4)
    p_trigger(b, guard="FrostDark")
    finish(b, -0.77, zb)


@model("Pistol_IcicleLauncher", CAT, "Uncommon. A navy launcher with an open rail that holds a big loaded icicle and a "
                                     "crystal magazine under the front.")
def icicle_launcher(b):
    p_grip(b, "FrostDark", lines="IceBlue")
    b.box((0, 0.02, 0.32), (0.2, 0.56, 0.22), "Navy", bevel=0.06)
    for sx in (-1, 1):
        b.box((sx * 0.07, -0.2, 0.46), (0.035, 0.95, 0.06), "Silver", bevel=0.015)
    b.crystal((0, 0.18, 0.52), 0.07, 1.05, "Ice", rot=RY, sides=6, tip=0.35)
    for sx in (-1, 1):
        pts = [Vector((sx * 0.08, -0.62, 0.44)), Vector((sx * 0.12, -0.7, 0.55)), Vector((sx * 0.06, -0.78, 0.6))]
        b.tube(pts, [0.025, 0.02, 0.012], "Silver", sides=5)
    b.crystal((0, -0.3, 0.24), 0.07, 0.26, "IceBlue", rot=(180, 0, 0), sides=5)
    b.crystal((0, -0.4, 0.24), 0.05, 0.2, "Ice", rot=(170, 0, 0), sides=5)
    p_trigger(b, guard="Silver", y=-0.14)
    finish(b, -0.85, 0.52)


@model("Pistol_BlizzardBlaster", CAT, "Rare. A wide-barrel blaster with a fan turbine at the back, a snowflake muzzle "
                                      "and small glowing cyan vents.")
def blizzard_blaster(b):
    p_grip(b, "NavyDark", lines="IceBlue")
    b.box((0, 0.0, 0.38), (0.24, 0.6, 0.3), "Navy", bevel=0.07)
    ycyl(b, 0.48, 0.18, 0.17, "Steel", z=0.4, segs=14, bevel=0.02)
    for k in range(6):
        a = math.radians(k * 60 + 15)
        b.box((0.08 * math.cos(a), 0.49, 0.4 + 0.08 * math.sin(a)), (0.04, 0.02, 0.13), "IceBlue",
              rot=(0, -k * 60 + 75, 0), bevel=0.0)
    b.sphere((0, 0.5, 0.4), 0.045, "NeonCyan", cls="neon", segs=8, rings=6)
    zb = 0.39
    ycyl(b, -0.28, 0.62, 0.12, "IceBlue", z=zb, segs=12)
    yring(b, -0.55, 0.125, 0.03, "Frost", z=zb, segs=12)
    b.star((0, -0.92, zb), 0.2, 0.06, "Snow", r_in=0.08, n=6, rot=(90, 0, 0), bevel=0.01)
    ycyl(b, -0.93, 0.03, 0.06, "NavyDark", z=zb, segs=10)
    for k in range(3):
        b.box((-0.122, 0.12 - k * 0.12, 0.42), (0.01, 0.07, 0.03), "NeonCyan", cls="neon", bevel=0.0)
    p_trigger(b, guard="IceBlue")
    finish(b, -0.96, zb)


@model("Pistol_CryoRevolver", CAT, "Epic. A frosted revolver with a cylinder of glowing cyan cryo capsules, ice spikes "
                                   "along the top and frost rings on the long barrel.")
def cryo_revolver(b):
    p_grip(b, "Navy", lines="IceBlue", tilt=22)
    b.box((0, 0.06, 0.34), (0.18, 0.42, 0.22), "FrostDark", bevel=0.05)
    zb = 0.38
    drum(b, 0.0, 0.33, "Frost", "Ice", "NeonCyan")
    ycyl(b, -0.22, 0.9, 0.065, "Frost", z=zb + 0.02, segs=10)
    for y in (-0.5, -0.85):
        yring(b, y, 0.075, 0.025, "Ice", z=zb + 0.02, segs=10)
    for k in range(4):
        b.crystal((0, 0.2 - k * 0.22, 0.46 - (0.02 if k else 0)), 0.035, 0.18 - 0.02 * k, "Ice",
                  rot=(-35, 0, 0), sides=4)
    b.crystal((0, -1.05, zb + 0.08), 0.03, 0.1, "IceBlue", sides=4)
    p_trigger(b, y=-0.12, z=0.18, guard="FrostDark")
    finish(b, -1.12, zb + 0.02)


@model("Pistol_AbsoluteZero", CAT, "Legendary. A sleek white crystal gun: a glowing cyan core barrel inside floating ice "
                                   "rings, an ice crown on top and a glowing white muzzle crystal.")
def absolute_zero(b):
    p_grip(b, "Snow", lines="IceBlue")
    b.ico((0, 0.02, 0.38), (0.15, 0.42, 0.18), "Ice", subdiv=1)
    b.box((0, 0.05, 0.3), (0.18, 0.5, 0.12), "Snow", bevel=0.05)
    zb = 0.4
    ycyl(b, -0.2, 1.0, 0.05, "NeonCyan", z=zb, segs=10, cls="neon")
    for k, y in enumerate((-0.42, -0.7, -0.98)):
        yring(b, y, 0.14 - 0.015 * k, 0.03, "Ice", z=zb, segs=6, rsegs=4)
    for k, (x, y, a) in enumerate(((-0.06, 0.15, -20), (0.06, 0.1, 20), (0.0, -0.05, 0), (0.0, 0.3, -10))):
        b.crystal((x, y, 0.5), 0.045, 0.28 - 0.04 * k, ("Ice", "IceBlue")[k % 2], rot=(-30, a, 0), sides=5)
    b.crystal((0, -1.15, zb), 0.06, 0.24, "NeonWhite", rot=RY, sides=6, cls="neon")
    ycyl(b, 0.42, 0.12, 0.08, "IceBlue", z=0.4, segs=6)
    p_trigger(b, guard="IceBlue")
    finish(b, -1.38, zb)


# ====================================================================== Feral Wild III: abyss sea
@model("Pistol_BubbleGun", CAT, "Common. A round coral-pink bubble gun with a glass bubble tank on top and a wand-ring "
                                "muzzle.")
def bubble_gun(b):
    p_grip(b, "CoralDark", lines="Coral")
    b.sphere((0, 0.0, 0.36), (0.17, 0.36, 0.17), "Coral", segs=14, rings=8)
    b.sphere((0, 0.05, 0.56), 0.13, "GlassTint", cls="glass", alpha=0.35, segs=12, rings=8)
    for x, y, z, r in ((-0.03, 0.08, 0.53, 0.04), (0.04, 0.02, 0.58, 0.03), (0.0, 0.1, 0.61, 0.025)):
        b.sphere((x, y, z), r, "Sky", segs=6, rings=4)
    zb = 0.36
    ycyl(b, -0.3, 0.42, 0.065, "Peach", z=zb, segs=10)
    yring(b, -0.76, 0.12, 0.03, "Coral", z=zb, segs=14)
    for k in range(3):
        a = 2 * math.pi * k / 3
        b.tube([Vector((0.06 * math.cos(a), -0.68, zb + 0.06 * math.sin(a))),
                Vector((0.11 * math.cos(a), -0.75, zb + 0.11 * math.sin(a)))], 0.015, "Coral", sides=4)
    p_trigger(b, guard="CoralDark")
    finish(b, -0.79, zb)


@model("Pistol_CoralShooter", CAT, "Uncommon. A coral-red blaster with branching coral growing on top and a lumpy coral "
                                   "barrel.")
def coral_shooter(b):
    p_grip(b, "Sand", lines="Shore")
    b.box((0, 0.0, 0.34), (0.2, 0.55, 0.24), "Coral", bevel=0.07)
    rnd = random.Random(4)
    for k, (y, h) in enumerate(((0.15, 0.32), (-0.05, 0.42), (-0.2, 0.26))):
        base = Vector((0.02 * (k - 1), y, 0.44))
        top = base + Vector((0.06 * (k - 1), 0.02, h))
        b.tube([base, base + Vector((0, 0, h * 0.5)), top], [0.045, 0.035, 0.025], ("CoralDark", "Pink")[k % 2],
               sides=6)
        b.sphere(top, 0.03, ("CoralDark", "Pink")[k % 2], segs=6, rings=4)
        mid = base + Vector((0, 0, h * 0.5))
        side = mid + Vector((0.08 * (1 if k % 2 else -1), -0.03, 0.1))
        b.tube([mid, side], [0.025, 0.018], ("CoralDark", "Pink")[k % 2], sides=5)
        b.sphere(side, 0.022, ("CoralDark", "Pink")[k % 2], segs=6, rings=4)
    zb = 0.35
    pts = [Vector((0, -0.25, zb)), Vector((0, -0.45, zb + 0.01)), Vector((0, -0.65, zb - 0.01)),
           Vector((0, -0.86, zb))]
    b.tube(catmull(pts, 3), [0.09, 0.1, 0.08, 0.095, 0.085, 0.1, 0.09, 0.1, 0.11, 0.11], "Coral", sides=9)
    ycyl(b, -0.85, 0.03, 0.065, "Black", z=zb, segs=10)
    p_trigger(b, guard="CoralDark")
    finish(b, -0.88, zb)


@model("Pistol_TideBlaster", CAT, "Rare. A blue blaster with a curling wave fin and foam on top, a see-through water "
                                  "barrel with swirl rings and a glowing cyan muzzle ring.")
def tide_blaster(b):
    p_grip(b, "BlueDark", lines="Blue")
    b.box((0, 0.0, 0.36), (0.22, 0.6, 0.26), "Blue", bevel=0.07)
    pts = [Vector((0, 0.3, 0.45)), Vector((0, 0.05, 0.6)), Vector((0, -0.2, 0.72)), Vector((0, -0.3, 0.68)),
           Vector((0, -0.25, 0.6))]
    path = catmull(pts, 3)
    b.tube(path, [0.07 - 0.04 * i / len(path) for i in range(len(path))], "BlueDark", sides=6, sx=0.5)
    for k, p in enumerate(path[5::2]):
        b.sphere(p + Vector((0, 0, 0.04)), 0.04 - 0.004 * k, "Snow", segs=6, rings=4)
    zb = 0.37
    ycyl(b, -0.3, 0.62, 0.09, "Water", z=zb, segs=12, cls="glass", alpha=0.45)
    ycyl(b, -0.3, 0.6, 0.03, "NeonCyan", z=zb, segs=8, cls="neon")
    for k, y in enumerate((-0.4, -0.55, -0.7)):
        b.torus((0, y, zb), 0.1, 0.022, "Water", rot=(90 + 18 * (1 if k % 2 else -1), 0, 0), segs=12, rsegs=4,
                cls="glass", alpha=0.6)
    yring(b, -0.93, 0.1, 0.025, "NeonCyan", z=zb, segs=12, cls="neon")
    p_trigger(b, guard="BlueDark")
    finish(b, -0.94, zb)


@model("Pistol_AbyssRevolver", CAT, "Epic. A dark purple revolver with a glowing angler lure hanging over the barrel, "
                                    "bone teeth around the muzzle and glowing purple cells.")
def abyss_revolver(b):
    p_grip(b, "AbyssDark", lines="Abyss", tilt=22)
    b.box((0, 0.06, 0.34), (0.18, 0.42, 0.22), "Abyss", bevel=0.05)
    zb = 0.38
    drum(b, 0.0, 0.33, "AbyssDark", "Lilac", "NeonPurple")
    ycyl(b, -0.22, 0.86, 0.075, "AbyssDark", z=zb + 0.02, segs=10)
    yring(b, -1.06, 0.085, 0.03, "Abyss", z=zb + 0.02, segs=10)
    for k in range(6):
        a = 2 * math.pi * k / 6
        p = Vector((0.07 * math.cos(a), -1.1, zb + 0.02 + 0.07 * math.sin(a)))
        b.cone(p, 0.022, 0.07, "Bone", rot=align((-0.4 * math.cos(a), -1, -0.4 * math.sin(a))), segs=5)
    pts = [Vector((0, 0.2, 0.46)), Vector((0, 0.05, 0.72)), Vector((0, -0.4, 0.78)), Vector((0, -0.8, 0.66)),
           Vector((0, -0.95, 0.55))]
    b.tube(catmull(pts, 3), 0.022, "Abyss", sides=5)
    b.sphere((0, -0.96, 0.49), 0.075, "Lilac", cls="glass", alpha=0.4, segs=10, rings=7)
    b.sphere((0, -0.96, 0.49), 0.05, "NeonCyan", cls="neon", segs=8, rings=6)
    p_trigger(b, y=-0.12, z=0.18, guard="Abyss")
    finish(b, -1.12, zb + 0.02)


@model("Pistol_LeviathanCannon", CAT, "Legendary. A big sea-monster hand cannon: the muzzle is an open jaw with teeth and "
                                      "a glowing throat, with glowing eyes, fins and scales.")
def leviathan_cannon(b):
    p_grip(b, "Starwhale", lines="Teal")
    c = Vector((0, -0.4, 0.5))
    b.sphere(c, (0.27, 0.95, 0.3), "Starwhale", segs=16, rings=10)
    b.sphere(c + Vector((0, -0.1, -0.12)), (0.24, 0.85, 0.2), "Teal", segs=14, rings=8)
    # jaws
    m = Vector((0, -1.3, 0.52))
    b.sphere(m + Vector((0, 0.05, 0.1)), (0.24, 0.3, 0.13), "Starwhale", segs=12, rings=8)
    b.sphere(m + Vector((0, 0.08, -0.14)), (0.22, 0.28, 0.1), "Teal", segs=12, rings=8)
    b.sphere(m + Vector((0, 0.05, -0.02)), (0.16, 0.2, 0.1), "Maw", segs=10, rings=6)
    b.sphere(m + Vector((0, 0.12, -0.02)), 0.09, "NeonCyan", cls="neon", segs=10, rings=6)
    for k in range(7):
        a = math.radians(-60 + k * 20)
        p = m + Vector((0.18 * math.sin(a), -0.12 + 0.08 * abs(math.sin(a)), 0.05))
        b.cone(p, 0.03, 0.1, "Bone", rot=(180, 0, 0), segs=5)
        q = m + Vector((0.17 * math.sin(a), -0.1 + 0.08 * abs(math.sin(a)), -0.1))
        b.cone(q, 0.026, 0.08, "Bone", segs=5)
    for sx in (-1, 1):
        b.eye(c + Vector((sx * 0.22, -0.6, 0.16)), 0.06, look=(sx, -0.6, 0.2), style="slit", iris="NeonCyan",
              tilt=sx * 10)
        # side fin
        b.tube([c + Vector((sx * 0.24, -0.1, -0.08)), c + Vector((sx * 0.42, 0.1, -0.2)),
                c + Vector((sx * 0.5, 0.3, -0.26))], [0.07, 0.05, 0.01], "StarwhaleLight", sides=6, sx=0.3)
    # dorsal fin
    b.tube([c + Vector((0, -0.2, 0.27)), c + Vector((0, 0.05, 0.5)), c + Vector((0, 0.35, 0.55))], [0.1, 0.06, 0.01],
           "StarwhaleLight", sides=6, sx=0.3)
    # tail fin at the back
    for sz in (-1, 1):
        b.tube([c + Vector((0, 0.9, 0.0)), c + Vector((0, 1.05, sz * 0.12)), c + Vector((0, 1.15, sz * 0.25))],
               [0.08, 0.05, 0.01], "StarwhaleLight", sides=6, sx=0.3)
    # scales
    for row in range(2):
        for k in range(5):
            y = c.y + 0.5 - k * 0.22
            z = c.z + 0.13 - row * 0.12
            b.sphere((-0.24 + row * 0.03, y, z), (0.04, 0.08, 0.06), "StarwhaleLight", segs=6, rings=4)
    b.sphere(c + Vector((-0.27, -0.1, 0.0)), 0.03, "NeonCyan", cls="neon", segs=6, rings=4)
    p_trigger(b, guard="Teal", y=-0.2, z=0.2)
    finish(b, -1.55, 0.5)
