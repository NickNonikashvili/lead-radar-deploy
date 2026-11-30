"""AFTERSKY melee weapons part A: Swords (16) -> Weapons/Swords.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
       --python _Source/generators/weapons_melee_a_swords.py
Grip centre at the origin, blade along +Z, edge toward -Y, flats facing +-X.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from weapons_melee_a_lib import *

CAT = "Weapons/Swords"
ROB = "Tool Handle: grip at pivot; blade along +Z (rotate so it lies along the Tool's grip axis)."


def export_sword(p, name, cat, rob):
    return export(p, name, cat, rob, fit=4.5)


# ------------------------------------------------------------------------------------------------
# shared: the Rust Machete handle (the Stop-Sign Cleaver is forged from a Rust Machete)
# ------------------------------------------------------------------------------------------------
def machete_handle(z0=-0.56, z1=0.46, scale_col="wood_dark", rivet_col="brass", tang_col="rust"):
    p = []
    L = z1 - z0

    def front(t):            # -Y side: finger swell, butt hook
        return -(0.095 + 0.018 * math.sin(math.pi * t * 1.6) + 0.06 * max(0.0, 1 - t / 0.14) ** 2)

    def back(t):
        return 0.098 + 0.012 * math.sin(math.pi * t) + 0.02 * max(0.0, 1 - t / 0.1)
    out = outline_from(z0, z1, front, back, 14)
    for s in (1, -1):
        sc = yz_slab(out, 0.062, x=s * 0.056, color=scale_col, name="scale")
        p.append(sc)
    # full tang visible between the scales
    tang = outline_from(z0 + 0.01, z1 + 0.04, lambda t: front(t) + 0.004, lambda t: back(t) - 0.004, 10)
    p.append(yz_slab(tang, 0.05, color=tang_col, name="tang"))
    for z in (z0 + 0.25 * L, z0 + 0.55 * L, z0 + 0.84 * L):
        p += rivet((0, 0.0, z), "X", r=0.028, length=0.17, color=rivet_col, segs=10)
    # lanyard eyelet + cord loop through it
    ez = z0 + 0.07
    p.append(cyl(0.04, 0.2, loc=(0, 0.035, ez), rot=(0, 90, 0), color="steel", segs=12))
    loop = [(0.0, 0.035 + 0.055 * math.sin(a), ez - 0.17 + 0.17 * math.cos(a))
            for a in [2 * math.pi * k / 16 for k in range(16)]]
    p.append(closed_tube(loop, 0.017, "cloth_grey", segs=6))
    return p


def rust_machete():
    p = machete_handle()
    W = lambda t: (0.29 + 0.19 * t ** 1.3) * kissaki(t, 0.8, 1)
    spine = lambda t: 0.115 - 0.07 * smoothstep((t - 0.78) / 0.22)
    b = blade1(0.42, 3.78, edge=lambda t: spine(t) - W(t), spine=spine,
               thick=lambda t: 0.075 - 0.035 * t, n=30, ridge=0.5, hamon=lambda t: 0.13, back="square",
               color="rust", edge_color="wma_blade_worn")
    p.append(b)
    # old repair: rusty tie-wire around the top of the handle where a scale cracked
    p.append(helix(0.18, 0.36, 0.118, 4.5, 0.012, "rust_dark", ry=0.112))
    # a strip of grey tape around the butt
    p += flat_bands(-0.42, -0.3, 0.12, 1, 0.1, 0.012, "tape_grey", tilt=4, rx=0.125, ry=0.118)
    export_sword(p, "Rust Machete", CAT, ROB + " Starter blade.")


def stop_sign_cleaver():
    p = machete_handle(z0=-0.56, z1=0.46)
    R = 0.94
    half = R * math.cos(math.radians(22.5))
    cy, cz = 0.03 - half, 2.22                               # sign's back edge sits 0.03 into the post
    oc = octagon(R)
    outline = [(cy + x, cz + y) for (x, y) in oc]            # (y, z)
    spine_y = cy + half
    flat = 0.945
    # the sign blank (bare galvanised back), edge ground along the -Y side
    sign = yz_blade(outline, 0.046, spine=spine_y, flat=flat, color="wma_galv", name="sign")
    p.append(sign)
    h = 0.023
    inner = [(spine_y + (y - spine_y) * flat, z) for (y, z) in outline]
    # reflective sheeting on the front face only: white border, red field (no lettering)
    p.append(yz_slab(inner, 0.012, x=h + 0.004, color="wma_stop_white", name="sheet_w"))
    red = [(cy + x, cz + y) for (x, y) in octagon(R - 0.11)]
    red = [(min(y, spine_y - 0.06), z) for (y, z) in red]
    red = [(max(y, inner[i][0] + 0.075) if y < cy else y, z) for i, (y, z) in enumerate(red)]
    p.append(yz_slab(red, 0.012, x=h + 0.009, color="wma_stop_red", name="sheet_r"))
    # the original mounting holes of the sign: two carriage-bolt heads on the centre line
    for dz in (-0.64, 0.64):
        p.append(sphere(0.045, loc=(h + 0.012, cy, cz + dz), scale=(0.45, 1, 1), color="steel", segs=12, rings=6))
        p.append(cyl(0.045, 0.02, loc=(-h - 0.006, cy, cz + dz), rot=(0, 90, 0), color="steel_dark", segs=6))
    # square perforated sign post = the spine; the sign is slotted into it and bolted through
    py = -0.045                                             # post centred on the grip axis
    post = box((0.15, 0.15, 3.0), loc=(0, py + 0.045, 1.86), color="wma_galv", bevel=0.012)
    inner_c = box((0.12, 0.12, 3.2), loc=(0, py + 0.045, 1.86), color="wma_galv")
    holes = []
    for i in range(10):
        z = 0.7 + i * 0.27
        holes.append(box((0.4, 0.045, 0.045), loc=(0, py + 0.045, z), color="wma_galv"))
    cut(post, [inner_c] + holes)
    p.append(post)
    p.append(box((0.13, 0.13, 0.03), loc=(0, py + 0.045, 3.36), color="steel_dark", bevel=0.01))   # end cap
    for z in (cz - 0.5, cz, cz + 0.5):
        p += hexbolt((0, py + 0.045, z), "X", size=0.05, length=0.16, color="steel_dark")
    # the machete tang runs up into the post: two bolts and a hose clamp hold it
    for z in (0.62, 0.86):
        p += hexbolt((0, py + 0.045, z), "X", size=0.045, length=0.16, color="steel_dark")
    p.append(box((0.04, 0.16, 0.42), loc=(0, 0.0, 0.62), color="rust"))
    p.append(wire_ring(0.45, 0.1, 0.018, "steel", rx=0.1, ry=0.115))
    p.append(box((0.06, 0.05, 0.06), loc=(0.11, 0.0, 0.45), color="steel", bevel=0.008))
    export_sword(p, "Stop-Sign Cleaver", CAT, ROB + " Forged from a Rust Machete; the blade is a real stop sign.")


# ------------------------------------------------------------------------------------------------
# shared hilt parts for European-style swords
# ------------------------------------------------------------------------------------------------
def crossguard(z, half, r=0.045, color="steel_dark", droop=0.0, knob=0.055, flat=0.75, segs=8, knob_col=None):
    pts = [(0, -half, z + droop), (0, -half * 0.55, z + droop * 0.3), (0, 0, z), (0, half * 0.55, z + droop * 0.3),
           (0, half, z + droop)]
    out = [tube(pts, [r * 0.8, r * 0.95, r * 1.15, r * 0.95, r * 0.8], color=color, segs=segs, smooth=4, flat=flat)]
    if knob:
        out += [sphere(knob, loc=(0, sg * half, z + droop), color=knob_col or color, segs=12, rings=8) for sg in (-1, 1)]
    return out


def grip_core(z0, z1, r, color, rx=None, swell=0.08, n=14):
    L = z1 - z0
    rx = rx or r
    zs = [z0, z0 + 0.2 * L, z0 + 0.5 * L, z0 + 0.8 * L, z1]
    k = [1.0, 1.0 + swell * 0.6, 1.0 + swell, 1.0 + swell * 0.6, 1.0]
    return ell_loft(zs, [rx * f for f in k], [r * f for f in k], color, n=n, name="grip")


def ferrule(z, r, h, color):
    return lathe([(r * 0.96, z - h / 2), (r * 1.06, z - h / 2 + h * 0.2), (r * 1.06, z + h / 2 - h * 0.2),
                  (r * 0.96, z + h / 2)], color=color, segs=18)


def surface_line(pts, r, color, segs=6):
    """Thin inlay / glow line laid along a blade surface (pts already on the surface)."""
    return tube(pts, r, color=color, segs=segs)


def lantern_pommel(ztop, metal="brass", lens="glass_amber", flame=None, s=1.0):
    """A small hanging-lamp pommel: collar, glass globe in a 4-bar cage, base, hanging ring."""
    p = []
    z = ztop
    p.append(lathe([(0.0, z + 0.01), (0.07 * s, z + 0.01), (0.085 * s, z - 0.03), (0.078 * s, z - 0.07),
                    (0.05 * s, z - 0.09), (0.0, z - 0.09)], color=metal, segs=16))
    zg = z - 0.2 * s
    if lens:
        p.append(sphere(0.075 * s, loc=(0, 0, zg), scale=(1, 1, 1.25), color=lens, segs=16, rings=10))
    if flame:
        p.append(lathe([(0.0, zg - 0.07 * s), (0.035 * s, zg - 0.05 * s), (0.04 * s, zg - 0.02 * s),
                        (0.025 * s, zg + 0.04 * s), (0.0, zg + 0.1 * s)], color=flame, segs=12))
        p.append(cyl(0.012 * s, 0.06 * s, loc=(0, 0, zg - 0.09 * s), color="charcoal", segs=6))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        pts = [(math.cos(a) * rr * s, math.sin(a) * rr * s, zz) for rr, zz in
               ((0.06, z - 0.08), (0.092, zg + 0.05 * s), (0.095, zg - 0.05 * s), (0.06, z - 0.33 * s))]
        p.append(tube(pts, 0.011 * s, color=metal, segs=6, smooth=3))
    zb = z - 0.33 * s
    p.append(lathe([(0.0, zb - 0.05 * s), (0.04 * s, zb - 0.045 * s), (0.075 * s, zb - 0.01 * s), (0.07 * s, zb + 0.03 * s),
                    (0.0, zb + 0.03 * s)], color=metal, segs=16))
    p.append(torus(0.045 * s, 0.011 * s, loc=(0, 0, zb - 0.09 * s), rot=(0, 90, 0), color=metal, seg=14, seg2=6))
    return p


def sabre_blade(z0, z1, w0, w1, sori, t0, t1, color, edge_color, groove=0.45, tk=0.85, drop=0.06, n=36, hamon=None):
    spine = lambda t: 0.085 - drop * smoothstep((t - tk) / (1 - tk))
    W = lambda t: lerp(w0, w1, t) * kissaki(t, tk, 1)
    th = lambda t: lerp(t0, t1, t) * (0.3 + 0.7 * kissaki(t, tk, 1))
    curve = lambda t: sori * t * t
    gr = lambda t: groove * smoothstep(t / 0.05) * (1 - smoothstep((t - 0.62) / 0.14))
    b = blade1(z0, z1, edge=lambda t: spine(t) - W(t), spine=spine, thick=th, n=n, ridge=0.62,
               hamon=hamon or (lambda t: 0.15), back="round", curve=curve, color=color, edge_color=edge_color,
               groove=gr)
    return b, spine, W, th, curve


# ------------------------------------------------------------------------------------------------
# builders
# ------------------------------------------------------------------------------------------------
def rebar_parts(z0, z1, r, color="rust", step=0.11, y=0.0, x=0.0):
    p = [cyl(r, z1 - z0, loc=(x, y, (z0 + z1) / 2), color=color, segs=10)]
    n = int((z1 - z0) / step)
    for i in range(n):
        p.append(torus(r, r * 0.2, loc=(x, y, z0 + (i + 0.5) * step), rot=(26, 0, 0), color=color, seg=10, seg2=4))
    for sg in (1, -1):
        p.append(box((r * 0.32, r * 0.32, z1 - z0), loc=(x + sg * r * 0.9, y, (z0 + z1) / 2), color=color))
    return p


def rebar_blade():
    """Common. Hollowed Scavenger drop. A hammered flat bar sharpened on one side, a length of rebar
    welded along its back for weight, a bent-rebar guard, rebar grip, and a lump of concrete still
    stuck on the end as a pommel."""
    p = []
    spine = lambda t: 0.1 - 0.05 * smoothstep((t - 0.84) / 0.16)
    W = lambda t: (0.31 - 0.04 * t) * kissaki(t, 0.84, 1)
    p.append(blade1(0.5, 3.95, edge=lambda t: spine(t) - W(t), spine=spine,
                    thick=lambda t: (0.1 - 0.035 * t) * (0.35 + 0.65 * kissaki(t, 0.84, 1)), n=30, ridge=0.42,
                    hamon=lambda t: 0.14 + 0.03 * math.sin(t * 47), back="square", color="wma_forged",
                    edge_color="wma_blade_worn"))
    # rebar welded along the back
    p += rebar_parts(0.62, 3.1, 0.055, "rust", y=0.142)
    for sx in (-1, 1):
        pts = [(sx * 0.036, 0.1, 0.62 + i * 0.12) for i in range(21)]
        p.append(tube(pts, [0.017 + 0.007 * abs(math.sin(i * 1.7)) for i in range(21)], color="steel_dark", segs=5))
    # bent rebar crossguard, welded
    g = [(0, -0.36, 0.74), (0, -0.33, 0.6), (0, -0.16, 0.53), (0, 0.16, 0.53), (0, 0.33, 0.6), (0, 0.38, 0.74)]
    p.append(tube(g, 0.045, color="rust", segs=8, smooth=4))
    for i in range(6):
        y = -0.3 + i * 0.12
        p.append(torus(0.045, 0.01, loc=(0, y, 0.555 + 0.06 * (abs(y) / 0.36) ** 2), rot=(0, 90, 0), color="rust",
                       seg=8, seg2=4))
    p.append(weld_blob((0, 0, 0.53)))
    # rebar grip: tie-wire at the ends, black tape in the middle
    p += rebar_parts(-0.66, 0.56, 0.07, "rust")
    p.append(helix(0.3, 0.5, 0.08, 4, 0.011, "rust_dark"))
    p.append(helix(-0.5, -0.34, 0.08, 3.5, 0.011, "rust_dark"))
    p += flat_bands(-0.32, 0.28, 0.085, 6, 0.12, 0.014, "wma_tape_black", tilt=8)
    # concrete chunk pommel with the bar poking through
    p.append(rock(0.17, loc=(0, 0, -0.76), color="concrete", seed=7, scale=(1.0, 1.15, 0.85), jitter=0.22))
    p.append(cyl(0.07, 0.16, loc=(0, 0, -0.95), color="rust", segs=10))
    export_sword(p, "Rebar Blade", CAT, ROB + " Heavy one-hander.")


def weld_blob(c, r=0.05, color="steel_dark", seed=1):
    return rock(r, loc=c, color=color, seed=seed, scale=(1.4, 1.4, 0.7), jitter=0.3, subdiv=2)


def lamplighters_sabre():
    """Uncommon. Kindle shop. A clean cavalry sabre for the Lamplighters: brass stirrup hilt and a small
    hanging-lamp pommel (amber glass; the Lamplighters keep the Lantern burning)."""
    p = []
    b, spine, W, th, curve = sabre_blade(0.48, 3.95, 0.2, 0.16, 0.24, 0.072, 0.05, "wma_blade", "wma_edge")
    p.append(b)
    # guard plate + knuckle bow + rear quillon
    p.append(cyl(1.0, 0.035, loc=(0, -0.07, 0.47), color="brass", segs=24, scale=(0.08, 0.22, 1)))
    bow = [(0, -0.26, 0.47), (0, -0.3, 0.3), (0, -0.29, -0.02), (0, -0.24, -0.33), (0, -0.09, -0.5)]
    p.append(tube(bow, [0.03, 0.028, 0.026, 0.026, 0.03], color="brass", segs=8, smooth=4, flat=0.6))
    q = [(0, 0.08, 0.47), (0, 0.19, 0.47), (0, 0.25, 0.42), (0, 0.255, 0.35)]
    p.append(tube(q, [0.028, 0.024, 0.02, 0.016], color="brass", segs=8, smooth=3))
    p.append(sphere(0.03, loc=(0, 0.255, 0.34), color="brass", segs=10, rings=6))
    # leather grip with twisted brass wire
    p.append(grip_core(-0.5, 0.45, 0.085, "leather_dark", rx=0.07))
    for ph in (0.0, math.pi):
        p.append(helix(-0.46, 0.42, 0.076, 8, 0.009, "brass", ry=0.092, phase=ph))
    p.append(ferrule(0.44, 0.085, 0.05, "brass"))
    p += lantern_pommel(-0.49)
    export_sword(p, "Lamplighters Sabre", CAT, ROB + " Pommel lamp glass is amber (not Neon).")


def clerks_letter_opener():
    """Uncommon. Faceless Clerk (Old Babel offices). An oversized letter opener: slim polished blade
    with office-ink stains, a paper-clip guard, a fountain-pen barrel grip with a gold clip, and a
    filing tag tied on with string."""
    p = []
    wfn = lambda t: (0.2 - 0.06 * t) * kissaki(t, 0.86, 1)
    tfn = lambda t: (0.045 - 0.018 * t) * (0.4 + 0.6 * kissaki(t, 0.86, 1))
    p.append(blade2(0.5, 3.95, wfn, tfn, n=28, bevel=0.16, color="steel_light", edge_color="wma_edge"))
    # ink stains on both flats near the base
    for sx in (1, -1):
        for (y, z, r, l) in ((-0.03, 0.75, 0.035, 0.22), (0.04, 0.95, 0.025, 0.14), (-0.01, 1.2, 0.018, 0.1)):
            t = (z - 0.5) / 3.45
            x = sx * tfn(t) / 2
            p.append(tube([(x, y, z + l), (x, y + 0.005, z + l * 0.5), (x, y, z)], [0.004, r * 0.7, r],
                          color="ink", segs=8, flat=0.25))
    # paper-clip guard, lying in the blade plane
    clip = [(-0.35, 0.0), (0.75, 0.0)] + [(0.75 + 0.15 * math.sin(a), -0.15 + 0.15 * math.cos(a))
                                          for a in [math.pi * k / 6 for k in range(1, 6)]] + \
           [(0.75, -0.3), (-1.0, -0.3)] + [(-1.0 - 0.25 * math.sin(a), -0.05 - 0.25 * math.cos(a))
                                           for a in [math.pi * k / 6 for k in range(1, 6)]] + \
           [(-1.0, 0.2), (0.95, 0.2)] + [(0.95 + 0.3 * math.sin(a), -0.1 + 0.3 * math.cos(a))
                                         for a in [math.pi * k / 6 for k in range(1, 6)]] + \
           [(0.95, -0.4), (-0.6, -0.4)]
    S = 0.33
    p.append(tube([(0, x * S, 0.58 + y * S) for x, y in clip], 0.024, color="chrome", segs=8, smooth=2))
    # fountain-pen barrel grip
    p.append(lathe([(0.0, -0.7), (0.035, -0.695), (0.06, -0.67), (0.075, -0.6), (0.082, -0.2), (0.08, 0.2),
                    (0.086, 0.4), (0.09, 0.48), (0.07, 0.52), (0.0, 0.53)], color="wma_lacquer_black", segs=20))
    for z, r in ((-0.6, 0.077), (-0.08, 0.083), (0.39, 0.087)):
        p.append(torus(r, 0.012, loc=(0, 0, z), color="gold", seg=20, seg2=6))
    p.append(lathe([(0.0, -0.79), (0.02, -0.785), (0.032, -0.75), (0.03, -0.71), (0.0, -0.69)], color="gold", segs=14))
    # pen clip on the back (+Y)
    p.append(box((0.034, 0.026, 0.42), loc=(0, 0.103, 0.14), color="gold", bevel=0.008))
    p.append(box((0.034, 0.04, 0.05), loc=(0, 0.09, 0.36), color="gold", bevel=0.008))
    p.append(sphere(0.026, loc=(0, 0.1, -0.08), color="gold", segs=10, rings=6))
    # filing tag on a string from the guard
    p.append(tube([(0, -0.24, 0.47), (0.01, -0.27, 0.4), (0, -0.265, 0.31)], 0.006,
                  color="wma_twine", segs=5, smooth=3))
    tag = [(-0.07, 0.0), (0.07, 0.0), (0.07, -0.2), (-0.07, -0.2)]
    p.append(yz_slab([(y - 0.265, z + 0.33) for y, z in tag], 0.008, color="paper"))
    p.append(torus(0.016, 0.005, loc=(0, -0.265, 0.3), rot=(0, 90, 0), color="wma_twine", seg=10, seg2=4))
    export_sword(p, "Clerks Letter Opener", CAT, ROB)


def glassedge():
    """Rare. Glass-backed Wolf (Glasslands). Fused, knapped glass edges set on a steel core rib,
    clamped through; downswept guard with glass-shard tips; glass-ball pommel."""
    p = []
    kt = 0.82
    core_w = lambda t: (0.13 - 0.04 * t) * kissaki(t, kt, 1)
    core_t = lambda t: (0.085 - 0.03 * t) * (0.3 + 0.7 * kissaki(t, kt, 1))
    p.append(blade2(0.5, 4.0, core_w, core_t, n=30, bevel=0.55, color="steel", edge_color="steel_dark"))
    gw = lambda t: (0.36 - 0.1 * t + 0.016 * math.sin(t * 61) + 0.01 * math.sin(t * 137)) * kissaki(t, kt - 0.04, 1)
    gt = lambda t: (0.05 - 0.016 * t) * (0.3 + 0.7 * kissaki(t, kt - 0.04, 1))
    p.append(blade2(0.6, 3.93, gw, gt, n=40, bevel=0.5, color="wma_glass_sea", edge_color="crystal",
                    center=lambda t: 0.006 * math.sin(t * 97)))
    for z in (1.35, 2.45):
        t = (z - 0.6) / 3.33
        w = gw(t)
        p.append(box((0.09, w * 0.32, 0.06), loc=(0, 0, z), color="steel_dark", bevel=0.01))
        p += rivet((0, 0, z), "X", r=0.018, length=0.1, color="steel")
    p += crossguard(0.5, 0.36, r=0.042, color="steel_dark", droop=-0.12, knob=0)
    for sg in (-1, 1):
        p.append(cone(0.04, 0.16, loc=(0, sg * 0.37, 0.33), rot=(180 + sg * 20, 0, 0), color="crystal", segs=6))
    p.append(grip_core(-0.52, 0.47, 0.082, "leather", rx=0.072))
    p += bands(-0.46, 0.42, 0.083, 8, 0.016, "leather_dark", tilt=10, rx=0.075, ry=0.086)
    p.append(ferrule(0.46, 0.082, 0.05, "steel_dark"))
    p.append(ferrule(-0.52, 0.08, 0.05, "steel_dark"))
    p.append(lathe([(0.0, -0.56), (0.06, -0.56), (0.08, -0.6), (0.06, -0.63), (0.0, -0.63)], color="steel_dark", segs=16))
    p.append(sphere(0.09, loc=(0, 0, -0.71), color="crystal", segs=16, rings=10))
    for k in range(3):
        a = 2 * math.pi * k / 3
        p.append(tube([(math.cos(a) * 0.06, math.sin(a) * 0.06, -0.62), (math.cos(a) * 0.095, math.sin(a) * 0.095, -0.7),
                       (math.cos(a) * 0.06, math.sin(a) * 0.06, -0.79)], 0.012, color="steel_dark", segs=6, smooth=3))
    export_sword(p, "Glassedge", CAT, ROB)


def gargoyles_fang():
    """Rare. Spire Gargoyle (Old Babel). A long curved stone fang rising out of the open jaws of a
    carved gargoyle head that forms the guard; copper-cable grip; stone claw-ball pommel."""
    p = []
    tk = 0.7
    spine = lambda t: 0.08
    W = lambda t: (0.26 - 0.12 * t) * kissaki(t, tk, 1)
    th = lambda t: (0.12 - 0.05 * t) * (0.3 + 0.7 * kissaki(t, tk, 1))
    p.append(blade1(0.7, 4.0, edge=lambda t: spine(t) - W(t), spine=spine, thick=th, n=34, ridge=0.55,
                    hamon=lambda t: 0.12, back="round", curve=lambda t: 0.32 * t * t, color="wma_fang_stone",
                    edge_color="bone_dark"))
    # gargoyle head guard, in profile: snout toward -Y, jaws open, horns swept back; the fang grows
    # out of its crown
    nodes = [(0, 0.03, 0.56), (0, -0.14, 0.55), (0, -0.27, 0.57), (0, 0.1, 0.42), (0, 0.0, 0.36),
             (0.1, 0.04, 0.6), (-0.1, 0.04, 0.6)]
    edges = [(0, 1), (1, 2), (0, 3), (3, 4), (0, 5), (0, 6)]
    radii = [(0.17, 0.16), (0.12, 0.1), (0.075, 0.07), (0.12, 0.11), (0.09, 0.09), 0.08, 0.08]
    p.append(skin_body(nodes, edges, radii, color="wma_gargoyle", subdiv=2, lumpy=0.012, name="garg_head"))
    jaw = [(0, -0.02, 0.45), (0, -0.14, 0.4), (0, -0.25, 0.4)]
    p.append(tube(jaw, [0.08, 0.06, 0.035], color="wma_gargoyle", segs=10, smooth=3, flat=0.7))
    for sx in (-1, 1):
        horn = [(sx * 0.09, 0.08, 0.66), (sx * 0.15, 0.2, 0.74), (sx * 0.17, 0.33, 0.76), (sx * 0.15, 0.43, 0.68)]
        p.append(tube(horn, [0.05, 0.04, 0.025, 0.004], color="wma_gargoyle", segs=8, smooth=4))
        p.append(sphere(0.032, loc=(sx * 0.072, -0.17, 0.615), color="onyx", segs=10, rings=6))
        p.append(tube([(sx * 0.03, -0.22, 0.62), (sx * 0.08, -0.17, 0.66), (sx * 0.12, -0.1, 0.65)], 0.026,
                      color="wma_gargoyle", segs=6, smooth=2))       # brow ridge
        ear = [(sx * 0.13, 0.05, 0.55), (sx * 0.23, 0.12, 0.6), (sx * 0.28, 0.2, 0.68)]
        p.append(tube(ear, [0.045, 0.03, 0.004], color="wma_gargoyle", segs=6, smooth=3, flat=0.45))
        for k in range(3):
            y = -0.25 + 0.06 * k
            p.append(cone(0.016, 0.07, loc=(sx * 0.035, y, 0.465 - 0.012 * k), rot=(0, 0, 0), color="tooth", segs=6))
            p.append(cone(0.016, 0.07, loc=(sx * 0.035, y + 0.01, 0.5 - 0.01 * k), rot=(180, 0, 0), color="tooth", segs=6))
    # copper-cable wrapped grip
    p.append(grip_core(-0.5, 0.38, 0.082, "leather_dark", rx=0.072))
    p.append(helix(-0.46, 0.34, 0.08, 9, 0.016, "copper", ry=0.09))
    p.append(ferrule(0.38, 0.085, 0.05, "iron"))
    p.append(ferrule(-0.5, 0.082, 0.05, "iron"))
    p.append(sphere(0.095, loc=(0, 0, -0.64), color="wma_gargoyle", segs=14, rings=10))
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.4
        claw = [(math.cos(a) * 0.06, math.sin(a) * 0.06, -0.53), (math.cos(a) * 0.105, math.sin(a) * 0.105, -0.62),
                (math.cos(a) * 0.08, math.sin(a) * 0.08, -0.72), (math.cos(a) * 0.03, math.sin(a) * 0.03, -0.76)]
        p.append(tube(claw, [0.03, 0.026, 0.016, 0.003], color="wma_gargoyle", segs=6, smooth=3))
    export_sword(p, "Gargoyles Fang", CAT, ROB)


def inkstained_longsword():
    """Rare. Unwritten Knight. A knight's longsword whose lower blade, guard and grip are soaked in
    Unwritten ink, with tendrils creeping up the fuller; blank-faced wheel pommel."""
    p = []
    wfn = lambda t: (0.3 - 0.13 * t) * kissaki(t, 0.9, 1)
    tfn = lambda t: (0.075 - 0.03 * t) * (0.3 + 0.7 * kissaki(t, 0.9, 1))
    ful = lambda t: 0.45 * smoothstep(t / 0.04) * (1 - smoothstep((t - 0.6) / 0.15))
    z0, z1 = 0.52, 4.0
    p.append(blade2(z0, z1, wfn, tfn, n=30, fuller=ful, color="wma_blade", edge_color="wma_edge"))
    # ink coat over the lower blade with a ragged top edge
    zc1 = 1.3
    tt = lambda t: t * (zc1 - z0) / (z1 - z0)
    coat = blade2(z0 - 0.02, zc1, lambda t: wfn(tt(t)) + 0.012, lambda t: tfn(tt(t)) + 0.01, n=8,
                  fuller=lambda t: ful(tt(t)) * 0.7, color="ink", edge_color="ink", tip_point=False)
    for v in coat.data.vertices:
        if v.co.z > zc1 - 0.001:
            v.co.z += 0.1 * math.sin(v.co.y * 31 + 1.0) + 0.05 * math.sin(v.co.y * 77) + 0.03
    p.append(coat)
    for sx in (1, -1):
        for k, (yf, top) in enumerate(((-0.42, 2.05), (0.4, 1.75), (-0.05, 2.35), (0.5, 1.6))):
            pts, rads = [], []
            for i in range(9):
                z = zc1 - 0.05 + (top - zc1) * i / 8
                t = (z - z0) / (z1 - z0)
                y = yf * wfn(t) / 2 + 0.012 * math.sin(i * 1.7 + k)
                f = ful(t) if abs(y) < 0.2 * wfn(t) / 2 else 0.0
                pts.append((sx * tfn(t) / 2 * (1 - f) * 0.97, y, z))
                rads.append(0.016 * (1 - i / 8) + 0.002)
            p.append(tube(pts, rads, color="ink", segs=6, flat=0.3, smooth=2))
    p += crossguard(0.5, 0.42, r=0.048, color="wma_blacksteel", droop=0.05, knob=0)
    for sg in (-1, 1):
        p.append(box((0.1, 0.07, 0.11), loc=(0, sg * 0.43, 0.55), color="wma_blacksteel", bevel=0.015))
        p.append(tube([(0.03, sg * 0.3, 0.49), (0.035, sg * 0.31, 0.4), (0.03, sg * 0.31, 0.35)],
                      [0.02, 0.012, 0.003], color="ink", segs=6))
    p.append(box((0.13, 0.13, 0.12), loc=(0, 0, 0.5), color="wma_blacksteel", bevel=0.02))
    p.append(grip_core(-0.55, 0.46, 0.085, "leather_dark", rx=0.075))
    p += bands(-0.5, 0.42, 0.086, 9, 0.014, "ink", tilt=12, rx=0.078, ry=0.089)
    p.append(ferrule(-0.55, 0.085, 0.05, "wma_blacksteel"))
    # wheel pommel with a blank face on each side
    p.append(lathe([(0.0, -0.06), (0.15, -0.06), (0.17, -0.03), (0.17, 0.03), (0.15, 0.06), (0.0, 0.06)],
                   loc=(0, 0, -0.73), rot=(0, 90, 0), color="wma_blacksteel", segs=24))
    for sx in (1, -1):
        p.append(cyl(0.1, 0.02, loc=(sx * 0.062, 0, -0.73), rot=(0, 90, 0), color="paper", segs=20))
    export_sword(p, "Inkstained Longsword", CAT, ROB)


def tidecaller():
    """Epic. Deep Crab Queen (Drowned Coast). A wave-forged blade with a verdigris-inlaid fuller, a
    guard of two crab pincers opening around the blade, kelp-rope grip and a shell pommel holding a
    brine pearl (gem socket)."""
    p = []
    wfn = lambda t: (0.3 - 0.1 * t) * kissaki(t, 0.88, 1)
    tfn = lambda t: (0.078 - 0.03 * t) * (0.3 + 0.7 * kissaki(t, 0.88, 1))
    cen = lambda t: 0.045 * math.sin(t * 2 * math.pi * 4.5) * (1 - 0.6 * t) * smoothstep(t / 0.08)
    ful = lambda t: 0.4 * smoothstep(t / 0.05) * (1 - smoothstep((t - 0.68) / 0.12))
    p.append(blade2(0.55, 4.0, wfn, tfn, n=56, center=cen, fuller=ful, fuller_w=0.24, color="wma_blade",
                    edge_color="wma_edge", fuller_color="verdigris"))
    # carapace hub + two pincers
    p.append(sphere(0.15, loc=(0, 0, 0.5), scale=(0.75, 1.25, 0.6), color="chitin_red", segs=18, rings=10))
    for sg in (-1, 1):
        claw = [(0, sg * 0.1, 0.5), (0, sg * 0.24, 0.53), (0, sg * 0.34, 0.63), (0, sg * 0.36, 0.78), (0, sg * 0.31, 0.93)]
        p.append(tube(claw, [0.07, 0.085, 0.07, 0.045, 0.006], color="chitin_red", segs=10, smooth=4, flat=0.7))
        fing = [(0, sg * 0.28, 0.6), (0, sg * 0.22, 0.7), (0, sg * 0.215, 0.82)]
        p.append(tube(fing, [0.038, 0.026, 0.005], color="chitin_red", segs=8, smooth=3, flat=0.7))
        for k in range(3):
            p.append(cone(0.012, 0.035, loc=(0, sg * (0.33 - 0.01 * k), 0.67 + 0.07 * k), rot=(0, 0, 0),
                          color="bone_dark", segs=5))
        for (bx, dy, dz) in ((0.085, 0.1, 0.5), (0.08, 0.05, 0.53)):
            p.append(lathe([(0.025, 0), (0.02, 0.02), (0.012, 0.03), (0.0, 0.025)], loc=(bx, sg * dy, dz),
                           rot=(0, 80, 0), color="stone", segs=8))
    # kelp-rope grip
    p.append(grip_core(-0.52, 0.42, 0.078, "wood_dark", rx=0.07))
    for ph in (0.0, math.pi):
        p.append(helix(-0.5, 0.4, 0.08, 6.5, 0.022, "kelp", ry=0.088, phase=ph))
    p.append(ferrule(-0.52, 0.08, 0.05, "verdigris"))
    # shell pommel with a pearl
    shell = lathe([(0.0, -0.92), (0.03, -0.9), (0.075, -0.82), (0.105, -0.72), (0.1, -0.64), (0.06, -0.57), (0.0, -0.55)],
                  color="coral", segs=18)
    p.append(shell)
    p.append(helix(-0.88, -0.6, 0.085, 2.5, 0.016, "coral", pts_per_turn=18))
    p.append(sphere(0.055, loc=(0, -0.085, -0.73), color="pearl", segs=16, rings=10))
    export_sword(p, "Tidecaller", CAT, ROB + " Pearl = gem socket.")


def spire_wardens_blade():
    """Epic. The Spire Warden (fights you down a falling skyscraper). Art-deco skyscraper blade that
    steps in at setbacks to a spire point, bronze raised spine, ziggurat guard holding the Warden's
    Keystone (topaz socket), stepped spire pommel with an antenna."""
    p = []

    def wfn(t):
        if t < 0.42:
            w = 0.36
        elif t < 0.46:
            w = lerp(0.36, 0.29, smoothstep((t - 0.42) / 0.04))
        elif t < 0.68:
            w = 0.29
        elif t < 0.72:
            w = lerp(0.29, 0.21, smoothstep((t - 0.68) / 0.04))
        elif t < 0.84:
            w = 0.21
        else:
            w = 0.21 * max(0.0, 1 - (t - 0.84) / 0.16) ** 1.15
        return w
    tfn = lambda t: (0.085 - 0.03 * t) * (0.25 + 0.75 * min(1.0, wfn(t) / 0.2))
    p.append(blade2(0.6, 4.1, wfn, tfn, n=75, fuller=lambda t: -0.35 * (1 - smoothstep((t - 0.86) / 0.1)),
                    fuller_w=0.12, color="wma_blade", edge_color="wma_edge", fuller_color="bronze"))
    # ziggurat guard
    for i, (w, h, d) in enumerate(((0.74, 0.07, 0.17), (0.54, 0.07, 0.15), (0.38, 0.06, 0.13))):
        p.append(box((d, w, h), loc=(0, 0, 0.47 + i * 0.065), color="brass", bevel=0.012))
    for sg in (-1, 1):
        for k in range(3):
            p.append(box((0.03, 0.02, 0.12 + 0.05 * k), loc=(0, sg * (0.3 - 0.06 * k), 0.43 + 0.04 * k), color="bronze",
                         bevel=0.006))
    key = [(-0.08, 0.4), (0.08, 0.4), (0.11, 0.62), (-0.11, 0.62)]
    p.append(yz_slab(key, 0.21, color="stone", name="keystone"))
    for sx in (1, -1):
        p.append(sphere(0.035, loc=(sx * 0.105, 0, 0.51), scale=(0.55, 1, 1), color="topaz", segs=12, rings=8))
    # grip with brass rings
    p.append(grip_core(-0.55, 0.42, 0.084, "leather_dark", rx=0.074))
    for i in range(5):
        p.append(torus(0.085, 0.012, loc=(0, 0, -0.45 + i * 0.2), color="brass", seg=18, seg2=6, scale=(0.9, 1.05, 1)))
    # stepped spire pommel + antenna
    for i, (w, h) in enumerate(((0.2, 0.07), (0.15, 0.06), (0.1, 0.06))):
        p.append(box((w * 0.8, w, h), loc=(0, 0, -0.59 - i * 0.06), color="brass", bevel=0.01))
    p.append(cone(0.035, 0.2, loc=(0, 0, -0.84), rot=(180, 0, 0), color="bronze", segs=8))
    p.append(sphere(0.022, loc=(0, 0, -0.96), color="brass", segs=8, rings=6))
    export_sword(p, "Spire Wardens Blade", CAT, ROB + " Topaz = gem socket.")


def ember_of_kindle():
    """Legendary. Forged from the Lamplighter's Sabre with Starburnt Ash and Crater Heartstones.
    Blackened sabre with molten fissures (Neon), dark-bronze half-basket, heartstones set in the
    guard, and the lamp pommel now holding a fire that water can't put out (Neon)."""
    p = []
    b, spine, W, th, curve = sabre_blade(0.48, 4.05, 0.24, 0.18, 0.28, 0.085, 0.055, "wma_blacksteel", "wma_edge",
                                         groove=0.0, tk=0.84, hamon=lambda t: 0.14 + 0.03 * math.sin(t * 33))
    p.append(b)
    # molten fissures on both flats (Neon)
    for sx in (1, -1):
        for k, (f0, tA, tB) in enumerate(((0.62, 0.08, 0.62), (0.8, 0.3, 0.8), (0.5, 0.5, 0.78))):
            pts = []
            for i in range(11):
                t = lerp(tA, tB, i / 10)
                ye, ys = spine(t) - W(t), spine(t)
                yr = ye + 0.62 * (ys - ye)
                fr = f0 + 0.13 * math.sin(i * 2.1 + k * 1.3)
                fr = max(0.3, min(0.95, fr))
                y = ye + fr * (yr - ye)
                x = sx * th(t) / 2 * fr * 0.96
                pts.append((x, y + curve(t), lerp(0.48, 4.05, t)))
            p.append(tube(pts, 0.012, color="glow_ember", segs=5))
    # dark-bronze half basket
    p.append(cyl(1.0, 0.04, loc=(0, -0.06, 0.47), color="bronze", segs=24, scale=(0.1, 0.25, 1)))
    for xo, w in ((0.0, 0.032), (0.1, 0.022), (-0.1, 0.022)):
        bow = [(xo * 0.6, -0.27, 0.47), (xo, -0.32, 0.3), (xo, -0.31, -0.02), (xo * 0.7, -0.25, -0.33), (0, -0.1, -0.5)]
        p.append(tube(bow, w, color="bronze", segs=8, smooth=4, flat=0.7))
    flame_q = [(0, 0.08, 0.47), (0, 0.2, 0.5), (0, 0.27, 0.6), (0, 0.24, 0.7), (0, 0.29, 0.76)]
    p.append(tube(flame_q, [0.03, 0.028, 0.022, 0.014, 0.003], color="bronze", segs=8, smooth=4))
    for sx in (1, -1):
        p.append(sphere(0.045, loc=(sx * 0.04, -0.07, 0.47), scale=(0.6, 1, 1.2), color="ruby", segs=14, rings=8))
    p.append(grip_core(-0.5, 0.45, 0.087, "leather_dark", rx=0.072))
    for ph in (0.0, math.pi):
        p.append(helix(-0.46, 0.42, 0.078, 8, 0.01, "bronze", ry=0.094, phase=ph))
    p.append(ferrule(0.44, 0.087, 0.05, "bronze"))
    p += lantern_pommel(-0.49, metal="bronze", lens=None, flame="glow_fire")
    export_sword(p, "Ember of Kindle", CAT, ROB + " _Glow meshes: molten fissures (ember) and pommel flame (fire), set Neon.")


def last_oath():
    """Legendary. Mission: Leonidas (Historical: bronze). A Spartan leaf-bladed xiphos with a raised
    bronze midrib, crescent bronze guard, bone grip with gold rivets and a red crest-tassel."""
    p = []

    def wfn(t):
        base = 0.2 + 0.13 * smoothstep(t / 0.62)
        if t > 0.62:
            base *= max(0.0, 1 - ((t - 0.62) / 0.38) ** 1.5)
        return base
    tfn = lambda t: (0.082 - 0.03 * t) * (0.3 + 0.7 * min(1.0, wfn(t) / 0.2))
    p.append(blade2(0.52, 3.95, wfn, tfn, n=34, fuller=lambda t: -0.3 * (1 - smoothstep((t - 0.85) / 0.12)),
                    fuller_w=0.1, color="wma_blade", edge_color="wma_edge", fuller_color="bronze"))
    arc = [(0, -0.3, 0.64), (0, -0.2, 0.55), (0, 0.0, 0.5), (0, 0.2, 0.55), (0, 0.3, 0.64)]
    p.append(tube(arc, [0.025, 0.045, 0.06, 0.045, 0.025], color="bronze", segs=10, smooth=4, flat=0.8))
    p.append(box((0.13, 0.22, 0.1), loc=(0, 0, 0.5), color="bronze", bevel=0.02))
    for sg in (-1, 1):
        p += rivet((0, sg * 0.07, 0.5), "X", r=0.016, length=0.13, color="gold")
    p.append(lathe([(0.075, -0.5), (0.085, -0.42), (0.075, -0.15), (0.072, 0.0), (0.078, 0.2), (0.09, 0.4), (0.085, 0.46)],
                   color="bone_dark", segs=16))
    for z in (-0.4, 0.38):
        p.append(torus(0.088, 0.013, loc=(0, 0, z), color="bronze", seg=18, seg2=6))
    for z in (-0.2, 0.0, 0.2):
        p += rivet((0, 0, z), "X", r=0.014, length=0.15, color="gold")
    p.append(lathe([(0.0, -0.66), (0.09, -0.65), (0.13, -0.6), (0.12, -0.55), (0.07, -0.52), (0.07, -0.49)],
                   color="bronze", segs=20))
    # red crest-tassel hanging from the pommel
    p.append(cyl(0.025, 0.08, loc=(0, 0, -0.69), color="gold", segs=10))
    for k in range(9):
        a = 2 * math.pi * k / 9
        r0 = 0.018
        pts = [(math.cos(a) * r0, math.sin(a) * r0, -0.72), (math.cos(a) * 0.04, math.sin(a) * 0.04 - 0.02, -0.86),
               (math.cos(a) * 0.06, math.sin(a) * 0.06 - 0.05, -1.04)]
        p.append(tube(pts, [0.016, 0.014, 0.008], color="cloth_red", segs=5, smooth=3))
    export_sword(p, "Last Oath", CAT, ROB + " Historical grade (bronze).")


def hoarfrost_sabre():
    """Legendary. Captain Hoarfrost (crashed sky-ship). A naval officer's sabre crusted with ice along
    the back, a ship's-wheel guard hung with icicles, brass knuckle bow, white sharkskin grip with gilt
    wire, and the Hoarfrost compass set in the pommel."""
    p = []
    b, spine, W, th, curve = sabre_blade(0.5, 3.95, 0.21, 0.17, 0.26, 0.074, 0.05, "wma_blade", "wma_edge")
    p.append(b)
    import random as _r
    rnd = _r.Random(5)
    for i in range(11):
        t = 0.1 + 0.62 * i / 10 + rnd.uniform(-0.02, 0.02)
        z = lerp(0.5, 3.95, t)
        y = spine(t) + curve(t) - 0.01
        for k in range(rnd.randint(2, 3)):
            L = rnd.uniform(0.07, 0.16) * (1 - 0.4 * t)
            p.append(cone(0.022, L, loc=(rnd.uniform(-0.015, 0.015), y + L * 0.35, z + L * 0.3),
                          rot=(-55 + rnd.uniform(-20, 20), rnd.uniform(-20, 20), 0), color="ice", segs=5))
    for sx in (1, -1):
        for (fy, z, r) in ((0.25, 0.75, 0.06), (0.45, 1.05, 0.045), (0.3, 1.4, 0.035)):
            t = (z - 0.5) / 3.45
            ye = spine(t) - W(t)
            y = ye + fy * W(t) + curve(t)
            p.append(sphere(r, loc=(sx * th(t) / 2 * 0.8, y, z), scale=(0.25, 1, 1.4), color="frost", segs=10, rings=6))
    # ship's wheel guard (in the XY plane) + icicles
    zw = 0.47
    p.append(torus(0.24, 0.024, loc=(0, 0, zw), color="brass", seg=32, seg2=6))
    p.append(cyl(0.075, 0.07, loc=(0, 0, zw), color="brass", segs=16))
    for k in range(8):
        a = 2 * math.pi * k / 8 + math.pi / 8
        d = (math.cos(a), math.sin(a))
        p.append(tube([(d[0] * 0.06, d[1] * 0.06, zw), (d[0] * 0.3, d[1] * 0.3, zw)], 0.016, color="wood_dark", segs=6))
        p.append(lathe([(0.0, 0.0), (0.022, 0.01), (0.026, 0.05), (0.018, 0.08), (0.0, 0.09)],
                       color="wood_dark", segs=8, loc=(d[0] * 0.29, d[1] * 0.29, zw), rot=(0, 90, math.degrees(a))))
        if k % 2 == 0:
            L = 0.08 + 0.05 * (k % 3)
            p.append(cone(0.016, L, loc=(d[0] * 0.24, d[1] * 0.24, zw - L / 2 - 0.015), rot=(180, 0, 0), color="ice", segs=5))
    bow = [(0, -0.24, zw - 0.01), (0, -0.27, 0.25), (0, -0.27, -0.05), (0, -0.23, -0.33), (0, -0.09, -0.5)]
    p.append(tube(bow, 0.025, color="brass", segs=8, smooth=4, flat=0.6))
    p.append(grip_core(-0.5, 0.44, 0.085, "wma_same", rx=0.07))
    for ph in (0.0, math.pi):
        p.append(helix(-0.46, 0.41, 0.074, 8, 0.009, "gold", ry=0.09, phase=ph))
    p.append(ferrule(0.43, 0.085, 0.05, "brass"))
    # compass pommel
    p.append(lathe([(0.0, -0.49), (0.06, -0.49), (0.08, -0.53), (0.11, -0.58), (0.11, -0.64), (0.0, -0.64)],
                   color="brass", segs=24))
    p.append(cyl(0.085, 0.012, loc=(0, 0, -0.645), color="paper", segs=24))            # compass card
    p.append(box((0.014, 0.13, 0.008), loc=(0, 0, -0.654), rot=(0, 0, 35), color="steel_dark"))   # needle
    p.append(cyl(0.012, 0.014, loc=(0, 0, -0.657), color="brass", segs=8))               # pivot
    p.append(torus(0.1, 0.014, loc=(0, 0, -0.645), color="brass", seg=24, seg2=6))
    export_sword(p, "Hoarfrost Sabre", CAT, ROB)


def caliburn_shard():
    """Mythic. Mission: King Arthur (Fable: silver-blue). A kingly longsword snapped two-thirds of the
    way up. Silver-blue light (Neon) runs along the fuller and spills from the jagged break.
    Gold cross, blue leather grip, sapphire pommel."""
    p = []
    z0, zfull, zb = 0.6, 4.2, 2.75
    wf = lambda t: (0.32 - 0.12 * t) * kissaki(t, 0.9, 1)
    tf = lambda t: (0.08 - 0.03 * t)
    tb = (zb - z0) / (zfull - z0)
    tt = lambda u: u * tb
    ful = lambda u: 0.5 * smoothstep(u / 0.05)
    bl = blade2(z0, zb, lambda u: wf(tt(u)), lambda u: tf(tt(u)), n=24, fuller=ful, fuller_w=0.22,
                color="wma_blade", edge_color="wma_edge", tip_point=False)
    ring = []
    for v in bl.data.vertices:
        if v.co.z > zb - 0.001:
            y = v.co.y
            v.co.z += 0.16 * abs(math.sin(y * 13 + 0.6)) + 0.07 * math.sin(y * 41) + 0.5 * y
            ring.append(v.co.copy())
    bl.data.update()
    p.append(bl)
    # glowing break surface just above the jagged end
    cen = sum(ring, Vector((0, 0, 0))) / len(ring)
    pts = sorted(ring, key=lambda q: math.atan2(q.x - cen.x, q.y - cen.y))
    verts = [tuple(cen + (q - cen) * 0.82 + Vector((0, 0, 0.012))) for q in pts] + [tuple(cen + Vector((0, 0, 0.05)))]
    nfan = len(pts)
    faces = [(i, (i + 1) % nfan, nfan) for i in range(nfan)]
    p.append(mesh_obj(verts, faces, "glow_silverblue", name="break_glow", hard=False))
    for sx in (1, -1):
        pts2 = []
        for i in range(12):
            u = 0.06 + 0.9 * i / 11
            h = tf(tt(u)) / 2
            pts2.append((sx * h * (1 - ful(u)) * 0.98, 0.0, lerp(z0, zb, u)))
        p.append(tube(pts2, 0.0095, color="glow_silverblue", segs=6))
    p += crossguard(0.55, 0.44, r=0.046, color="gold", droop=0.1, knob=0.05)
    p.append(box((0.14, 0.18, 0.14), loc=(0, 0, 0.55), color="gold", bevel=0.025))
    for sx in (1, -1):
        p.append(sphere(0.045, loc=(sx * 0.07, 0, 0.55), scale=(0.5, 1, 1.25), color="sapphire", segs=14, rings=8))
    p.append(grip_core(-0.55, 0.5, 0.085, "wma_leather_blue", rx=0.075))
    for ph in (0.0, math.pi):
        p.append(helix(-0.5, 0.46, 0.078, 9, 0.009, "gold", ry=0.088, phase=ph))
    p.append(ferrule(-0.55, 0.085, 0.05, "gold"))
    p.append(lathe([(0.0, -0.07), (0.14, -0.07), (0.165, -0.035), (0.165, 0.035), (0.14, 0.07), (0.0, 0.07)],
                   loc=(0, 0, -0.74), rot=(0, 90, 0), color="gold", segs=24))
    for sx in (1, -1):
        p.append(sphere(0.07, loc=(sx * 0.07, 0, -0.74), scale=(0.45, 1, 1), color="sapphire", segs=16, rings=10))
    export_sword(p, "Caliburn Shard", CAT, ROB + " _Glow = silver-blue light in the fuller and at the break (Neon).")


def star4(r_long, r_short, waist=0.28, n=4):
    pts = []
    for k in range(n * 2):
        a = math.pi * k / n
        r = (r_long if (k // 2) % 2 == 0 else r_short) if k % 2 == 0 else waist * min(r_long, r_short) * 1.4
        pts.append((math.cos(a) * r, math.sin(a) * r))
    return pts


def starfall_edge():
    """Mythic. The Star-Eater (sky-whale that swallows falling stars). Meteoric-iron longsword with a
    dark fuller seeded with fallen stars (Neon), a silver four-point star guard with a star core, and a
    meteorite pommel."""
    p = []
    wfn = lambda t: (0.33 - 0.13 * t) * kissaki(t, 0.88, 1)
    tfn = lambda t: (0.08 - 0.03 * t) * (0.3 + 0.7 * kissaki(t, 0.88, 1))
    ful = lambda t: 0.5 * smoothstep(t / 0.04) * (1 - smoothstep((t - 0.74) / 0.1))
    z0, z1 = 0.6, 4.15
    p.append(blade2(z0, z1, wfn, tfn, n=34, fuller=ful, fuller_w=0.24, color="wma_meteor", edge_color="wma_edge",
                    fuller_color="wma_blacksteel"))
    for sx in (1, -1):
        for (t, r) in ((0.1, 0.036), (0.24, 0.026), (0.37, 0.04), (0.52, 0.024), (0.64, 0.032)):
            h = tfn(t) / 2 * (1 - ful(t))
            p.append(ico(r, loc=(sx * h, 0.0, lerp(z0, z1, t)), subdiv=1, scale=(0.6, 1, 1.5), color="glow_star"))
    star = star4(0.44, 0.2, waist=0.2)
    p.append(yz_slab([(y, z + 0.55) for (y, z) in star], 0.1, color="silver", name="star_guard"))
    p.append(yz_slab([(y * 0.7, z * 0.7 + 0.55) for (y, z) in star4(0.44, 0.2, waist=0.2)], 0.14, color="steel_dark"))
    for sx in (1, -1):
        p.append(sphere(0.055, loc=(sx * 0.07, 0, 0.55), scale=(0.55, 1, 1), color="glow_star", segs=14, rings=8))
    p.append(grip_core(-0.55, 0.4, 0.085, "cloth_blue", rx=0.075))
    for ph in (0.0, math.pi):
        p.append(helix(-0.5, 0.37, 0.079, 8, 0.009, "silver", ry=0.089, phase=ph))
    p.append(ferrule(0.4, 0.088, 0.05, "silver"))
    p.append(lathe([(0.0, -0.53), (0.1, -0.53), (0.11, -0.6), (0.08, -0.64), (0.0, -0.64)], color="silver", segs=18))
    p.append(rock(0.12, loc=(0, 0, -0.72), color="wma_meteor_rock", seed=11, scale=(1, 1.1, 1.0), jitter=0.25))
    export_sword(p, "Starfall Edge", CAT, ROB + " _Glow = fallen stars in the fuller and the guard core (Neon).")


def the_first_light():
    """Celestial. Forged from Starfall Edge at the Celestial Forge. White-gold longsword with a starlight
    core (Neon white-gold) along the fuller, a sunburst guard of white-gold rays tipped with stars,
    a halo collar, white grip with white-gold wire and an eight-point star pommel."""
    p = []
    wfn = lambda t: (0.3 - 0.1 * t + 0.035 * math.sin(math.pi * t)) * kissaki(t, 0.9, 1)
    tfn = lambda t: (0.078 - 0.03 * t) * (0.3 + 0.7 * kissaki(t, 0.9, 1))
    ful = lambda t: 0.5 * smoothstep(t / 0.04) * (1 - smoothstep((t - 0.8) / 0.1))
    z0, z1 = 0.62, 4.2
    p.append(blade2(z0, z1, wfn, tfn, n=34, fuller=ful, fuller_w=0.2, color="wma_whitegold_pale",
                    edge_color="wma_edge", fuller_color="wma_whitegold"))
    for sx in (1, -1):
        pts = []
        for i in range(14):
            t = 0.04 + 0.82 * i / 13
            pts.append((sx * tfn(t) / 2 * (1 - ful(t)) * 0.98, 0.0, lerp(z0, z1, t)))
        p.append(tube(pts, [0.013] * 13 + [0.004], color="glow_whitegold", segs=6))
    # sunburst guard: rays in the blade plane (sides and below), star tips on the two main rays
    zg = 0.56
    p.append(box((0.15, 0.26, 0.12), loc=(0, 0, zg), color="wma_whitegold", bevel=0.03))
    for ang, L in ((0, 0.5), (180, 0.5), (22, 0.36), (158, 0.36), (-25, 0.3), (205, 0.3), (-55, 0.22), (235, 0.22)):
        a = math.radians(ang)
        tip = (0, math.cos(a) * L, zg + math.sin(a) * L)
        p.append(tube([(0, math.cos(a) * 0.08, zg + math.sin(a) * 0.04), tip], [0.045 if L > 0.4 else 0.032, 0.004],
                      color="wma_whitegold", segs=8, flat=0.55))
    for sg in (-1, 1):
        p.append(ico(0.045, loc=(0, sg * 0.45, zg), subdiv=1, scale=(0.7, 1, 1), color="glow_star"))
    p.append(torus(0.12, 0.018, loc=(0, 0, zg + 0.1), color="wma_whitegold_pale", seg=24, seg2=6))
    p.append(grip_core(-0.55, 0.48, 0.084, "wma_same", rx=0.074))
    for ph in (0.0, math.pi):
        p.append(helix(-0.5, 0.45, 0.077, 9, 0.009, "wma_whitegold", ry=0.087, phase=ph))
    p.append(ferrule(-0.55, 0.085, 0.05, "wma_whitegold"))
    p.append(ferrule(0.47, 0.085, 0.05, "wma_whitegold"))
    zp = -0.75
    p.append(yz_slab([(y, z + zp) for (y, z) in star4(0.17, 0.17, waist=0.3)], 0.06, color="wma_whitegold"))
    p.append(yz_slab([(y * 0.7071 - z * 0.7071, y * 0.7071 + z * 0.7071 + zp) for (y, z) in star4(0.12, 0.12, waist=0.35)],
                     0.08, color="wma_whitegold_pale"))
    for sx in (1, -1):
        p.append(sphere(0.04, loc=(sx * 0.04, 0, zp), scale=(0.6, 1, 1), color="glow_star", segs=12, rings=8))
    export_sword(p, "The First Light", CAT, ROB + " Celestial. _Glow meshes: white-gold core line and star points (Neon).")


BUILDERS = [
    ("Rust_Machete", rust_machete),
    ("Rebar_Blade", rebar_blade),
    ("Lamplighters_Sabre", lamplighters_sabre),
    ("Stop_Sign_Cleaver", stop_sign_cleaver),
    ("Clerks_Letter_Opener", clerks_letter_opener),
    ("Glassedge", glassedge),
    ("Gargoyles_Fang", gargoyles_fang),
    ("Inkstained_Longsword", inkstained_longsword),
    ("Tidecaller", tidecaller),
    ("Spire_Wardens_Blade", spire_wardens_blade),
    ("Ember_of_Kindle", ember_of_kindle),
    ("Last_Oath", last_oath),
    ("Hoarfrost_Sabre", hoarfrost_sabre),
    ("Caliburn_Shard", caliburn_shard),
    ("Starfall_Edge", starfall_edge),
    ("The_First_Light", the_first_light),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
