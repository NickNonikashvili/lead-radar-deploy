"""Generate, export and preview creature animations.

  cd /workspace/lead-radar-deploy/AFTERSKY_Assets
  xvfb-run -a blender -b --factory-startup --python _Source/animation/creatures/run_creatures.py -- [Name,Name|cls=quadruped|all]
Env: AKA_NOEXPORT=1 (preview only), AKA_NOPREVIEW=1, AKA_WITH_MESH=1 (include the skinned mesh in each FBX).
Writes  Animations/Creatures/<category>/<Asset>/<Asset>_<Action>.fbx  (+ <Asset>_Events.json)
        Animations/Previews/Creatures/<category>/<Asset>.png
        _Source/animation/creatures/meta/<Asset>.json   (for write_spec.py)
"""
import bpy, os, sys, json, time, traceback, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import acore
from acore import ROOT, FPS, import_rig, Rig
import rigspec

OUT_ANIM = os.path.join(ROOT, "Animations", "Creatures")
OUT_PREV = os.path.join(ROOT, "Animations", "Previews", "Creatures")
META = os.path.join(HERE, "meta")


def preview_times(a):
    L = a["length"]
    mk = dict()
    for t, n in a["markers"]:
        mk.setdefault(n, t)
    if a["loop"] or not a.get("telegraph"):
        return [L * i / 6 for i in range(6)]
    t0, t1 = a["telegraph"]
    hs = mk.get("HitStart", mk.get("Release", t1 + 0.1))
    he = mk.get("HitEnd", hs + 0.15)
    ts = [0.0, t0 + (t1 - t0) * 0.5, t1, (hs + he) / 2, he + (L - he) * 0.3, L]
    out = []
    for t in ts:
        t = min(max(t, 0.0), L)
        if out and t <= out[-1] + 1e-3:
            t = min(L, out[-1] + 0.05)
        out.append(t)
    return out


def labels_for(a, times):
    labs = []
    for i, t in enumerate(times):
        gap = (times[1] - times[0]) / 2 if len(times) > 1 else 0.05
        near = [n for (mt, n) in a["markers"] if abs(mt - t) <= 2.5 / FPS]
        lab = f"{t:.2f}s  f{int(round(t * FPS))}"
        if near:
            lab += "\n" + " ".join(near)[:30]
        labs.append(lab)
    return labs


def process(rec, spec, do_export=True, do_preview=True):
    name, folder = rec["name"], rec["folder"]
    cat = os.path.dirname(folder)
    t0 = time.time()
    arm = import_rig(os.path.join(ROOT, folder, name + ".fbx"))
    rig = Rig(arm)
    gen = rigspec.generator(spec["cls"])
    actions = gen(rig, spec)
    out_dir = os.path.join(OUT_ANIM, cat, name)
    os.makedirs(out_dir, exist_ok=True)
    with_mesh = bool(os.environ.get("AKA_WITH_MESH"))
    metas = []
    acts = {}
    for a in actions:
        act, nfr = rig.bake(f"{name}_{a['name']}", a["fn"], a["length"], a["loop"])
        acts[a["name"]] = act
        fbx = os.path.join(out_dir, f"{name}_{a['name']}.fbx")
        if do_export:
            rig.export_action(act, nfr, fbx, with_mesh=with_mesh)
        metas.append({"name": a["name"], "length": round(nfr / FPS, 3), "frames": nfr, "loop": a["loop"],
                      "priority": a.get("priority", "Action"),
                      "telegraph": [round(x, 3) for x in a["telegraph"]] if a.get("telegraph") else None,
                      "markers": [{"t": round(t, 3), "frame": int(round(t * FPS)), "name": n} for t, n in a["markers"]],
                      "notes": a.get("notes", ""), "file": os.path.relpath(fbx, ROOT)})
    pv_name = spec.get("preview") or ("Idle" if spec["role"] in ("npc",) else
                                       "Attack1" if "Attack1" in acts else "Act" if "Act" in acts else "Idle")
    if pv_name not in acts:
        pv_name = list(acts)[0]
    review = os.environ.get("AKA_PREVIEW_ACTION")      # review mode: render another action into AKA_PREVIEW_DIR
    if review and do_preview:
        for rv in review.split(","):
            if rv in acts:
                a = [x for x in actions if x["name"] == rv][0]
                times = preview_times(a)
                rig.preview(acts[rv], times, labels_for(a, times), os.path.join(os.environ.get("AKA_PREVIEW_DIR", "/tmp"), f"{name}_{rv}.png"),
                            f"{name}  {rv}  {a['length']:.2f}s", view_yaw=spec.get("view_yaw", rigspec.view_yaw(spec["cls"])), elev=spec.get("view_elev", 14.0))
        do_preview = False
    if do_preview:
        a = [x for x in actions if x["name"] == pv_name][0]
        times = preview_times(a)
        title = f"{name}  [{spec['cls']} / {spec['role']}]  {pv_name}  {a['length']:.2f}s"
        rig.preview(acts[pv_name], times, labels_for(a, times), os.path.join(OUT_PREV, cat, name + ".png"), title,
                    view_yaw=spec.get("view_yaw", rigspec.view_yaw(spec["cls"])), elev=spec.get("view_elev", 14.0))
    meta = {"name": name, "folder": folder, "category": cat, "cls": spec["cls"], "role": spec["role"],
            "size": rec.get("size"), "bones": len(rig.names), "preview_action": pv_name,
            "preview": os.path.relpath(os.path.join(OUT_PREV, cat, name + ".png"), ROOT),
            "summary": spec.get("summary", ""), "actions": metas}
    os.makedirs(META, exist_ok=True)
    json.dump(meta, open(os.path.join(META, name + ".json"), "w"), indent=1)
    ev = {m["name"]: {"length": m["length"], "loop": m["loop"], "telegraph": m["telegraph"],
                      "markers": [{"t": x["t"], "name": x["name"]} for x in m["markers"]]} for m in metas}
    json.dump(ev, open(os.path.join(out_dir, f"{name}_Events.json"), "w"), indent=1)
    print(f"[ANIM] ok {name} ({spec['cls']}/{spec['role']}): {len(metas)} actions in {time.time() - t0:.1f}s")
    return meta


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    sel = argv[0] if argv else "all"
    survey = json.load(open(os.path.join(HERE, "rig_survey.json")))
    recs = sorted(survey.values(), key=lambda r: r["folder"])
    todo = []
    for rec in recs:
        spec = rigspec.spec_for(rec)
        if sel == "all":
            pass
        elif sel.startswith("cls="):
            if spec["cls"] not in sel[4:].split("+"):
                continue
        elif sel.startswith("role="):
            if spec["role"] not in sel[5:].split("+"):
                continue
        elif rec["name"] not in sel.split(","):
            continue
        todo.append((rec, spec))
    ok, bad = 0, []
    for rec, spec in todo:
        if os.environ.get("AKA_SKIP_DONE") and os.path.exists(os.path.join(META, rec["name"] + ".json")):
            continue
        try:
            process(rec, spec, not os.environ.get("AKA_NOEXPORT"), not os.environ.get("AKA_NOPREVIEW"))
            ok += 1
        except Exception as e:
            traceback.print_exc()
            bad.append((rec["name"], repr(e)))
            print(f"[ANIM] FAILED {rec['name']}: {e!r}")
    print(f"[ANIM] done: {ok} ok, {len(bad)} failed")
    for n, e in bad:
        print(f"[ANIM] FAILED {n}: {e}")


main()
