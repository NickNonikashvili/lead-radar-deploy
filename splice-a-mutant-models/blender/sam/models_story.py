"""Story characters (design/specs/Story_and_Intro.md).

NPC_ProfessorHelix: the friendly head scientist who tells the story, gives the intro and the story toasts.
Same conventions as every model: 1 unit = 1 stud, Z up, front faces -Y, stands on z = 0, centred.
The mouth is its own group so a portrait renderer (or a script in Roblox) can swap it for a talking one.
"""
import math

from mathutils import Vector

from .core import model, align
from .models_world import helix

STORY = "Story"


HEAD_C = (0.0, 0.0, 4.75)
HEAD_R = (1.32, 1.22, 1.24)


def face_y(x, z, out=0.0):
    """Front surface of the head (y < 0) at (x, z), pushed `out` further forward."""
    k = 1 - (x / HEAD_R[0]) ** 2 - ((z - HEAD_C[2]) / HEAD_R[2]) ** 2
    return -HEAD_R[1] * math.sqrt(max(k, 0.0)) - out


def _arc(cx, cz, half_w, depth, n=11, out=0.02):
    """A smile curve lying on the face (x left-right, z lowest in the middle)."""
    pts = []
    for i in range(n):
        t = -1 + 2 * i / (n - 1)
        x, z = cx + t * half_w, cz - depth * (1 - t * t)
        pts.append(Vector((x, face_y(x, z, out), z)))
    return pts


def professor_mouth(m, open_mouth=False):
    """Smile (closed) or open talking mouth, on the face of NPC_ProfessorHelix."""
    if open_mouth:
        # a half-oval opening with a tongue, slightly sunk into the head
        m.sphere((0, face_y(0, 4.26, -0.06), 4.26), (0.34, 0.1, 0.24), "Mouth")
        m.sphere((0, face_y(0, 4.15, -0.03), 4.15), (0.2, 0.08, 0.1), "Tongue")
    else:
        m.tube(_arc(0, 4.38, 0.34, 0.15), 0.065, "Mouth")
        for sx in (-1, 1):
            m.sphere((sx * 0.35, face_y(sx * 0.35, 4.39, 0.0), 4.39), 0.075, "Mouth", segs=10, rings=6)


@model("NPC_ProfessorHelix", STORY,
       "Professor Helix, the head scientist who tells the story (Story_and_Intro.md): big head, round teal "
       "goggles over big eyes, fluffy white hair with a DNA-twist curl on top, white lab coat with a pink bow "
       "tie, a slime stain and a test-tube pocket, waving with his right hand and holding a glowing goo flask "
       "in his left. ~4.9 wide x 3.3 deep x 7.4 tall. NPC_ProfessorHelix_Mouth = the smile, a separate part so "
       "a talking mouth can replace it. Stand him next to the Quest Board on the Splice Lab, facing the street.")
def professor_helix(m):
    G = "NPC_ProfessorHelix"
    # -- shoes and legs ------------------------------------------------------
    for sx in (-1, 1):
        m.sphere((sx * 0.42, -0.12, 0.24), (0.36, 0.55, 0.26), "Charcoal", cut_below=0.0)
        m.cyl((sx * 0.4, 0.05, 0.3), 0.27, 0.9, "Navy", segs=16)
    # -- lab coat: a soft bell from the knees to the shoulders ----------------
    coat = [(0.0, 0.92), (1.22, 0.92), (1.3, 1.02), (1.24, 1.5), (1.14, 2.2), (1.08, 2.8), (1.0, 3.2),
            (0.78, 3.48), (0.5, 3.62), (0.0, 3.66)]
    m.lathe(coat, "LabWhite", segs=32, scale=(1.0, 0.82, 1.0))
    # coat hem stripe and the collar
    m.torus((0, 0, 1.0), 1.26, 0.08, "LabTeal", scale=(1.0, 0.82, 1.0))
    m.torus((0, 0, 3.5), 0.62, 0.14, "LabTeal", scale=(1.0, 0.85, 1.0))
    # front opening: a teal shirt strip and three buttons
    m.box((0, -0.9, 2.45), (0.34, 0.12, 1.9), "LabTealLight", bevel=0.05)
    for k, z in enumerate((2.0, 2.55, 3.05)):
        m.sphere((0.26, -0.93 + 0.02 * k, z), 0.09, "LabTeal", segs=12, rings=8)
    # pink bow tie
    for sx in (-1, 1):
        m.cone((sx * 0.42, -0.76, 3.42), 0.2, 0.36, "DNAPink", rot=(0, -sx * 90, 0), segs=12)
    m.sphere((0, -0.79, 3.42), 0.11, "HotPink", segs=12, rings=8)
    # chest pocket with two test tubes (left side of the coat = his left = +X)
    m.box((0.55, -0.83, 2.65), (0.48, 0.1, 0.44), "LightGrey", bevel=0.05)
    for dx, col in ((-0.1, "ToxicGreen"), (0.1, "DNAPink")):
        m.cyl((0.55 + dx, -0.86, 2.55), 0.07, 0.62, "GlassTint", cls="glass", alpha=0.45, segs=10)
        m.cyl((0.55 + dx, -0.86, 2.56), 0.06, 0.3, col, segs=10)
    # a slime stain on the coat (lower right of the picture = his right = -X)
    m.sphere((-0.5, -0.97, 1.6), (0.3, 0.08, 0.23), "SlimeGreen", rot=(0, 0, 10))
    m.sphere((-0.42, -0.98, 1.36), (0.1, 0.06, 0.15), "SlimeGreen")
    # -- arms ---------------------------------------------------------------
    # right arm (-X) up in a wave
    sh_r = Vector((-0.98, 0.0, 3.2))
    el_r = Vector((-1.9, -0.2, 3.55))
    ha_r = Vector((-2.45, -0.35, 4.55))
    m.tube([sh_r, (sh_r + el_r) / 2, el_r, (el_r + ha_r) / 2, ha_r], 0.3, "LabWhite", sides=14)
    m.torus(ha_r + (el_r - ha_r).normalized() * 0.32, 0.27, 0.08, "LabTeal",
            rot=align(ha_r - el_r), segs=20, rsegs=8)
    m.sphere(ha_r + Vector((0, 0, 0.12)), (0.32, 0.26, 0.36), "LabTeal", segs=16, rings=10)
    m.sphere(ha_r + Vector((0.22, -0.05, 0.02)), (0.12, 0.12, 0.17), "LabTeal", rot=(0, -30, 0))
    # left arm (+X) bent forward holding a glowing goo flask
    sh_l = Vector((0.98, 0.0, 3.2))
    el_l = Vector((1.45, -0.2, 2.45))
    ha_l = Vector((1.15, -0.75, 2.2))
    m.tube([sh_l, (sh_l + el_l) / 2, el_l, (el_l + ha_l) / 2, ha_l], 0.3, "LabWhite", sides=14)
    m.torus(ha_l + (el_l - ha_l).normalized() * 0.32, 0.27, 0.08, "LabTeal",
            rot=align(ha_l - el_l), segs=20, rsegs=8)
    fl = ha_l + Vector((0.0, -0.18, 0.0))
    m.sphere(fl + Vector((0, 0, 0.32)), 0.36, "GlassTint", cls="glass", alpha=0.4, segs=18, rings=12)
    m.sphere(fl + Vector((0, 0, 0.24)), 0.28, "ToxicGreen", cls="neon", segs=16, rings=10, cut_below=None)
    m.cyl(fl + Vector((0, 0, 0.6)), 0.12, 0.3, "GlassTint", cls="glass", alpha=0.45, segs=12)
    m.cyl(fl + Vector((0, 0, 0.88)), 0.15, 0.14, "Wood", segs=12, bevel=0.03)
    m.sphere(ha_l + Vector((0.05, 0.08, 0.05)), (0.3, 0.26, 0.28), "LabTeal", segs=16, rings=10)
    # -- head ---------------------------------------------------------------
    m.cyl((0, 0, 3.5), 0.32, 0.4, "Peach", segs=16)
    head = Vector((0, 0, 4.75))
    m.sphere(head, (1.32, 1.22, 1.24), "Peach", segs=32, rings=20)
    for sx in (-1, 1):
        m.sphere((sx * 1.3, 0.05, 4.7), (0.2, 0.14, 0.28), "Peach", segs=12, rings=8)   # ears
        m.sphere((sx * 0.72, face_y(sx * 0.72, 4.32, -0.03), 4.32), (0.22, 0.07, 0.14), "Blush",
                 rot=(0, 0, -sx * 30), segs=12, rings=8)                                 # cheeks
    m.sphere((0, -1.28, 4.62), (0.2, 0.17, 0.17), "Peach", segs=14, rings=10)             # nose
    # big eyes behind round goggles
    for sx in (-1, 1):
        c = Vector((sx * 0.5, -1.0, 4.95))
        m.eye(c, 0.36, look=(sx * -0.05, -1, 0.02))
        m.torus(c + Vector((0, -0.3, 0)), 0.5, 0.11, "LabTeal", rot=(90, 0, 0), segs=28, rsegs=10)
        m.cyl(c + Vector((0, -0.38, 0)), 0.46, 0.04, "GlassTint", rot=(90, 0, 0), cls="glass", alpha=0.25,
              segs=24)
    m.box((0, -1.3, 4.98), (0.24, 0.12, 0.12), "LabTealDark", bevel=0.05)                # goggle bridge
    m.torus((0, 0.02, 4.96), 1.3, 0.08, "Charcoal", scale=(1.0, 0.95, 1.0), segs=40, rsegs=8)  # strap
    # fluffy white hair: puffs around the sides and the back, bald on top
    for k, a in enumerate((-112, -88, -64, -40, -14, 14, 40, 64, 88, 112)):
        r = math.radians(a)
        x, y = math.sin(r) * 1.18, math.cos(r) * 1.08
        z = 5.15 + 0.25 * math.cos(r)
        m.sphere((x, y, z), 0.42 + 0.06 * (k % 2), "OffWhite", segs=14, rings=10)
    for sx in (-1, 1):
        m.sphere((sx * 1.42, -0.15, 5.25), (0.36, 0.42, 0.4), "OffWhite", segs=14, rings=10)
        m.sphere((sx * 0.6, -0.55, 5.74), (0.36, 0.16, 0.13), "OffWhite", rot=(0, sx * 12, 0))   # eyebrows
    # the DNA-twist curl on top
    helix(m, (0, 0.05, 5.85), (0.05, -0.1, 7.15), 0.26, 1.6, 0.085, rungs=5, steps=36)
    m.sphere((0.05, -0.1, 7.3), 0.17, "DNAPink", segs=12, rings=8)
    # -- mouth (own group) ------------------------------------------------------
    m.set_group(G + "_Mouth")
    professor_mouth(m, open_mouth=False)
    m.set_group(G)
