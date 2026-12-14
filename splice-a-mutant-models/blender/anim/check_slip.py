"""
Numbers check for the stepping walks: push each foot through the joint chain while the body moves at its
natural speed, and report how much the planted foot slides and how high it sits during stance.
    python anim/check_slip.py [Body,Body,...]
"""
import os
import sys

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
from rigbuild import build_rig  # noqa: E402
import walks as W  # noqa: E402


def world_mats(plan, p, root_t):
    mats = W.matrices(plan, p)
    out = {"Root": Matrix.Translation(root_t)}
    for n in plan.names:            # parents first (rig.bones is ordered)
        par = plan.parent[n]
        ppv = plan.pivot_c.get(par, Vector((0, 0, 0)))
        R, t = mats[n]
        local = Matrix.Translation(plan.pivot_c[n] - ppv + t) @ R.to_4x4()
        out[n] = out[par] @ local
    return out


def main():
    only = sys.argv[1].split(",") if len(sys.argv) > 1 else None
    C.fresh_scene()
    core, mm = C.load_mutants()
    for body in (only or C.body_order()):
        coll = bpy.data.collections.new(body)
        bpy.context.scene.collection.children.link(coll)
        rig = build_rig(core, mm, body, coll, traits=False)
        plan = W.make_plan(rig)
        k = plan.k
        if not plan.legs:
            print("%-10s %-9s speed=%.2f  (no stepping legs)" % (body, plan.family, plan.speed))
        else:
            T, v, beta = k["T"], plan.speed, k["beta"]
            n = 96
            rows = []
            for lg in plan.legs:
                pos = []
                for i in range(n + 1):
                    p = i / n
                    M = world_mats(plan, p, Vector((0, 0, -v * p * T)))
                    pos.append((p, M[getattr(lg, 'foot_bone', lg.name)] @ lg.foot))
                slips, hs = [], []
                for (p0, a), (p1, b) in zip(pos[:-1], pos[1:]):
                    q = (p0 + lg.phase) % 1.0
                    if 0.1 * beta < q < 0.9 * beta:
                        dt = (p1 - p0) * T
                        slips.append(((b - a) * Vector((1, 0, 1))).length / dt)
                        hs.append(b.y)
                rows.append((lg.name, max(slips) / v if slips else 0, min(hs), max(hs)))
            worst = max(r[1] for r in rows)
            print("%-10s %-9s speed=%.2f studs/s  T=%.2f  worst slip=%3.0f%% of speed  foot y %.2f..%.2f" % (
                body, plan.family, v, T, worst * 100, min(r[2] for r in rows), max(r[3] for r in rows)))
            for r in rows:
                if r[1] > 0.25:
                    print("      %-6s slip %3.0f%%  y %.2f..%.2f" % (r[0], r[1] * 100, r[2], r[3]))
        for ob in list(coll.objects):
            bpy.data.objects.remove(ob, do_unlink=True)


if __name__ == "__main__":
    main()
