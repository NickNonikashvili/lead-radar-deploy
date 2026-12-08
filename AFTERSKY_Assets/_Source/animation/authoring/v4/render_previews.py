"""Per-clip previews of the v5 constellation powers: one contact sheet per tap, stage, variant, M1, Awakening
and extra clip.

  python3 _Source/animation/authoring/v4/render_previews.py [--jobs 2] [--only Musashi,Tesla]

Writes Animations/Previews/Constellations/<Grade>/<Slug>/<Clip>.jpg: two rows of 7 frames from a 3/4 camera that
follows the body up into leaps, every frame labelled with its time and the markers that fire there (the old 8-frame
Blender filmstrips could not show 3-10 s moves). Removes the v3 <Clip>.png filmstrips and the _Base previews.
numpy + OpenCV only (the same rig and look as v4/sheet.py and the showcase reels).
"""
import glob
import json
import os
import sys
from multiprocessing import Pool

import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
ROOT = os.environ.get("AK_OUT", os.path.abspath(os.path.join(HERE, "..", "..", "..", "..")))
os.environ["AK_OUT"] = ROOT
PREV = os.path.join(ROOT, "Animations", "Previews")
MANIFEST = os.path.join(ROOT, "Animations", "Spec", "Powers_Manifest.json")
WIDTH = 1500            # px; the sheet is drawn at 2100 and scaled down
QUALITY = 82


def clips_of(e):
    """Every clip a player sees: taps, v5 stage clips (stage i of a move with recasts), variants, M1 hits, the
    Awakening and the v5 extras (M1 holds, passives, overlays, forms)."""
    names = []
    for key in ("Z", "X", "C", "V", "F", "Awaken"):
        mv = e["moves"][key]
        for n in [mv["tap"]] + [st["clip"] for st in mv.get("stages") or []] + \
                [v["clip"] for v in (mv.get("variants") or {}).values()]:
            if n not in names:
                names.append(n)
        if key == "F":
            names += [n for n in e["moves"]["M1"]["clips"] if n not in names]
    names += [x["clip"] for x in (e.get("extras") or {}).values() if x["clip"] not in names]
    return names


def _job(args):
    folder, name, weapon = args
    import sheet as SH
    out_dir = os.path.join(PREV, folder)
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, "_tmp_" + name)
    p = SH.contact_sheet(folder, name, tmp, weapon=weapon)
    im = cv2.imread(p)
    s = WIDTH / im.shape[1]
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    dst = os.path.join(out_dir, name + ".jpg")
    cv2.imwrite(dst, im, [cv2.IMWRITE_JPEG_QUALITY, QUALITY, cv2.IMWRITE_JPEG_OPTIMIZE, 1])
    os.remove(p)
    os.rmdir(tmp)
    old = os.path.join(out_dir, name + ".png")
    if os.path.exists(old):
        os.remove(old)
    return dst


def main():
    jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 2
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
    man = json.load(open(MANIFEST))["kits"]
    work = []
    for kit, e in man.items():
        if only and e["slug"] not in only and kit not in only:
            continue
        for n in clips_of(e):
            work.append((e["folder"], n, e["weapon"]))
        # v3 leftovers in the kit folder: filmstrips of clips that no longer have a preview
        keep = set(clips_of(e))
        for p in glob.glob(os.path.join(PREV, e["folder"], "*.png")):
            if os.path.splitext(os.path.basename(p))[0] not in keep and not p.endswith("_Bond.png"):
                os.remove(p)
    base = os.path.join(PREV, "Constellations", "_Base")
    if not only and os.path.isdir(base):
        for p in glob.glob(os.path.join(base, "*")):
            os.remove(p)
        os.rmdir(base)
    with Pool(jobs) as pool:
        for i, dst in enumerate(pool.imap_unordered(_job, work), 1):
            if i % 50 == 0 or i == len(work):
                print(f"[previews] {i}/{len(work)}  {os.path.relpath(dst, ROOT)}", flush=True)


if __name__ == "__main__":
    main()
