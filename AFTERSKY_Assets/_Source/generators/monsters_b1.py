"""AFTERSKY late-game monsters, part 1: The Glasslands and The Frostbound Reach.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
      --python _Source/generators/monsters_b1.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monsters_b_lib import *          # noqa: F401,F403
from monsters_b_lib import K, V, Vector

GL = "Monsters/Glasslands"
FR = "Monsters/Frostbound_Reach"


# =================================================================================================
# THE GLASSLANDS
# =================================================================================================
def glass_backed_wolf():
    A = Asm()
    P = {
        'spine': [((0, 1.55, 2.88), (0.44, 0.44)),       # rump (root)
                  ((0, 1.1, 2.8), (0.58, 0.54)),         # hips
                  ((0, 0.3, 2.84), (0.54, 0.48)),        # waist (tucked)
                  ((0, -0.5, 2.76), (0.62, 0.7)),        # ribs
                  ((0, -1.2, 2.66), (0.66, 0.84)),       # deep chest
                  ((0, -1.7, 2.66), (0.52, 0.64))],      # breast
        'neck_at': 5,
        'neck': [((0, -1.95, 3.12), (0.47, 0.54)), ((0, -2.28, 3.52), (0.38, 0.42)), ((0, -2.55, 3.78), (0.34, 0.36))],
        'head': [((0, -2.8, 3.86), (0.4, 0.37)), ((0, -3.1, 3.78), (0.28, 0.27)),
                 ((0, -3.4, 3.68), (0.2, 0.19)), ((0, -3.66, 3.63), (0.14, 0.13))],
        'tail': [((0, 2.05, 2.86), 0.2), ((0, 2.6, 2.5), 0.27), ((0, 3.05, 1.95), 0.27), ((0, 3.3, 1.45), 0.17),
                 ((0, 3.38, 1.15), 0.05)],
        'fl_at': 4,
        'fl': [((0.42, -1.12, 2.95), (0.35, 0.44)), ((0.5, -1.5, 2.3), (0.33, 0.38)),
               ((0.48, -1.2, 1.7), (0.24, 0.26)), ((0.46, -1.34, 1.15), (0.2, 0.2)),
               ((0.45, -1.42, 0.52), (0.14, 0.14)), ((0.45, -1.62, 0.16), (0.16, 0.12))],
        'hl_at': 1,
        'hl': [((0.46, 1.15, 2.72), (0.4, 0.52)), ((0.53, 0.88, 2.05), (0.34, 0.44)),
               ((0.53, 0.7, 1.62), (0.22, 0.24)), ((0.49, 1.12, 1.18), (0.18, 0.2)),
               ((0.47, 1.46, 0.72), (0.14, 0.14)), ((0.46, 1.33, 0.3), (0.12, 0.12)),
               ((0.46, 1.14, 0.15), (0.15, 0.11))],
    }
    body = quad_body(P, "mb_wolf_fur", lumpy=0.03, seed=3)
    A(body)
    tail = A(quad_tail(P))
    sk = Skel()                                      # lower jaw, slightly open
    j0 = sk.add((0, -2.82, 3.62), (0.27, 0.15))
    sk.path(j0, [(0, -3.15, 3.5), (0, -3.48, 3.42)], [(0.18, 0.09), (0.11, 0.06)])
    A(sk.build("mb_wolf_fur_dk", name="jaw"), "Jaw")
    A(sphere(1.0, loc=(0, -3.2, 3.54), scale=(0.14, 0.3, 0.05), color="skin_dark", segs=12, rings=6), "Jaw")
    A(sphere(1.0, loc=(0, -3.76, 3.66), scale=(0.11, 0.07, 0.075), color="rubber", segs=12, rings=8), "Head")
    for sx in (-1, 1):
        A(eye((sx * 0.21, -3.0, 3.97), 0.06, "glow_amber", lid=True, lid_color="mb_wolf_fur_dk", d=(sx * 0.3, -1, 0)), "Head")
        e = cone(0.19, 0.55, segs=10, color="mb_wolf_fur_dk", name="ear")
        move(e, scale=(1, 0.4, 1))
        orient(e, (sx * 0.3, 0.5, 1.0), (sx * 0.24, -2.64, 4.1))
        A(e, "Head")
        ei = cone(0.12, 0.38, segs=8, color="skin_dark", name="ear_in")
        move(ei, scale=(1, 0.28, 1))
        orient(ei, (sx * 0.3, 0.5, 1.0), (sx * 0.24, -2.69, 4.12))
        A(ei, "Head")
    up_pts = [(sx * (0.16 - 0.07 * t), -3.0 - 0.55 * t, 3.56 - 0.04 * t) for sx in (-1, 1) for t in (0.0, 0.25, 0.5, 0.75)]
    A(teeth_row(up_pts, (0, 0, -1), 0.1, 0.03, seed=2), "Head")
    lo_pts = [(sx * (0.12 - 0.05 * t), -3.0 - 0.45 * t, 3.5 - 0.06 * t) for sx in (-1, 1) for t in (0.1, 0.4, 0.7)]
    A(teeth_row(lo_pts, (0, 0, 1), 0.08, 0.025, seed=5), "Jaw")
    for sx in (-1, 1):                               # the glass fangs
        A(shard((sx * 0.11, -3.42, 3.62), (0, -0.1, -1), 0.34, 0.045, "mb_glassfang", segs=5, tip=0.5), "Head")
        A(shard((sx * 0.08, -3.36, 3.42), (0, -0.15, 1), 0.22, 0.035, "mb_glassfang", segs=5, tip=0.5), "Jaw")
    for key, tag in (('fl', 'F'), ('hl', 'B')):
        pp = P[key][-1][0]
        for sx, sd in ((1, 'L'), (-1, 'R')):
            paw(A, (sx * pp[0], pp[1] - 0.05, 0.08), 0.34, "mb_wolf_fur_dk", "obsidian", bone=f"Leg{tag}{sd}_Foot",
                claw_len=0.45)
    # fur: dark saddle along the back, thick mane/ruff, cheeks, bushy tail, belly fringe
    A(tufts(body, 110, "mb_wolf_fur_dk", 0.42, 0.13, lambda co, n: n.z > 0.45 and -1.9 < co.y < 1.7, seed=1,
            droop=0.1, lift=0.18))
    A(tufts(body, 130, "mb_wolf_fur", 0.55, 0.15, lambda co, n: -2.6 < co.y < -1.45 and co.z > 2.2, seed=2,
            droop=0.5, lift=0.3))
    A(tufts(body, 30, "mb_wolf_fur", 0.25, 0.08, lambda co, n: co.y < -2.65 and abs(co.x) > 0.25 and co.z < 3.9,
            seed=3, droop=0.3, lift=0.25, back=(0, 1, 0)))
    A(tufts(tail, 80, "mb_wolf_fur_dk", 0.4, 0.12, lambda co, n: co.y > 1.85, seed=4, droop=0.6, lift=0.35))
    A(tufts(body, 45, "mb_wolf_fur", 0.28, 0.09, lambda co, n: n.z < -0.4 and -1.6 < co.y < 0.7, seed=5,
            droop=1.2, lift=0.3))
    # glass back: a swept crest of shards from the nape to the hips + glass scabs fused into the hide
    rnd = random.Random(7)
    for i in range(17):
        t = i / 16
        y = -2.1 + 3.6 * t
        z = 3.25 + 0.42 * math.sin(math.pi * min(1.0, 0.25 + t * 1.1))
        L = (0.5 + 1.0 * math.sin(math.pi * (0.1 + 0.75 * t))) * rnd.uniform(0.8, 1.15)
        for kk in range(3 if i % 2 == 0 else 1):
            sx = 0 if kk == 0 else (-1 if kk == 1 else 1) * rnd.uniform(0.15, 0.3)
            d = (sx * 1.8 + rnd.uniform(-0.1, 0.1), 1.25 + rnd.uniform(-0.15, 0.25), 1.0)
            col = rnd.choice(("mb_glassfang", "mb_glassfang", "mb_sandglass", "mb_smokeglass"))
            A(shard((sx, y, z - 0.3), d, L * (1 if kk == 0 else 0.55), 0.1 * (0.8 + L * 0.3), col,
                    segs=rnd.choice((5, 6)), roll=rnd.uniform(0, 60)))
    for co, nm in surf_pts(body, 10, lambda co, n: n.z > 0.2 and co.z > 2.4 and -1.6 < co.y < 1.4 and abs(co.x) > 0.2,
                           seed=4, min_dist=0.6):
        r_ = chunk(0.24, color="mb_sandglass", seed=int(abs(co.y) * 10) & 63, cuts=5)
        move(r_, scale=(1.2, 1.0, 0.4))
        A(orient(r_, nm, co))
        A(shard(co, nrm(nm + Vector((0, 1.2, 0.3))), rnd.uniform(0.3, 0.55), 0.06, "mb_glassfang", segs=5))
    rig = A.rig(quad_specs(P, jaw=((0, -2.82, 3.62), (0, -3.48, 3.42))))
    K.export_asset(A.parts, "Glass_backed_Wolf", GL, origin="bottom", rig=rig,
                   roblox="Rigged creature (bones). Eyes = _Glow mesh (Neon). Ashborn: glass-shard crest on the back.")


def sunscorched_hollowed():
    A = Asm()
    J = human_joints(5.5, sw=0.92, arm_out=22, elbow_bend=20, stoop=0.35, knee_bend=8)
    u = J['u']
    body = A(human_body(J, "mb_scorch_skin", build=0.9, belly=0.82, chest=0.95, arm_th=0.95, leg_th=0.95,
                        lumpy=0.02, seed=4))
    hc = J['head']
    A(head_mesh(hc, 0.95, "mb_scorch_skin", gaunt=1.0, sockets=1.5), "Head")
    A(head_wrap(hc + Vector((0, 0.02, 0.0)), 1.0, "mb_wrap", "mb_wrap_dk", layers=4, seed=3), "Head")
    # face scarf (mouth and neck) and the goggles: one cracked sunglass lens, the other socket empty and lit
    A(robe(hc.z - 0.12, J['neck'].z - 0.15, 0.37, 0.48, "mb_wrap_dk", center=(hc.x, hc.y + 0.03, 0), folds=7,
           fold_amp=0.035, segs=24, rings=5, depth=0.92, hem_jag=0.06), "Head")
    eL = hc + Vector((0.17, -0.42, 0.08))
    A(orient(cyl(0.11, 0.035, segs=16, color="mb_sandglass"), (0.2, -1, 0), eL), "Head")
    A(orient(torus(0.12, 0.028, seg=16, seg2=5, color="steel_dark"), (0.2, -1, 0), eL), "Head")
    eR = hc + Vector((-0.17, -0.42, 0.08))
    A(orient(torus(0.12, 0.028, seg=16, seg2=5, color="steel_dark"), (-0.2, -1, 0), eR), "Head")
    A(strap([eL + Vector((0.1, 0.06, 0)), hc + Vector((0.44, 0.0, 0.1)), hc + Vector((0.3, 0.4, 0.12)),
             hc + Vector((-0.3, 0.4, 0.12)), hc + Vector((-0.44, 0.0, 0.1)), eR + Vector((-0.1, 0.06, 0))],
            0.04, "leather_dark"), "Head")
    A(eye(eR + Vector((0, 0.06, 0)), 0.045, "glow_amber"), "Head")
    A(eye(eL + Vector((0, 0.05, 0)), 0.035, "glow_amber"), "Head")
    # shoulder mantle (poncho), loincloth panels, belt with canteen and pouch
    A(robe(J['neck'].z - 0.05, J['waist'].z - 0.1, 0.34, 1.12, "mb_wrap", center=(0, 0.06, 0), folds=9,
           fold_amp=0.08, segs=40, rings=8, depth=0.74, hem_jag=0.3, seed=2), "UpperTorso")
    A(robe(J['neck'].z + 0.02, J['chest'].z + 0.1, 0.3, 0.62, "mb_wrap_dk", center=(0, 0.04, 0), folds=6,
           fold_amp=0.05, segs=28, rings=4, depth=0.8, hem_jag=0.1, seed=5), "UpperTorso")
    pz = J['pelvis'].z
    A(belt(pz + 0.2, 0.5, 0.37, "leather", center=J['pelvis'], buckle="brass", h=0.16), "LowerTorso")
    for sy, rz in ((-1, 0), (1, 180)):
        A(cape(V(0, J['pelvis'].y + sy * 0.42, pz + 0.25), 0.62, 1.55, "mb_wrap", sway=0.08 * -sy, seed=7 + sy,
               jag=0.18, rot=(0, 0, rz), nx=6, ny=10), "LowerTorso")
    A(lathe([(0.0, -0.2), (0.15, -0.18), (0.17, 0.0), (0.15, 0.17), (0.06, 0.22), (0.05, 0.28)],
            loc=J['pelvis'] + Vector((0.55, 0.12, -0.05)), color="steel", segs=14), "LowerTorso")
    A(box((0.28, 0.16, 0.26), loc=J['pelvis'] + Vector((-0.45, -0.25, 0.0)), rot=(0, 0, 20), color="leather_dark",
          bevel=0.04), "LowerTorso")
    # trousers (cloth legs), wrapped forearms and shins, wrapped bare feet
    sk = Skel()
    pel = sk.add(J['pelvis'], (0.56, 0.4))
    for s in ('L', 'R'):
        hp, kn, an = J['hip' + s], J['kn' + s], J['an' + s]
        sk.path(pel, [hp, lerp(hp, kn, 0.5), kn, lerp(kn, an, 0.4), an + Vector((0, 0, 0.25))],
                [(0.34, 0.36), (0.3, 0.31), (0.22, 0.23), (0.23, 0.25), (0.2, 0.2)])
    A(sk.build("mb_wrap_dk", lumpy=0.025, name="trousers"))
    for s, nm in (('L', 'Left'), ('R', 'Right')):
        A(wraps(lerp(J['el' + s], J['wr' + s], 0.2), J['wr' + s], 0.16, 0.11, 7, "mb_wrap"), nm + "LowerArm")
        A(wraps(lerp(J['kn' + s], J['an' + s], 0.45), J['an' + s] + Vector((0, 0, 0.05)), 0.21, 0.17, 6, "mb_wrap"),
          nm + "LowerLeg")
        A(bare_foot(J['an' + s], 1.0, "mb_scorch_skin", claws="bone_dark"), nm + "Foot")
        A(wraps(J['an' + s] + Vector((0, -0.08, -0.17)), J['an' + s] + Vector((0, -0.3, -0.25)), 0.15, 0.15, 3,
                "mb_wrap_dk"), nm + "Foot")
    human_hands(A, J, "mb_scorch_skin", curl=50, fat=0.9, claws="bone_dark", claw_len=0.05)
    # weapon: a flat blade of desert glass lashed to a rebar haft, held low and forward (right hand)
    grip = J['wrR'] + J['armdirR'] * 0.2 * u
    hd = nrm(Vector((-0.1, -0.85, -0.5)))
    A(tube([grip - hd * 0.45, grip + hd * 0.7], 0.045, color="rust", segs=8), "RightHand")
    A(wraps(grip - hd * 0.1, grip + hd * 0.3, 0.05, 0.05, 4, "mb_wrap_dk", thick=0.02), "RightHand")
    bl = blade([(0, -0.1), (0.9, -0.17), (1.45, -0.1), (1.75, 0.08), (1.2, 0.12), (0, 0.08)], thickness=0.07,
               spine=0.06, flat=0.4, color="mb_sandglass")
    X, Y, Z = frame(hd, (0, 0, 1))
    basis(bl, grip + hd * 0.55, hd, -Z, Y)
    A(bl, "RightHand")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Sunscorched_Hollowed", GL, origin="bottom", rig=rig,
                   roblox="R15-style rig (bones). Hollowed husk in desert wraps; one 'Sunglass Eye'. Glow = eyes, cracks.")


def shard_golem():
    A = Asm()
    rnd = random.Random(21)
    J = {'pelvis': V(0, 0.1, 4.3), 'waist': V(0, 0.1, 5.4), 'neck': V(0, -0.1, 8.0), 'headtop': V(0, -0.5, 9.5)}
    for s, sx in (('L', 1), ('R', -1)):
        J['sh' + s] = V(sx * 2.35, 0.0, 7.4)
        J['el' + s] = V(sx * 2.95, -0.1, 5.3)
        J['wr' + s] = V(sx * 3.15, -0.5, 3.3)
        J['tip' + s] = V(sx * 3.2, -0.7, 2.2)
        J['hip' + s] = V(sx * 1.1, 0.1, 4.0)
        J['kn' + s] = V(sx * 1.25, -0.2, 2.2)
        J['an' + s] = V(sx * 1.25, 0.0, 0.7)
        J['toe' + s] = V(sx * 1.25, -1.1, 0.3)

    def st(r, loc, sc=(1, 1, 1), bone=None, color="mb_glassrock", seed=0, cuts=7):
        return A(chunk(r, loc, color=color, seed=seed, cuts=cuts, scale=sc, jitter=0.14), bone)
    torso = st(2.0, (0, 0.15, 6.5), (1.25, 0.85, 1.0), "UpperTorso", seed=1, cuts=9)
    st(1.0, (0, 0.95, 7.3), (1.6, 0.6, 0.8), "UpperTorso", seed=31, color="mb_sandstone_dk")
    st(1.25, (0, 0.2, 4.6), (1.25, 0.9, 0.75), "LowerTorso", seed=2, color="mb_sandstone_dk")
    st(0.78, (0, -0.35, 8.55), (0.95, 0.9, 0.85), "Head", seed=3)
    A(shard((-0.5, -0.92, 8.78), (1, -0.15, 0.05), 1.0, 0.13, "obsidian", segs=5, tip=0.25), "Head")
    A(box((0.66, 0.1, 0.08), loc=(0, -1.0, 8.52), color="glow_whitegold", bevel=0.03), "Head")
    for s, sx, nm in (('L', 1, 'Left'), ('R', -1, 'Right')):
        st(1.05, J['sh' + s] + V(0, 0.1, 0.2), (1.0, 0.9, 0.85), nm + "UpperArm", seed=4 + sx)
        st(0.85, lerp(J['sh' + s], J['el' + s], 0.55), (0.85, 0.8, 1.2), nm + "UpperArm", seed=6 + sx,
           color="mb_sandstone_dk")
        st(1.0, lerp(J['el' + s], J['wr' + s], 0.5), (0.9, 0.85, 1.25), nm + "LowerArm", seed=8 + sx)
        st(0.95, J['wr' + s] + V(0, -0.1, -0.35), (1.0, 1.0, 0.95), nm + "Hand", seed=10 + sx, color="mb_sandstone_dk")
        st(0.78, lerp(J['hip' + s], J['kn' + s], 0.5), (1.0, 1.0, 1.25), nm + "UpperLeg", seed=12 + sx,
           color="mb_sandstone_dk")
        st(0.85, lerp(J['kn' + s], J['an' + s], 0.5), (1.0, 1.0, 1.1), nm + "LowerLeg", seed=14 + sx)
        st(0.8, J['an' + s] + V(0, -0.35, -0.3), (1.0, 1.35, 0.55), nm + "Foot", seed=16 + sx, color="mb_sandstone_dk")
        for kk in range(4):
            uu = (kk - 1.5) / 1.5
            p = J['wr' + s] + V(sx * 0.2 + uu * 0.35, -0.75, -0.55 + abs(uu) * 0.1)
            A(shard(p, (sx * 0.2, -1, -0.2), rnd.uniform(0.5, 0.8), 0.13, "mb_glassfang", segs=5), nm + "Hand")
        A(shard(J['el' + s] + V(sx * 0.4, 0.4, 0), (sx * 0.5, 0.8, 0.3), 1.3, 0.2, "mb_smokeglass"), nm + "LowerArm")
        for jn, bn in ((J['sh' + s], nm + "UpperArm"), (J['el' + s], nm + "LowerArm"), (J['kn' + s], nm + "LowerLeg"),
                       (J['wr' + s], nm + "Hand"), (J['hip' + s], nm + "UpperLeg")):
            A(chunk(0.5, jn, color="mb_sandglass", seed=int(jn.z * 7) & 63, cuts=5), bn)
        base = J['sh' + s] + V(sx * 0.3, 0.25, 0.85)
        for kk in range(7):
            d = V(sx * rnd.uniform(0.1, 0.9), rnd.uniform(-0.2, 0.7), 1.0)
            A(shard(base + V(sx * rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), rnd.uniform(-0.2, 0.1)), d,
                    rnd.uniform(0.9, 2.1), rnd.uniform(0.18, 0.3),
                    rnd.choice(("mb_glassfang", "mb_glassfang", "mb_sandglass", "mb_smokeglass")),
                    segs=rnd.choice((5, 6)), roll=rnd.uniform(0, 60)), nm + "UpperArm")
    for kk in range(10):
        d = V(rnd.uniform(-0.4, 0.4), 1.0, rnd.uniform(0.3, 1.1))
        A(shard(V(rnd.uniform(-1.4, 1.4), 1.3, rnd.uniform(5.6, 7.9)), d, rnd.uniform(1.0, 2.5), rnd.uniform(0.2, 0.34),
                rnd.choice(("mb_glassfang", "mb_sandglass", "mb_smokeglass")), roll=rnd.uniform(0, 60)), "UpperTorso")
    core = V(0, -1.45, 6.6)                          # the Shard Core, caged in glass
    A(sphere(0.5, loc=core, color="glow_whitegold", segs=16, rings=10), "UpperTorso")
    A(orient(torus(0.62, 0.1, seg=20, seg2=6, color="mb_sandglass"), (0, -1, 0), core + V(0, 0.05, 0)), "UpperTorso")
    for kk in range(8):
        a = 2 * math.pi * kk / 8 + 0.2
        d = V(math.cos(a), -0.7, math.sin(a))
        A(shard(core + V(math.cos(a) * 0.72, 0.3, math.sin(a) * 0.72), d, rnd.uniform(0.7, 1.1), 0.12,
                "mb_glassfang", segs=5, tip=0.5), "UpperTorso")
    A(surface_lines(torso, 5, 18, "glow_whitegold", 0.035, seed=5, lift=0.1,
                    filt=lambda co, n: n.y < -0.4 and abs(co.x) < 1.6, stride=2), "UpperTorso")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Shard_Golem", GL, origin="bottom", rig=rig,
                   roblox="R15-style rig; all stones rigid per bone. Glow = Shard Core + cracks (white-gold).")


def _nemes(A, hc, hs, bone="Head"):
    """Egyptian nemes headdress in sandstone with glass/brass stripes, a headband and a false beard."""
    cap = sphere(0.5, segs=28, rings=18, color="mb_sandstone", name="nemes")
    me = cap.data
    for v in me.vertices:
        d = v.co.normalized()
        x, y, z = d
        zz = z * 0.56 + 0.1
        if z > 0.55:
            zz = 0.56 * 0.55 + 0.1 + (z - 0.55) * 0.35       # flattened top
        v.co = Vector((x * 0.56, y * 0.6 + 0.06, zz)) * hs
    bm = bmesh.new()
    bm.from_mesh(me)
    kill = [v for v in bm.verts if v.co.y < -0.1 * hs and v.co.z < 0.3 * hs]
    bmesh.ops.delete(bm, geom=kill, context='VERTS')
    kill = [v for v in bm.verts if v.co.z < -0.15 * hs]
    bmesh.ops.delete(bm, geom=kill, context='VERTS')
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.04 * hs)
    bm.to_mesh(me)
    bm.free()
    cap["ak_hard"] = False
    move(cap, loc=hc)
    A(cap, bone)
    band = torus(0.555 * hs, 0.035 * hs, seg=32, seg2=6, color="mb_old_brass", arc=200)
    move(band, rot=(0, 0, 170), scale=(1.0, 1.08, 1.0), loc=hc + V(0, 0.04 * hs, 0.27 * hs))
    A(band, bone)
    for sx in (-1, 1):                                # flared side flaps, striped
        n = 9
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            def w(t):
                return 0.42 + 0.55 * math.sin(min(1.0, t * 1.4) * math.pi * 0.5)
            z0, z1 = 0.25 - 1.15 * t0, 0.25 - 1.15 * t1
            yc0, yc1 = 0.08 + 0.05 * t0, 0.08 + 0.05 * t1
            outline = [(-w(t0) * 0.5 + yc0, z0), (w(t0) * 0.5 + yc0, z0), (w(t1) * 0.5 + yc1, z1), (-w(t1) * 0.5 + yc1, z1)]
            sl = slab([(a * hs, b * hs) for a, b in outline], 0.05 * hs,
                      color=("mb_sandstone" if i % 2 == 0 else "mb_smokeglass"), name="flap")
            # slab local XY -> world (Y, Z); thickness along world X, flared outward going down
            fl = 0.5 + 0.25 * (t0 + t1)
            basis(sl, hc + V(sx * (0.5 + 0.12 * (t0 + t1)) * hs, 0, 0), V(0, 1, 0), V(sx * 0.3, 0, 1), V(1, 0, 0))
            A(sl, bone)
        lap = box((0.3 * hs, 0.08 * hs, 1.05 * hs), color="mb_sandstone", bevel=0.02 * hs, taper=(0.85, 1.0))
        move(lap, rot=(12, 0, sx * -6), loc=hc + V(sx * 0.5 * hs, -0.25 * hs, -0.95 * hs))
        A(lap, bone)
        for j in range(5):
            A(box((0.32 * hs, 0.1 * hs, 0.06 * hs), loc=hc + V(sx * 0.5 * hs, -0.27 * hs, -0.6 * hs - j * 0.19 * hs),
                  rot=(12, 0, sx * -6), color="mb_old_brass" if j % 2 else "mb_smokeglass", bevel=0.01 * hs), bone)
    A(tube([hc + V(0, 0.55 * hs, 0.05 * hs), hc + V(0, 0.66 * hs, -0.4 * hs), hc + V(0, 0.62 * hs, -0.95 * hs)],
           [0.22 * hs, 0.16 * hs, 0.1 * hs], color="mb_sandstone", segs=10, flat=0.5, smooth=3), bone)
    beard = lathe([(0.0, -0.62), (0.07, -0.6), (0.08, -0.5), (0.09, -0.42), (0.085, -0.34), (0.08, -0.25),
                   (0.06, -0.2)], color="mb_old_brass", segs=10)
    move(beard, scale=(hs, hs, hs), rot=(-12, 0, 0), loc=hc + V(0, -0.34 * hs, -0.1 * hs))
    A(beard, bone)
    for j in range(5):
        A(torus(0.085 * hs, 0.012 * hs, seg=12, seg2=4, color="mb_sandstone_dk",
                loc=hc + V(0, -0.34 * hs + j * 0.0, -0.1 * hs - (0.3 + 0.07 * j) * hs), rot=(-12, 0, 0)), bone)


def mirror_sphinx():
    A = Asm()
    k = 5.0
    def S(x, y, z):
        return (x * k, y * k, z * k)
    def R(a, b):
        return (a * k, b * k)
    P = {
        'spine': [(S(0, 1.5, 2.55), R(0.5, 0.5)), (S(0, 1.1, 2.45), R(0.68, 0.68)),
                  (S(0, 0.3, 2.5), R(0.6, 0.6)), (S(0, -0.5, 2.45), R(0.75, 0.86)),
                  (S(0, -1.15, 2.4), R(0.8, 1.0)), (S(0, -1.6, 2.3), R(0.62, 0.78))],
        'neck_at': 5,
        'neck': [(S(0, -1.85, 2.9), R(0.6, 0.62)), (S(0, -2.05, 3.5), R(0.48, 0.5)), (S(0, -2.12, 3.85), R(0.38, 0.38))],
        'head': [],
        'tail': [(S(0, 1.95, 2.65), 0.15 * k), (S(0, 2.5, 2.2), 0.12 * k), (S(0, 2.9, 1.4), 0.1 * k),
                 (S(0, 3.25, 1.1), 0.08 * k), (S(0, 3.55, 1.35), 0.06 * k)],
        'fl_at': 4,
        'fl': [(S(0.55, -1.05, 2.9), R(0.46, 0.55)), (S(0.68, -1.4, 2.1), R(0.5, 0.54)),
               (S(0.64, -1.15, 1.3), R(0.36, 0.38)), (S(0.6, -1.3, 0.82), R(0.32, 0.32)),
               (S(0.58, -1.38, 0.38), R(0.25, 0.25)), (S(0.58, -1.62, 0.18), R(0.34, 0.19))],
        'hl_at': 1,
        'hl': [(S(0.55, 1.1, 2.4), R(0.56, 0.68)), (S(0.66, 0.85, 1.8), R(0.48, 0.58)),
               (S(0.64, 0.65, 1.35), R(0.3, 0.32)), (S(0.6, 1.0, 0.95), R(0.26, 0.28)),
               (S(0.57, 1.3, 0.55), R(0.2, 0.2)), (S(0.57, 1.2, 0.25), R(0.2, 0.2)),
               (S(0.57, 1.0, 0.17), R(0.32, 0.18))],
    }
    body = limit(quad_body(P, "mb_sandstone", lumpy=0.05, seed=9), 9000)
    A(body)
    A(quad_tail(P))
    hc = V(S(0, -2.3, 4.35))
    hs = 1.1 * k
    A(head_mesh(hc, hs, "mb_mirror", sockets=0.3, nose=0.7, brow=0.5, ears=False, segs=24, rings=16), "Head")
    _nemes(A, hc, hs)
    A(tube([hc + V(0, -0.5 * hs, 0.3 * hs), hc + V(0, -0.6 * hs, 0.42 * hs), hc + V(0, -0.55 * hs, 0.58 * hs)],
           [0.05 * hs, 0.06 * hs, 0.03 * hs], color="mb_whitegold", segs=8, smooth=3), "Head")
    A(sphere(0.045 * hs, loc=hc + V(0, -0.62 * hs, 0.44 * hs), color="glow_whitegold", segs=10, rings=6), "Head")
    for sx in (-1, 1):
        A(orient(cyl(0.012 * hs, 0.16 * hs, segs=6, color="glow_whitegold"), (1, 0, 0),
                 hc + V(sx * 0.17 * hs, -0.46 * hs, 0.09 * hs)), "Head")
    # pectoral collar of brass and glass plates, a mirror medallion on the breast (reflects beams)
    for i in range(15):
        a = math.radians(-105 + 210 * i / 14)
        p = V(S(0, -1.95, 3.15)) + V(math.sin(a) * 0.7 * k, -math.cos(a) * 0.5 * k, -0.25 * k * abs(math.sin(a)))
        pl = slab([(-0.17 * k, 0), (0.17 * k, 0), (0.1 * k, -0.62 * k), (0, -0.75 * k), (-0.1 * k, -0.62 * k)],
                  0.05 * k, color=("mb_old_brass", "mb_sandglass", "mb_smokeglass")[i % 3])
        X = V(math.cos(a), math.sin(a), 0)
        Zd = nrm(V(math.sin(a), -math.cos(a), 0.3))
        basis(pl, p, X, nrm(V(0, 0, 1) - Zd * 0.3), Zd)
        A(pl, "Chest")
    med = V(S(0, -2.12, 2.55))
    A(orient(cyl(0.38 * k, 0.08 * k, segs=28, color="mb_mirror"), (0, -1, 0.15), med), "Chest")
    A(orient(torus(0.39 * k, 0.05 * k, seg=28, seg2=6, color="mb_old_brass"), (0, -1, 0.15), med), "Chest")
    for key, tag in (('fl', 'F'), ('hl', 'B')):
        L = P[key]
        for sx, sd in ((1, 'L'), (-1, 'R')):
            a, b = V(L[-3][0]), V(L[-2][0])
            a.x *= sx
            b.x *= sx
            for j in range(3):                       # brass bands on the lower legs
                A(ring_band(lerp(a, b, 0.25 + 0.25 * j), b, (0.26 - 0.02 * j) * k * (1.05 if tag == 'F' else 0.85),
                            "mb_old_brass", thick=0.05 * k), f"Leg{tag}{sd}_Lower")
            pp = V(L[-1][0])
            paw(A, (sx * pp.x, pp.y - 0.05 * k, 0.1 * k), 0.42 * k, "mb_sandstone_dk", "mb_glassfang",
                bone=f"Leg{tag}{sd}_Foot", claw_len=0.5)
    tl = V(P['tail'][-1][0])
    for j in range(7):                               # glass tail tuft
        A(shard(tl, (random.Random(j).uniform(-0.5, 0.5), 1.0, random.Random(j + 9).uniform(-0.2, 0.8)), 1.4 * k * 0.6,
                0.08 * k, "mb_glassfang", segs=5), "Tail3")
    wj = {}
    for side, nm in ((1, "WingL"), (-1, "WingR")):
        parts, jj = feather_wing(V(S(side * 0.5, -0.8, 3.2)), 4.8 * k, "mb_sandstone_dk", "mb_glassfang", up=58, back=42,
                                 n=18, side=side, flen=1.7 * k, fw=0.55 * k, droop=(0.9, -1.0), spread=0.25, arm_r=0.03,
                                 layers=((1.0, 0.0), (0.62, 1.0), (0.35, 2.0)))
        for o in parts[1:]:
            if o.data.materials and o["ak_color"] == "mb_sandstone_dk":
                K.set_color(o, "mb_mirror_dull")
        A(parts, nm)
        wj[nm] = jj
    A(surface_lines(body, 5, 24, "glow_whitegold", 0.04, seed=2, lift=0.1, filt=lambda co, n: co.z > 10 and n.z > 0.3,
                    stride=2))
    extra = []
    for nm in ("WingL", "WingR"):
        r_, el, wr, tip = wj[nm]
        extra += [(nm, r_, el, "Chest")]
    rig = A.rig(quad_specs(P, extra=extra))
    for b in rig:
        if b["name"] == "Head":
            b["tail"] = tuple(hc + V(0, 0, 0.6 * hs))
    K.export_asset(A.parts, "The_Mirror_Sphinx", GL, origin="bottom", rig=rig,
                   roblox="Region boss. Rigged (bones). Mirror face + breast medallion (reflective). Glow = brow gem, eye slits, star cracks.")


K.define_material("mb_mirage_skin", "skin", "b3a58c")
K.define_material("mb_silk", "fabric", "d9d3c2", weave=0.015, rough=0.6)
K.define_material("mb_worm_skin", "skin", "8c7a60")
K.define_material("mb_worm_belly", "skin", "b8a888")
K.define_material("mb_hoof", "bone", "3e3630")
K.define_material("mb_rime", "ice", "d8eef5")
K.define_material("mb_frost_cloth", "fabric", "6a7580", weave=0.02)
K.define_material("mb_fur_collar", "fur", "d8d4ca")


def mirage_stalker():
    A = Asm()
    J = human_joints(8.6, sw=0.85, arm_out=14, elbow_bend=30, stoop=1.15, arm_len=1.5, leg_len=1.1, digi=True,
                     knee_bend=6)
    u = J['u']
    body = A(human_body(J, "mb_mirage_skin", build=0.62, belly=0.68, chest=0.98, arm_th=0.8, leg_th=0.95, neck=0.75,
                        lumpy=0.02, seed=8))
    hc = J['head'] + V(0, -0.15 * u, -0.1 * u)
    # long featureless mirror mask (the face shows you the desert behind you), skull wrapped in silk
    hd = head_mesh(V(0, 0, 0), 1.0 * u, "mb_mirror", sockets=0.0, nose=0.1, brow=0.15, jaw=1.8, ears=False)
    for o in hd:
        move(o, scale=(0.78, 1.25, 1.3), rot=(-22, 0, 0), loc=hc)
    A(hd, "Head")
    A(head_wrap(hc + V(0, 0.2 * u, 0.1 * u), 1.0 * u, "mb_silk", "mb_wrap_dk", layers=3, tail=False, seed=4), "Head")
    A(orient(cyl(0.022 * u, 0.5 * u, segs=6, color="glow_amber"), (0, -0.3, 1), hc + V(0, -0.63 * u, 0.05 * u)), "Head")
    # mirror shards grown along the spine like a dorsal crest (they bend the light: the mirage)
    rnd = random.Random(3)
    sp = [J['waist'], J['chest'], J['upchest'], J['neck']]
    for i in range(10):
        t = i / 9
        p = lerp(sp[int(t * 2.99)], sp[int(t * 2.99) + 1], (t * 2.99) % 1.0) + V(0, 0.32 * u, 0.05 * u)
        for sx in ((0,) if i % 2 else (-1, 1)):
            A(shard(p + V(sx * 0.15 * u, 0, 0), nrm(V(sx * 0.4, 1.0, 0.7)), rnd.uniform(0.5, 1.1) * u, 0.07 * u,
                    rnd.choice(("mb_mirror_dull", "mb_mirror", "mb_sandglass")), segs=4, tip=0.4, roll=45))
    # the mirage silk: a long hooded shawl trailing to the ground + tattered strips on arms and waist
    up = J['upchest']
    A(cape(up + V(0, 0.42 * u, 0.3 * u), 1.6 * u, 5.0 * u, "mb_silk", sway=1.3, seed=21, jag=0.5 * u, nx=12, ny=18),
      "UpperTorso")
    for s_, sx, nm in (('L', 1, 'Left'), ('R', -1, 'Right')):
        sh, el, wr = J['sh' + s_], J['el' + s_], J['wr' + s_]
        for k in range(2):
            top = lerp(sh, el, 0.3 + 0.4 * k) + V(sx * 0.05, 0.12 * u, 0)
            A(cape(top, 0.5 * u, (2.0 - 0.5 * k) * u, "mb_silk", sway=0.6, seed=k + sx * 5, jag=0.35 * u,
                   rot=(0, 0, sx * 15), nx=5, ny=10), nm + "UpperArm")
        A(cape(lerp(el, wr, 0.35) + V(0, 0.1 * u, 0), 0.35 * u, 1.6 * u, "mb_silk", sway=0.5, seed=11 + sx, jag=0.3 * u,
               rot=(0, 0, sx * 10), nx=4, ny=9), nm + "LowerArm")
        A(wraps(lerp(el, wr, 0.55), wr, 0.12 * u, 0.09 * u, 5, "mb_wrap_dk", thick=0.03 * u), nm + "LowerArm")
        A(wraps(lerp(sh, el, 0.6), el, 0.15 * u, 0.13 * u, 3, "mb_wrap_dk", thick=0.03 * u), nm + "UpperArm")
    pz = J['pelvis'].z
    A(belt(pz + 0.3 * u, 0.42 * u, 0.32 * u, "leather_dark", center=J['pelvis'], buckle=None, h=0.12 * u), "LowerTorso")
    for k in range(7):
        a = math.radians(-150 + 300 * k / 6)
        top = J['pelvis'] + V(math.sin(a) * 0.42 * u, -math.cos(a) * 0.32 * u, 0.3 * u)
        A(cape(top, 0.3 * u, rnd.uniform(1.0, 1.7) * u, "mb_silk" if k % 2 else "mb_wrap_dk", sway=0.15, seed=30 + k,
               jag=0.25 * u, rot=(0, 0, math.degrees(a)), nx=3, ny=8), "LowerTorso")
    # long three-fingered hands with glass talons; digitigrade feet
    for s_, nm, sx in (('L', 'Left', 1), ('R', 'Right', -1)):
        A(hand(J['wr' + s_], J['armdir' + s_], V(sx, 0, 0.3), 1.25 * u, "mb_mirage_skin", side=sx, curl=40,
               claws="mb_glassfang", claw_len=0.32, finger_len=2.0, fingers=3, fat=0.85), nm + "Hand")
        an, toe = J['an' + s_], J['toe' + s_]
        for k in range(3):
            uu = (k - 1) * 0.16 * u
            p0 = an + V(uu, 0, 0)
            p1 = toe + V(uu * 1.6, 0, 0)
            A(tube([p0, lerp(p0, p1, 0.6) + V(0, 0, 0.04 * u), p1], [0.07 * u, 0.06 * u, 0.045 * u], color="mb_mirage_skin",
                   segs=7, smooth=2), nm + "Foot")
            A(claw(p1, (0, -1, -0.2), 0.22 * u, 0.04 * u, color="obsidian"), nm + "Foot")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Mirage_Stalker", GL, origin="bottom", rig=rig,
                   roblox="R15-style rig, digitigrade legs (LowerLeg = knee->hock). Mirror mask + mirage-silk veils. Glow = eye slit.")


def sand_leviathan_hatchling():
    A = Asm()
    path = [(0.0, 7.2, 0.45), (0.7, 5.8, 0.8), (0.5, 4.2, 1.1), (-0.35, 2.6, 1.32), (0.0, 1.0, 1.5), (0.0, -0.3, 2.0),
            (0.0, -1.3, 3.1), (0.0, -2.0, 4.3), (0.0, -2.8, 5.0), (0.0, -3.55, 4.95)]
    rads = [0.35, 0.85, 1.12, 1.32, 1.5, 1.5, 1.45, 1.4, 1.38, 1.32]
    pts = [V(p) for p in K.smooth_path(path, 3)]
    rr = []
    for i in range(len(path) - 1):
        for k in range(3):
            rr.append(rads[i] * (1 - k / 3) + rads[i + 1] * k / 3)
    rr.append(rads[-1])
    sk = Skel()
    prev = sk.add(pts[0], rr[0] * 0.5)
    for i in range(1, len(pts)):
        ridge = 1.0 if i % 2 else 0.9
        prev = sk.add(pts[i], (rr[i] * ridge, rr[i] * ridge * 0.92), prev)
    body = A(sk.build("mb_worm_skin", lumpy=0.05, seed=2))
    tip = pts[-1]
    fwd = nrm(pts[-1] - pts[-2])
    X, Y, Z = frame(fwd, (0, 0, 1))
    # armour: overlapping fused-glass plates on the back of each segment, scutes underneath
    rnd = random.Random(5)
    for i in range(2, len(pts) - 2, 2):
        p, t = pts[i], nrm(pts[i + 1] - pts[i - 1])
        Xi, Yi, Zi = frame(t, (0, 0, 1))
        r = rr[i]
        for side in (-1, 0, 1):
            ang = side * 0.75
            n = nrm(Zi * math.cos(ang) + Xi * math.sin(ang))
            pl = plate((r * (0.95 if side == 0 else 0.7), r * 0.85, 0.12), (0, 0, 0),
                       color=("mb_glassrock" if side == 0 else "mb_sandstone_dk"), bevel=0.05, curve=40, axis="X")
            basis(pl, p + n * (r * 0.93), nrm(n.cross(t)) * -1, t, n)
            A(pl)
        if i % 4 == 0:
            for side in (-1, 1):
                n = nrm(Zi * 0.5 + Xi * side)
                A(shard(p + n * r * 0.9, nrm(n + t * 0.8), rnd.uniform(0.5, 0.9), 0.1, "mb_glassfang", segs=5))
        bel = plate((r * 1.1, r * 0.7, 0.1), (0, 0, 0), color="mb_worm_belly", bevel=0.04, curve=60, axis="X")
        basis(bel, p - Zi * r * 0.9, Xi, t, -Zi)
        A(bel)
    # the maw: a dark throat ringed by inward-pointing glass teeth, three opening mandibles
    rim = tip + Y * 0.25
    throat = lathe([(0.0, -0.9), (0.4, -0.75), (0.75, -0.35), (0.98, 0.0)], color="soot", segs=24)
    basis(throat, rim, X, Z, -Y)
    A(throat, "Head")
    lip = torus(1.0, 0.16, seg=28, seg2=8, color="mb_worm_belly")
    basis(lip, rim + fwd * 0.02, X, Z, -fwd)
    A(lip, "Head")
    A(sphere(0.32, loc=rim - fwd * 0.75, color="glow_amber", segs=12, rings=8), "Head")     # a swallowed shard, glowing
    for ring, (R, n, L) in enumerate(((0.98, 14, 0.62), (0.7, 11, 0.45), (0.44, 8, 0.3))):
        for k in range(n):
            a = 2 * math.pi * (k + 0.5 * ring) / n
            rd = X * math.cos(a) + Z * math.sin(a)
            base = rim - Y * 0.0 + rd * R - (Y * -0.12 * ring)
            A(shard(base + Y * 0.1 * ring, nrm(-rd * 0.75 - Y * 0.7), L, 0.06, "mb_glassfang", segs=5, tip=0.5), "Head")
    for m in range(3):
        a = 2 * math.pi * m / 3 + math.pi / 2
        rd = X * math.cos(a) + Z * math.sin(a)
        mand = plate((0.9, 1.7, 0.14), (0, 0, 0), color="mb_glassrock", bevel=0.05, curve=50, axis="Y")
        subdivide(mand, 2)
        taper(mand, "Y", 1.0, 0.3, axes="X")
        basis(mand, rim + rd * 1.35 - fwd * 0.2, nrm(rd.cross(fwd)), nrm(fwd + rd * 0.9), nrm(rd - fwd * 0.6))
        A(mand, f"Mandible{m + 1}")
        A(shard(rim + rd * 1.35 + nrm(fwd + rd * 0.9) * 0.9, nrm(fwd * 0.6 - rd * 0.6), 0.45, 0.07, "mb_glassfang", segs=5),
          f"Mandible{m + 1}")
    for k in range(3):                                # eye pits: rows of small amber beads above the maw
        for sx in (-1, 1):
            p = tip + Y * 0.9 * 0 + X * sx * (0.55 + 0.18 * k) + Z * (0.85 - 0.12 * k) - fwd * (0.4 + 0.35 * k)
            A(sphere(0.07 - 0.012 * k, loc=p, color="glow_amber", segs=8, rings=6), "Head")
    nb = 7
    idx = [round(i * (len(pts) - 1) / nb) for i in range(nb + 1)]
    specs = []
    par = None
    names = ["Tail3", "Tail2", "Tail1", "Body3", "Body2", "Body1", "Neck"]
    # root bone at the coiled middle; chain toward the tail and toward the head
    mid = idx[3]
    specs.append(("Body", pts[idx[4]], pts[idx[3]], None))
    specs.append(("Tail1", pts[idx[4]], pts[idx[5]], "Body"))
    specs.append(("Tail2", pts[idx[5]], pts[idx[6]], "Tail1"))
    specs.append(("Tail3", pts[idx[6]], pts[idx[7]], "Tail2"))
    specs.append(("Neck1", pts[idx[3]], pts[idx[2]], "Body"))
    specs.append(("Neck2", pts[idx[2]], pts[idx[1]], "Neck1"))
    specs.append(("Head", pts[idx[1]], pts[idx[0]], "Neck2"))
    # path runs tail(+Y) -> head(-Y); reverse naming so Tail is at +Y
    specs = [("Body", pts[idx[4]], pts[idx[5]], None),
             ("Tail1", pts[idx[4]], pts[idx[3]], "Body"), ("Tail2", pts[idx[3]], pts[idx[1]], "Tail1"),
             ("Tail3", pts[idx[1]], pts[idx[0]], "Tail2"),
             ("Neck1", pts[idx[5]], pts[idx[6]], "Body"), ("Neck2", pts[idx[6]], pts[idx[7]], "Neck1"),
             ("Head", pts[idx[7]], tip + fwd * 0.6, "Neck2")]
    for m in range(3):
        specs.append((f"Mandible{m + 1}", rim, rim + fwd * 1.5, "Head"))
    rig = A.rig(specs)
    K.export_asset(A.parts, "Sand_Leviathan_Hatchling", GL, origin="bottom", rig=rig,
                   roblox="Rigged worm (spine chain + 3 mandible bones). Glow = eye pits.")


# =================================================================================================
# THE FROSTBOUND REACH
# =================================================================================================
def _ram_horn(base, sx, size=1.0, color="horn"):
    c = V(base) - V(0, -0.3 * size, 0.42 * size)
    pts, rads = [], []
    n = 22
    for i in range(n):
        t = i / (n - 1)
        a = -0.45 * math.pi + 1.8 * math.pi * t
        R = 0.5 * size * (1 - 0.35 * t)
        pts.append(c + V(sx * (0.05 + 0.55 * t * t + 0.1 * t) * size, R * math.sin(a), R * math.cos(a)))
        rads.append(size * (0.2 * (1 - t) + 0.04) * (1.0 if i % 2 else 0.9))
    return pts, tube(pts, rads, color=color, segs=12, smooth=2, name="horn")


def rimehorn_ram():
    A = Asm()
    P = {
        'spine': [((0, 1.3, 2.42), (0.5, 0.5)), ((0, 0.6, 2.36), (0.7, 0.7)), ((0, -0.35, 2.33), (0.78, 0.8)),
                  ((0, -1.12, 2.3), (0.64, 0.72))],
        'neck_at': 3,
        'neck': [((0, -1.45, 2.85), (0.44, 0.48)), ((0, -1.7, 3.25), (0.36, 0.38))],
        'head': [((0, -1.95, 3.45), (0.34, 0.33)), ((0, -2.28, 3.3), (0.24, 0.26)), ((0, -2.55, 3.08), (0.16, 0.17))],
        'tail': [((0, 1.75, 2.48), 0.16), ((0, 1.95, 2.3), 0.12), ((0, 2.02, 2.1), 0.05)],
        'fl_at': 3,
        'fl': [((0.42, -0.92, 2.55), (0.32, 0.38)), ((0.47, -1.12, 1.82), (0.24, 0.27)), ((0.44, -1.04, 1.22), (0.14, 0.14)),
               ((0.42, -1.1, 0.62), (0.1, 0.1)), ((0.42, -1.14, 0.26), (0.09, 0.09)), ((0.42, -1.2, 0.1), (0.1, 0.09))],
        'hl_at': 1,
        'hl': [((0.44, 0.85, 2.32), (0.38, 0.48)), ((0.5, 0.6, 1.75), (0.3, 0.35)), ((0.48, 0.5, 1.35), (0.15, 0.16)),
               ((0.44, 0.85, 0.95), (0.11, 0.12)), ((0.42, 0.95, 0.55), (0.09, 0.09)), ((0.42, 0.9, 0.25), (0.085, 0.085)),
               ((0.42, 0.86, 0.1), (0.1, 0.09))],
    }
    body = A(quad_body(P, "mb_ram_fur", lumpy=0.04, seed=6))
    A(quad_tail(P))
    # thick fleece: many wool clumps over the body, darker shanks
    A(wool(body, 210, "mb_ram_fur", 0.17, lambda co, n: co.z > 1.5 and -1.55 < co.y < 1.75, seed=1, flat=0.6))
    A(tufts(body, 60, "fur_grey", 0.22, 0.07, lambda co, n: co.z < 1.4, seed=2, droop=1.0, lift=0.2))
    A(tufts(body, 25, "fur_grey", 0.32, 0.07, lambda co, n: co.y < -2.2 and co.z < 3.15, seed=3, droop=1.5, lift=0.3),
      "Head")                                           # beard
    for key, tag in (('fl', 'F'), ('hl', 'B')):     # cloven hooves
        pp = V(P[key][-1][0])
        for sx, sd in ((1, 'L'), (-1, 'R')):
            for h in (-1, 1):
                hf = lathe([(0.0, 0.0), (0.075, 0.01), (0.07, 0.16), (0.05, 0.2)], color="mb_hoof", segs=10)
                move(hf, scale=(1, 1.3, 1), loc=(sx * pp.x + h * 0.055, pp.y - 0.05, 0.0))
                A(hf, f"Leg{tag}{sd}_Foot")
    for sx in (-1, 1):
        A(eye((sx * 0.25, -2.12, 3.52), 0.05, "glow_ice", lid=True, lid_color="mb_ram_fur", d=(sx * 0.6, -1, 0)), "Head")
        e = cone(0.11, 0.32, segs=8, color="mb_ram_fur")
        move(e, scale=(1, 0.4, 1))
        A(orient(e, (sx, 0.3, -0.25), (sx * 0.33, -1.8, 3.42)), "Head")
        hp, horn = _ram_horn((sx * 0.2, -1.82, 3.72), sx, 1.25)
        A(horn, "Head")
        for j in range(4, len(hp) - 2, 2):          # horn ridges and rime crystals
            A(ring_band(hp[j], hp[j + 1], (0.2 * (1 - j / len(hp)) + 0.04) * 1.25, "bone_dark", thick=0.03), "Head")
        rnd = random.Random(sx + 4)
        for j in range(3, len(hp) - 3, 2):
            p = hp[j]
            for q in range(2):
                d = nrm(V(sx * rnd.uniform(0.2, 1.0), rnd.uniform(-0.6, 0.6), rnd.uniform(0.4, 1.0)))
                A(shard(p + d * 0.12, d, rnd.uniform(0.15, 0.38), 0.04, rnd.choice(("mb_rime", "ice", "frost")), segs=5),
                  "Head")
    A(sphere(1.0, loc=(0, -2.68, 3.08), scale=(0.11, 0.06, 0.07), color="skin_dark", segs=10, rings=6), "Head")
    rig = A.rig(quad_specs(P, tail_bones=1))
    K.export_asset(A.parts, "Rimehorn_Ram", FR, origin="bottom", rig=rig,
                   roblox="Rigged quadruped. Rime-crusted spiral horns ('Rime Horn'). Glow = eyes.")


def ice_wraith():
    A = Asm()
    J = human_joints(7.6, sw=0.95, arm_out=40, elbow_bend=35, stoop=0.25, arm_len=1.25)
    u = J['u']
    # no legs: a tapering spectral trunk of ice that frays into icicle tatters
    sk = Skel()
    p0 = sk.add(J['pelvis'], (0.5 * u, 0.38 * u))
    sk.path(p0, [J['waist'], J['chest'], J['upchest'], J['neck']], [(0.42 * u, 0.32 * u), (0.56 * u, 0.38 * u),
                                                                   (0.62 * u, 0.38 * u), (0.22 * u, 0.22 * u)])
    for s_ in ('L', 'R'):
        cl = sk.path(p0 + 3, [J['clav' + s_]], [(0.24 * u, 0.22 * u)])[0]
        sk.path(cl, [J['sh' + s_], lerp(J['sh' + s_], J['el' + s_], 0.5), J['el' + s_], J['wr' + s_]],
                [(0.2 * u, 0.2 * u), (0.15 * u, 0.15 * u), (0.11 * u, 0.11 * u), (0.07 * u, 0.06 * u)])
    torso = A(sk.build("ice_dark", lumpy=0.03 * u, seed=4))
    # tattered frost robe from the chest down to the ground, frayed into icicles
    A(robe(J['chest'].z, 0.25, 0.62 * u, 1.35 * u, "mb_frost_cloth", folds=11, fold_amp=0.1, segs=44, rings=10,
           depth=0.85, hem_jag=0.9 * u, seed=7), "LowerTorso")
    rnd = random.Random(2)
    for k in range(26):
        a = 2 * math.pi * k / 26 + rnd.uniform(-0.1, 0.1)
        r = 1.33 * u * rnd.uniform(0.92, 1.02)
        base = V(math.cos(a) * r, math.sin(a) * r * 0.85, rnd.uniform(0.55, 1.6))
        A(orient(cone(rnd.uniform(0.09, 0.16), rnd.uniform(0.6, 1.5), segs=6, color=rnd.choice(("ice", "mb_rime", "ice_dark"))),
                 (0, 0, -1), base), "LowerTorso")
    # hood with a dark void face and two ice-blue eyes; a frost mantle
    hc = J['head']
    A(sphere(0.34 * u, loc=hc + V(0, 0.05 * u, 0), color="void", segs=16, rings=10), "Head")
    A(hood(hc + V(0, 0.05 * u, 0.05 * u), 1.2 * u, "mb_frost_cloth", depth=1.15, peak=0.5), "Head")
    for sx in (-1, 1):
        A(eye(hc + V(sx * 0.14 * u, -0.27 * u, 0.02 * u), 0.05 * u, "glow_ice"), "Head")
    A(robe(J['neck'].z + 0.1 * u, J['chest'].z - 0.1 * u, 0.4 * u, 1.05 * u, "mb_frost_cloth", folds=9, fold_amp=0.06,
           segs=36, rings=5, depth=0.8, hem_jag=0.35 * u, seed=3), "UpperTorso")
    for co, nm in surf_pts(torso, 20, lambda co, n: n.z > 0.4 and co.z > J['chest'].z, seed=3, min_dist=0.3 * u):
        A(shard(co, nrm(nm + V(0, 0.3, 0.4)), rnd.uniform(0.3, 0.7) * u, 0.05 * u, "mb_rime", segs=5))
    # frozen-feather wings: ragged ice feathers on a dark arm
    wj = {}
    for side, nm in ((1, "WingL"), (-1, "WingR")):
        def ice_feather(p, fd, L, w, i, Z, side=side):
            o = blade([(0, -w * 0.4), (L * 0.55, -w * 0.5), (L * 0.85, -w * 0.15), (L, 0.0), (L * 0.6, w * 0.45),
                       (0, w * 0.35)], thickness=w * 0.12, spine=0.0, flat=0.5,
                      color=("ice", "mb_rime", "ice_dark")[i % 3])
            Y = Z.cross(fd).normalized()
            basis(o, p, fd, Y, Z)
            return [o]
        parts, jj = feather_wing(J['upchest'] + V(side * 0.35 * u, 0.4 * u, 0.1 * u), 6.0 * u, "ice_dark", up=35,
                                 back=40, n=13, side=side, flen=2.2 * u, fw=0.42 * u, feather_fn=ice_feather,
                                 droop=(0.6, -1.0), spread=0.4)
        A(parts, nm)
        wj[nm] = jj
    human_hands(A, J, "ice_dark", size=1.15, curl=30, claws="ice", claw_len=0.22, fat=0.8, finger_len=1.5)
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        A(wraps(lerp(J['el' + s_], J['wr' + s_], 0.3), J['wr' + s_], 0.13 * u, 0.09 * u, 4, "mb_frost_cloth",
                thick=0.035 * u), nm + "LowerArm")
    specs = [(n, h, t, p) for (n, h, t, p) in r15_specs(J) if "Leg" not in n and "Foot" not in n]
    for nm in ("WingL", "WingR"):
        r_, el, wr, tip = wj[nm]
        specs += [(nm, r_, el, "UpperTorso"), (nm + "2", el, tip, nm)]
    rig = A.rig(specs)
    K.export_asset(A.parts, "Ice_Wraith", FR, origin="bottom", rig=rig,
                   roblox="Floating wraith (hover ~0.5 studs). Rig: torso/arms/head + 2-bone wings. Glow = eyes.")


def aurora_fox():
    A = Asm()
    P = {
        'spine': [((0, 0.95, 1.62), (0.3, 0.3)), ((0, 0.65, 1.58), (0.36, 0.36)), ((0, 0.1, 1.6), (0.32, 0.3)),
                  ((0, -0.45, 1.56), (0.38, 0.42)), ((0, -0.85, 1.52), (0.34, 0.4))],
        'neck_at': 4,
        'neck': [((0, -1.08, 1.85), (0.27, 0.3)), ((0, -1.3, 2.12), (0.22, 0.23))],
        'head': [((0, -1.48, 2.2), (0.25, 0.22)), ((0, -1.72, 2.12), (0.15, 0.13)), ((0, -1.95, 2.06), (0.08, 0.075))],
        'tail': [((0, 1.25, 1.65), 0.2), ((0, 1.75, 1.6), 0.36), ((0, 2.3, 1.75), 0.38), ((0, 2.75, 2.05), 0.3),
                 ((0, 3.05, 2.4), 0.18), ((0, 3.15, 2.65), 0.04)],
        'tail_sub': 3,
        'fl_at': 3,
        'fl': [((0.25, -0.75, 1.7), (0.2, 0.25)), ((0.28, -0.92, 1.25), (0.19, 0.21)), ((0.27, -0.78, 0.9), (0.13, 0.13)),
               ((0.26, -0.85, 0.4), (0.085, 0.085)), ((0.26, -0.88, 0.15), (0.08, 0.08)), ((0.26, -1.0, 0.07), (0.1, 0.07))],
        'hl_at': 1,
        'hl': [((0.27, 0.68, 1.55), (0.25, 0.33)), ((0.31, 0.5, 1.15), (0.21, 0.26)), ((0.3, 0.42, 0.88), (0.13, 0.14)),
               ((0.28, 0.65, 0.58), (0.1, 0.1)), ((0.27, 0.85, 0.32), (0.08, 0.08)), ((0.27, 0.8, 0.14), (0.075, 0.075)),
               ((0.27, 0.7, 0.07), (0.1, 0.07))],
    }
    body = A(quad_body(P, "mb_fox_fur", lumpy=0.015, seed=9))
    tail = A(quad_tail(P))
    A(tufts(tail, 170, "mb_fox_fur", 0.34, 0.1, lambda co, n: co.y > 1.2, seed=1, droop=0.0, lift=0.4, flat=0.5,
            back=(0, 1, 0.3)))
    A(tufts(body, 90, "mb_fox_fur", 0.26, 0.08, lambda co, n: -1.45 < co.y < -0.7 and co.z > 1.2, seed=2, droop=0.5,
            lift=0.35))
    A(tufts(body, 60, "mb_fox_fur_dk", 0.18, 0.06, lambda co, n: n.z > 0.5 and -0.8 < co.y < 1.1, seed=3, droop=0.1,
            lift=0.15))
    A(tufts(body, 24, "mb_fox_fur", 0.2, 0.06, lambda co, n: co.y < -1.45 and abs(co.x) > 0.12 and co.z < 2.2, seed=4,
            droop=0.2, lift=0.4, back=(0, 0.5, 0)), "Head")
    # aurora: glowing streaks down the spine and along the tail, light-tipped tail
    spine_line = [V(0, -1.2, 2.18), V(0, -0.8, 1.98), V(0, -0.2, 1.93), V(0, 0.5, 1.96), V(0, 1.0, 1.92)]
    A(tube(spine_line, [0.012, 0.03, 0.035, 0.03, 0.01], color="glow_aurora", segs=6, smooth=3))
    tl = [V(p) for p, r in P['tail']]
    for sx in (-1, 0, 1):
        pts = [p + V(sx * 0.18, 0, 0.25 if sx == 0 else 0.12) for p in tl[1:]]
        A(tube(pts, [0.02, 0.035, 0.035, 0.025, 0.01], color="glow_aurora", segs=6, smooth=3), "Tail3")
    A(sphere(0.14, loc=tl[-2] + V(0, 0.1, 0.18), color="glow_aurora", segs=10, rings=6), "Tail3")
    for sx in (-1, 1):
        A(eye((sx * 0.13, -1.66, 2.27), 0.04, "glow_aurora", lid=True, lid_color="mb_fox_fur", d=(sx * 0.4, -1, 0)), "Head")
        e = cone(0.15, 0.42, segs=10, color="mb_fox_fur")
        move(e, scale=(1, 0.35, 1))
        A(orient(e, (sx * 0.3, 0.25, 1.0), (sx * 0.15, -1.42, 2.36)), "Head")
        ei = cone(0.1, 0.3, segs=8, color="mb_fox_fur_dk")
        move(ei, scale=(1, 0.25, 1))
        A(orient(ei, (sx * 0.3, 0.25, 1.0), (sx * 0.15, -1.46, 2.38)), "Head")
    A(sphere(1.0, loc=(0, -2.02, 2.07), scale=(0.05, 0.04, 0.04), color="rubber", segs=10, rings=6), "Head")
    for key, tag in (('fl', 'F'), ('hl', 'B')):
        pp = P[key][-1][0]
        for sx, sd in ((1, 'L'), (-1, 'R')):
            paw(A, (sx * pp[0], pp[1] - 0.03, 0.04), 0.17, "mb_fox_fur", "bone_dark", bone=f"Leg{tag}{sd}_Foot",
                claw_len=0.3)
    rig = A.rig(quad_specs(P, tail_bones=3))
    K.export_asset(A.parts, "Aurora_Fox", FR, origin="bottom", rig=rig,
                   roblox="Rigged quadruped. Glow = aurora streaks + eyes (one _Glow mesh, glow_aurora).")


def frozen_legionary():
    A = Asm()
    J = human_joints(6.0, sw=1.05, arm_out=24, elbow_bend=30, stoop=0.12)
    u = J['u']
    body = A(human_body(J, "mb_coat_grey", build=1.08, belly=1.05, chest=1.05, arm_th=1.15, leg_th=1.1, lumpy=0.02, seed=1))
    hc = J['head']
    A(head_mesh(hc, 0.95 * u, "mb_hollow_skin", ears=False), "Head")
    # gas mask with round lenses and a filter snout; brodie-style steel helmet
    mask = sphere(0.5, segs=20, rings=12, color="rubber", scale=(0.78, 0.6, 0.85))
    move(mask, loc=hc + V(0, -0.2 * u, -0.08 * u))
    A(mask, "Head")
    for sx in (-1, 1):
        lp = hc + V(sx * 0.17 * u, -0.47 * u, 0.06 * u)
        A(orient(torus(0.1 * u, 0.03 * u, seg=16, seg2=6, color="mb_frost_metal"), (sx * 0.25, -1, 0), lp), "Head")
        A(orient(cyl(0.09 * u, 0.03 * u, segs=16, color="glow_ice"), (sx * 0.25, -1, 0), lp + V(0, 0.01, 0)), "Head")
    fp = hc + V(0, -0.5 * u, -0.25 * u)
    A(orient(cyl(0.13 * u, 0.25 * u, segs=16, color="mb_frost_metal"), (0, -1, -0.5), fp), "Head")
    A(orient(cyl(0.1 * u, 0.04 * u, segs=16, color="steel_dark"), (0, -1, -0.5), fp + nrm(V(0, -1, -0.5)) * 0.13 * u),
      "Head")
    helm = lathe([(0.0, 0.32), (0.25, 0.3), (0.42, 0.18), (0.5, 0.02), (0.68, -0.02), (0.7, -0.05), (0.5, -0.04),
                  (0.0, -0.04)], color="mb_frost_metal", segs=28)
    move(helm, scale=(u, u * 1.05, u), loc=hc + V(0, 0.02 * u, 0.24 * u), rot=(4, 0, 0))
    A(helm, "Head")
    rnd = random.Random(4)
    for k in range(16):                                    # icicles hanging off the helmet brim
        a = 2 * math.pi * k / 16
        p = hc + V(math.cos(a) * 0.66 * u, math.sin(a) * 0.7 * u + 0.02 * u, 0.17 * u)
        A(orient(cone(0.035 * u, rnd.uniform(0.1, 0.3) * u, segs=5, color="ice"), (0, 0, -1), p), "Head")
    # greatcoat skirt, belt, crossed straps, pouches, collar
    A(robe(J['waist'].z, J['kn' + 'L'].z - 0.25 * u, 0.56 * u, 0.95 * u, "mb_coat_grey", folds=9, fold_amp=0.06,
           segs=36, rings=8, depth=0.78, hem_jag=0.12 * u, seed=4, open_front=0.25), "LowerTorso")
    A(belt(J['waist'].z, 0.56 * u, 0.4 * u, "leather_dark", center=J['waist'] + V(0, 0.0, 0), buckle="mb_frost_metal",
           h=0.16 * u), "LowerTorso")
    for sx in (-1, 1):
        A(box((0.24 * u, 0.14 * u, 0.22 * u), loc=J['waist'] + V(sx * 0.32 * u, -0.42 * u, -0.02 * u),
              color="leather_dark", bevel=0.03 * u), "LowerTorso")
        A(strap([J['upchest'] + V(sx * 0.42 * u, -0.38 * u, 0.25 * u), J['chest'] + V(0, -0.47 * u, 0),
                 J['waist'] + V(-sx * 0.4 * u, -0.4 * u, 0.0)], 0.07 * u, "leather_dark"), "UpperTorso")
    A(torus(0.38 * u, 0.13 * u, seg=24, seg2=8, color="mb_coat_grey", loc=J['neck'] + V(0, 0, 0.02 * u)), "UpperTorso")
    for k in range(4):                                     # brass buttons
        A(sphere(0.045 * u, loc=J['chest'] + V(0.14 * u, -0.45 * u, 0.25 * u - k * 0.25 * u), color="brass", segs=8,
                 rings=5), "UpperTorso")
    # backpack with the Avalanche Core
    bp = J['chest'] + V(0, 0.55 * u, 0.05 * u)
    A(box((0.85 * u, 0.4 * u, 0.95 * u), loc=bp, color="canvas", bevel=0.06 * u), "UpperTorso")
    A(orient(cyl(0.16 * u, 0.8 * u, segs=16, color="glow_ice"), (1, 0, 0), bp + V(0, 0.28 * u, 0.55 * u)), "UpperTorso")
    for sx in (-1, 1):
        A(orient(cyl(0.2 * u, 0.08 * u, segs=16, color="mb_frost_metal"), (1, 0, 0), bp + V(sx * 0.42 * u, 0.28 * u, 0.55 * u)),
          "UpperTorso")
    # frost crust on the shoulders and arms
    for co, nm in surf_pts(body, 30, lambda co, n: n.z > 0.5 and co.z > J['chest'].z, seed=2, min_dist=0.18 * u):
        A(orient(chunk(0.13 * u, color=rnd.choice(("mb_rime", "frost", "snow")), seed=rnd.randint(0, 50), cuts=4,
                       scale=(1.3, 1.3, 0.5)), nm, co))
    human_hands(A, J, "leather_dark", size=1.08, curl=55, fat=1.05)
    for s_, nm in (('L', 'Left'), ('R', 'Right')):
        A(boot(J['an' + s_], 1.05 * u, "leather_dark", "rubber", top=0.75, cuff="mb_frost_metal"), nm + "Foot")
        A(ring_band(lerp(J['el' + s_], J['wr' + s_], 0.85), J['wr' + s_], 0.13 * u, "mb_coat_grey", thick=0.05 * u),
          nm + "LowerArm")
        for k in range(3):
            A(orient(cone(0.03 * u, rnd.uniform(0.12, 0.25) * u, segs=5, color="ice"), (0, 0, -1),
                     lerp(J['el' + s_], J['wr' + s_], 0.3 + 0.2 * k) + V(0, 0.08 * u, -0.1 * u)), nm + "LowerArm")
    # old-world rifle with bayonet, held low in the right hand
    grip = J['wrR'] + J['armdirR'] * 0.15 * u
    rd = nrm(V(0.05, -1, 0.15))
    X, Y, Z = frame(rd)
    stock = box((0.12 * u, 1.2 * u, 0.22 * u), color="wood_dark", bevel=0.03 * u)
    basis(stock, grip + rd * 0.1 * u, X, Y, Z)
    A(stock, "RightHand")
    A(orient(cyl(0.05 * u, 1.9 * u, segs=10, color="steel_dark"), rd, grip + rd * 1.35 * u + Z * 0.06 * u), "RightHand")
    A(orient(box((0.1 * u, 0.35 * u, 0.12 * u), color="steel_dark"), Z, grip + rd * 0.55 * u + Z * 0.12 * u),
      "RightHand")
    bay = blade([(0, -0.03), (0.6, -0.05), (0.75, 0.0), (0.6, 0.03), (0, 0.03)], thickness=0.025, color="mb_frost_metal")
    move(bay, scale=(u, u, u))
    basis(bay, grip + rd * 2.25 * u + Z * 0.02 * u, rd, Z, X)
    A(bay, "RightHand")
    A(orient(cone(0.03 * u, 0.25 * u, segs=5, color="ice"), (0, 0, -1), grip + rd * 1.6 * u - Z * 0.05 * u), "RightHand")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Frozen_Legionary", FR, origin="bottom", rig=rig,
                   roblox="R15-style rig. Old-world soldier frozen in the pass. Glow = mask lenses + Avalanche Core pack.")


def avalanche_golem():
    A = Asm()
    rnd = random.Random(31)
    J = {'pelvis': V(0, 0.4, 4.6), 'waist': V(0, 0.3, 5.8), 'neck': V(0, -0.6, 8.9), 'headtop': V(0, -1.4, 10.2)}
    for s, sx in (('L', 1), ('R', -1)):
        J['sh' + s] = V(sx * 2.8, -0.2, 8.0)
        J['el' + s] = V(sx * 3.5, -0.6, 5.4)
        J['wr' + s] = V(sx * 3.7, -1.1, 2.6)
        J['tip' + s] = V(sx * 3.7, -1.3, 0.9)
        J['hip' + s] = V(sx * 1.3, 0.5, 4.3)
        J['kn' + s] = V(sx * 1.5, 0.0, 2.5)
        J['an' + s] = V(sx * 1.5, 0.3, 0.9)
        J['toe' + s] = V(sx * 1.5, -0.9, 0.3)

    def st(r, loc, sc=(1, 1, 1), bone=None, color="mb_bluestone", seed=0, cuts=7):
        return A(chunk(r, loc, color=color, seed=seed, cuts=cuts, scale=sc, jitter=0.14), bone)

    def snow(r, loc, sc=(1, 1, 1), bone=None, seed=0):
        ob = rock(r, seed=seed, color="mb_snowpack", subdiv=3, jitter=0.12)
        return A(move(ob, scale=sc, loc=loc), bone)
    torso = st(2.3, (0, 0.2, 7.0), (1.25, 0.95, 0.95), "UpperTorso", seed=3, cuts=9)
    st(1.5, (0, 0.4, 5.1), (1.15, 0.9, 0.75), "LowerTorso", seed=4, color="stone_dark")
    snow(2.0, (0, 0.9, 8.4), (1.35, 0.85, 0.55), "UpperTorso", seed=5)            # snow cornice on the back
    st(0.85, (0, -1.0, 9.2), (1.0, 0.95, 0.85), "Head", seed=6)
    snow(0.8, (0, -0.9, 9.8), (1.15, 1.0, 0.5), "Head", seed=7)                  # snow brow
    for sx in (-1, 1):
        A(eye((sx * 0.35, -1.78, 9.25), 0.13, "glow_ice"), "Head")
    for s, sx, nm in (('L', 1, 'Left'), ('R', -1, 'Right')):
        st(1.25, J['sh' + s] + V(0, 0.1, 0.1), (1.0, 0.9, 0.9), nm + "UpperArm", seed=10 + sx)
        snow(1.1, J['sh' + s] + V(sx * 0.1, 0.2, 0.9), (1.1, 1.0, 0.5), nm + "UpperArm", seed=12 + sx)
        st(0.95, lerp(J['sh' + s], J['el' + s], 0.55), (0.9, 0.85, 1.3), nm + "UpperArm", seed=14 + sx, color="stone_dark")
        st(1.25, lerp(J['el' + s], J['wr' + s], 0.5), (0.95, 0.95, 1.35), nm + "LowerArm", seed=16 + sx)
        st(1.15, J['wr' + s] + V(0, -0.1, -0.7), (1.0, 1.05, 0.9), nm + "Hand", seed=18 + sx, color="stone_dark")
        st(0.85, lerp(J['hip' + s], J['kn' + s], 0.5), (1.0, 1.0, 1.25), nm + "UpperLeg", seed=20 + sx, color="stone_dark")
        st(0.95, lerp(J['kn' + s], J['an' + s], 0.5), (1.0, 1.0, 1.1), nm + "LowerLeg", seed=22 + sx)
        st(0.9, J['an' + s] + V(0, -0.35, -0.4), (1.0, 1.35, 0.5), nm + "Foot", seed=24 + sx, color="stone_dark")
        for jn, bn in ((J['el' + s], nm + "LowerArm"), (J['kn' + s], nm + "LowerLeg"), (J['wr' + s], nm + "Hand")):
            A(move(rock(0.6, seed=int(jn.z * 5) & 63, color="mb_snowpack", subdiv=2, jitter=0.15), loc=jn), bn)
        for k in range(6):                                  # icicles under the forearms
            p = lerp(J['el' + s], J['wr' + s], 0.15 + 0.13 * k) + V(0, 0.3, -0.75)
            A(orient(cone(rnd.uniform(0.1, 0.18), rnd.uniform(0.5, 1.1), segs=6, color=rnd.choice(("ice", "mb_rime"))),
                     (0, 0, -1), p), nm + "LowerArm")
        for k in range(4):                                  # ice knuckles
            uu = (k - 1.5) / 1.5
            A(shard(J['wr' + s] + V(sx * 0.2 + uu * 0.4, -0.9, -0.95), (0, -1, -0.4), rnd.uniform(0.4, 0.7), 0.14,
                    "ice", segs=5), nm + "Hand")
    for k in range(12):                                     # ice spires out of the back
        d = nrm(V(rnd.uniform(-0.6, 0.6), 1.0, rnd.uniform(0.6, 1.6)))
        A(shard(V(rnd.uniform(-1.8, 1.8), 1.1, rnd.uniform(6.5, 8.8)), d, rnd.uniform(1.2, 2.8), rnd.uniform(0.22, 0.4),
                rnd.choice(("ice", "ice_dark", "mb_rime")), segs=6, roll=rnd.uniform(0, 60)), "UpperTorso")
    core = V(0, -1.75, 7.0)                                 # Avalanche Core in a fractured chest
    A(sphere(0.6, loc=core, color="glow_ice", segs=16, rings=10), "UpperTorso")
    for k in range(7):
        a = 2 * math.pi * k / 7
        A(shard(core + V(math.cos(a) * 0.8, 0.3, math.sin(a) * 0.8), V(math.cos(a), -0.8, math.sin(a)), 0.9, 0.14, "ice",
                segs=5), "UpperTorso")
    A(surface_lines(torso, 5, 18, "glow_ice", 0.04, seed=8, lift=0.1, filt=lambda co, n: n.y < -0.5 and abs(co.x) < 1.6),
      "UpperTorso")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Avalanche_Golem", FR, origin="bottom", rig=rig,
                   roblox="R15-style rig; stone/snow/ice chunks rigid per bone. Glow = Avalanche Core + eyes (glow_ice).")


def captain_hoarfrost():
    A = Asm()
    H = 26.0
    J = human_joints(H, sw=1.12, arm_out=28, elbow_bend=34, stoop=0.08)
    u = J['u']
    body = A(human_body(J, "mb_coat_navy", build=1.15, belly=1.15, chest=1.08, arm_th=1.15, leg_th=1.05, lumpy=0.01,
                        seed=2))
    hc = J['head']
    A(head_mesh(hc, 0.98 * u, "mb_hollow_skin", gaunt=0.6, sockets=1.2, brow=1.4), "Head")
    for sx in (-1, 1):
        A(eye(hc + V(sx * 0.17 * u, -0.38 * u, 0.08 * u), 0.05 * u, "glow_ice"), "Head")
    rnd = random.Random(9)
    for k in range(34):                                    # frozen beard: ice shards hanging from the jaw
        a = math.radians(rnd.uniform(-80, 80))
        p = hc + V(math.sin(a) * 0.33 * u, -math.cos(a) * 0.32 * u - 0.05 * u, -0.22 * u + rnd.uniform(-0.05, 0.08) * u)
        d = nrm(V(math.sin(a) * 0.2, -0.25, -1.0))
        A(shard(p, d, rnd.uniform(0.35, 0.75) * u, rnd.uniform(0.04, 0.07) * u,
                rnd.choice(("mb_rime", "frost", "ice")), segs=5, tip=0.5), "Head")
    for sx in (-1, 1):                                     # frosted moustache
        A(tube([hc + V(sx * 0.03 * u, -0.5 * u, -0.1 * u), hc + V(sx * 0.2 * u, -0.48 * u, -0.15 * u),
                hc + V(sx * 0.32 * u, -0.38 * u, -0.28 * u)], [0.05 * u, 0.045 * u, 0.015 * u], color="mb_rime", segs=8,
               smooth=3), "Head")
    # tricorn hat with brass trim and icicles
    hat_c = hc + V(0, 0.02 * u, 0.42 * u)
    A(lathe([(0.0, 0.0), (0.4, 0.0), (0.42, 0.12), (0.36, 0.3), (0.0, 0.34)], loc=hat_c, color="mb_coat_navy", segs=24,
            scale=(u, u, u)), "Head")
    brim_pts = []
    for k in range(3):                                     # three upturned brim walls
        a0 = math.radians(90 + 120 * k)
        pts = []
        for j in range(7):
            a = a0 - math.radians(60) + math.radians(120) * j / 6
            pts.append(hat_c + V(math.cos(a) * 0.72 * u, math.sin(a) * 0.72 * u, 0.05 * u + 0.18 * u * (1 - abs(j - 3) / 3)))
        brim_pts.append(pts)
        A(tube(pts, 0.07 * u, color="mb_coat_navy", segs=8, flat=2.2, smooth=2), "Head")
        A(tube([p + V(0, 0, 0.13 * u) for p in pts], 0.025 * u, color="mb_old_brass", segs=6, smooth=2), "Head")
    A(cyl(0.68 * u, 0.06 * u, loc=hat_c + V(0, 0, 0.02 * u), color="mb_coat_navy", segs=3, rot=(0, 0, 90),
          scale=(1, 1, 1)), "Head")
    for k in range(10):
        pts = brim_pts[k % 3]
        p = pts[1 + (k * 2) % 5]
        A(orient(cone(0.04 * u, rnd.uniform(0.15, 0.35) * u, segs=5, color="ice"), (0, 0, -1), p - V(0, 0, 0.05 * u)), "Head")
    # long captain's coat: tails to the shins, fur collar, epaulettes with fringe, brass buttons, sash
    A(robe(J['waist'].z + 0.1 * u, 1.1 * u, 0.6 * u, 1.25 * u, "mb_coat_navy", folds=10, fold_amp=0.06, segs=44,
           rings=10, depth=0.82, hem_jag=0.15 * u, seed=5, open_front=0.35), "LowerTorso")
    A(torus(0.45 * u, 0.2 * u, seg=26, seg2=10, color="mb_fur_collar", loc=J['neck'] + V(0, 0.02 * u, -0.05 * u)),
      "UpperTorso")
    A(tufts(A.parts[-1], 50, "mb_fur_collar", 0.25 * u, 0.06 * u, seed=4, droop=0.8, lift=0.4), "UpperTorso")
    A(belt(J['waist'].z + 0.05 * u, 0.6 * u, 0.44 * u, "leather_dark", center=J['waist'], buckle="mb_old_brass",
           h=0.2 * u), "LowerTorso")
    A(strap([J['upchest'] + V(0.55 * u, -0.38 * u, 0.2 * u), J['chest'] + V(0, -0.5 * u, -0.05 * u),
             J['waist'] + V(-0.5 * u, -0.38 * u, -0.1 * u)], 0.16 * u, "cloth_red", thick=0.04 * u), "UpperTorso")
    for k in range(6):
        for sx in (-1, 1):
            A(sphere(0.05 * u, loc=J['chest'] + V(sx * 0.22 * u, -0.46 * u, 0.4 * u - k * 0.22 * u), color="mb_old_brass",
                     segs=8, rings=5), "UpperTorso")
    for s_, sx, nm in (('L', 1, 'Left'), ('R', -1, 'Right')):
        sh = J['sh' + s_]
        ep = sphere(1.0, segs=18, rings=8, color="mb_old_brass", scale=(0.38 * u, 0.34 * u, 0.1 * u))
        A(move(ep, rot=(0, sx * -22, 0), loc=sh + V(0, 0, 0.25 * u)), nm + "UpperArm")
        for k in range(11):
            a = math.radians(-90 + 180 * k / 10)
            p = sh + V(sx * (0.0 + math.cos(a) * 0.36) * u, math.sin(a) * 0.32 * u, 0.2 * u)
            A(tube([p, p + V(sx * 0.06 * u, 0, -0.32 * u)], 0.025 * u, color="gold", segs=5), nm + "UpperArm")
        A(ring_band(lerp(J['el' + s_], J['wr' + s_], 0.82), J['wr' + s_], 0.15 * u, "mb_fur_collar", thick=0.06 * u),
          nm + "LowerArm")
        A(boot(J['an' + s_], 1.05 * u, "leather_dark", "rubber", top=1.0, cuff="mb_old_brass"), nm + "Foot")
    human_hands(A, J, "mb_hollow_skin", size=1.05, curl=55, fat=1.05)
    # Hoarfrost Compass on the chest (glowing needle)
    cp = J['chest'] + V(-0.32 * u, -0.5 * u, 0.15 * u)
    A(orient(cyl(0.18 * u, 0.06 * u, segs=24, color="mb_old_brass"), (0, -1, 0.1), cp), "UpperTorso")
    A(orient(slab([(-0.025, 0), (0, -0.14), (0.025, 0), (0, 0.14)], 0.01, color="glow_ice", scale=(u, u, u)), (0, -1, 0.1),
             cp + V(0, -0.04 * u, 0)), "UpperTorso")
    # ship's wheel, frozen to the left hand
    wl = J['wrL'] + J['armdirL'] * 0.3 * u + V(0.25 * u, -0.55 * u, 0)
    wd = nrm(V(1, -0.35, 0.05))
    A(orient(torus(1.25 * u, 0.09 * u, seg=36, seg2=8, color="wood_dark"), wd, wl), "LeftHand")
    A(orient(torus(0.35 * u, 0.1 * u, seg=20, seg2=8, color="mb_old_brass"), wd, wl), "LeftHand")
    X, Y, Z = frame(wd, (0, 0, 1))
    for k in range(8):
        a = 2 * math.pi * k / 8
        r = X * math.cos(a) + Z * math.sin(a)
        A(tube([wl + r * 0.3 * u, wl + r * 1.25 * u, wl + r * 1.75 * u], [0.07 * u, 0.06 * u, 0.075 * u],
               color="wood_dark", segs=8), "LeftHand")
        A(sphere(0.09 * u, loc=wl + r * 1.75 * u, color="wood", segs=10, rings=6), "LeftHand")
    for k in range(8):
        a = rnd.uniform(0, 6.28)
        r = X * math.cos(a) + Z * math.sin(a)
        A(orient(chunk(0.2 * u, color="mb_rime", seed=k, cuts=4), r, wl + r * 1.2 * u), "LeftHand")
    # Hoarfrost Sabre in the right hand
    grip = J['wrR'] + J['armdirR'] * 0.18 * u
    sd = nrm(V(-0.25, -0.75, -0.6))
    X, Y, Z = frame(sd)
    sab = blade([(0, -0.12), (1.6, -0.2), (2.8, -0.2), (3.5, -0.05), (3.7, 0.12), (2.4, 0.13), (0, 0.1)],
                thickness=0.07, spine=0.1, flat=0.35, color="mb_frost_metal")
    move(sab, scale=(u, u, u))
    basis(sab, grip + sd * 0.25 * u, sd, Z, X)
    A(sab, "RightHand")
    A(orient(torus(0.22 * u, 0.04 * u, seg=18, seg2=6, color="mb_old_brass", arc=200), Z, grip + sd * 0.0), "RightHand")
    A(orient(box((0.08 * u, 0.5 * u, 0.12 * u), color="mb_old_brass"), sd, grip + sd * 0.22 * u), "RightHand")
    for k in range(5):
        A(shard(grip + sd * (0.9 + 0.55 * k) * u, nrm(Z + sd * 0.4), rnd.uniform(0.15, 0.3) * u, 0.03 * u, "mb_rime",
                segs=5), "RightHand")
    # rime crust on shoulders, hat and coat; icicles from the coat hem
    for co, nm in surf_pts(body, 40, lambda co, n: n.z > 0.45 and co.z > J['chest'].z, seed=6, min_dist=0.25 * u):
        A(orient(chunk(0.14 * u, color=rnd.choice(("mb_rime", "frost", "snow")), seed=rnd.randint(0, 60), cuts=4,
                       scale=(1.4, 1.4, 0.5)), nm, co))
    for k in range(28):
        a = 2 * math.pi * k / 28
        p = V(math.cos(a) * 1.22 * u, math.sin(a) * 1.22 * u * 0.82, 1.15 * u + rnd.uniform(-0.05, 0.05) * u)
        A(orient(cone(0.05 * u, rnd.uniform(0.2, 0.55) * u, segs=5, color="ice"), (0, 0, -1), p), "LowerTorso")
    rig = A.rig(r15_specs(J))
    K.export_asset(A.parts, "Captain_Hoarfrost", FR, origin="bottom", rig=rig,
                   roblox="Region boss (26 studs). R15-style rig. Ship's wheel (L hand), Hoarfrost Sabre (R hand), compass. Glow = eyes + compass needle.")


BUILDERS = [
    ("Glass_backed_Wolf", glass_backed_wolf),
    ("Mirage_Stalker", mirage_stalker),
    ("Shard_Golem", shard_golem),
    ("Sand_Leviathan_Hatchling", sand_leviathan_hatchling),
    ("Sunscorched_Hollowed", sunscorched_hollowed),
    ("The_Mirror_Sphinx", mirror_sphinx),
    ("Rimehorn_Ram", rimehorn_ram),
    ("Ice_Wraith", ice_wraith),
    ("Aurora_Fox", aurora_fox),
    ("Frozen_Legionary", frozen_legionary),
    ("Avalanche_Golem", avalanche_golem),
    ("Captain_Hoarfrost", captain_hoarfrost),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
