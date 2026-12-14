"""Dump each body's primitives grouped by helper call (debug aid for authoring the rigs).
usage: python dump_units.py [Body ...]   -> scratchpad/rigdump/<Body>.txt"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
from common import fresh_scene, load_mutants, build_kit, body_order, centroid, bounds  # noqa: E402
from recorder import Recorder  # noqa: E402

OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "/tmp/rigdump"
names = [a for a in sys.argv[1:] if not a.startswith("--") and a != OUT]
os.makedirs(OUT, exist_ok=True)
fresh_scene()
core, mm = load_mutants()
for body in names or body_order():
    coll = bpy.data.collections.new(body)
    bpy.context.scene.collection.children.link(coll)
    with Recorder(core) as rec:
        b, ctx = build_kit(core, mm, body, coll, traits=True)
    units = {}
    for ob in b.parts:
        st = rec.stacks[ob["rec"]]
        owner = st[0] if st else None
        unit = st[1] if len(st) > 1 else None
        key = (ob["sam_group"], repr(owner), repr(unit))
        units.setdefault(key, []).append(ob)
    lines = []
    for (grp, owner, unit), obs in units.items():
        c = sum((centroid(o) for o in obs), centroid(obs[0]) * 0) / len(obs)
        mn = [min(bounds(o)[0][i] for o in obs) for i in range(3)]
        mx = [max(bounds(o)[1][i] for o in obs) for i in range(3)]
        st = rec.stacks[obs[0]["rec"]]
        args = st[1].args if len(st) > 1 else {}
        inner = "/".join(c_.fn for c_ in st[2:4])
        lines.append("%-22s %-24s %-22s n=%-3d c=(%5.2f %5.2f %5.2f) mn=(%5.2f %5.2f %5.2f) mx=(%5.2f %5.2f %5.2f) %s %s" % (
            grp, owner, unit, len(obs), c.x, c.y, c.z, *mn, *mx, inner,
            {k: v for k, v in args.items() if k in ("hip", "pts", "root", "base", "wrist", "sx", "ang")}))
    with open(os.path.join(OUT, body + ".txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    for ob in list(coll.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    print("dumped", body, len(b.parts))
