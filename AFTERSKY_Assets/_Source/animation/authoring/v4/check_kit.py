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
        "unknown ease", "without Release", "non-standard marker")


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
    for w in comp.warnings:
        if not any(w.startswith(n + ":") for _, n, _, _ in comp.files):
            print("  warn:", w)
            if any(x in w for x in HARD):
                hard.append(w)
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
