"""Measure the walk kits: tris and part counts per group (helper for lod0_polish.py)."""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "anim"))
import bpy
import common as C
from rigbuild import build_rig

def tris(me):
    return sum(len(p.vertices) - 2 for p in me.polygons)

def main():
    only = sys.argv[1].split(",") if len(sys.argv) > 1 and sys.argv[1] != "all" else None
    out = sys.argv[2] if len(sys.argv) > 2 else None
    C.fresh_scene()
    core, mm = C.load_mutants()
    res = {}
    for body in (only or C.body_order()):
        t0 = time.time()
        coll = bpy.data.collections.new(body); bpy.context.scene.collection.children.link(coll)
        rig = build_rig(core, mm, body, coll, traits=True)
        rig.apply()
        st = {}
        for ob in rig.b.parts:
            g = ob["sam_group"]; base = g.split("@")[0]; bone = g.split("@")[1]
            k = "Body" if base == "Body" or base.startswith("BodySlot_") else base.split("_")[0]
            d = st.setdefault(k, dict(tris=0, prims=0, parts=set()))
            d["tris"] += tris(ob.data); d["prims"] += 1
            cls = ob["sam_cls"]
            d["parts"].add((g, cls, ob["sam_color"] if cls != "paint" else ""))
        r = {k: dict(tris=v["tris"], prims=v["prims"], parts=len(v["parts"]),
                     neon=len([p for p in v["parts"] if p[1] == "neon"])) for k, v in st.items()}
        r["bones"] = len(rig.bones)
        res[body] = r
        b = r["Body"]
        print("%-11s bones=%2d body: tris=%6d prims=%3d parts=%2d neon=%2d | kit tris=%7d  %.1fs" % (
            body, r["bones"], b["tris"], b["prims"], b["parts"], b["neon"],
            sum(v["tris"] for k, v in r.items() if k != "bones"), time.time() - t0), flush=True)
        for ob in list(coll.objects): bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.collections.remove(coll)
        for me in list(bpy.data.meshes):
            if me.users == 0: bpy.data.meshes.remove(me)
    if out:
        json.dump(res, open(out, "w"), indent=1)

main()
