"""BOSS: The Tow-King (Graveyard of Trucks, Lv 15). A tow truck rebuilt into a crawling scrap giant.
Imported by monsters_a_graveyard.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monsters_a_lib import *

CAT = "Monsters/Graveyard_of_Trucks"


def box(size=(1, 1, 1), loc=(0, 0, 0), rot=(0, 0, 0), color="ash", bevel=0.0, name="box", taper=None, segments=1):
    """single-segment bevel boxes keep the boss under the triangle budget"""
    return K.box(size, loc, rot, color, bevel, name, taper, segments)


def between(make, p0, p1, roll=0.0):
    """make(L) builds a part along local +Z centred at origin; orient it from p0 to p1."""
    a, b = Vector(p0), Vector(p1)
    L = (b - a).length
    ob = make(L)
    orient_ob(ob, tuple((a + b) / 2), tuple(b - a), roll=roll)
    return ob


def beam(p0, p1, w, h, color, bevel=0.06, roll=0.0):
    return between(lambda L: box((w, h, L), color=color, bevel=bevel, name="beam", segments=1), p0, p1, roll)


def piston(p0, p1, r, ext=0.55):
    """hydraulic ram: barrel from p0, chrome rod to p1"""
    a, b = Vector(p0), Vector(p1)
    m = a.lerp(b, ext)
    barrel = between(lambda L: cyl(r, L, color="steel_dark", segs=12, name="barrel"), tuple(a), tuple(m))
    rod = between(lambda L: cyl(r * 0.55, L, color="chrome", segs=10, name="rod"), tuple(m), tuple(b))
    cap = between(lambda L: cyl(r * 1.15, L, color="steel", segs=12, name="gland"), tuple(m - (m - a).normalized() * 0.15),
                  tuple(m + (b - a).normalized() * 0.05))
    eyes = []
    for p in (a, b):
        e = cyl(r * 0.9, r * 1.4, color="steel_dark", segs=10, name="pin")
        orient_ob(e, tuple(p), (1, 0, 0))
        eyes.append(e)
    return [barrel, rod, cap] + eyes


def wheel(center, r=1.55, w=1.0, axis=(1, 0, 0), rim="rust", tire="rubber", segs=18, hub=True, lugs=False):
    prof = [(0.0, -w / 2), (r * 0.72, -w / 2), (r * 0.95, -w * 0.44), (r, -w * 0.15), (r, w * 0.15), (r * 0.95, w * 0.44),
            (r * 0.72, w / 2), (0.0, w / 2)]
    t = lathe(prof, color=tire, segs=segs, name="tire")
    orient_ob(t, center, axis)
    parts = [t]
    if hub:
        rm = lathe([(0.0, -w * 0.53), (r * 0.5, -w * 0.53), (r * 0.62, -w * 0.45), (r * 0.62, w * 0.45),
                    (r * 0.5, w * 0.53), (0.0, w * 0.53)], color=rim, segs=16, name="rim")
        orient_ob(rm, center, axis)
        parts.append(rm)
        ax = Vector(axis).normalized()
        for k in range(6 if lugs else 0):
            a = 2 * math.pi * k / 6
            u = ax.orthogonal().normalized()
            v = ax.cross(u)
            p = Vector(center) + ax * w * 0.55 + (u * math.cos(a) + v * math.sin(a)) * r * 0.32
            n = cyl(0.07 * r, 0.12 * r, color="steel", segs=6, name="lugnut")
            orient_ob(n, tuple(p), tuple(ax))
            parts.append(n)
    return parts


def tow_king():
    P = {}   # parts per bone
    def put(bone, *objs):
        for o in objs:
            if isinstance(o, (list, tuple)):
                P.setdefault(bone, []).extend(o)
            else:
                P.setdefault(bone, []).append(o)

    # ---------------- cab = head (tilted down/forward) ----------------
    cab = []
    cab.append(box((8.0, 6.2, 3.6), loc=(0, 0, 1.8), color="ma_tow_paint", bevel=0.25, segments=2))
    cab.append(box((7.6, 4.6, 3.1), loc=(0, 0.6, 5.1), color="ma_tow_paint", bevel=0.3, taper=(0.96, 0.84), segments=2))
    cab.append(box((6.6, 0.14, 2.3), loc=(0, -1.58, 5.15), rot=(-16, 0, 0), color="glass_dark"))        # windscreen
    # windscreen cracks (thin dark ridges)
    for k in range(5):
        a = k * 37 + 10
        cr = box((0.05, 0.06, 1.2 + k * 0.15), loc=(0.8, -1.66, 5.1), rot=(-16, a, 0), color="soot")
        cab.append(cr)
    for x in (-3.84, 3.84):
        cab.append(box((0.12, 2.6, 1.8), loc=(x, 0.6, 5.2), color="glass_dark"))                         # side window
        cab.append(box((0.15, 0.5, 0.18), loc=(x * 1.02, -0.3, 3.2), color="chrome", bevel=0.04))        # handle
        cab.append(box((0.1, 0.25, 0.9), loc=(x * 1.04, -1.6, 5.6), rot=(0, 0, 0), color="steel_dark"))  # mirror arm
        cab.append(box((0.25, 0.7, 1.1), loc=(x * 1.12, -1.7, 5.9), color="chrome", bevel=0.05))         # mirror
    # upper grille (stays with the head) + headlights = eyes
    cab.append(box((6.4, 0.5, 1.6), loc=(0, -3.2, 2.6), color="steel_dark", bevel=0.08))
    for i in range(5):
        cab.append(box((6.0, 0.25, 0.1), loc=(0, -3.45, 2.0 + i * 0.3), color="chrome", bevel=0.02))
    eyes = []
    for x in (-2.75, 2.75):
        cab.append(cyl(0.62, 0.3, loc=(x, -3.25, 2.55), rot=(90, 0, 0), color="chrome", segs=20))
        eyes.append(cyl(0.5, 0.2, loc=(x, -3.38, 2.55), rot=(90, 0, 0), color="glow_amber", segs=20))
        eyes.append(cyl(0.22, 0.12, loc=(x * 0.78, -3.3, 1.55), rot=(90, 0, 0), color="glow_amber", segs=12))
    # roof light bar = the crown, with rebar spikes
    cab.append(box((5.6, 0.9, 0.35), loc=(0, 0.2, 6.75), color="steel_dark", bevel=0.06))
    for k in range(6):
        x = -2.3 + k * 0.92
        eyes.append(box((0.62, 0.7, 0.4), loc=(x, 0.2, 7.05), color="glow_amber", bevel=0.08))
    for k in range(7):
        x = -3.0 + k * 1.0
        h = 1.6 + (0.9 if k == 3 else 0.4 * (k % 2))
        sp = cone(0.12, h, color="rust_dark", segs=6, name="crown_spike")
        move(sp, rot=(-10 + 4 * (k - 3), (k - 3) * 6, 0), loc=(x, 0.65, 6.95 + h / 2))
        cab.append(sp)
    # cab furniture: sun visor, roof marker lights
    cab.append(box((7.0, 0.8, 0.12), loc=(0, -1.6, 6.55), rot=(-8, 0, 0), color="ma_tow_paint", bevel=0.03))
    # ---- transform head: tilt down 14 deg about the back-bottom edge, then place
    for o in cab + eyes:
        move(o, rot=(-14, 0, 0), loc=(0, -9.0, 4.2))
    put("Head", cab, eyes)
    # ---------------- jaw = bumper + lower grille, dropped open ----------------
    jaw = []
    jaw.append(box((8.8, 1.0, 1.0), loc=(0, -0.6, -0.4), color="steel_dark", bevel=0.15))              # bumper
    jaw.append(box((6.2, 0.8, 1.2), loc=(0, -0.2, 0.4), color="rust", bevel=0.08))
    for k in range(9):                                                                                 # teeth
        x = -3.6 + k * 0.9
        t = cone(0.22, 1.1 + 0.3 * (k % 2), color="steel", segs=6, name="tooth")
        move(t, loc=(x, -0.5, 1.4 + 0.15 * (k % 2)))
        jaw.append(t)
    for x in (-4.2, 4.2):
        jaw.append(box((0.7, 1.1, 0.35), loc=(x, -0.5, -0.4), color="paint_yellow", bevel=0.04))      # hazard ends
    for o in jaw:
        move(o, rot=(34, 0, 0), loc=(0, -11.6, 4.0))
    put("Jaw", jaw)
    # ---------------- body: chassis, engine, toolboxes, fuel tank, spine of tires ----------------
    body = []
    for x in (-1.9, 1.9):
        body.append(beam((x, -7.5, 5.0), (x, 3.0, 4.4), 0.45, 0.9, "rust_dark", bevel=0.05))
        body.append(beam((x, 3.0, 4.4), (x, 12.5, 3.6), 0.45, 0.9, "rust_dark", bevel=0.05))
    for y in (-6.0, -1.0, 4.0, 9.0):
        body.append(beam((-2.2, y, 4.6 - y * 0.06), (2.2, y, 4.6 - y * 0.06), 0.35, 0.6, "steel_dark", bevel=0.04))
    # engine block behind the head (exposed heart)
    body.append(box((3.4, 3.6, 2.4), loc=(0, -6.0, 6.3), color="iron", bevel=0.12))
    for x in (-1.0, 1.0):
        body.append(box((0.9, 3.4, 0.6), loc=(x, -6.0, 7.75), color="rust", bevel=0.08))               # valve covers
    body.append(cyl(0.7, 0.35, loc=(0, -7.9, 6.8), rot=(90, 0, 0), color="steel_dark", segs=16))        # pulley
    heart = [box((2.4, 0.2, 1.0), loc=(0, -4.15, 6.0), color="glow_ember", bevel=0.05)]               # furnace glow
    for x in (-1.75, 1.75):
        for k in range(3):
            heart.append(box((0.12, 0.6, 0.35), loc=(x, -6.9 + k * 1.0, 6.0), color="glow_ember"))
    body += [cyl(0.32, 6.5, loc=(x, -3.4, 9.3), rot=(-8, 4 * (1 if x > 0 else -1), 0), color="rust_dark", segs=10)
             for x in (-2.6, 2.6)]                                                                     # exhaust stacks
    body += [cyl(0.4, 0.5, loc=(x, -3.0, 12.45), rot=(-30, 0, 0), color="soot", segs=10) for x in (-2.75, 2.75)]
    # bonnet bent over the engine like a carapace, fenders over the shoulder wheels, crane housing
    hood = box((5.0, 4.4, 0.25), loc=(0, 0, 0), color="ma_tow_paint", bevel=0.08, name="bonnet", segments=1)
    subdivide(hood, 4)
    sculpt(hood, [("push", (0, 0, 0), (3.2, 3.0, 2.0), (0, 0, 0.6))])
    move(hood, rot=(-6, 0, 0), loc=(0, -6.2, 8.4))
    body.append(hood)
    for side in (1, -1):
        fd = torus(1.95, 0.22, color="ma_tow_paint", seg=14, seg2=5, arc=170, name="fender")
        move(fd, rot=(0, 90, 0))
        move(fd, loc=(side * 4.9, -5.5, 7.4))
        body.append(fd)
    body.append(box((4.6, 5.2, 3.0), loc=(0, 1.2, 7.0), rot=(5, 0, 0), color="ma_tow_paint", bevel=0.15))
    body.append(box((4.7, 0.25, 2.6), loc=(0, -1.45, 7.1), color="steel_dark", bevel=0.04))
    for k in range(4):
        body.append(box((4.65, 0.18, 0.12), loc=(0, 3.83, 5.9 + k * 0.6), color="steel", bevel=0.02, segments=1))
    # wrecker body: side toolboxes + deck
    for x in (-3.3, 3.3):
        body.append(box((1.6, 5.2, 2.2), loc=(x, 2.0, 5.2), color="ma_tow_paint", bevel=0.1))
        body.append(box((1.65, 5.0, 0.08), loc=(x, 2.0, 6.0), color="steel", bevel=0.02))
        for k in range(3):
            body.append(box((0.08, 1.4, 1.6), loc=(x * 1.25, 0.4 + k * 1.65, 5.1), color="ma_tow_paint", bevel=0.03))
            body.append(box((0.12, 0.4, 0.12), loc=(x * 1.28, 0.4 + k * 1.65, 5.6), color="chrome", bevel=0.02))
    body.append(box((5.2, 9.0, 0.35), loc=(0, 6.5, 4.6), rot=(4, 0, 0), color="steel", bevel=0.05))      # deck plate
    body.append(cyl(0.85, 3.0, loc=(-3.0, -3.0, 4.6), rot=(0, 90, 0), color="chrome", segs=16))          # fuel tank
    for t in (-0.9, 0.9):
        body.append(torus(0.88, 0.05, loc=(-3.0 + t, -3.0, 4.6), rot=(0, 90, 0), color="steel_dark", seg=16, seg2=4))
    # spine: stacked tires and bent rebar spines along the back
    for k, (y, z) in enumerate(((-2.6, 8.9), (4.6, 8.0), (8.4, 6.0))):
        body += wheel((0, y, z), r=1.45, w=0.85, axis=(0, 0.25 + 0.1 * k, 1), hub=False, segs=16)
    for k in range(6):
        y = -3.2 + k * 1.8
        z = 7.6 - k * 0.25
        sp = tube([(0.0, y, z), (0.15, y + 0.4, z + 1.2), (0.0, y + 1.0, z + 2.0 - k * 0.12)], [0.11, 0.09, 0.02],
                  color="rust", segs=6, smooth=2, name="rebar_spine")
        body.append(sp)
    # rear axle wheels (it drags its hind end on dual wheels) + fenders
    rear = {}
    for y, tag in ((8.2, "1"), (11.6, "2")):
        for side, L in ((1, "L"), (-1, "R")):
            w = wheel((side * 3.7, y, 1.75), r=1.75, w=1.15, axis=(side, 0, 0))
            w2 = wheel((side * 2.5, y, 1.75), r=1.7, w=1.0, axis=(side, 0, 0), hub=False, segs=18)
            rear[L + tag] = w + w2
        body.append(beam((-3.2, y, 1.75), (3.2, y, 1.75), 0.5, 0.5, "steel_dark", bevel=0.05))           # axle
    for side in (1, -1):
        body.append(box((1.6, 7.0, 0.25), loc=(side * 3.6, 9.9, 3.75), rot=(0, side * 8, 0), color="rust", bevel=0.05))
        body.append(beam((side * 1.9, 9.9, 3.7), (side * 3.0, 9.9, 2.2), 0.5, 0.5, "rust_dark"))           # springs hanger
    # tail lights (small glow)
    tails = [box((0.6, 0.15, 0.4), loc=(x, 13.5, 3.6), color="glow_ember", bevel=0.03) for x in (-2.0, 2.0)]
    body.append(box((5.0, 0.4, 0.8), loc=(0, 13.4, 3.4), color="steel_dark", bevel=0.06))                  # rear bumper
    put("Body", body, heart, tails)
    # ---------------- crawling arms ----------------
    for side, L in ((1, "L"), (-1, "R")):
        S = Vector((side * 4.6, -5.5, 7.4))
        E = Vector((side * 8.6, -8.4, 7.0))
        Wr = Vector((side * 7.8, -13.6, 1.5))
        upper, lower, handp = [], [], []
        upper += wheel(tuple(S), r=1.6, w=1.1, axis=(side, 0, 0), lugs=True)                                         # shoulder wheel
        upper.append(beam(tuple(S), tuple(E), 1.4, 1.9, "ma_tow_paint", bevel=0.1, roll=side * 20))
        upper.append(beam(tuple(S + Vector((0, 0.5, 0.9))), tuple(E + Vector((0, 0.4, 0.8))), 0.9, 0.5, "rust", bevel=0.05))
        upper.append(beam(tuple(S + Vector((0, 0, -0.9))), tuple(E + Vector((0, 0, -0.75))), 0.25, 0.6, "steel_dark",
                          bevel=0.03))
        upper += piston(tuple(S + Vector((side * 0.2, 0.6, 1.2))), tuple(E + Vector((-side * 0.3, 0.8, 0.9))), 0.3)
        # car door armour on the upper arm
        dr = box((0.15, 3.0, 2.0), color="ma_cab_paint", bevel=0.06, name="door")
        place = S.lerp(E, 0.5) + Vector((side * 0.6, 0, 0.3))
        move(dr, rot=(0, side * 12, -side * 38), loc=tuple(place))
        upper.append(dr)
        upper.append(box((0.12, 1.6, 0.8), loc=tuple(place + Vector((side * 0.09, -0.2, 0.45))), rot=(0, side * 12, -side * 38),
                         color="glass_dark"))
        # elbow joint
        lower += wheel(tuple(E), r=1.05, w=0.9, axis=(side, 0.2, 0), hub=True, segs=18)
        # forearm: leaf-spring stack + axle tube + ram
        for k in range(4):
            off = Vector((0, 0, 0.18 * k))
            lower.append(beam(tuple(E + off + Vector((0, 0, -0.2))), tuple(Wr + off * 0.6 + Vector((0, 0.3, 0.3))),
                              0.7 - 0.08 * k, 0.14, "steel_dark", bevel=0.02))
        lower.append(beam(tuple(E + Vector((side * 0.4, 0, 0.2))), tuple(Wr + Vector((side * 0.3, 0.2, 0.6))), 1.1, 1.0,
                          "rust", bevel=0.06))
        lower.append(beam(tuple(E.lerp(Wr, 0.1) + Vector((side * 0.6, 0, 0.5))), tuple(E.lerp(Wr, 0.75) + Vector((side * 0.7, 0.2, 0.7))),
                          0.12, 1.5, "ma_cab_paint", bevel=0.03))
        lower += piston(tuple(E + Vector((-side * 0.5, -0.2, 0.9))), tuple(Wr + Vector((-side * 0.5, 0.6, 0.9))), 0.24)
        lower += chain_links(tuple(E + Vector((side * 0.5, -0.5, -0.6))), tuple(Wr + Vector((side * 0.8, 1.2, 0.8))),
                             link=0.7, wire=0.1, color="steel_dark", sag=0.9)
        # hand: wheel-rim palm + four crowbar fingers + thumb, gripping the ground
        palm = lathe([(0.0, -0.3), (0.9, -0.3), (1.1, -0.15), (1.1, 0.15), (0.9, 0.3), (0.0, 0.3)], color="rust", segs=16,
                     name="palm")
        orient_ob(palm, tuple(Wr + Vector((0, -0.4, -0.2))), (0, -0.3, 1))
        handp.append(palm)
        for k in range(4):
            a = math.radians(-50 + k * 33)
            d = Vector((side * math.sin(a), -math.cos(a), 0))
            b = Wr + Vector((0, -0.3, 0.0)) + d * 0.8
            f = tube([tuple(b), tuple(b + d * 1.3 + Vector((0, 0, 0.3))), tuple(b + d * 2.4 + Vector((0, 0, -0.4))),
                      tuple(b + d * 2.9 + Vector((0, 0, -1.25)))], [0.26, 0.23, 0.2, 0.08], color="steel_dark", segs=8,
                     smooth=2, name="finger")
            handp.append(f)
            for t in (0.35, 0.7):
                kn = sphere(0.27, loc=tuple(b + d * (2.9 * t) + Vector((0, 0, 0.2 if t < 0.5 else 0.0))),
                            color="rust", segs=7, rings=5, name="knuckle")
                handp.append(kn)
        th = tube([tuple(Wr + Vector((-side * 0.6, 0.2, 0.0))), tuple(Wr + Vector((-side * 1.6, -0.6, 0.0))),
                   tuple(Wr + Vector((-side * 2.1, -1.4, -1.2)))], [0.26, 0.2, 0.08], color="steel_dark", segs=8,
                  smooth=2, name="thumb")
        handp.append(th)
        put(f"Arm{L}_Upper", upper)
        put(f"Arm{L}_Lower", lower)
        put(f"Hand{L}", handp)
        P.setdefault("_joints", {})[L] = (S, E, Wr)
        # outrigger leg (wrecker stabiliser) at the rear
        O0 = Vector((side * 2.6, 12.6, 3.8))
        O1 = Vector((side * 6.0, 13.2, 3.0))
        O2 = Vector((side * 6.6, 13.6, 0.45))
        og = [beam(tuple(O0), tuple(O1), 0.7, 0.7, "paint_yellow", bevel=0.05),
              beam(tuple(O1 + Vector((0, 0, 0.3))), tuple(O2 + Vector((0, 0, 0.3))), 0.55, 0.55, "steel_dark", bevel=0.04),
              cyl(1.0, 0.3, loc=tuple(O2 + Vector((0, 0, -0.25))), color="steel_dark", segs=14),
              box((0.75, 0.75, 0.4), loc=tuple(O1), color="ma_tow_paint", bevel=0.05)]
        for k in range(4):                                                                              # hazard stripes
            og.append(box((0.72, 0.36, 0.72), loc=tuple(O0.lerp(O1, 0.15 + k * 0.22)), rot=(0, 0, 0),
                          color="steel_dark" if k % 2 else "paint_yellow", bevel=0.03))
        put(f"Outrigger{L}", og)
        P.setdefault("_out", {})[L] = (O0, O1, O2)
    for k, v in rear.items():
        put("Wheel" + k, v)
    # ---------------- tow boom (scorpion tail) carrying the hook like a lure ----------------
    B0 = Vector((0, 9.5, 5.0))
    B1 = Vector((0, 6.0, 15.0))
    B2 = Vector((0, -3.5, 19.0))
    boom1 = [beam(tuple(B0), tuple(B1), 1.3, 1.5, "ma_tow_paint", bevel=0.1),
             beam(tuple(B0 + Vector((0, 0.3, -0.2))), tuple(B1 + Vector((0, 0.5, 0.3))), 0.5, 2.0, "steel_dark", bevel=0.05)]
    boom1 += piston((0, 12.0, 4.2), tuple(B0.lerp(B1, 0.6) + Vector((0, 0.9, 0))), 0.38)
    drum = cyl(0.9, 1.8, loc=tuple(B0 + Vector((0, -0.6, 1.2))), rot=(0, 90, 0), color="steel_dark", segs=16)
    wraps = [torus(0.92, 0.07, loc=tuple(B0 + Vector((x, -0.6, 1.2))), rot=(0, 90, 0), color="steel_light", seg=14, seg2=4)
             for x in (-0.6, -0.3, 0.0, 0.3, 0.6)]
    boom1 += [drum] + wraps
    boom1 += wheel(tuple(B1), r=0.9, w=1.7, axis=(1, 0, 0), hub=True, segs=16)
    boom2 = [beam(tuple(B1), tuple(B2), 1.0, 1.2, "ma_tow_paint", bevel=0.08),
             beam(tuple(B1.lerp(B2, 0.1)), tuple(B2), 0.7, 0.85, "paint_yellow", bevel=0.06)]
    for k in range(5):
        boom2.append(box((1.04, 0.5, 1.24), loc=tuple(B1.lerp(B2, 0.15 + k * 0.17)), rot=(0, 0, 0),
                         color="steel_dark" if k % 2 else "paint_yellow", bevel=0.03))
    sheave = cyl(0.7, 0.6, loc=tuple(B2 + Vector((0, -0.4, -0.3))), rot=(0, 90, 0), color="steel", segs=16)
    boom2.append(sheave)
    beacon = [cyl(0.4, 0.6, loc=tuple(B2 + Vector((0, 0.3, 0.9))), color="glow_amber", segs=12)]
    boom2.append(cyl(0.45, 0.2, loc=tuple(B2 + Vector((0, 0.3, 0.55))), color="steel_dark", segs=12))
    # cable along boom + down to hook block
    cab_pts = [tuple(B0 + Vector((0, -0.6, 2.1))), tuple(B1 + Vector((0, -0.9, 0.2))), tuple(B2 + Vector((0, -0.5, 0.45)))]
    cable1 = tube(cab_pts, 0.08, color="steel_light", segs=6, name="cable")
    boom2.append(cable1)
    H0 = B2 + Vector((0, -1.0, -0.4))
    H1 = Vector((0, -4.8, 9.4))
    cable2 = tube([tuple(H0), tuple(H0.lerp(H1, 0.5) + Vector((0.1, 0, 0))), tuple(H1)], 0.08, color="steel_light", segs=6,
                  name="cable")
    hook = [cable2]
    hook.append(box((0.9, 0.55, 1.2), loc=tuple(H1 + Vector((0, 0, -0.5))), color="paint_yellow", bevel=0.08))  # block
    hook.append(cyl(0.38, 0.62, loc=tuple(H1 + Vector((0, 0, -0.4))), rot=(0, 90, 0), color="steel_dark", segs=12))
    hk = tube([tuple(H1 + Vector((0, 0, -1.1))), tuple(H1 + Vector((0, 0, -2.0))), tuple(H1 + Vector((0, 0.15, -3.0))),
               tuple(H1 + Vector((0, -0.6, -3.7))), tuple(H1 + Vector((0, -1.4, -3.4))), tuple(H1 + Vector((0, -1.6, -2.5))),
               tuple(H1 + Vector((0, -1.35, -2.0)))], [0.35, 0.38, 0.42, 0.42, 0.36, 0.26, 0.12], color="steel_dark",
              segs=10, smooth=3, flat=0.7, name="hook")
    hook.append(hk)
    hook.append(cone(0.18, 0.6, loc=tuple(H1 + Vector((0, -1.3, -1.75))), rot=(-20, 0, 0), color="chrome", segs=8))
    hook += chain_links(tuple(H1 + Vector((0.3, 0, -1.2))), tuple(H1 + Vector((1.2, 0.2, -4.5))), link=0.55, wire=0.09,
                        color="rust_dark", sag=0.0)
    put("Boom1", boom1)
    put("Boom2", boom2, beacon)
    for o in hook[1:]:
        move(o, loc=tuple(-H1))
        move(o, scale=(1.5, 1.5, 1.5))
        move(o, loc=tuple(H1))
    put("Hook", hook)
    # hanging chains from the boom
    hang = chain_links(tuple(B1.lerp(B2, 0.4) + Vector((0.5, 0, -0.6))), tuple(B1.lerp(B2, 0.4) + Vector((0.8, 0.0, -5.0))),
                       link=0.55, wire=0.09, color="rust", sag=0.0)
    put("Boom2", hang)

    parts = []
    for k, v in P.items():
        if not k.startswith("_"):
            parts += v
    J = P["_joints"]
    O = P["_out"]
    rig = [make_bone("Body", (0, 12.0, 4.0), (0, -5.5, 6.5), parts=P["Body"]),
           make_bone("Head", (0, -7.5, 5.5), (0, -12.5, 5.5), parent="Body", parts=P["Head"]),
           make_bone("Jaw", (0, -11.6, 4.0), (0, -13.0, 2.0), parent="Head", parts=P["Jaw"]),
           make_bone("Boom1", tuple(B0), tuple(B1), parent="Body", parts=P["Boom1"]),
           make_bone("Boom2", tuple(B1), tuple(B2), parent="Boom1", parts=P["Boom2"]),
           make_bone("Hook", tuple(H0), tuple(H1 + Vector((0, 0, -3.0))), parent="Boom2", parts=P["Hook"])]
    for L in ("L", "R"):
        S, E, Wr = J[L]
        O0, O1, O2 = O[L]
        rig += [make_bone(f"Arm{L}_Upper", tuple(S), tuple(E), parent="Body", parts=P[f"Arm{L}_Upper"]),
                make_bone(f"Arm{L}_Lower", tuple(E), tuple(Wr), parent=f"Arm{L}_Upper", parts=P[f"Arm{L}_Lower"]),
                make_bone(f"Hand{L}", tuple(Wr), tuple(Wr + Vector((0, -2.5, -1.0))), parent=f"Arm{L}_Lower",
                          parts=P[f"Hand{L}"]),
                make_bone(f"Outrigger{L}", tuple(O0), tuple(O2), parent="Body", parts=P[f"Outrigger{L}"])]
        for tag, y in (("1", 8.2), ("2", 11.6)):
            sx = 1 if L == "L" else -1
            rig.append(make_bone(f"Wheel{L}{tag}", (sx * 2.4, y, 1.75), (sx * 4.3, y, 1.75), parent="Body",
                                 parts=P["Wheel" + L + tag]))
    export(parts, "The_Tow_King", CAT, rig=rig,
           roblox="Boss. Rigged mechanical creature (bones, every part bound rigidly). Glow meshes: amber headlights/"
                  "light-bar/beacon, ember furnace heart + tail lights (Neon).",
           notes="Region boss. A wrecker tow truck rebuilt into a crawling scrap giant: cab head with bumper jaw, hydraulic "
                 "crawling arms with crowbar fingers, outrigger hind legs, dual rear wheels, tow boom carrying the "
                 "Tow-King's Hook over its head like a lure. ~30 studs long, ~20 tall.")
