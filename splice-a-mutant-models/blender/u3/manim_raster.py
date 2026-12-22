"""
Fast preview clips: Blender poses the rig, a small flat-shaded painter's renderer (numpy + PIL) draws it.
Cycles with one shared thread is far too slow for thousands of frames; the contact sheets stay Cycles.

    python u3/manim_raster.py OUT_DIR Body [--res 360] [--fps 15]
        OUT_DIR/<Body>/clip/f_####.png + captions.json   (manim_video.py adds the captions and encodes)

Every animation plays in a row: loops run at least 1.2 s, one-shots hold their last pose 0.3 s.
Walk and Run slide the checker floor at walkSpeed / runSpeed (1 square = 1 stud), so foot sliding shows.
"""
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import manim_core as K  # noqa: E402
import manim_gens as G  # noqa: E402
import manim_preview as MP  # noqa: E402
import common as C  # noqa: E402

SUN = Vector((0.45, 0.32, -0.83)).normalized()       # light travels this way (Blender, Z up)
LOOK = Vector((0.72, 0.6, -0.34)).normalized()       # camera looks this way
BG = (28, 33, 43)
FLOOR = ((92, 107, 102), (74, 87, 84))


def arg(name, default):
    if name in sys.argv:
        return type(default)(sys.argv[sys.argv.index(name) + 1])
    return default


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


class Mesh:
    """one object: local vertices, triangles, a colour and alpha per triangle, a 'neon' flag per triangle"""

    def __init__(self, core, ob):
        me = ob.data
        me.calc_loop_triangles()
        self.ob = ob
        self.v = np.array([v.co[:] for v in me.vertices], dtype=np.float64)
        tris = me.loop_triangles
        self.t = np.array([tr.vertices[:] for tr in tris], dtype=np.int32).reshape(-1, 3)
        pal = {n: hexrgb(h) for n, h in core.PALETTE}
        names = [n for n, _ in core.PALETTE]
        uv = me.uv_layers.active.data if me.uv_layers.active else None
        cols, alpha, neon = [], [], []
        for tr in tris:
            mat = me.materials[tr.material_index].name if me.materials else "SAM_Palette"
            if mat.startswith("SAM_Neon_"):
                cols.append(pal.get(mat[9:], (255, 255, 255)))
                alpha.append(1.0)
                neon.append(True)
            elif mat.startswith("SAM_Glass_"):
                parts = mat[10:].rsplit("_", 1)
                cols.append(pal.get(parts[0], (200, 220, 255)))
                alpha.append(max(0.25, min(0.9, int(parts[1]) / 100.0)) if len(parts) > 1 and parts[1].isdigit()
                             else 0.5)
                neon.append(False)
            else:
                c = (200, 200, 200)
                if uv is not None:
                    u = sum(uv[i].uv[0] for i in tr.loops) / 3.0
                    w = sum(uv[i].uv[1] for i in tr.loops) / 3.0
                    cx = min(core.GRID - 1, max(0, int(u * core.GRID)))
                    cy = min(core.GRID - 1, max(0, int((1.0 - w) * core.GRID)))
                    i = cy * core.GRID + cx
                    if i < len(names):
                        c = pal[names[i]]
                cols.append(c)
                alpha.append(1.0)
                neon.append(False)
        self.col = np.array(cols, dtype=np.float64).reshape(-1, 3)
        self.alpha = np.array(alpha)
        self.neon = np.array(neon, dtype=bool)


class Cam:
    def __init__(self, ctr, width, res_x, res_y):
        f = LOOK
        r = f.cross(Vector((0, 0, 1))).normalized()
        u = r.cross(f).normalized()
        self.f, self.r, self.u = np.array(f), np.array(r), np.array(u)
        self.ctr = np.array(ctr)
        self.s = res_x / width
        self.cx, self.cy = res_x / 2.0, res_y / 2.0

    def project(self, p):
        d = p - self.ctr
        x = d @ self.r * self.s + self.cx
        y = self.cy - d @ self.u * self.s
        z = d @ self.f
        return x, y, z


def draw_frame(meshes, cam, W, H, floor_off, ss=2):
    im = Image.new("RGB", (W * ss, H * ss), BG)
    dr = ImageDraw.Draw(im, "RGBA")
    Wp, Hp = W * ss, H * ss
    sc = Cam(Vector(cam.ctr), (W / cam.s), Wp, Hp)
    # floor: 1-stud checker, slid by floor_off along the walking direction (Blender -Y is forward)
    span = int(W / cam.s * 1.4) + 6
    c0 = cam.ctr
    gx0, gy0 = int(math.floor(c0[0])) - span, int(math.floor(c0[1])) - span
    k = math.floor(floor_off)
    frac = floor_off - k
    for ix in range(gx0, gx0 + 2 * span):
        for iy in range(gy0, gy0 + 2 * span):
            cell = (ix + iy - k) % 2
            y0 = iy + frac
            q = np.array([[ix, y0, 0], [ix + 1, y0, 0], [ix + 1, y0 + 1, 0], [ix, y0 + 1, 0]], dtype=np.float64)
            x, y, _ = sc.project(q)
            dr.polygon(list(zip(x, y)), fill=FLOOR[cell])
    # world triangles
    allp, allc, alla, alln, alls = [], [], [], [], []
    sun = np.array(SUN)
    for m in meshes:
        Mw = np.array(m.ob.matrix_world)
        P = m.v @ Mw[:3, :3].T + Mw[:3, 3]
        tri = P[m.t]                                       # (n, 3, 3)
        allp.append(tri)
        allc.append(m.col)
        alla.append(m.alpha)
        alln.append(m.neon)
    if not allp:
        return im.resize((W, H), Image.LANCZOS)
    tri = np.concatenate(allp)
    col = np.concatenate(allc)
    alp = np.concatenate(alla)
    neo = np.concatenate(alln)
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ln = np.linalg.norm(n, axis=1)
    ok = ln > 1e-12
    tri, col, alp, neo, n = tri[ok], col[ok], alp[ok], neo[ok], n[ok] / ln[ok][:, None]
    # shadow on the floor (z = 0), drawn as one soft dark layer
    sh = Image.new("L", (Wp, Hp), 0)
    sd = ImageDraw.Draw(sh)
    lit = (n @ -sun) > 0
    st = tri[lit & (alp > 0.6)]
    proj = st - sun[None, None, :] * (st[:, :, 2:3] / sun[2])
    proj[:, :, 2] = 0.0
    x, y, _ = sc.project(proj.reshape(-1, 3))
    xy = np.stack([x, y], 1).reshape(-1, 3, 2)
    for t in xy.tolist():
        sd.polygon([tuple(t[0]), tuple(t[1]), tuple(t[2])], fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(2 * ss))
    dark = Image.new("RGB", (Wp, Hp), (20, 24, 30))
    im = Image.composite(dark, im, sh.point(lambda v: int(v * 0.45)))
    dr = ImageDraw.Draw(im, "RGBA")
    # the creature: back faces culled, far to near
    view = np.array(LOOK)
    front = (n @ view) < 0
    tri, col, alp, neo, n = tri[front], col[front], alp[front], neo[front], n[front]
    lam = np.clip(n @ -sun, 0.0, 1.0)
    sky = 0.5 + 0.5 * n[:, 2]
    shade = 0.38 + 0.62 * lam + 0.12 * sky
    rgb = np.where(neo[:, None], np.minimum(255, col * 1.08 + 18), np.clip(col * shade[:, None], 0, 255))
    x, y, z = sc.project(tri.reshape(-1, 3))
    xy = np.stack([x, y], 1).reshape(-1, 3, 2)
    depth = z.reshape(-1, 3).mean(1)
    order = np.argsort(-depth)
    xy, rgb, alp = xy[order].tolist(), rgb[order].astype(int).tolist(), alp[order].tolist()
    for t, c, a in zip(xy, rgb, alp):
        fill = (c[0], c[1], c[2], int(255 * a))
        dr.polygon([tuple(t[0]), tuple(t[1]), tuple(t[2])], fill=fill, outline=fill if a > 0.99 else None)
    return im.resize((W, H), Image.LANCZOS)


def main():
    clean = []
    skip = False
    for a in sys.argv[1:]:
        if skip:
            skip = False
            continue
        if a in ("--res", "--fps", "--anims"):
            skip = True
            continue
        if not a.startswith("--"):
            clean.append(a)
    out, body = clean[0], clean[1]
    H = arg("--res", 360)
    W = int(H * 16 / 9) // 2 * 2
    fps = arg("--fps", 15)
    only = arg("--anims", "").split(",") if "--anims" in sys.argv else None
    C.fresh_scene()
    core, mm = C.load_mutants()
    coll = bpy.data.collections.new(body)
    bpy.context.scene.collection.children.link(coll)
    M, empties, objs = MP.build(core, mm, body, coll)
    meshes = [Mesh(core, ob) for ob in objs if ob.type == "MESH"]
    mn, mx = C.bbox_all(objs)
    size = max(mx.x - mn.x, mx.y - mn.y, mx.z - mn.z + M.hover_h)
    ctr = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, (mn.z + mx.z + M.hover_h) / 2))
    cam = Cam(ctr, size * 3.0, W, H)
    d = os.path.join(out, body, "clip")
    os.makedirs(d, exist_ok=True)
    caps = []
    f = 0
    for spec in G.specs(M):
        if only and spec.name not in only:
            continue
        if spec.loop:
            reps = max(1, int(math.ceil(1.2 / spec.length - 1e-6)))
            dur = spec.length * reps
        else:
            dur = spec.length + 0.3
        nfr = int(round(dur * fps))
        speed = {"Walk": M.plan.speed, "Run": M.run.speed}.get(spec.name, 0.0)
        f0 = f
        for i in range(nfr):
            t = i / fps
            tt = (t % spec.length) if spec.loop else min(t, spec.length)
            MP.apply(empties, K.pose_at(M, spec, tt))
            bpy.context.view_layer.update()
            im = draw_frame(meshes, cam, W, H, speed * t)
            im.save(os.path.join(d, "f_%04d.png" % f))
            f += 1
        caps.append(dict(name=spec.name, start=f0, end=f - 1, length=round(spec.length, 3), loop=spec.loop,
                         markers=[list(m[:2]) for m in spec.markers]))
    with open(os.path.join(d, "captions.json"), "w") as fh:
        json.dump(dict(body=body, fps=fps, family=M.fam, bodyType=M.type, attack=M.attack, clips=caps), fh)
    print("raster", body, f, "frames", flush=True)


if __name__ == "__main__":
    main()
