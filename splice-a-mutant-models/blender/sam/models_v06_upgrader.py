"""v0.6: the Upgrader (replaces the Splicer), the per-player zone gate barrier and two VFX props.

Front faces -Y in Blender (= -Z in Roblox after export). Glowing parts are separate pieces named
<group>__Neon_<Colour>, glass is <group>__Glass_<Colour>_<alpha>. Pivot = bottom centre, 1 unit = 1 stud.

Part names the code needs (see Update_v0.6/3_Upgrader_and_Props/UPGRADER.md):
    Sim_Upgrader                      the machine body (paint)
    Sim_Upgrader_Chamber__Glass_*     the glass tube round the mutant
    Sim_Upgrader_Floor__Neon_NeonMint the glowing floor the mutant stands on
    Star01 .. Star10 (__Neon_NeonGold)   the 10 star lamps, lit 0-10
    Socket_Catalyst / Socket_RainbowSerum / Socket_Essence           the three ingredient cradles
    Socket_<Item>_Glow__Neon_*        the parts that light up when that item is used
    Socket_<Item>_Flow__Neon_*        the glowing core of the pipe from that socket into the chamber
    Sim_Upgrader_Beacon__Neon_NeonGold   the three chevrons on top
    Sim_Upgrader_Screen               blank front screen (SurfaceGui: "Ready in 42:17")
    Sim_Upgrader_LockSign             blank plate under the screen (SurfaceGui: "Reach level 50 ...")
    PromptAnchor                      small box in front of the console: put the ProximityPrompt here, Transparency 1
"""
import math
from mathutils import Vector
from .core import model, align, catmull, star_poly, circle_poly, rounded_rect_poly

CAT = "UpgraderV06"

STAR_R = 3.2           # radius of the star crown (star centres)
STAR_Z = 7.95          # height of the star crown centre
CHAMBER_R = 2.45
FLOOR_Z = 1.95         # top of the chamber floor (the mutant stands here)
SOCKETS = (            # name, angle (deg, 270 = front), glow colour
    ("Catalyst", 205.0, "NeonMagenta"),
    ("RainbowSerum", 90.0, "NeonWhite"),
    ("Essence", 335.0, "NeonOrange"),
)
SOCKET_R = 5.35


def _pol(r, ang_deg, z=0.0):
    a = math.radians(ang_deg)
    return Vector((r * math.cos(a), r * math.sin(a), z))


def _socket_catalyst(m, top, glow):
    """Test-tube clamp: a slanted cradle with a vial-shaped slot and a magenta glow ring."""
    m.set_group("Socket_Catalyst")
    m.cyl(top, 0.95, 0.35, "LabWhite", bevel=0.1, segs=16)
    m.cyl(top + Vector((0, 0, 0.35)), 0.55, 1.5, "LabTealDark", r2=0.42, segs=12, bevel=0.06)
    for k in range(3):
        a = math.radians(90 + 120 * k)
        p = top + Vector((0.62 * math.cos(a), 0.62 * math.sin(a), 0.35))
        m.tube([p, p + Vector((0.05 * math.cos(a), 0.05 * math.sin(a), 1.1)),
                p + Vector((-0.12 * math.cos(a), -0.12 * math.sin(a), 1.75))], 0.1, "Steel", sides=8)
    # the slot: an empty glass vial that shows the catalyst when one is used
    m.set_group("Socket_Catalyst_Slot")
    m.cyl(top + Vector((0, 0, 1.85)), 0.33, 1.15, "GlassTint", segs=14, cls="glass", alpha=0.35, cap=False)
    m.set_group("Socket_Catalyst_Glow")
    m.torus(top + Vector((0, 0, 1.85)), 0.42, 0.09, glow, segs=20, rsegs=6, cls="neon")
    m.torus(top + Vector((0, 0, 0.52)), 0.98, 0.08, glow, segs=24, rsegs=6, cls="neon")
    m.cyl(top + Vector((0, 0, 1.9)), 0.26, 0.7, glow, segs=10, cls="neon")


def _socket_serum(m, top):
    """Round flask cradle with a ring of six rainbow segments."""
    m.set_group("Socket_RainbowSerum")
    m.cyl(top, 1.0, 0.35, "LabWhite", bevel=0.1, segs=16)
    m.lathe([(0.0, 0.35), (0.85, 0.4), (0.95, 0.8), (0.7, 1.15), (0.0, 1.2)], "LabTealDark", loc=top, segs=18)
    m.set_group("Socket_RainbowSerum_Slot")
    m.lathe([(0.0, 1.15), (0.55, 1.25), (0.78, 1.7), (0.6, 2.2), (0.28, 2.45), (0.26, 2.85)], "GlassTint",
            loc=top, segs=16, cls="glass", alpha=0.35, cap_top=False)
    m.set_group("Socket_RainbowSerum_Glow")
    cols = ("Red", "Orange", "Yellow", "Green", "Blue", "Purple")
    for k, c in enumerate(cols):
        a0 = math.radians(60 * k + 4)
        a1 = math.radians(60 * (k + 1) - 4)
        pts = [top + Vector((1.12 * math.cos(a0 + (a1 - a0) * i / 5), 1.12 * math.sin(a0 + (a1 - a0) * i / 5),
                             1.0)) for i in range(6)]
        m.tube(pts, 0.11, c, sides=8, cls="neon")
    m.sphere(top + Vector((0, 0, 1.75)), 0.42, "NeonWhite", segs=14, rings=8, cls="neon")


def _socket_essence(m, top, glow):
    """Four-prong claw holding an orb slot; one small gem per element on the prongs."""
    m.set_group("Socket_Essence")
    m.cyl(top, 0.95, 0.35, "LabWhite", bevel=0.1, segs=16)
    m.cyl(top + Vector((0, 0, 0.35)), 0.45, 0.6, "LabTealDark", segs=12, bevel=0.06)
    gems = ("Blue", "Orange", "Lime", "Yellow")      # Water, Fire, Acid, Lightning
    for k in range(4):
        a = math.radians(45 + 90 * k)
        c, s = math.cos(a), math.sin(a)
        base = top + Vector((0.35 * c, 0.35 * s, 0.9))
        pts = [base, base + Vector((0.45 * c, 0.45 * s, 0.55)), base + Vector((0.38 * c, 0.38 * s, 1.25)),
               base + Vector((0.12 * c, 0.12 * s, 1.6))]
        m.tube(pts, [0.13, 0.12, 0.1, 0.05], "Steel", sides=8)
        m.set_group("Socket_Essence_Gems")
        m.ico(base + Vector((0.5 * c, 0.5 * s, 0.62)), 0.15, gems[k], subdiv=1)
        m.set_group("Socket_Essence")
    m.set_group("Socket_Essence_Slot")
    m.sphere(top + Vector((0, 0, 1.55)), 0.5, "GlassTint", segs=14, rings=8, cls="glass", alpha=0.35)
    m.set_group("Socket_Essence_Glow")
    m.sphere(top + Vector((0, 0, 1.55)), 0.3, glow, segs=12, rings=8, cls="neon")
    m.torus(top + Vector((0, 0, 0.52)), 0.98, 0.08, glow, segs=24, rsegs=6, cls="neon")


# --------------------------------------------------------------------------
# the machine
# --------------------------------------------------------------------------
@model("Sim_Upgrader", CAT,
       "The Upgrader (v0.6, replaces the Splicer): one shared machine on Glowshroom Grove, about 15 wide and 12 "
       "tall. A mutant stands in the glass chamber (floor top at (0,0,1.95)); 10 star lamps (Star01..Star10) "
       "ring the top; three ingredient sockets (Catalyst front-left, Rainbow Serum back, Essence front-right) "
       "feed glass pipes into the chamber; a front console holds the timer screen, the lock sign and "
       "PromptAnchor. Players stand round the platform; each sees their own UI.")
def sim_upgrader(m):
    me = m.name
    # ---- platform: two round tiers and a mint trim
    m.cyl((0, 0, 0), 7.45, 0.5, "Graphite", segs=28, bevel=0.15)
    m.cyl((0, 0, 0.5), 6.95, 0.35, "Slab", segs=28, bevel=0.1)
    m.torus((0, 0, 0.5), 7.2, 0.1, "Verdigris", segs=40, rsegs=6)
    m.set_group("Sim_Upgrader_Trim")
    for k in range(16):
        a = 360.0 * k / 16 + 11.25
        m.box(_pol(7.42, a, 0.25), (0.5, 0.14, 0.16), "NeonMint", rot=(0, 0, a + 90), bevel=0.04, cls="neon")
    m.set_group(me)
    # front step
    m.box((0, -7.35, 0.2), (4.6, 1.4, 0.4), "SlabDark", bevel=0.12)

    # ---- chamber: pedestal, glowing floor, glass tube, cap
    m.cyl((0, 0, 0.85), 2.9, 1.0, "LabWhite", bevel=0.25, segs=32)
    m.torus((0, 0, 1.35), 2.92, 0.17, "LabTeal", segs=32, rsegs=6)
    m.set_group("Sim_Upgrader_Floor")
    m.cyl((0, 0, 1.85), 2.35, 0.1, "NeonMint", segs=32, cls="neon")
    m.set_group(me)
    m.torus((0, 0, 1.92), CHAMBER_R + 0.05, 0.12, "LabTealDark", segs=32, rsegs=6)
    m.set_group("Sim_Upgrader_Chamber")
    m.cyl((0, 0, 1.95), CHAMBER_R, 4.6, "GlassTint", segs=32, cls="glass", alpha=0.28, cap=False)
    m.set_group(me)
    for a in (45, 135, 225, 315):
        p = _pol(CHAMBER_R + 0.12, a, 1.9)
        m.cyl(p, 0.17, 4.7, "Steel", segs=10)
    m.cyl((0, 0, 6.5), 2.95, 0.85, "LabWhite", bevel=0.3, segs=32)
    m.torus((0, 0, 6.92), 2.97, 0.17, "LabTeal", segs=32, rsegs=6)
    m.lathe([(2.45, 7.35), (2.2, 7.75), (1.5, 8.15), (0.75, 8.3), (0.0, 8.32)], "LabTealDark", segs=32)

    # ---- star crown: a band on the cap with 10 outward-facing stars (Star01 = front, then clockwise seen
    # from above: Star02..Star05 run round the left side, Star06 is at the back, Star07..Star10 the right side)
    m.lathe([(2.8, 7.35), (3.08, 7.4), (3.12, 7.95), (3.08, 8.5), (2.8, 8.55)], "Graphite", segs=40,
            cap_bottom=False)
    for z in (7.4, 8.5):
        m.torus((0, 0, z), 3.1, 0.07, "LabTeal", segs=40, rsegs=5)
    for i in range(10):
        a = 270.0 - 36.0 * i
        p = _pol(STAR_R, a, STAR_Z)
        m.set_group("Star%02d" % (i + 1))
        m.star(p, 0.52, 0.2, "NeonGold", rot=(90, 0, a + 90), bevel=0.05, cls="neon")
        m.set_group(me)

    # ---- beacon: mast with three up-chevrons (the "upgrade" sign), seen from the front and the back
    m.cyl((0, 0, 8.55), 0.3, 0.75, "Steel", segs=12)
    m.cyl((0, 0, 9.25), 0.6, 0.22, "Graphite", segs=16, bevel=0.06)
    m.set_group("Sim_Upgrader_Beacon")
    arrow = [(-0.42, 0.0), (0.42, 0.0), (0.42, 1.0), (1.15, 1.0), (0.0, 2.25), (-1.15, 1.0), (-0.42, 1.0)]
    m.extrude(arrow, 0.42, "NeonGold", loc=(0, 0, 9.47), rot=(90, 0, 0), bevel=0.12, bseg=1, cls="neon")
    m.set_group(me)
    m.torus((0, 0, 10.55), 1.55, 0.13, "Graphite", rot=(90, 0, 0), segs=36, rsegs=6)

    # ---- timer screen on the front of the cap (flat and vertical, so a SurfaceGui on its Front face works)
    m.box((0, -2.8, 6.9), (3.5, 0.55, 1.02), "LabTealDark", bevel=0.14)
    m.set_group("Sim_Upgrader_Screen")
    m.box((0, -3.1, 6.9), (3.1, 0.06, 0.78), "Screen", bevel=0.02, sharp=30)
    m.set_group(me)

    # ---- three socket pylons with glass pipes into the chamber cap
    for name, ang, glow in SOCKETS:
        base = _pol(SOCKET_R, ang, 0.85)
        h = 2.6 if name != "RainbowSerum" else 3.3
        m.box(base + Vector((0, 0, h / 2)), (1.5, 1.5, h), "Graphite", rot=(0, 0, ang), bevel=0.2)
        m.box(base + Vector((0, 0, h * 0.55)), (1.56, 1.2, h * 0.6), "Panel", rot=(0, 0, ang), bevel=0.1)
        m.cyl(base + Vector((0, 0, h)), 0.9, 0.18, "Verdigris", segs=16, bevel=0.05)
        top = base + Vector((0, 0, h + 0.18))
        if name == "Catalyst":
            _socket_catalyst(m, top, glow)
            flow_col = "NeonMagenta"
        elif name == "RainbowSerum":
            _socket_serum(m, top)
            flow_col = "NeonWhite"
        else:
            _socket_essence(m, top, glow)
            flow_col = "NeonOrange"
        # pipe from the back of the cradle up and over into the chamber cap
        start = top + Vector((0, 0, 0.2)) + _pol(-0.95, ang)
        end = _pol(2.35, ang, 7.0)
        mid1 = start + _pol(-0.9, ang) + Vector((0, 0, 2.2))
        mid2 = end + _pol(1.1, ang) + Vector((0, 0, 0.8))
        pts = catmull([start, mid1, mid2, end], 5)
        m.set_group("Socket_%s_Pipe" % name)
        m.tube(pts, 0.24, "GlassTint", sides=10, cls="glass", alpha=0.35)
        m.set_group("Socket_%s_Flow" % name)
        m.tube(pts, 0.1, flow_col, sides=8, cls="neon")
        m.set_group(me)
        for t in (2, len(pts) - 3):
            p = Vector(pts[t]); d = (Vector(pts[t + 1]) - Vector(pts[t - 1])).normalized()
            m.torus(p, 0.3, 0.09, "Steel", rot=align(d), segs=12, rsegs=6)

    # ---- front console: slanted terminal with the lock sign and the prompt anchor
    cx, cy = 0.0, -5.0
    prof = [(-0.95, 0.0), (0.95, 0.0), (0.95, 2.6), (-0.6, 2.0)]
    from .models_lab import YZ_PLANE
    m.extrude(prof, 3.6, "Graphite", loc=(cx, cy, 0.85), rot=YZ_PLANE, bevel=0.18, bseg=2)
    nrm = Vector((0, -0.6, 1.55)).normalized()
    face_c = Vector((cx, cy + 0.175, 0.85 + 2.3))
    m.box(face_c + nrm * 0.05, (3.15, 1.45, 0.14), "Verdigris", rot=align(nrm), bevel=0.05)
    # lock sign plate on the console's front face
    m.box((cx, cy - 0.9, 1.95), (2.9, 0.36, 1.05), "SlabDark", bevel=0.06)
    m.set_group("Sim_Upgrader_LockSign")
    m.box((cx, cy - 1.09, 1.95), (2.6, 0.04, 0.8), "Screen", bevel=0.01, sharp=30)
    m.set_group(me)
    # glow strips either side of the console
    m.set_group("Sim_Upgrader_Lamps")
    for dx in (-1.95, 1.95):
        m.box((cx + dx, cy - 0.2, 1.7), (0.16, 0.16, 1.6), "NeonMint", bevel=0.04, cls="neon")
    m.set_group("PromptAnchor")
    m.box((cx, cy - 1.9, 1.5), (0.6, 0.6, 0.6), "NeonMint", bevel=0.05)
    m.set_group(me)
    m.meta["render"] = dict(view=(0.5, -1.0, 0.42))


# --------------------------------------------------------------------------
# per-player zone gate barrier
# --------------------------------------------------------------------------
def _padlock(m, y, flip, s=1.0):
    """Chunky padlock on the barrier face. y = face position, flip = +1 for the back face."""
    z = 5.3
    m.set_group("Zone_GateBarrier_Lock")
    m.box((0, y, z), (2.0 * s, 0.45, 1.65 * s), "Graphite", bevel=0.25)
    m.torus((0, y, z + 0.85 * s), 0.68 * s, 0.2 * s, "Steel", rot=(90, 0, 0), segs=24, rsegs=8)
    m.box((-0.68 * s, y, z + 0.55 * s), (0.4 * s, 0.4, 0.6 * s), "Steel", bevel=0.08)
    m.box((0.68 * s, y, z + 0.55 * s), (0.4 * s, 0.4, 0.6 * s), "Steel", bevel=0.08)
    m.set_group("Zone_GateBarrier_Keyhole")
    by = (y - 0.22) if flip < 0 else (y + 0.28)
    m.cyl((0, by, z + 0.1 * s), 0.2 * s, 0.06, "NeonCyan", rot=(90, 0, 0), segs=12, cls="neon")
    m.box((0, y + flip * 0.25, z - 0.25 * s), (0.16 * s, 0.06, 0.5 * s), "NeonCyan", bevel=0.02, cls="neon")


@model("Zone_GateBarrier", CAT,
       "Per-player gate barrier (v0.6): a glass energy membrane 10.3 wide x 8.7 tall with a padlock on both "
       "faces and a blank sign plate (Zone_GateBarrier_Sign, SurfaceGui: 'Lv 48 . 1.2B'). Fits the opening of "
       "Zone_Gate (place its pivot at the gate pivot + (0, 0, 0.45)). The client shows or hides it per player.")
def zone_gate_barrier(m):
    W, H = 10.3, 8.7
    m.set_group("Zone_GateBarrier")
    m.box((0, 0, H / 2), (W, 0.22, H), "Crystal", cls="glass", alpha=0.3, bevel=0.03)
    m.set_group("Zone_GateBarrier_Glow")
    for z in (0.2, H - 0.2):
        m.box((0, 0, z), (W, 0.34, 0.24), "NeonCyan", bevel=0.06, cls="neon")
    for x in (-W / 2 + 0.12, W / 2 - 0.12):
        m.box((x, 0, H / 2), (0.24, 0.34, H), "NeonCyan", bevel=0.06, cls="neon")
    # thin diagonal hex lines across the membrane (a lattice look, few tris)
    for k in range(-3, 4):
        x = k * 1.45
        m.box((x, 0, 2.2), (0.06, 0.26, 3.2), "NeonCyan", rot=(0, 28, 0), bevel=0.0, cls="neon")
        m.box((x, 0, 7.2), (0.06, 0.26, 2.2), "NeonCyan", rot=(0, -28, 0), bevel=0.0, cls="neon")
    for y, flip in ((-0.35, -1), (0.35, 1)):
        _padlock(m, y, flip)
        m.set_group("Zone_GateBarrier_Frame")
        m.box((0, y, 3.25), (4.2, 0.24, 1.2), "Graphite", bevel=0.14)
        m.set_group("Zone_GateBarrier_Sign")
        m.box((0, y + flip * 0.14, 3.25), (3.85, 0.04, 0.9), "Screen", bevel=0.01, sharp=30)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.25))


# --------------------------------------------------------------------------
# VFX props
# --------------------------------------------------------------------------
@model("Sim_UpgradeStar", CAT,
       "Upgrade star (v0.6 VFX): a chunky gold star with a glowing rim, about 2 studs across. Pops out of the "
       "chamber and flies to the star crown when an upgrade finishes; also good for BillboardGui-free effects.")
def sim_upgrade_star(m):
    m.set_group("Sim_UpgradeStar")
    m.star((0, 0, 0.92), 1.0, 0.42, "Gold", rot=(90, 0, 0), bevel=0.14, bseg=2)
    m.set_group("Sim_UpgradeStar_Glow")
    m.star((0, 0.0, 0.92), 0.55, 0.5, "NeonGold", rot=(90, 0, 0), bevel=0.06, cls="neon")
    m.extrude(star_poly(1.14, 0.56, 5), 0.16, "NeonGold", loc=(0, 0.08, 0.92), rot=(90, 0, 0), cls="neon")
    m.meta["render"] = dict(view=(0.25, -1.0, 0.2))


@model("Sim_UpgraderBeam", CAT,
       "Upgrade beam (v0.6 VFX): a vertical beam, 2.4 across and 12 tall, a glass sleeve round a neon core "
       "with three rings. Grows up out of the chamber during an upgrade (scale it on Y in Roblox).")
def sim_upgrader_beam(m):
    m.set_group("Sim_UpgraderBeam_Core")
    m.cyl((0, 0, 0), 0.55, 12.0, "NeonMint", segs=16, cls="neon")
    m.set_group("Sim_UpgraderBeam")
    m.cyl((0, 0, 0), 1.2, 12.0, "GlassGreen", r2=0.9, segs=20, cls="glass", alpha=0.6, cap=False)
    m.set_group("Sim_UpgraderBeam_Rings")
    for z, r in ((2.5, 1.35), (6.0, 1.22), (9.5, 1.08)):
        m.torus((0, 0, z), r, 0.1, "NeonGold", segs=24, rsegs=6, cls="neon")
    m.meta["render"] = dict(view=(0.45, -1.0, 0.25))
