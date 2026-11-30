"""AFTERSKY late-game monsters, part 3: The Endless Descent (Warden + 5 Depth Lords), world bosses and the
hostile factions (Rust Choir, Hollowed).
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
      --python _Source/generators/monsters_b3.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monsters_b_lib import *          # noqa: F401,F403
from monsters_b_lib import K, V, Vector, bmesh

ED = "Monsters/Endless_Descent"
WB = "Monsters/World_Bosses"
FA = "Monsters/Factions"

K.define_material("mb_deep_cloth", "fabric", "1d1a24", weave=0.025)
K.define_material("mb_deep_iron", "metal", "3a3a40", rough=0.55, rust=0.3)
K.define_material("mb_choir_robe", "fabric", "4a2c26", weave=0.02)
K.define_material("mb_clock_face", "enamel", "d8cfb8")
K.define_material("mb_hivis_vest", "painted", "c9d63a", rust=0.15)
K.define_material("mb_denim", "fabric", "3c4a5e", weave=0.015)
K.define_material("mb_hoodie", "fabric", "4c4a46", weave=0.02)
K.define_material("mb_helmet_red", "painted", "8a3a30", rust=0.2)
K.define_material("mb_stopsign", "painted", "9c3a32", rust=0.45)
K.define_material("mb_meteor", "stone", "3d3734")


def _void_edge(pts, r, bone=None, A=None):
    return tube([V(p) for p in pts], r, color="glow_void_edge", segs=5, smooth=2)


def mseg(A, a, b, r, bone, col="mb_engine_plate", col2="mb_engine_dark", pist=True, rivet=True, ball=True):
    """Mechanical limb segment: tapered armour housing, inner frame, side pistons, joint ball, rivets."""
    a, b = V(a), V(b)
    d = b - a
    L = d.length
    dn = nrm(d)
    m = lerp(a, b, 0.5)
    hb = box((2 * r, 1.7 * r, L * 0.74), color=col, bevel=r * 0.12, taper=(0.82, 0.85))
    A(orient(hb, dn, m), bone)
    A(orient(cyl(r * 0.5, L, segs=12, color=col2), dn, m), bone)
    X, Y, Z = frame(dn, (0, -1, 0))
    if pist:
        for sx in (-1, 1):
            A(piston(a + dn * L * 0.12 + X * sx * r * 1.05, b - dn * L * 0.15 + X * sx * r * 1.05, r * 0.13,
                     color="steel_light", sleeve=col2), bone)
    if ball:
        A(sphere(r * 0.72, loc=a, color=col2, segs=14, rings=8), bone)
    if rivet:
        for k in range(4):
            A(rivets([m + dn * L * (-0.3 + 0.2 * k) + Z * r * 0.86], r * 0.07, "brass", d=Z), bone)
    for k in (0.3, 0.7):
        A(orient(box((2.05 * r, 1.75 * r, r * 0.12), color=col2, bevel=r * 0.03), dn, lerp(a, b, k)), bone)


# =================================================================================================
# THE ENDLESS DESCENT
# =================================================================================================
def descent_warden():
    A = Asm()
    J = human_joints(10.0, sw=1.1, arm_out=20, elbow_bend=28, stoop=0.2, arm_len=1.1)
    u = J['u']
    body = A(human_body(J, "mb_deep_cloth", build=1.1, belly=1.05, chest=1.1, arm_th=1.1, leg_th=1.05, lumpy=0.01, seed=3))
    A(robe(J['waist'].z, 0.08, 0.6 * u, 1.25 * u, "mb_deep_cloth", folds=11, fold_amp=0.07, segs=40, rings=10, depth=0.8,
           hem_jag=0.18 * u, seed=3), "LowerTorso")
    A(robe(J['neck'].z, J['chest'].z - 0.35 * u, 0.36 * u, 1.05 * u, "mb_deep_cloth", folds=9, fold_amp=0.06, segs=36,
           rings=5, depth=0.8, hem_jag=0.25 * u, seed=5), "UpperTorso")
    hc = J['head']
    # birdcage helm: iron bars around a void head, the Warden Sigil burning inside
    A(sphere(0.38 * u, loc=hc, color="void", segs=16, rings=10), "Head")
    A(sphere(0.12 * u, loc=hc + V(0, -0.15 * u, 0.05 * u), color="glow_ink", segs=10, rings=6), "Head")
    for k in range(10):
        a = 2 * math.pi * k / 10
        pts = [hc + V(math.cos(a) * 0.45 * u * math.sin(t), math.sin(a) * 0.45 * u * math.sin(t), math.cos(t) * 0.55 * u)
               for t in (0.15, 0.8, 1.6, 2.4, 2.9)]
        A(tube(pts, 0.035 * u, color="mb_deep_iron", segs=6, smooth=2), "Head")
    for z in (-0.25, 0.1):
        A(torus(0.45 * u * math.cos(z * 1.2), 0.04 * u, seg=24, seg2=5, color="mb_deep_iron", loc=hc + V(0, 0, z * u)), "Head")
    A(torus(0.12 * u, 0.04 * u, seg=14, seg2=5, color="mb_deep_iron", loc=hc + V(0, 0, 0.62 * u), rot=(90, 0, 0)), "Head")
    # iron collar, chains crossing the chest, ring of keys, a lantern staff
    A(band(J['neck'].z - 0.1 * u, 0.42 * u, 0.4 * u, 0.3 * u, "mb_deep_iron", thick=0.06 * u), "UpperTorso")
    for sx in (-1, 1):
        pts = [J['upchest'] + V(sx * 0.6 * u, -0.48 * u, 0.25 * u), J['chest'] + V(0, -0.55 * u, -0.1 * u),
               J['waist'] + V(-sx * 0.55 * u, -0.45 * u, 0.0)]
        sp = [V(p) for p in K.smooth_path(pts, 5)]
        for i, p in enumerate(sp):
            A(orient(torus(0.07 * u, 0.02 * u, seg=10, seg2=4, color="mb_deep_iron"), (1, 0, 0) if i % 2 else (0, 1, 0), p),
              "UpperTorso")
    kr = J['pelvis'] + V(0.75 * u, -0.2 * u, 0.1 * u)
    A(orient(torus(0.25 * u, 0.03 * u, seg=20, seg2=5, color="mb_old_brass"), (1, 0, 0), kr), "LowerTorso")
    for k in range(6):
        a = 2 * math.pi * k / 6
        p = kr + V(0, math.cos(a) * 0.25 * u, math.sin(a) * 0.25 * u - 0.05 * u)
        A(tube([p, p + V(0, 0, -0.45 * u)], 0.03 * u, color="mb_old_brass", segs=6), "LowerTorso")
        A(box((0.04 * u, 0.12 * u, 0.08 * u), loc=p + V(0, 0, -0.42 * u), color="mb_old_brass"), "LowerTorso")
    grip = J['wrR'] + J['armdirR'] * 0.25 * u
    sd = nrm(V(-0.05, -0.15, 1.0))
    A(tube([grip - sd * 3.4 * u, grip + sd * 4.0 * u], 0.07 * u, color="mb_deep_iron", segs=8), "RightHand")
    top = grip + sd * 4.0 * u
    A(tube([top, top + V(0, -0.5 * u, 0.3 * u), top + V(0, -0.9 * u, 0.0)], 0.05 * u, color="mb_deep_iron", segs=8, smooth=2),
      "RightHand")
    lp = top + V(0, -0.9 * u, -0.55 * u)
    A(lathe([(0.0, -0.32), (0.2, -0.3), (0.24, 0.0), (0.2, 0.25), (0.08, 0.35), (0.04, 0.45)], loc=lp, color="mb_deep_iron",
            segs=8, scale=(u, u, u)), "RightHand")
    A(sphere(0.17 * u, loc=lp, color="glow_ink", segs=12, rings=8), "RightHand")
    human_hands(A, J, "mb_deep_iron", size=1.1, curl=55, fat=1.1, claws="mb_deep_iron", claw_len=0.1)
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        A(robe(lerp(J['el' + s_], J['wr' + s_], 0.2).z, J['wr' + s_].z - 0.05 * u, 0.2 * u, 0.2 * u, "mb_deep_iron",
               center=(lerp(J['el' + s_], J['wr' + s_], 0.5).x, lerp(J['el' + s_], J['wr' + s_], 0.5).y, 0), folds=0,
               fold_amp=0, segs=12, rings=2), nm + "LowerArm")
        A(boot(J['an' + s_], 1.05 * u, "mb_deep_iron", "steel_dark", top=0.6), nm + "Foot")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Descent_Warden", ED, origin="bottom", rig=rig,
                   roblox="R15-style rig. Warden every 10 floors: cage helm with the Warden Sigil inside, lantern staff. Glow = sigil + lantern (glow_ink).")


def hollow_choir():
    A = Asm()
    rnd = random.Random(5)
    # a 30-stud mass of fused hollow singers: one great robe, many hooded heads with open mouths, organ pipes
    A(robe(19.0, 0.1, 3.6, 7.5, "mb_deep_cloth", folds=13, fold_amp=0.09, segs=48, rings=12, depth=0.85, hem_jag=1.2,
           seed=2), "Body")
    sk = Skel()
    r0 = sk.add((0, 0, 14.0), (3.8, 3.2))
    sk.path(r0, [(0, 0.2, 19.0), (0, 0.4, 23.0)], [(3.6, 3.0), (2.0, 1.8)])
    for sx in (-1, 1):
        sk.path(r0, [(sx * 4.2, -0.4, 18.5), (sx * 7.5, -1.6, 14.5), (sx * 8.8, -3.6, 10.5)], [(1.2, 1.1), (0.75, 0.75), (0.5, 0.5)])
    body = A(sk.build("mb_deep_cloth", lumpy=0.12, seed=3), "Body")
    heads = [((0, -0.4, 25.0), 2.4, "Head1"), ((-3.4, -1.9, 21.0), 1.7, "Head2"), ((3.6, -1.6, 21.6), 1.8, "Head3"),
             ((-2.0, -3.2, 17.0), 1.4, "Head4"), ((2.2, -3.3, 16.3), 1.35, "Head5"), ((0.1, -3.7, 12.4), 1.2, "Head6"),
             ((-4.6, 1.0, 17.5), 1.2, "Head7"), ((4.8, 1.3, 18.2), 1.2, "Head8")]
    for c, s, bn in heads:
        c = V(c)
        A(hood(c, s, "mb_deep_cloth", depth=1.15, peak=0.35, seed=rnd.randint(0, 9)), bn)
        mask = sphere(0.5, segs=18, rings=12, color="bone_dark", scale=(0.62 * s, 0.4 * s, 0.78 * s))
        A(move(mask, loc=c + V(0, -0.2 * s, -0.02 * s)), bn)
        # hollow eyes and a round singing mouth: black light with a thin white edge
        for sx in (-1, 1):
            A(orient(cyl(0.06 * s, 0.06 * s, segs=10, color="void"), (0, -1, 0), c + V(sx * 0.13 * s, -0.4 * s, 0.1 * s)), bn)
        A(orient(cyl(0.12 * s, 0.08 * s, segs=14, color="void"), (0, -1, 0), c + V(0, -0.39 * s, -0.17 * s)), bn)
        A(orient(torus(0.13 * s, 0.012 * s, seg=16, seg2=4, color="glow_void_edge"), (0, -1, 0), c + V(0, -0.43 * s, -0.17 * s)), bn)
    # organ pipes rising behind, rusted and brass, each with a mouth slot
    for k in range(11):
        x = -5.0 + k
        h = 8.0 + 9.0 * math.sin(math.pi * (k + 0.5) / 11) + rnd.uniform(-1, 1)
        r = 0.42 + 0.18 * math.sin(math.pi * (k + 0.5) / 11)
        col = rnd.choice(("rust", "mb_old_brass", "rust_dark"))
        A(cyl(r, h, loc=(x, 3.4 + abs(x) * 0.15, 15.0 + h / 2), color=col, segs=12), "Body")
        A(cone(r * 1.1, 0.8, loc=(x, 3.4 + abs(x) * 0.15, 15.0 + h + 0.4), color=col, segs=12), "Body")
        A(box((r * 1.1, 0.2, r * 0.5), loc=(x, 3.4 + abs(x) * 0.15 - r, 16.5 + h * 0.25), color="void"), "Body")
        A(torus(r * 1.02, 0.06, seg=12, seg2=4, color="mb_old_brass", loc=(x, 3.4 + abs(x) * 0.15, 15.3)), "Body")
    # long thin arms with too many fingers reaching out, conducting
    for sx, nm in ((1, "ArmL"), (-1, "ArmR")):
        wr = V(sx * 8.8, -3.6, 10.5)
        A(hand(wr, (sx * 0.2, -0.6, -0.8), (sx, 0, 0.3), 3.5, "bone_dark", side=sx, curl=30, fingers=5, finger_len=1.8,
               claws="void", claw_len=0.1), nm)
        A(wraps(V(sx * 7.5, -1.6, 14.5), wr, 0.75, 0.5, 6, "mb_deep_cloth", thick=0.12), nm)
    A(surface_lines(body, 6, 26, "glow_void_edge", 0.06, seed=4, lift=0.1, filt=lambda co, n: co.z > 15))
    specs = [("Body", V(0, 0, 0), V(0, 0, 14), None), ("Chest", V(0, 0, 14), V(0, 0.4, 23), "Body")]
    for c, s, bn in heads:
        specs.append((bn, V(c) + V(0, 0.6, -s * 0.6), V(c) + V(0, 0, s * 0.6), "Chest"))
    for sx, nm in ((1, "ArmL"), (-1, "ArmR")):
        specs += [(nm + "Upper", V(sx * 4.2, -0.4, 18.5), V(sx * 7.5, -1.6, 14.5), "Chest"),
                  (nm, V(sx * 7.5, -1.6, 14.5), V(sx * 9.5, -5.0, 8.5), nm + "Upper")]
    rig = A.rig(specs)
    K.export_asset(A.parts, "The_Hollow_Choir", ED, origin="bottom", rig=rig,
                   roblox="Depth Lord (30 studs). Bones: Body, Chest, Head1-8 (each singer), ArmL/R. Glow = thin white edges (void light) on mouths and seams.")


def ink_leviathan():
    A = Asm()
    rnd = random.Random(8)
    path = [(0, 30.0, 2.0), (6.0, 22.0, 3.0), (4.0, 12.0, 4.5), (-5.0, 4.0, 6.0), (-4.0, -6.0, 9.0), (3.0, -13.0, 13.0),
            (2.0, -20.0, 18.0), (0.0, -25.0, 20.0)]
    rads = [0.4, 1.6, 2.6, 3.2, 3.4, 3.2, 2.8, 2.6]
    sp = [V(p) for p in K.smooth_path(path, 3)]
    rr = []
    for i in range(len(path) - 1):
        for k in range(3):
            rr.append(rads[i] * (1 - k / 3) + rads[i + 1] * k / 3)
    rr.append(rads[-1])
    body = A(tube(sp, rr, color="mb_ink_gloss", segs=14), "Body")
    add_noise(body, 0.12, scale=0.8, seed=2)
    # head: long jaws full of quill-nib teeth, a crown of torn pages, a field of eyes
    hc = V(0, -27.5, 20.0)
    sk = Skel()
    h0 = sk.add((0, -24.0, 20.2), (2.7, 2.5))
    sk.path(h0, [(0, -28.0, 20.6), (0, -31.5, 20.4)], [(2.2, 1.5), (1.2, 0.8)])
    A(sk.build("mb_ink_gloss", lumpy=0.1, seed=4, name="skull"), "Head")
    sk = Skel()
    j0 = sk.add((0, -24.5, 18.6), (2.0, 1.0))
    sk.path(j0, [(0, -28.0, 17.4), (0, -31.0, 16.6)], [(1.7, 0.7), (1.0, 0.45)])
    A(sk.build("mb_ink_gloss", lumpy=0.08, seed=5, name="jaw"), "Jaw")
    for sx in (-1, 1):
        A(teeth_row([(sx * (1.6 - 0.15 * t * 6), -25.5 - t * 5.5, 19.3) for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0)], (0, -0.2, -1), 0.9,
                    0.18, color="mb_old_brass", seed=sx), "Head")
        A(teeth_row([(sx * (1.3 - 0.12 * t * 6), -25.8 - t * 4.8, 17.9) for t in (0.1, 0.35, 0.6, 0.85)], (0, -0.2, 1), 0.7, 0.15,
                    color="mb_old_brass", seed=sx + 5), "Jaw")
    for k in range(14):
        a = rnd.uniform(-1.3, 1.3)
        p = V(math.sin(a) * 2.3, -27.0 + rnd.uniform(-2.5, 2.5) + abs(a) * 1.2, 21.2 + math.cos(a) * 0.9)
        A(eye(p, rnd.uniform(0.15, 0.35), "glow_ink"), "Head")
    for k in range(9):
        a = math.radians(-80 + 160 * k / 8)
        pg = slab([(0, 0), (2.2, 0.15), (2.0, 3.0), (0.1, 2.8)], 0.06, color="mb_inkpaper")
        A(move(pg, rot=(70 + rnd.uniform(-15, 15), 0, math.degrees(a) + 180), loc=(math.sin(a) * 2.0, -23.0 + abs(a), 21.5)), "Head")
    # fins of blank, ink-stained paper down the back; ink drips falling off the body
    for i in range(3, len(sp) - 3, 2):
        p, t = sp[i], nrm(sp[i + 1] - sp[i - 1])
        X, Y, Z = frame(t, (0, 0, 1))
        fin = slab([(0, 0), (2.5, 0.0), (1.6, 2.6 + rr[i] * 0.4), (0.2, 2.2 + rr[i] * 0.3)], 0.08,
                   color="mb_inkpaper" if i % 4 == 3 else "mb_deep_cloth")
        basis(fin, p + Z * rr[i] * 0.85, -t, Z, X)
        A(fin, "Body")
        if i % 3 == 0:
            L = rnd.uniform(2.0, 4.5)
            q = p - Z * rr[i] * 0.9
            A(tube([q, q + V(0, 0, -L * 0.6), q + V(0, 0, -L)], [0.35, 0.2, 0.3], color="mb_ink_gloss", segs=8, smooth=2), "Body")
        if i % 2 == 1:
            for sx in (-1, 1):
                pf = slab([(0, 0), (3.0, 0.4), (2.2, 1.6), (0.3, 1.2)], 0.06, color="mb_inkpaper")
                basis(pf, p + X * sx * rr[i] * 0.9, nrm(X * sx + t * 0.5), -t, Z)
                A(pf, "Body")
    A(surface_lines(body, 10, 30, "glow_ink", 0.18, seed=3, lift=0.1))
    n = 6
    idx = [round(i * (len(sp) - 1) / n) for i in range(n + 1)]
    specs = [("Body", sp[idx[3]], sp[idx[4]], None)]
    par = "Body"
    for k, i in enumerate(range(4, n)):
        specs.append((f"Neck{k + 1}", sp[idx[i]], sp[idx[i + 1]], par))
        par = f"Neck{k + 1}"
    specs.append(("Head", sp[-1], V(0, -31.5, 20.4), par))
    specs.append(("Jaw", V(0, -24.5, 18.6), V(0, -31.0, 16.6), "Head"))
    par = "Body"
    for k, i in enumerate(range(3, 0, -1)):
        specs.append((f"Tail{k + 1}", sp[idx[i]], sp[idx[i - 1]], par))
        par = f"Tail{k + 1}"
    rig = A.rig(specs)
    K.export_asset(A.parts, "The_Ink_Leviathan", ED, origin="bottom", rig=rig,
                   roblox="Depth Lord (60-stud ink serpent, swims through air). Spine chain + Jaw. Glow = eyes and ink veins (glow_ink).")


def clockless():
    A = Asm()
    J = human_joints(28.0, sw=1.05, arm_out=35, elbow_bend=30, stoop=0.1)
    u = J['u']
    body = A(human_body(J, "mb_deep_cloth", build=0.9, belly=0.8, chest=1.0, arm_th=0.85, legs=False, lumpy=0.01, seed=2))
    A(robe(J['waist'].z, 0.1, 0.6 * u, 1.35 * u, "mb_deep_cloth", folds=12, fold_amp=0.08, segs=44, rings=10, depth=0.85,
           hem_jag=0.3 * u, seed=4), "LowerTorso")
    rnd = random.Random(3)
    # the hem dissolves into scattered gears
    for k in range(14):
        a = rnd.uniform(0, 6.28)
        r = rnd.uniform(1.0, 1.6) * u
        A(gear(rnd.uniform(0.18, 0.4) * u, 0.05 * u, rnd.choice((8, 10, 12)), loc=(math.cos(a) * r, math.sin(a) * r * 0.85,
                                                                                    rnd.uniform(0.1, 0.6) * u),
               d=(rnd.uniform(-1, 1), rnd.uniform(-1, 1), 1), color=rnd.choice(("mb_old_brass", "verdigris", "bronze"))),
          "LowerTorso")
    # the head is a cracked clock face with no hands, ringed by a halo of gears
    hc = J['head'] + V(0, 0, 0.1 * u)
    face = cyl(0.62 * u, 0.22 * u, segs=40, color="mb_clock_face")
    A(orient(face, (0, -1, 0), hc), "Head")
    A(orient(torus(0.64 * u, 0.07 * u, seg=40, seg2=8, color="mb_old_brass"), (0, -1, 0), hc + V(0, -0.1 * u, 0)), "Head")
    A(orient(cyl(0.5 * u, 0.3 * u, segs=24, color="mb_old_brass"), (0, -1, 0), hc + V(0, 0.2 * u, 0)), "Head")
    for k in range(12):
        a = 2 * math.pi * k / 12
        L = 0.12 if k % 3 else 0.2
        p = hc + V(math.sin(a) * (0.52 - L / 2) * u, -0.115 * u, math.cos(a) * (0.52 - L / 2) * u)
        A(move(box((0.035 * u, 0.02 * u, L * u), color="glow_amber"), rot=(0, math.degrees(a), 0), loc=p), "Head")
    A(orient(cyl(0.05 * u, 0.06 * u, segs=12, color="void"), (0, -1, 0), hc + V(0, -0.12 * u, 0)), "Head")
    for k in range(3):                                         # cracks across the dial
        a = rnd.uniform(0, 6.28)
        pts = [hc + V(math.sin(a) * 0.05 * u, -0.115 * u, math.cos(a) * 0.05 * u)]
        for j in range(4):
            a += rnd.uniform(-0.4, 0.4)
            pts.append(hc + V(math.sin(a) * (0.15 + 0.12 * j) * u, -0.115 * u, math.cos(a) * (0.15 + 0.12 * j) * u))
        A(tube(pts, 0.012 * u, color="void", segs=4), "Head")
    for k in range(7):
        a = 2 * math.pi * k / 7
        A(gear((0.3 + 0.12 * (k % 3)) * u, 0.06 * u, 10 + 2 * (k % 3),
               loc=hc + V(math.cos(a) * 1.0 * u, 0.35 * u, math.sin(a) * 1.0 * u), d=(0, -1, 0),
               color=("mb_old_brass", "verdigris", "bronze")[k % 3]), "Head")
    # open ribcage of clockwork in the chest, a swinging pendulum inside
    ch = J['chest'] + V(0, -0.15 * u, 0)
    for k in range(5):
        A(orient(torus(0.5 * u - 0.03 * k * u, 0.04 * u, seg=24, seg2=5, color="mb_old_brass", arc=230), (0, 0, 1),
                 ch + V(0, 0, (0.35 - 0.17 * k) * u)), "UpperTorso")
    A(tube([ch + V(0, 0, 0.55 * u), ch + V(0.1 * u, -0.05 * u, -0.4 * u)], 0.025 * u, color="mb_old_brass", segs=6), "UpperTorso")
    A(orient(cyl(0.2 * u, 0.05 * u, segs=24, color="mb_old_brass"), (0, -1, 0), ch + V(0.12 * u, -0.06 * u, -0.5 * u)),
      "UpperTorso")
    A(gear(0.28 * u, 0.05 * u, 14, loc=ch + V(-0.15 * u, -0.25 * u, 0.15 * u), d=(0, -1, 0)), "UpperTorso")
    A(sphere(0.12 * u, loc=ch + V(0, 0.1 * u, 0.0), color="glow_amber", segs=12, rings=8), "UpperTorso")
    # the hands it lost: it holds two great clock hands as blades
    for s_, nm, L in (('L', 'Left', 2.6), ('R', 'Right', 3.4)):
        sx = 1 if s_ == 'L' else -1
        A(hand(J['wr' + s_], J['armdir' + s_], V(sx, 0, 0.3), 1.1 * u, "mb_old_brass", side=sx, curl=60, fat=0.9), nm + "Hand")
        grip = J['wr' + s_] + J['armdir' + s_] * 0.18 * u
        d = nrm(V(sx * 0.3, -0.5, 0.8))
        X, Y, Z = frame(d)
        hb = slab([(0, -0.05), (L * 0.75, -0.06), (L * 0.78, -0.2), (L, 0.0), (L * 0.78, 0.2), (L * 0.75, 0.06), (0, 0.05),
                   (-0.25, 0.12), (-0.35, 0.0), (-0.25, -0.12)], 0.05, color="mb_deep_iron", scale=(u, u, u))
        basis(hb, grip, d, X, Z)
        A(hb, nm + "Hand")
        A(orient(torus(0.12 * u, 0.03 * u, seg=14, seg2=5, color="mb_old_brass"), Z, grip + d * L * 0.85 * u), nm + "Hand")
        A(ring_band(lerp(J['el' + s_], J['wr' + s_], 0.8), J['wr' + s_], 0.14 * u, "mb_old_brass", thick=0.04 * u), nm + "LowerArm")
    A(robe(J['neck'].z, J['chest'].z - 0.2 * u, 0.32 * u, 0.95 * u, "mb_deep_cloth", folds=9, fold_amp=0.05, segs=36, rings=5,
           depth=0.8, hem_jag=0.2 * u, seed=7), "UpperTorso")
    specs = [(n, h, t, p) for (n, h, t, p) in r15_specs(J) if "Leg" not in n and "Foot" not in n]
    rig = A.rig(specs)
    K.export_asset(A.parts, "The_Clockless", ED, origin="bottom", rig=rig,
                   roblox="Depth Lord (28 studs). R15 upper-body rig, robe hovers. Clock face head with no hands; holds them as blades. Glow = amber dial marks + core.")


def mirror_legion():
    A = Asm()
    J = human_joints(24.0, sw=1.1, arm_out=28, elbow_bend=22)
    u = J['u']
    main = A(human_body(J, "mb_mirror_dull", build=1.05, belly=0.9, chest=1.05, arm_th=1.0, leg_th=1.0, lumpy=0.0, seed=1))
    limit(main, 6500)
    hc = J['head']
    A(head_mesh(hc, 0.95 * u, "mb_mirror", sockets=0.2, nose=0.3, brow=0.3, ears=False, segs=20, rings=14), "Head")
    A(box((0.42 * u, 0.04 * u, 0.04 * u), loc=hc + V(0, -0.42 * u, 0.08 * u), color="glow_white"), "Head")
    rnd = random.Random(4)
    # copies of you: smaller mirror Strays fused into the body, reaching out of its back, shoulders and hips
    copies = [((0.0, 1.2, 0.72), (0, 1, 0.25), 0.42, "UpperTorso"), ((1.0, 0.9, 0.78), (0.8, 0.7, 0.4), 0.36, "UpperTorso"),
              ((-1.0, 0.9, 0.78), (-0.8, 0.7, 0.4), 0.36, "UpperTorso"), ((0.9, 0.5, 0.5), (1, 0.4, -0.1), 0.33, "LowerTorso"),
              ((-0.9, 0.5, 0.5), (-1, 0.4, -0.1), 0.33, "LowerTorso"), ((0.0, 0.9, 0.42), (0, 1, -0.5), 0.3, "LowerTorso")]
    for k, (off, d, sc, bn) in enumerate(copies):
        Jc = human_joints(5.6, arm_out=rnd.uniform(40, 80), elbow_bend=rnd.uniform(5, 40), stoop=0.2)
        parts = [human_body(Jc, "mb_mirror", build=0.95, lumpy=0.0, sub=1, seed=k)]
        parts += head_mesh(Jc['head'], 0.95, "mb_mirror", sockets=0.3, ears=False, segs=14, rings=10)
        parts.append(box((0.4, 0.04, 0.04), loc=Jc['head'] + V(0, -0.42, 0.08), color="glow_white"))
        # each copy emerges waist-first out of the giant: rotate to point along d, scale, attach
        P0 = V(off[0] * u * 0.6, off[1] * u * 0.4, off[2] * 24.0 * 0.95)
        for o in parts:
            move(o, loc=(0, 0, -2.6))
            move(o, scale=(sc * 2.4, sc * 2.4, sc * 2.4))
            orient(o, nrm(V(d)), P0)
        A(parts, bn)
    # mirror shards growing from the joints; Severance, a long mirror blade
    for co, nm in surf_pts(main, 24, lambda co, n: co.z > 8, seed=3, min_dist=1.2):
        A(shard(co - nm * 0.1, nrm(nm + V(0, 0.4, 0.3)), rnd.uniform(0.8, 2.0), 0.18, rnd.choice(("mb_mirror", "mb_mirror_dull", "glass")),
                segs=4, roll=45))
    human_hands(A, J, "mb_mirror_dull", size=1.0, curl=55)
    grip = J['wrR'] + J['armdirR'] * 0.15 * u
    sd = nrm(V(-0.15, -0.55, -0.82))
    X, Y, Z = frame(sd)
    sw = blade([(0, -0.07), (3.3, -0.07), (3.7, 0.0), (3.3, 0.04), (0, 0.06)], thickness=0.05, flat=0.4, color="mb_mirror")
    move(sw, scale=(u, u, u))
    basis(sw, grip + sd * 0.3 * u, sd, X, Z)
    A(sw, "RightHand")
    A(orient(box((0.5 * u, 0.06 * u, 0.06 * u), color="mb_mirror_dull"), sd, grip + sd * 0.28 * u), "RightHand")
    A(orient(cyl(0.05 * u, 0.4 * u, segs=10, color="void"), sd, grip + sd * 0.05 * u), "RightHand")
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        A(bare_foot(J['an' + s_], 1.0 * u, "mb_mirror_dull", toes=0), nm + "Foot")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "The_Mirror_Legion", ED, origin="bottom", rig=rig,
                   roblox="Depth Lord (24 studs). R15 rig; mirrored copies of a Stray fused into its back (ride the torso bones). Holds Severance. Glow = white eye slits.")


def nameless():
    A = Asm()
    J = human_joints(30.0, sw=0.95, arm_out=18, elbow_bend=20, stoop=0.15, arm_len=1.3)
    u = J['u']
    A(human_body(J, "void", build=0.75, belly=0.75, chest=0.9, arm_th=0.75, legs=False, lumpy=0.0, seed=1))
    hem_z = 0.1
    robe_ob = A(robe(J['chest'].z, hem_z, 0.62 * u, 1.3 * u, "void", folds=11, fold_amp=0.07, segs=44, rings=10, depth=0.85,
                     hem_jag=0.25 * u, seed=8), "LowerTorso")
    hc = J['head']
    A(hood(hc + V(0, 0.05 * u, 0.02 * u), 1.3 * u, "void", depth=1.15, peak=0.6), "Head")
    A(sphere(0.33 * u, loc=hc + V(0, 0.05 * u, 0), color="void", segs=16, rings=10), "Head")
    # the thin white edge: hood opening, robe hem, sleeve cuffs, cloak border and fingertips
    ring = [hc + V(math.sin(a) * 0.4 * u, -0.42 * u, math.cos(a) * 0.48 * u - 0.02 * u) for a in
            [math.radians(-120 + 240 * k / 16) for k in range(17)]]
    A(_void_edge(ring, 0.03 * u), "Head")
    hem = []
    for k in range(49):
        a = 2 * math.pi * k / 48
        hem.append(V(math.cos(a) * 1.33 * u, math.sin(a) * 1.33 * u * 0.85, hem_z + 0.12 * u))
    A(_void_edge(hem, 0.035 * u), "LowerTorso")
    A(cape(J['upchest'] + V(0, 0.5 * u, 0.3 * u), 2.4 * u, 5.0 * u, "void", sway=0.5, seed=2, jag=0.3 * u, nx=12, ny=16),
      "UpperTorso")
    for x in (-1.2, 1.2):
        A(_void_edge([J['upchest'] + V(x * u * 0.5, 0.55 * u, 0.3 * u), J['upchest'] + V(x * u * 0.75, 1.2 * u, -2.0 * u),
                      J['upchest'] + V(x * u * 0.95, 2.0 * u, -4.6 * u)], 0.025 * u), "UpperTorso")
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        sx = 1 if s_ == 'L' else -1
        el, wr = J['el' + s_], J['wr' + s_]
        A(robe(lerp(J['sh' + s_], el, 0.2).z, wr.z - 0.1 * u, 0.25 * u, 0.42 * u, "void",
               center=(lerp(el, wr, 0.4).x, lerp(el, wr, 0.4).y, 0), folds=5, fold_amp=0.06, segs=20, rings=4, depth=0.9,
               hem_jag=0.15 * u, seed=sx + 3), nm + "LowerArm")
        cuff = [wr + V(math.cos(a) * 0.42 * u, math.sin(a) * 0.38 * u, 0.0) for a in [2 * math.pi * k / 16 for k in range(17)]]
        A(_void_edge(cuff, 0.025 * u), nm + "LowerArm")
        hp = hand(wr, J['armdir' + s_], V(sx, 0, 0.3), 1.25 * u, "void", side=sx, curl=25, finger_len=1.7, fat=0.8)
        A(hp, nm + "Hand")
        for k in range(4):
            u_ = (k - 1.5) / 1.5
            tip = wr + J['armdir' + s_] * (0.62 * u) + V(sx * 0.0, -u_ * 0.18 * u, 0)
            A(sphere(0.03 * u, loc=tip, color="glow_void_edge", segs=8, rings=5), nm + "Hand")
    # the Locket with No Photo hanging on its chest: an open, empty frame
    lp = J['chest'] + V(0, -0.5 * u, -0.25 * u)
    A(tube([J['neck'] + V(-0.25 * u, -0.25 * u, 0), lp + V(0, 0, 0.18 * u), J['neck'] + V(0.25 * u, -0.25 * u, 0)], 0.012 * u,
           color="mb_old_brass", segs=5, smooth=3), "UpperTorso")
    A(orient(torus(0.15 * u, 0.025 * u, seg=20, seg2=5, color="mb_old_brass"), (0, -1, 0), lp), "UpperTorso")
    A(orient(cyl(0.13 * u, 0.01 * u, segs=18, color="void"), (0, -1, 0), lp + V(0, 0.01 * u, 0)), "UpperTorso")
    A(orient(torus(0.15 * u, 0.02 * u, seg=20, seg2=5, color="mb_old_brass", arc=180), (1, 0, 0),
             lp + V(0.15 * u, -0.1 * u, 0)), "UpperTorso")
    specs = [(n, h, t, p) for (n, h, t, p) in r15_specs(J) if "Leg" not in n and "Foot" not in n]
    rig = A.rig(specs)
    K.export_asset(A.parts, "The_Nameless", ED, origin="bottom", rig=rig,
                   roblox="Depth Lord (30 studs). R15 upper-body rig, robe hovers. Pure black (void) with a thin white edge (_Glow, glow_void_edge). Empty locket on its chest.")


# =================================================================================================
# WORLD BOSSES
# =================================================================================================
def _mech_hull(A, J, u, col="mb_engine_plate", col2="mb_engine_dark", chest_w=1.0):
    ch = J['chest']
    tor = box((1.7 * u * chest_w, 1.15 * u, 1.35 * u), color=col, bevel=0.1 * u, taper=(1.12, 1.0))
    A(move(tor, loc=ch + V(0, 0.05 * u, 0.1 * u)), "UpperTorso")
    A(box((1.2 * u, 0.9 * u, 0.7 * u), loc=J['waist'] + V(0, 0.05 * u, -0.1 * u), color=col2, bevel=0.06 * u), "LowerTorso")
    A(box((1.4 * u, 1.0 * u, 0.6 * u), loc=J['pelvis'] + V(0, 0.05 * u, -0.1 * u), color=col, bevel=0.08 * u, taper=(0.9, 0.95)),
      "LowerTorso")
    for k in range(4):
        A(box((1.75 * u * chest_w, 0.04 * u, 0.06 * u), loc=ch + V(0, -0.53 * u, -0.45 * u + 0.25 * k * u), color=col2), "UpperTorso")
    # cockpit: an empty pilot's seat behind a cracked canopy (the bonded soldier is long gone)
    cp = ch + V(0, -0.55 * u, 0.25 * u)
    A(orient(cyl(0.42 * u, 0.12 * u, segs=24, color=col2), (0, -1, 0), cp), "UpperTorso")
    can = sphere(0.36 * u, segs=20, rings=10, color="glass_dark", scale=(1.0, 0.5, 1.0))
    A(move(can, loc=cp + V(0, -0.06 * u, 0)), "UpperTorso")
    A(box((0.3 * u, 0.25 * u, 0.06 * u), loc=cp + V(0, 0.05 * u, -0.2 * u), color="leather_dark"), "UpperTorso")
    A(box((0.3 * u, 0.06 * u, 0.32 * u), loc=cp + V(0, 0.18 * u, -0.02 * u), color="leather_dark"), "UpperTorso")
    for sx in (-1, 1):
        A(orient(cyl(0.12 * u, 0.9 * u, segs=12, color="rust_dark"), (0, 0.3, 1), ch + V(sx * 0.55 * u, 0.6 * u, 0.7 * u)),
          "UpperTorso")
        A(box((0.5 * u, 0.12 * u, 0.4 * u), loc=ch + V(sx * 0.55 * u, -0.6 * u, -0.25 * u), color=col2, bevel=0.03 * u),
          "UpperTorso")
        for k in range(4):
            A(box((0.45 * u, 0.04 * u, 0.04 * u), loc=ch + V(sx * 0.55 * u, -0.67 * u, -0.38 * u + 0.08 * k * u), color="steel_dark"),
              "UpperTorso")
    A(gear(0.35 * u, 0.08 * u, 14, loc=ch + V(0.9 * u * chest_w, 0.0, 0.3 * u), d=(1, 0, 0)), "UpperTorso")
    A(gear(0.25 * u, 0.08 * u, 10, loc=ch + V(-0.9 * u * chest_w, 0.2 * u, 0.0), d=(-1, 0, 0)), "UpperTorso")


def _mech_limbs(A, J, u, col="mb_engine_plate", col2="mb_engine_dark", arm_r=0.28, leg_r=0.36, feet=True, hands=True):
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        sx = 1 if s_ == 'L' else -1
        mseg(A, J['sh' + s_], J['el' + s_], arm_r * u, nm + "UpperArm", col, col2)
        mseg(A, J['el' + s_], J['wr' + s_], arm_r * 0.9 * u, nm + "LowerArm", col, col2)
        mseg(A, J['hip' + s_], J['kn' + s_], leg_r * u, nm + "UpperLeg", col, col2)
        mseg(A, J['kn' + s_], J['an' + s_], leg_r * 0.9 * u, nm + "LowerLeg", col, col2)
        pd = sphere(0.5, segs=18, rings=9, color=col, scale=(1.1 * u, 1.0 * u, 0.62 * u))
        A(move(pd, rot=(0, sx * -22, 0), loc=J['sh' + s_] + V(sx * 0.12 * u, 0, 0.28 * u)), nm + "UpperArm")
        A(sphere(0.3 * u, loc=J['kn' + s_] + V(0, -0.25 * u, 0), color=col2, segs=14, rings=8), nm + "LowerLeg")
        if feet:
            ft = box((0.75 * u, 1.3 * u, 0.4 * u), color=col, bevel=0.06 * u, taper=(0.9, 0.85))
            A(move(ft, loc=J['an' + s_] + V(0, -0.3 * u, -0.12 * u)), nm + "Foot")
            for k in range(3):
                A(box((0.2 * u, 0.35 * u, 0.25 * u), loc=J['an' + s_] + V(sx * 0 + (k - 1) * 0.25 * u, -1.0 * u, -0.18 * u),
                      color=col2, bevel=0.03 * u), nm + "Foot")
        if hands:
            A(hand(J['wr' + s_], J['armdir' + s_], V(sx, 0, 0.3), 1.2 * u, col2, side=sx, curl=50, fat=1.25), nm + "Hand")


def myth_engine_atlas():
    A = Asm()
    H = 46.0
    J = human_joints(H, sw=1.25, stoop=0.45, knee_bend=14)
    u = J['u']
    # arms raised to carry the globe on its back and shoulders
    gc = J['upchest'] + V(0, 1.6 * u, 2.2 * u)
    for s_, sx in (('L', 1), ('R', -1)):
        sh = J['sh' + s_]
        el = sh + V(sx * 0.75 * u, 0.15 * u, 0.6 * u)
        wr = el + V(sx * -0.05 * u, 0.55 * u, 0.85 * u)
        J['el' + s_], J['wr' + s_] = el, wr
        J['armdir' + s_] = nrm(wr - el)
        J['tip' + s_] = wr + J['armdir' + s_] * 0.6 * u
    _mech_hull(A, J, u, chest_w=1.15)
    _mech_limbs(A, J, u, arm_r=0.32, leg_r=0.42)
    # head: low, heavy helm with an amber visor slit under the weight
    hc = J['head'] + V(0, -0.1 * u, -0.25 * u)
    A(box((0.7 * u, 0.75 * u, 0.6 * u), loc=hc, color="mb_engine_plate", bevel=0.08 * u, taper=(0.85, 0.9)), "Head")
    A(box((0.55 * u, 0.06 * u, 0.08 * u), loc=hc + V(0, -0.39 * u, 0.05 * u), color="glow_amber"), "Head")
    A(box((0.12 * u, 0.85 * u, 0.2 * u), loc=hc + V(0, 0.0, 0.38 * u), color="mb_engine_dark", bevel=0.03 * u), "Head")
    # the globe: an armillary of iron meridians with broken continental plates, a lamp of belief inside
    R = 2.1 * u
    A(sphere(0.35 * u, loc=gc, color="glow_amber", segs=16, rings=10), "Globe")
    for k in range(4):
        A(move(torus(R, 0.07 * u, seg=48, seg2=6, color="mb_engine_dark"), rot=(90, 0, 45 * k), loc=gc), "Globe")
    for z in (-0.5, 0.0, 0.5):
        rr = R * math.cos(math.asin(z))
        A(torus(rr, 0.06 * u, seg=44, seg2=6, color="mb_old_brass", loc=gc + V(0, 0, z * R)), "Globe")
    rnd = random.Random(2)
    for k in range(16):
        th, ph = rnd.uniform(0, 6.28), rnd.uniform(-1.2, 1.2)
        d = V(math.cos(ph) * math.cos(th), math.cos(ph) * math.sin(th), math.sin(ph))
        pl = plate((rnd.uniform(0.5, 1.0) * u, rnd.uniform(0.4, 0.8) * u, 0.07 * u), (0, 0, 0),
                   color=rnd.choice(("mb_engine_plate2", "verdigris", "rust")), curve=25, axis="X")
        A(orient(pl, d, gc + d * R * 0.98), "Globe")
    A(tube([gc + V(0, 0, -R), gc + V(0, 0, -R - 0.4 * u)], 0.15 * u, color="mb_engine_dark", segs=10), "Globe")
    # back: boiler stacks and a belief-engine drum with Myth Engine pistons
    for sx in (-1, 1):
        A(piston(J['chest'] + V(sx * 0.6 * u, 0.6 * u, 0.0), gc + V(sx * 0.8 * u, 0, -R * 0.8), 0.12 * u), "UpperTorso")
    A(orient(cyl(0.45 * u, 1.2 * u, segs=20, color="mb_engine_dark"), (1, 0, 0), J['chest'] + V(0, 0.75 * u, -0.3 * u)), "UpperTorso")
    A(cable([J['chest'] + V(0.4 * u, 0.6 * u, -0.6 * u), J['waist'] + V(0.5 * u, 0.6 * u, -0.5 * u), J['pelvis'] + V(0.6 * u, 0.4 * u, 0)],
            0.08 * u), "UpperTorso")
    specs = r15_specs(J, extra=[("Globe", gc - V(0, 0, R), gc + V(0, 0, R), "UpperTorso")])
    rig = A.rig(specs)
    K.export_asset(A.parts, "Myth_Engine_Atlas", WB, origin="bottom", rig=rig,
                   roblox="World boss, dormant war automaton (~66 studs with globe). R15 rig + Globe bone; all parts rigid. Empty pilot cockpit in chest. Glow = amber visor + globe lamp.")


def myth_engine_colossus_of_babel():
    A = Asm()
    rnd = random.Random(6)
    J = {'pelvis': V(0, 0, 15.0), 'waist': V(0, 0, 19.0), 'neck': V(0, 0, 54.0), 'headtop': V(0, 0, 70.0)}
    for s_, sx in (('L', 1), ('R', -1)):
        J['sh' + s_] = V(sx * 10.5, 0, 42.0)
        J['hip' + s_] = V(sx * 5.0, 0, 14.0)
        J['kn' + s_] = V(sx * 5.5, -1.0, 8.0)
        J['an' + s_] = V(sx * 5.5, 0.0, 2.5)
        J['toe' + s_] = V(sx * 5.5, -4.0, 0.5)
    J['elL'], J['wrL'], J['tipL'] = V(13.5, -1.0, 32.0), V(14.0, -5.0, 24.0), V(14.0, -7.0, 20.0)
    J['elR'], J['wrR'], J['tipR'] = V(-13.5, -3.0, 34.0), V(-13.5, -11.0, 31.0), V(-13.5, -28.0, 29.0)
    # tiered tower torso: the Tower of Babel as a war machine
    tiers = [(15.0, 22.0, 15.5, 6.0), (21.0, 19.5, 14.0, 6.0), (27.0, 17.0, 12.5, 6.5), (33.5, 14.5, 11.0, 6.5),
             (40.0, 12.5, 9.5, 6.5), (46.5, 10.0, 8.0, 6.0), (52.5, 7.5, 6.5, 5.5)]
    for i, (z, w, d, h) in enumerate(tiers):
        bn = "LowerTorso" if i < 2 else ("UpperTorso" if i < 6 else "Head")
        A(box((w, d, h), loc=(0, 0, z + h / 2), color=("mb_sandstone_dk", "mb_engine_plate", "mb_engine_plate2")[i % 3],
              bevel=0.3, taper=(0.93, 0.93)), bn)
        A(box((w + 0.8, d + 0.8, 0.5), loc=(0, 0, z + h - 0.1), color="mb_engine_dark", bevel=0.1), bn)
        n = max(3, int(w / 2.6))
        for k in range(n):                                          # arched windows, a few still lit
            x = -w / 2 + (k + 0.5) * w / n
            lit = rnd.random() < 0.25
            A(box((w / n * 0.45, 0.3, h * 0.45), loc=(x, -d / 2 - 0.05, z + h * 0.45),
                  color="glow_amber" if lit else "void"), bn)
            A(box((w / n * 0.6, 0.4, 0.25), loc=(x, -d / 2 - 0.1, z + h * 0.72), color="mb_sandstone", bevel=0.05), bn)
        for sx in (-1, 1):
            A(cyl(0.45, h, loc=(sx * (w / 2 - 0.3), -d / 2 - 0.2, z + h / 2), color="mb_sandstone", segs=10), bn)
    # scaffolding and banners clinging to the tiers
    for k in range(6):
        x = rnd.uniform(-8, 8)
        z0 = rnd.uniform(20, 45)
        A(tube([V(x, -9.0, z0), V(x, -9.0, z0 + 8)], 0.15, color="rust", segs=6), "UpperTorso")
        A(tube([V(x - 2, -9.0, z0 + 4), V(x + 2, -9.0, z0 + 4)], 0.12, color="rust", segs=6), "UpperTorso")
    for x in (-5.0, 5.0):
        A(cape(V(x, -7.8, 38.5), 3.0, 11.0, "cloth_red", sway=-0.2, seed=int(x) + 9, jag=0.8, rot=(0, 0, 180), nx=5, ny=12),
          "UpperTorso")
    # head: the crowning tier, one great amber eye and an antenna spire
    A(orient(cyl(1.6, 0.6, segs=24, color="mb_old_brass"), (0, -1, 0), V(0, -3.3, 55.5)), "Head")
    A(sphere(1.2, loc=(0, -3.5, 55.5), color="glow_amber", segs=16, rings=10), "Head")
    A(lathe([(1.8, 58.0), (1.2, 61.0), (0.5, 66.0), (0.15, 70.0), (0.0, 71.0)], color="mb_engine_dark", segs=12), "Head")
    for z in (60.0, 63.5):
        A(torus(1.3 - (z - 60) * 0.18, 0.15, seg=20, seg2=5, color="mb_old_brass", loc=(0, 0, z)), "Head")
    # legs: massive pillars with buttress feet
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        mseg(A, J['hip' + s_], J['kn' + s_], 3.0, nm + "UpperLeg", "mb_engine_plate", "mb_engine_dark")
        mseg(A, J['kn' + s_], J['an' + s_], 2.8, nm + "LowerLeg", "mb_sandstone_dk", "mb_engine_dark")
        A(box((6.5, 9.0, 2.6), loc=J['an' + s_] + V(0, -1.5, -1.2), color="mb_engine_plate", bevel=0.3, taper=(0.85, 0.85)),
          nm + "Foot")
        mseg(A, J['sh' + s_], J['el' + s_], 2.2, nm + "UpperArm", "mb_engine_plate2", "mb_engine_dark")
        pd = sphere(0.5, segs=18, rings=9, color="mb_engine_plate", scale=(7.0, 6.5, 4.0))
        A(move(pd, loc=J['sh' + s_] + V(0, 0, 2.0)), nm + "UpperArm")
    # left arm: crane boom with hook; right arm: the Myth Rifle (long barrel, cooling rings, scope)
    mseg(A, J['elL'], J['wrL'], 1.8, "LeftLowerArm", "mb_engine_plate", "mb_engine_dark")
    A(tube([J['wrL'], J['wrL'] + V(0, -1.0, -3.0)], 0.2, color="steel_dark", segs=8), "LeftHand")
    hk = J['wrL'] + V(0, -1.0, -3.0)
    A(torus(1.0, 0.35, seg=20, seg2=8, color="rust", arc=250, loc=hk + V(0, 0, -1.0), rot=(90, 0, 0)), "LeftHand")
    mseg(A, J['elR'], J['wrR'], 2.0, "RightLowerArm", "mb_engine_plate", "mb_engine_dark")
    rd = nrm(J['tipR'] - J['wrR'])
    A(orient(cyl(1.6, 6.0, segs=20, color="mb_engine_dark"), rd, J['wrR'] + rd * 2.0), "RightHand")
    A(orient(cyl(0.75, 16.0, segs=16, color="gunmetal"), rd, J['wrR'] + rd * 11.0), "RightHand")
    for k in range(6):
        A(orient(torus(0.95, 0.25, seg=16, seg2=6, color="mb_old_brass"), rd, J['wrR'] + rd * (6.0 + 1.6 * k)), "RightHand")
    A(orient(cyl(1.0, 1.2, segs=16, color="steel_dark"), rd, J['wrR'] + rd * 19.0), "RightHand")
    A(orient(cyl(0.5, 4.0, segs=12, color="mb_engine_dark"), rd, J['wrR'] + rd * 5.0 + V(0, 0, 2.0)), "RightHand")
    A(orient(cyl(0.4, 0.2, segs=12, color="glow_amber"), rd, J['wrR'] + rd * 7.1 + V(0, 0, 2.0)), "RightHand")
    A(sphere(0.6, loc=J['wrR'] + rd * 19.5, color="glow_amber", segs=12, rings=8), "RightHand")
    specs = [("LowerTorso", J['pelvis'], J['waist'], None), ("UpperTorso", J['waist'], J['neck'], "LowerTorso"),
             ("Head", J['neck'], J['headtop'], "UpperTorso")]
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        specs += [(nm + "UpperArm", J['sh' + s_], J['el' + s_], "UpperTorso"),
                  (nm + "LowerArm", J['el' + s_], J['wr' + s_], nm + "UpperArm"),
                  (nm + "Hand", J['wr' + s_], J['tip' + s_], nm + "LowerArm"),
                  (nm + "UpperLeg", J['hip' + s_], J['kn' + s_], "LowerTorso"),
                  (nm + "LowerLeg", J['kn' + s_], J['an' + s_], nm + "UpperLeg"),
                  (nm + "Foot", J['an' + s_], J['toe' + s_], nm + "LowerLeg")]
    rig = A.rig(specs)
    K.export_asset(A.parts, "Myth_Engine_Colossus_of_Babel", WB, origin="bottom", rig=rig,
                   roblox="World boss (~71 studs). Tiered tower automaton; R15 rig, rigid parts. RightHand = Myth Rifle, LeftHand = crane hook. Glow = eye, lit windows, rifle.")


def myth_engine_iron_shepherd():
    A = Asm()
    H = 50.0
    J = human_joints(H, sw=1.0, arm_out=18, elbow_bend=35, stoop=0.25, leg_len=1.05)
    u = J['u']
    _mech_hull(A, J, u, col="mb_engine_dark", col2="iron", chest_w=0.85)
    _mech_limbs(A, J, u, col="mb_engine_dark", col2="iron", arm_r=0.22, leg_r=0.3)
    # iron cowl with one lantern eye
    hc = J['head']
    A(hood(hc + V(0, 0.05 * u, 0.0), 1.25 * u, "mb_deep_iron", depth=1.2, peak=0.4), "Head")
    A(sphere(0.33 * u, loc=hc, color="mb_engine_dark", segs=16, rings=10), "Head")
    A(orient(cyl(0.12 * u, 0.1 * u, segs=16, color="mb_old_brass"), (0, -1, 0), hc + V(0, -0.32 * u, 0.0)), "Head")
    A(sphere(0.09 * u, loc=hc + V(0, -0.38 * u, 0.0), color="glow_amber", segs=12, rings=8), "Head")
    # a cloak of hanging iron plates (rows of overlapping scales), a herd-bell at the chest
    A(robe(J['neck'].z, J['kn' + 'L'].z, 0.4 * u, 1.3 * u, "mb_deep_iron", folds=10, fold_amp=0.05, segs=40, rings=10,
           depth=0.82, hem_jag=0.15 * u, seed=4, open_front=0.6), "UpperTorso")
    rnd = random.Random(3)
    for row in range(5):
        z = J['neck'].z - 0.4 * u - row * 0.75 * u
        r = 0.55 * u + row * 0.17 * u
        for k in range(12):
            a = math.radians(30 + 300 * k / 11) + (0.12 if row % 2 else 0)
            p = V(math.sin(a) * r, math.cos(a) * r * 0.82 + 0.1 * u, z)
            if p.y < -0.2 * u and abs(p.x) < 0.5 * u:
                continue
            pl = box((0.32 * u, 0.04 * u, 0.42 * u), color=rnd.choice(("mb_deep_iron", "rust_dark", "iron")), bevel=0.01 * u)
            A(move(pl, rot=(12, 0, -math.degrees(a)), loc=p), "UpperTorso")
    bl = J['chest'] + V(0, -0.75 * u, -0.25 * u)
    A(lathe([(0.0, 0.0), (0.3, 0.02), (0.32, 0.1), (0.24, 0.3), (0.2, 0.55), (0.08, 0.62), (0.0, 0.62)], loc=bl,
            color="bronze", segs=20, scale=(u, u, u)), "UpperTorso")
    A(sphere(0.07 * u, loc=bl + V(0, 0, -0.05 * u), color="bronze", segs=10, rings=6), "UpperTorso")
    A(tube([J['neck'] + V(-0.3 * u, -0.3 * u, 0), bl + V(0, 0, 0.62 * u), J['neck'] + V(0.3 * u, -0.3 * u, 0)], 0.04 * u,
           color="iron", segs=6, smooth=3), "UpperTorso")
    # the crook: a tall iron staff curling into a hook, a lantern hanging from it
    grip = J['wrR'] + J['armdirR'] * 0.25 * u
    sd = nrm(V(-0.1, -0.15, 1.0))
    A(tube([grip - sd * 4.3 * u, grip + sd * 5.5 * u], 0.07 * u, color="mb_deep_iron", segs=10), "RightHand")
    top = grip + sd * 5.5 * u
    cr = [top + V(0, -math.sin(a) * 0.55 * u, (1 - math.cos(a)) * 0.0 + math.sin(a * 0.5) * 0.6 * u) for a in
          [math.pi * k / 10 for k in range(11)]]
    cr = [top + V(0, -0.55 * u * (1 - math.cos(a)), 0.55 * u * math.sin(a)) for a in [math.pi * 1.15 * k / 10 for k in range(11)]]
    A(tube(cr, 0.07 * u, color="mb_deep_iron", segs=10, smooth=2), "RightHand")
    lp = cr[-1] + V(0, 0, -0.65 * u)
    A(tube([cr[-1], lp + V(0, 0, 0.35 * u)], 0.02 * u, color="iron", segs=5), "RightHand")
    A(lathe([(0.0, -0.3), (0.18, -0.28), (0.22, 0.0), (0.18, 0.22), (0.06, 0.32)], loc=lp, color="mb_deep_iron", segs=8,
            scale=(u, u, u)), "RightHand")
    A(sphere(0.15 * u, loc=lp, color="glow_amber", segs=12, rings=8), "RightHand")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Myth_Engine_Iron_Shepherd", WB, origin="bottom", rig=rig,
                   roblox="World boss (~55 studs with crook). R15 rig, rigid mech parts; iron-plate cloak, herd bell, crook with lantern. Glow = eye + lantern.")


def starfall_behemoth():
    A = Asm()
    k = 8.5
    def S(x, y, z):
        return (x * k, y * k, z * k)
    def R(a, b):
        return (a * k, b * k)
    P = {
        'spine': [(S(0, 1.55, 2.6), R(0.6, 0.6)), (S(0, 0.8, 2.7), R(0.85, 0.85)), (S(0, -0.2, 2.85), R(0.95, 1.0)),
                  (S(0, -1.15, 2.85), R(0.9, 1.05))],
        'neck_at': 3,
        'neck': [(S(0, -1.75, 2.75), R(0.62, 0.65)), (S(0, -2.25, 2.4), R(0.5, 0.48))],
        'head': [(S(0, -2.65, 2.25), R(0.48, 0.42)), (S(0, -3.05, 2.0), R(0.32, 0.3))],
        'tail': [(S(0, 2.1, 2.4), 0.3 * k), (S(0, 2.7, 1.8), 0.22 * k), (S(0, 3.1, 1.0), 0.12 * k)],
        'fl_at': 3,
        'fl': [(S(0.6, -1.0, 3.0), R(0.5, 0.55)), (S(0.78, -1.3, 2.1), R(0.5, 0.5)), (S(0.78, -1.15, 1.3), R(0.4, 0.4)),
               (S(0.76, -1.25, 0.6), R(0.38, 0.38)), (S(0.76, -1.3, 0.15), R(0.42, 0.25))],
        'hl_at': 1,
        'hl': [(S(0.6, 0.85, 2.6), R(0.6, 0.65)), (S(0.78, 0.7, 1.9), R(0.52, 0.55)), (S(0.78, 0.55, 1.3), R(0.42, 0.42)),
               (S(0.76, 0.75, 0.6), R(0.38, 0.38)), (S(0.76, 0.75, 0.15), R(0.42, 0.25))],
    }
    body = A(quad_body(P, "mb_meteor", lumpy=0.3, seed=5))
    body = limit(body, 7000)
    A(quad_tail(P))
    rnd = random.Random(9)
    # meteor-rock armour plates and star-crystal spires bursting from the back
    for co, nm in surf_pts(body, 40, lambda co, n: n.z > 0.0, seed=2, min_dist=2.2):
        A(orient(chunk(rnd.uniform(1.0, 2.0), color=rnd.choice(("mb_meteor", "mb_slag", "mb_star_rock")), seed=rnd.randint(0, 99),
                       cuts=6, scale=(1.3, 1.2, 0.45)), nm, co))
    for co, nm in surf_pts(body, 18, lambda co, n: n.z > 0.6 and -12 < co.y < 14, seed=4, min_dist=3.0):
        for j in range(3):
            d = nrm(nm + V(rnd.uniform(-0.4, 0.4), rnd.uniform(0.0, 0.6), 0.5))
            A(shard(co + V(rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 0), d, rnd.uniform(3.0, 7.0), rnd.uniform(0.4, 0.8),
                    rnd.choice(("mb_star_crystal", "mb_star_crystal", "obsidian")), segs=6, roll=rnd.uniform(0, 60)))
    # head: tusks and swept horns, white-gold eyes and a molten maw
    hp = V(S(0, -2.65, 2.25))
    for sx in (-1, 1):
        A(spike(hp + V(sx * 2.6, -1.0, 1.8), (sx * 0.6, 0.9, 0.5), 7.5, 0.9, "bone_dark", segs=10, curve=0.25), "Head")
        A(spike(hp + V(sx * 1.6, -4.5, -1.6), (sx * 0.4, -0.8, 0.5), 4.5, 0.55, "bone", segs=8, curve=0.35), "Head")
        A(eye(hp + V(sx * 2.4, -2.6, 0.9), 0.55, "glow_whitegold", lid=True, lid_color="mb_slag", d=(sx * 0.6, -1, 0)), "Head")
    A(sphere(1.4, loc=hp + V(0, -5.6, -1.7), color="glow_whitegold", segs=12, rings=8), "Head")
    A(surface_lines(body, 16, 30, "glow_whitegold", 0.28, seed=3, lift=0.15, stride=2))
    for key, tag in (('fl', 'F'), ('hl', 'B')):
        pp = V(P[key][-1][0])
        for sx, sd in ((1, 'L'), (-1, 'R')):
            paw(A, (sx * pp.x, pp.y - 0.4, 0.4), 3.6, "mb_slag", "obsidian", bone=f"Leg{tag}{sd}_Foot", toes=3, claw_len=0.35)
    rig = A.rig(quad_specs(P, tail_bones=2))
    K.export_asset(A.parts, "Starfall_Behemoth", WB, origin="bottom", rig=rig,
                   roblox="World boss during meteor showers (~55 studs long). Rigged quadruped. Glow = white-gold molten cracks, eyes, maw.")


def cantor():
    A = Asm()
    J = human_joints(15.0, sw=0.95, arm_out=40, elbow_bend=25, stoop=0.0, arm_len=1.05)
    u = J['u']
    A(human_body(J, "mb_choir_robe", build=0.85, belly=0.85, chest=0.95, arm_th=0.9, legs=False, lumpy=0.01, seed=2))
    A(robe(J['waist'].z + 0.2 * u, 0.1, 0.55 * u, 1.45 * u, "mb_choir_robe", folds=12, fold_amp=0.08, segs=44, rings=10,
           depth=0.85, hem_jag=0.25 * u, seed=5), "LowerTorso")
    A(robe(J['neck'].z, J['chest'].z - 0.4 * u, 0.36 * u, 1.05 * u, "mb_rustcloth_dk", folds=9, fold_amp=0.05, segs=36,
           rings=6, depth=0.8, hem_jag=0.2 * u, seed=7), "UpperTorso")
    hc = J['head']
    A(hood(hc + V(0, 0.06 * u, 0.04 * u), 1.18 * u, "mb_choir_robe", depth=1.12, peak=0.3), "Head")
    # the singing mask: rust-iron face with an open round mouth, mid-note
    mk = head_mesh(hc + V(0, -0.02 * u, 0), 0.9 * u, "rust", sockets=1.4, nose=0.4, brow=0.8, ears=False, segs=22, rings=16)
    A(mk, "Head")
    A(orient(cyl(0.11 * u, 0.1 * u, segs=16, color="void"), (0, -1, -0.15), hc + V(0, -0.4 * u, -0.22 * u)), "Head")
    A(orient(torus(0.12 * u, 0.02 * u, seg=16, seg2=5, color="glow_ember"), (0, -1, -0.15), hc + V(0, -0.44 * u, -0.22 * u)),
      "Head")
    for sx in (-1, 1):
        A(orient(cyl(0.05 * u, 0.05 * u, segs=10, color="void"), (0, -1, 0), hc + V(sx * 0.15 * u, -0.38 * u, 0.08 * u)), "Head")
    # halo of rusted organ pipes and bells rising behind the head (the choir loft it carries)
    rnd = random.Random(4)
    cen = J['upchest'] + V(0, 0.75 * u, 0.4 * u)
    for k in range(15):
        a = math.radians(-80 + 160 * k / 14)
        h = (3.2 + 2.0 * math.cos(a * 1.1)) * u * 0.55
        r = (0.14 + 0.05 * math.cos(a)) * u
        base = cen + V(math.sin(a) * 1.15 * u, 0.25 * u, math.cos(a) * 0.3 * u)
        d = nrm(V(math.sin(a) * 0.65, 0.15, 1.0))
        col = rnd.choice(("rust", "rust_dark", "rust_light", "mb_old_brass"))
        A(orient(cyl(r, h, segs=10, color=col), d, base + d * h / 2), "UpperTorso")
        A(orient(cone(r * 1.25, 0.25 * u, segs=10, color=col), d, base + d * (h + 0.1 * u)), "UpperTorso")
        A(orient(box((r * 1.2, r * 0.6, 0.1 * u), color="void"), d, base + d * h * 0.25 + V(0, -r, 0)), "UpperTorso")
    A(orient(torus(1.2 * u, 0.06 * u, seg=40, seg2=6, color="rust_dark", arc=180), (0, -1, 0.1), cen + V(0, 0.2 * u, -0.05 * u),
             roll=0), "UpperTorso")
    for k in range(5):
        a = math.radians(-60 + 30 * k)
        p = cen + V(math.sin(a) * 1.3 * u, 0.0, math.cos(a) * 0.35 * u - 0.6 * u)
        A(tube([p + V(0, 0, 0.3 * u), p], 0.015 * u, color="iron", segs=5), "UpperTorso")
        A(lathe([(0.0, -0.18), (0.13, -0.17), (0.12, -0.08), (0.08, 0.05), (0.03, 0.1), (0.0, 0.1)], loc=p, color="rust",
                segs=12, scale=(u, u, u)), "UpperTorso")
    # a dimmed star in a rust cage, held aloft in the left hand: when the Choir sings, stars go dark
    sp = J['wrL'] + J['armdirL'] * 0.5 * u + V(0, -0.2 * u, 0.55 * u)
    A(sphere(0.3 * u, loc=sp, color="void", segs=16, rings=10), "LeftHand")
    A(orient(torus(0.31 * u, 0.012 * u, seg=24, seg2=4, color="glow_void_edge"), (0, -1, 0), sp), "LeftHand")
    for k in range(6):
        A(move(torus(0.38 * u, 0.025 * u, seg=20, seg2=4, color="rust_dark"), rot=(90, 0, 30 * k), loc=sp), "LeftHand")
    A(tube([J['wrL'] + J['armdirL'] * 0.15 * u, sp - V(0, 0, 0.38 * u)], 0.03 * u, color="rust_dark", segs=6), "LeftHand")
    # iron collar with a chain stole; chains trailing at the hem
    A(band(J['neck'].z - 0.05 * u, 0.36 * u, 0.34 * u, 0.25 * u, "iron", thick=0.05 * u), "UpperTorso")
    for sx in (-1, 1):
        pts = [V(p) for p in K.smooth_path([J['neck'] + V(sx * 0.3 * u, -0.25 * u, 0), J['chest'] + V(sx * 0.3 * u, -0.55 * u, 0),
                                            J['waist'] + V(sx * 0.3 * u, -0.6 * u, -0.6 * u)], 5)]
        for i, p in enumerate(pts):
            A(orient(torus(0.06 * u, 0.018 * u, seg=10, seg2=4, color="rust"), (1, 0, 0) if i % 2 else (0, 1, 0), p), "UpperTorso")
    human_hands(A, J, "mb_husk_skin", size=1.05, curl=45, fat=0.95)
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        A(robe(lerp(J['sh' + s_], J['el' + s_], 0.3).z, J['wr' + s_].z - 0.05 * u, 0.24 * u, 0.4 * u, "mb_choir_robe",
               center=(lerp(J['el' + s_], J['wr' + s_], 0.4).x, lerp(J['el' + s_], J['wr' + s_], 0.4).y, 0), folds=5,
               fold_amp=0.05, segs=18, rings=4, depth=0.9, hem_jag=0.1 * u, seed=3), nm + "LowerArm")
    specs = [(n, h, t, p) for (n, h, t, p) in r15_specs(J) if "Leg" not in n and "Foot" not in n]
    rig = A.rig(specs)
    K.export_asset(A.parts, "The_Cantor", WB, origin="bottom", rig=rig,
                   roblox="World boss on Choir Nights (15-stud figure, ~22 studs with the organ-pipe halo). R15 upper-body rig, robe hovers. Glow = ember mouth ring + white edge of the dimmed star.")


# =================================================================================================
# FACTIONS
# =================================================================================================
def rust_choir_singer():
    A = Asm()
    J = human_joints(5.7, sw=0.95, arm_out=24, elbow_bend=30)
    u = J['u']
    A(human_body(J, "mb_choir_robe", build=0.92, lumpy=0.01, seed=3))
    A(robe(J['waist'].z, 0.12, 0.55, 1.0, "mb_choir_robe", folds=10, fold_amp=0.07, segs=36, rings=8, depth=0.85,
           hem_jag=0.15, seed=3), "LowerTorso")
    A(robe(J['neck'].z, J['chest'].z - 0.2, 0.34, 0.9, "mb_rustcloth", folds=8, fold_amp=0.05, segs=32, rings=5, depth=0.8,
           hem_jag=0.15, seed=4), "UpperTorso")
    hc = J['head']
    A(head_mesh(hc, 0.95, "mb_husk_skin", ears=False), "Head")
    A(hood(hc + V(0, 0.06, 0.04), 1.15, "mb_choir_robe", depth=1.1, peak=0.3), "Head")
    mask = sphere(0.5, segs=20, rings=14, color="rust", scale=(0.74, 0.45, 0.9))
    A(move(mask, loc=hc + V(0, -0.22, -0.02)), "Head")
    A(orient(cyl(0.1, 0.08, segs=16, color="void"), (0, -1, -0.1), hc + V(0, -0.43, -0.2)), "Head")
    A(orient(torus(0.11, 0.025, seg=16, seg2=5, color="rust_dark"), (0, -1, -0.1), hc + V(0, -0.45, -0.2)), "Head")
    for sx in (-1, 1):
        A(orient(cyl(0.05, 0.05, segs=10, color="void"), (0, -1, 0), hc + V(sx * 0.15, -0.42, 0.08)), "Head")
    A(band(J['neck'].z - 0.05, 0.3, 0.29, 0.16, "iron", thick=0.04), "UpperTorso")
    for sx in (-1, 0, 1):
        p = J['neck'] + V(sx * 0.25, -0.32 + abs(sx) * 0.08, -0.12)
        A(lathe([(0.0, -0.1), (0.07, -0.09), (0.06, -0.03), (0.03, 0.03), (0.0, 0.04)], loc=p, color="rust", segs=10), "UpperTorso")
    A(belt(J['waist'].z, 0.5, 0.4, "rust_dark", center=J['waist'], buckle=None, h=0.1), "LowerTorso")
    A(cape(J['waist'] + V(0, -0.44, 0), 0.4, 2.4, "mb_rustcloth_dk", sway=-0.05, seed=2, jag=0.15, rot=(0, 0, 180), nx=4,
           ny=10), "LowerTorso")
    human_hands(A, J, "mb_husk_skin", curl=45, fat=0.9)
    # tuning-fork staff of rebar: struck, it hums the note that dims the stars
    grip = J['wrR'] + J['armdirR'] * 0.2
    sd = nrm(V(-0.05, -0.1, 1.0))
    A(tube([grip - sd * 2.5, grip + sd * 2.2], 0.05, color="rust", segs=8), "RightHand")
    top = grip + sd * 2.2
    A(torus(0.22, 0.05, seg=16, seg2=6, color="rust", arc=180, loc=top + V(0, 0, 0.0), rot=(90, 180, 0)), "RightHand")
    for sx in (-1, 1):
        A(tube([top + V(sx * 0.22, 0, 0), top + V(sx * 0.22, 0, 0.9)], 0.045, color="rust", segs=8), "RightHand")
    A(wraps(grip - sd * 0.2, grip + sd * 0.25, 0.055, 0.055, 4, "mb_rustcloth_dk", thick=0.02), "RightHand")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Rust_Choir_Singer", FA, origin="bottom", rig=rig,
                   roblox="R15-style rig. Rust Choir: rust robes, iron singing mask, rebar tuning-fork staff. No glow (the Choir dims light).")


def rust_choir_acolyte():
    A = Asm()
    J = human_joints(5.4, sw=0.9, arm_out=22, elbow_bend=35, stoop=0.2)
    u = J['u']
    A(human_body(J, "burlap", build=0.88, lumpy=0.01, seed=5))
    A(robe(J['waist'].z, 0.4, 0.52, 0.9, "burlap", folds=9, fold_amp=0.08, segs=32, rings=8, depth=0.85, hem_jag=0.25,
           seed=6), "LowerTorso")
    hc = J['head']
    A(head_mesh(hc, 0.95, "mb_husk_skin", gaunt=0.5), "Head")
    A(hood(hc + V(0, 0.07, 0.03), 1.12, "mb_rustcloth", depth=1.1, peak=0.2), "Head")
    A(torus(0.45, 0.06, seg=24, seg2=6, color="mb_rustcloth_dk", loc=hc + V(0, -0.02, 0.08), rot=(4, 0, 0)), "Head")  # blindfold
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        A(wraps(lerp(J['el' + s_], J['wr' + s_], 0.1), J['wr' + s_], 0.15, 0.11, 6, "mb_wrap_dk"), nm + "LowerArm")
        A(wraps(lerp(J['kn' + s_], J['an' + s_], 0.5), J['an' + s_], 0.17, 0.13, 4, "mb_wrap_dk"), nm + "LowerLeg")
        A(bare_foot(J['an' + s_], 1.0, "mb_husk_skin"), nm + "Foot")
    # rope belt and rusted chains wound round the body
    A(belt(J['waist'].z, 0.48, 0.38, "mb_wrap", center=J['waist'], buckle=None, h=0.08), "LowerTorso")
    pts = [V(p) for p in K.smooth_path([J['upchest'] + V(0.5, -0.4, 0.2), J['chest'] + V(0, -0.5, -0.1), J['waist'] + V(-0.5, -0.4, 0),
                                        J['waist'] + V(-0.55, 0.3, 0.1), J['chest'] + V(0.2, 0.45, 0.1), J['upchest'] + V(0.5, 0.3, 0.2)], 4)]
    for i, p in enumerate(pts):
        A(orient(torus(0.06, 0.018, seg=10, seg2=4, color="rust"), (1, 0, 0) if i % 2 else (0, 0, 1), p), "UpperTorso")
    human_hands(A, J, "mb_husk_skin", curl=60, fat=0.88)
    # a censer swung on a chain: dull embers (the light the Choir lets die)
    grip = J['wrL'] + J['armdirL'] * 0.25
    cp = grip + V(0.1, -0.2, -1.1)
    A(tube([grip, cp + V(0, 0, 0.3)], 0.015, color="rust_dark", segs=5), "LeftHand")
    A(lathe([(0.0, -0.22), (0.14, -0.2), (0.2, -0.05), (0.18, 0.08), (0.1, 0.18), (0.04, 0.3)], loc=cp, color="rust",
            segs=14), "LeftHand")
    for k in range(6):
        a = 2 * math.pi * k / 6
        A(box((0.03, 0.03, 0.12), loc=cp + V(math.cos(a) * 0.17, math.sin(a) * 0.17, 0.02), color="void"), "LeftHand")
    A(sphere(0.1, loc=cp + V(0, 0, 0.0), color="glow_ember", segs=8, rings=6), "LeftHand")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Rust_Choir_Acolyte", FA, origin="bottom", rig=rig,
                   roblox="R15-style rig. Rust Choir acolyte: burlap robe, blindfold, rusted chains, censer (LeftHand). Glow = dull embers in the censer.")


def _husk_base(A, J, skin="mb_hollow_skin"):
    hc = J['head']
    A(head_mesh(hc, 0.95, skin, gaunt=1.0, sockets=1.7), "Head")
    for sx in (-1, 1):
        A(eye(hc + V(sx * 0.17, -0.37, 0.08), 0.04, "glow_amber"), "Head")
    human_hands(A, J, skin, curl=55, fat=0.92, claws="bone_dark", claw_len=0.04)


def hollowed_husk_a():
    A = Asm()
    J = human_joints(5.6, sw=0.97, arm_out=22, elbow_bend=25, stoop=0.3, knee_bend=8)
    A(human_body(J, "mb_hollow_skin", build=0.9, belly=0.85, lumpy=0.02, seed=7))
    _husk_base(A, J)
    hc = J['head']
    # scavenged roadworks gear: cracked hard hat, hi-vis vest, jeans, sneakers, rebar club, stop-sign shield
    A(lathe([(0.0, 0.32), (0.3, 0.3), (0.45, 0.12), (0.5, 0.0), (0.62, -0.02), (0.6, -0.05), (0.0, -0.05)], loc=hc + V(0, 0.0, 0.22),
            color="paint_yellow", segs=24), "Head")
    A(box((0.08, 0.7, 0.08), loc=hc + V(0, 0.0, 0.5), color="paint_yellow", bevel=0.03), "Head")
    vest = robe(J['upchest'].z + 0.25, J['waist'].z - 0.15, 0.62, 0.6, "mb_hivis_vest", folds=4, fold_amp=0.02, segs=28,
                rings=4, depth=0.75, hem_jag=0.05, open_front=0.4)
    A(vest, "UpperTorso")
    for z in (J['chest'].z - 0.05, J['waist'].z + 0.1):
        A(band(z, 0.63, 0.48, 0.1, "steel_light", thick=0.02), "UpperTorso")
    sk = Skel()
    pel = sk.add(J['pelvis'], (0.58, 0.42))
    for s_ in ('L', 'R'):
        hp, kn, an = J['hip' + s_], J['kn' + s_], J['an' + s_]
        sk.path(pel, [hp, lerp(hp, kn, 0.5), kn, lerp(kn, an, 0.5), an + V(0, 0, 0.15)],
                [(0.35, 0.37), (0.31, 0.32), (0.23, 0.24), (0.21, 0.23), (0.17, 0.18)])
    A(sk.build("mb_denim", lumpy=0.02, name="jeans"))
    A(belt(J['pelvis'].z + 0.22, 0.52, 0.38, "leather_dark", center=J['pelvis'], buckle="steel", h=0.12), "LowerTorso")
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        A(boot(J['an' + s_], 1.0, "plastic_white", "rubber", top=0.38, toe_cap="plastic_grey"), nm + "Foot")
    grip = J['wrR'] + J['armdirR'] * 0.18
    sd = nrm(V(-0.1, -0.6, -0.8))
    A(tube([grip - sd * 0.4, grip + sd * 2.0], 0.05, color="rust", segs=8), "RightHand")
    for k in range(5):
        A(ring_band(grip + sd * (1.0 + 0.2 * k), grip + sd * 2.0, 0.06, "rust_dark", thick=0.015), "RightHand")
    A(chunk(0.2, grip + sd * 2.0, color="concrete", seed=3, cuts=5), "RightHand")
    A(wraps(grip - sd * 0.2, grip + sd * 0.25, 0.06, 0.06, 4, "tape_grey", thick=0.02), "RightHand")
    # octagonal sign as a shield on the left forearm (blank, faded red, bolt holes, strap)
    sc = lerp(J['elL'], J['wrL'], 0.55) + V(0.18, -0.05, 0)
    oct_ = [(math.cos(math.radians(22.5 + 45 * k)) * 0.9, math.sin(math.radians(22.5 + 45 * k)) * 0.9) for k in range(8)]
    sg = slab(oct_, 0.05, color="mb_stopsign")
    A(orient(sg, (1, -0.15, 0), sc + V(0.06, 0, 0)), "LeftLowerArm")
    sg2 = slab([(x * 0.86, y * 0.86) for x, y in oct_], 0.02, color="paint_white")
    A(orient(sg2, (1, -0.15, 0), sc + V(0.095, 0, 0)), "LeftLowerArm")
    sg3 = slab([(x * 0.8, y * 0.8) for x, y in oct_], 0.02, color="mb_stopsign")
    A(orient(sg3, (1, -0.15, 0), sc + V(0.11, 0, 0)), "LeftLowerArm")
    for k in range(2):
        A(rivets([sc + V(0.13, 0, 0.55 - 1.1 * k)], 0.04, "steel", d=(1, 0, 0)), "LeftLowerArm")
    A(ring_band(sc + V(-0.05, 0, 0.15), sc + V(-0.05, 0, 1), 0.15, "leather_dark", thick=0.03), "LeftLowerArm")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Hollowed_Husk_A", FA, origin="bottom", rig=rig,
                   roblox="R15-style rig. Hollowed husk in roadworks scavenge: hard hat, hi-vis vest, rebar club (R), blank stop-sign shield (L forearm). Glow = dim eyes.")


def hollowed_husk_b():
    A = Asm()
    J = human_joints(5.5, sw=1.0, arm_out=26, elbow_bend=30, stoop=0.25, knee_bend=10)
    A(human_body(J, "mb_hoodie", build=0.95, belly=0.95, lumpy=0.02, seed=9))
    _husk_base(A, J, "mb_husk_skin")
    hc = J['head']
    # cracked motorcycle helmet (visor up, one side smashed), tyre-strip pauldrons, hoodie, cargo pants, pipe club
    helm = sphere(0.5, segs=24, rings=16, color="mb_helmet_red", scale=(1.12, 1.18, 1.12))
    bm = bmesh.new()
    bm.from_mesh(helm.data)
    kill = [v for v in bm.verts if v.co.y < -0.12 and -0.32 < v.co.z < 0.22]
    bmesh.ops.delete(bm, geom=kill, context='VERTS')
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.04)
    bm.to_mesh(helm.data)
    bm.free()
    A(move(helm, loc=hc + V(0, 0.03, 0.04)), "Head")
    vis = sphere(0.5, segs=20, rings=10, color="glass_dark", scale=(1.15, 1.2, 0.5))
    A(move(vis, rot=(-35, 0, 0), loc=hc + V(0, -0.1, 0.38)), "Head")
    A(chunk(0.08, hc + V(0.5, -0.2, 0.0), color="mb_helmet_red", seed=2, cuts=4), "Head")
    A(hood(hc + V(0, 0.18, -0.15), 1.1, "mb_hoodie", depth=0.9, peak=0.0), "UpperTorso")
    for s_, sx, nm in (('L', 1, 'Left'), ('R', -1, 'Right')):
        sh = J['sh' + s_]
        for k in range(3):
            t = torus(0.36 - 0.03 * k, 0.09, seg=20, seg2=6, color="rubber", arc=200)
            A(move(t, rot=(90, 0, 90 + sx * 90), loc=sh + V(sx * 0.05 * k, 0, 0.18 - 0.14 * k)), nm + "UpperArm")
        A(strap([sh + V(0, -0.3, 0.15), J['chest'] + V(-sx * 0.1, -0.45, 0), J['waist'] + V(-sx * 0.45, -0.38, 0.0)], 0.06,
                "leather_dark"), "UpperTorso")
    sk = Skel()
    pel = sk.add(J['pelvis'], (0.6, 0.44))
    for s_ in ('L', 'R'):
        hp, kn, an = J['hip' + s_], J['kn' + s_], J['an' + s_]
        sk.path(pel, [hp, lerp(hp, kn, 0.5), kn, lerp(kn, an, 0.5), an + V(0, 0, 0.3)],
                [(0.37, 0.39), (0.34, 0.35), (0.25, 0.26), (0.24, 0.26), (0.2, 0.21)])
    A(sk.build("cloth_green", lumpy=0.03, name="cargo"))
    for s_, sx, nm in (('L', 1, 'Left'), ('R', -1, 'Right')):
        A(box((0.2, 0.3, 0.3), loc=lerp(J['hip' + s_], J['kn' + s_], 0.55) + V(sx * 0.3, -0.02, 0), color="cloth_green", bevel=0.04),
          nm + "UpperLeg")
        A(boot(J['an' + s_], 1.0, "leather_dark", "rubber", top=0.6), nm + "Foot")
    A(box((0.9, 0.45, 1.1), loc=J['chest'] + V(0, 0.55, -0.05), color="canvas", bevel=0.1), "UpperTorso")    # backpack
    A(box((0.7, 0.2, 0.4), loc=J['chest'] + V(0, 0.82, -0.3), color="canvas", bevel=0.06), "UpperTorso")
    A(cyl(0.15, 0.95, loc=J['chest'] + V(0, 0.6, 0.62), rot=(0, 90, 0), color="tarp_blue", segs=12), "UpperTorso")
    grip = J['wrR'] + J['armdirR'] * 0.18
    sd = nrm(V(-0.15, -0.35, 0.9))
    A(tube([grip - sd * 0.4, grip + sd * 1.8], 0.07, color="steel_dark", segs=10), "RightHand")
    A(orient(cyl(0.12, 0.25, segs=10, color="iron"), sd, grip + sd * 1.75), "RightHand")
    for k in range(4):
        A(orient(cyl(0.035, 0.36, segs=6, color="steel"), V(1, 0, 0) if k % 2 else V(0, 1, 0), grip + sd * (1.3 + 0.12 * k)),
          "RightHand")
    A(wraps(grip - sd * 0.2, grip + sd * 0.25, 0.075, 0.075, 4, "tape_grey", thick=0.02), "RightHand")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Hollowed_Husk_B", FA, origin="bottom", rig=rig,
                   roblox="R15-style rig. Hollowed husk in road scavenge: cracked motorcycle helmet, tyre pauldrons, backpack, bolted pipe club (R). Glow = dim eyes.")


BUILDERS = [
    ("Descent_Warden", descent_warden),
    ("The_Hollow_Choir", hollow_choir),
    ("The_Ink_Leviathan", ink_leviathan),
    ("The_Clockless", clockless),
    ("The_Mirror_Legion", mirror_legion),
    ("The_Nameless", nameless),
    ("Myth_Engine_Atlas", myth_engine_atlas),
    ("Myth_Engine_Colossus_of_Babel", myth_engine_colossus_of_babel),
    ("Myth_Engine_Iron_Shepherd", myth_engine_iron_shepherd),
    ("Starfall_Behemoth", starfall_behemoth),
    ("The_Cantor", cantor),
    ("Rust_Choir_Singer", rust_choir_singer),
    ("Rust_Choir_Acolyte", rust_choir_acolyte),
    ("Hollowed_Husk_A", hollowed_husk_a),
    ("Hollowed_Husk_B", hollowed_husk_b),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
