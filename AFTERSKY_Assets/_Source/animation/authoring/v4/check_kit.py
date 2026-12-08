"""Compile one or more v4 kit files and report: every clip's length, keys, hits and warnings.

  python3 _Source/animation/authoring/v4/check_kit.py Musashi [Leonidas ...] [--sheet] [--only Z,X]

Writes the clips under v4/_out/Animations/Data (scratch, git-ignored) - never into the real Animations/Data; the real
build is powers_v4_build.py. --sheet also draws a contact sheet per clip (v4/_out/sheets/<Slug>/<clip>.png):
a row of frames from a 3/4 camera, so you can SEE the choreography. Exit code 1 if any clip has a hard error.
"""
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("V4_OUT", os.path.join(HERE, "_out"))
os.environ["AK_OUT"] = OUT
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

import powers_v4_lib as V  # noqa: E402

REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
KITS_JSON = os.path.join(REPO, "AFTERSKY_Assets", "Redesign_v3", "data", "constellations_v3.json")
if not os.path.exists(KITS_JSON):
    KITS_JSON = os.path.join(os.path.dirname(HERE), "..", "..", "..", "Redesign_v3", "data", "constellations_v3.json")

HARD = ("slerp hazard", "through floor", "unknown joint", "out of range", "count mismatch", ">=", "not closed",
        "first key", "last key", "names marker", "no ModelSwap", "no VFX_ChargeLoop", "without HitStart",
        "unknown ease", "without Release", "non-standard marker", "stage 1 lock", "unknown sound", "plan:")
PLANS = os.path.join(HERE, "plans")


def load_plan(slug):
    p = os.path.join(PLANS, slug + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


def check_plan(slug, comp, plan):
    """v5: the plan file exists, has its sections, and every kit sound a clip uses is in its palette."""
    errs = []
    if plan is None:
        return [f"plan: v4/plans/{slug}.json is missing"]
    for sec in ("identity", "signature", "moves", "pairs", "sounds", "status"):
        if sec not in plan:
            errs.append(f"plan: no '{sec}' section")
    sig = plan.get("signature") or {}
    for f in ("name", "rule", "hud", "body_tell", "marks", "sound"):
        if f not in sig:
            errs.append(f"plan: signature has no '{f}'")
    if len(plan.get("pairs") or []) < 3:
        errs.append("plan: fewer than 3 setup/payoff pairs")
    for k in ("Z", "X", "C", "V", "F"):
        if k not in (plan.get("moves") or {}):
            errs.append(f"plan: moves has no '{k}'")
    pal = {x["id"] for x in plan.get("sounds") or []}
    kid = comp.manifest["slug"].lower()
    for x in plan.get("sounds") or []:
        if not x["id"].startswith(kid + "/"):
            errs.append(f"plan: sound id {x['id']} must start with {kid}/")
    used = set()
    for clip, cues in comp.sounds.items():
        for c in cues:
            snd = c["sound"]
            if snd.startswith("shared/"):
                if snd not in V.SHARED_SOUNDS:
                    errs.append(f"{clip}: unknown sound {snd}")
            elif snd not in pal:
                errs.append(f"{clip}: unknown sound {snd} (add it to the plan's sounds)")
            used.add(snd)
    return errs


def load_kit(slug):
    path = os.path.join(HERE, "kits", slug + ".py")
    spec = importlib.util.spec_from_file_location("v4kit_" + slug, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.KIT


def kit_data(name):
    for k in json.load(open(KITS_JSON)):
        if k["name"] == name:
            return k
    raise SystemExit(f"no kit named {name!r} in constellations_v3.json")


def check(slug, sheet=False, only=None, quiet=False):
    t0 = time.time()
    kit = load_kit(slug)
    data = kit_data(kit.name)
    comp = V.compile_kit(kit, data)
    V.save(comp)
    hard = []
    if not quiet:
        print(f"\n{kit.name} ({data['grade']}, {V.WEAPON.get(kit.name, 'none')}) -> {len(comp.files)} clips "
              f"in {time.time() - t0:.0f}s")
        print(f"  {'clip':<34}{'len':>6}{'keys':>6}{'hits':>6}  markers / warnings")
    for group, name, d, warns in comp.files:
        hits = sum(1 for m in d["markers"] if m["name"] == "HitStart")
        names = sorted({m["name"] for m in d["markers"] if m["name"] not in ("HitStart", "HitEnd")})
        h = [w for w in warns if any(x in w for x in HARD)]
        hard += [f"{name}: {w}" for w in h]
        if not quiet:
            print(f"  {name:<34}{d['length']:>6.2f}{len(d['keys']):>6}{hits:>6}  {', '.join(names)[:70]}")
            ik = [float(w.split("by ")[1].split(" ")[0]) for w in warns if w.startswith("IK ")]
            if ik:
                print(f"      note : arm IK off by up to {max(ik):.2f} studs at {len(ik)} keys (fine under 0.35)")
            for w in warns:
                if not w.startswith("IK "):
                    print(f"      {'ERROR' if w in h else 'warn '}: {w}")
    per_clip = {f"{n}: {w}" for _, n, _, ws in comp.files for w in ws}
    for w in comp.warnings + check_plan(V.kit_slug(kit.name, data["grade"]), comp, load_plan(slug)):
        if w not in per_clip:
            isHard = any(x in w for x in HARD)
            print("  %s:" % ("ERROR" if isHard else "warn "), w)
            if isHard:
                hard.append(w)
    if not quiet:
        man = comp.manifest
        print(f"  {'stages':<10}lock = seconds until the player may act; window = recast window")
        for key in ("Z", "X", "C", "V", "F"):
            mv = man["moves"][key]
            parts = []
            for i, st in enumerate(mv["stages"]):
                p = f"S{i + 1} lock {st['lock']}" if st.get("lock") is not None else f"S{i + 1}"
                if st.get("window"):
                    p += f" +{st['window']}s window"
                if st.get("on_hit"):
                    p += " (on hit)"
                parts.append(p)
            tail = f", tail from {mv['tail_at']}" if mv.get("tail_at") is not None else ", NO TAIL"
            var = f", variants: {', '.join(mv['variants'])}" if mv.get("variants") else ""
            print(f"    {key}: {' > '.join(parts)}{tail}{var}")
        if man.get("extras"):
            print("    extras: " + ", ".join(f"{e['clip']} ({e['role']}, {e['length']:.2f}s)"
                                         for e in man["extras"].values()))
    if sheet:
        import sheet as SH
        names = [n for _, n, _, _ in comp.files]
        if only:
            names = [n for n in names if any(n.endswith("_" + k) or ("_" + k + "_") in n for k in only)]
        folder = comp.files[0][0]
        outdir = os.path.join(OUT, "sheets", V.kit_slug(kit.name, data["grade"]))
        for n in names:
            p = SH.contact_sheet(folder, n, outdir, weapon=V.WEAPON.get(kit.name, "none"))
            if not quiet:
                print("  sheet:", p)
    return comp, hard


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sheet = "--sheet" in sys.argv
    only = None
    if "--only" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1].split(",")
        args = [a for a in args if a != sys.argv[sys.argv.index("--only") + 1]]
    bad = []
    for slug in args:
        _, hard = check(slug, sheet, only)
        bad += hard
    if bad:
        print(f"\n{len(bad)} hard error(s):")
        for b in bad:
            print("  ", b)
        sys.exit(1)
    print("\nOK: no hard errors")


if __name__ == "__main__":
    main()
