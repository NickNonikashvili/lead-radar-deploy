"""Design file for every v4 constellation power animation (57 kits x Z X C V F, M1 string, Awakening; every clip
individually choreographed in _Source/animation/authoring/v4/kits/<Slug>.py, no shared base animations).

Joins the clip data (Animations/Data), the manifest (Spec/Powers_Manifest.json), the effect recipes
(Spec/Powers_VFX.json), the kit design (Redesign_v3/data/constellations_v3.json) and the showcase reels
(Previews/Constellations/<Grade>/<Kit>/<Kit>_Showcase.mp4 + Showcase_Chapters.json) into:

  Redesign_v3/AFTERSKY_Power_Animations.pdf     the design file: 3 stills (wind-up, impact, aftermath) + spec per move
  Redesign_v3/AFTERSKY_Power_Animations.md      the same spec as text (for the build session to read and grep)
  Redesign_v3/data/power_animations.json        the same spec as data (one record per move)
  Redesign_v3/Power_Animations/stills/<Slug>_<Key>.jpg   the 3-frame strip of every move

Usage: python3 _Source/redesign/make_power_animations.py [--no-stills]   (needs ffmpeg, OpenCV, node + playwright)
"""
import html
import importlib.util
import json
import os
import re
import subprocess
import sys

import cv2
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")) + "/"
R = ROOT + "Redesign_v3/"
ANIM = ROOT + "Animations/"
PREV = ANIM + "Previews/"
STILLS = R + "Power_Animations/stills/"
PDF = R + "AFTERSKY_Power_Animations.pdf"
MD = R + "AFTERSKY_Power_Animations.md"
JSN = R + "data/power_animations.json"
CHAPTERS = PREV + "Constellations/Showcase_Chapters.json"
WORK = os.environ.get("PA_WORK", "/tmp/aftersky_power_animations")
os.makedirs(WORK, exist_ok=True)
os.makedirs(STILLS, exist_ok=True)

KEYS = ["Z", "X", "C", "V", "F", "M1", "Awaken"]
GRADE = {"Historical": ("#ffb347", "#3a2a14"), "Fable": ("#9cc7ff", "#16253d"), "God Tier": ("#f3d88a", "#3b3318"),
         "Outer God": ("#d9d9e6", "#000000")}
KIND_WORD = {"aoe": "area", "m1": "M1 string", "awaken": "Awakening"}
e = html.escape


def load_fx_doc():
    spec = importlib.util.spec_from_file_location("pvb", ROOT + "_Source/animation/authoring/powers_vfx_build.py")
    mod = importlib.util.module_from_spec(spec)
    sys.argv, argv = [sys.argv[0]], sys.argv
    spec.loader.exec_module(mod)
    sys.argv = argv
    return mod.FX_DOC


def clip(folder, name):
    p = "%sData/%s/%s.json" % (ANIM, folder, name)
    if not os.path.exists(p):
        return None
    d = json.load(open(p))
    return {"name": name, "length": round(d["length"], 3), "loop": bool(d.get("loop")),
            "markers": [[round(m["t"], 3), m["name"]] for m in d.get("markers", [])]}


def hexc(c):
    return "#%02x%02x%02x" % tuple(int(v) for v in c)


def mk_list(ms, skip_sfx=True):
    return ", ".join("%s %.2f" % (n, t) for t, n in ms if not (skip_sfx and n.startswith("SFX_")))


# ----------------------------------------------------------------------------------------------------- stills
def score(f):
    """Colourful detail (saturation x edges), minus blown-out flash frames."""
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
    sat = hsv[..., 1] * hsv[..., 2] / 65025
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
    edge = cv2.GaussianBlur(np.abs(cv2.Laplacian(g, cv2.CV_32F, ksize=3)), (0, 0), 3) / 40.0
    blown = (f.min(2) > 225).mean()
    return float((sat * np.clip(edge, 0, 1)).mean()) - 0.5 * blown - 0.004 * max(0.0, float(g.mean()) - 170)


REEL_PRE = 0.45     # vfx_reel.Shot.pre: a move's first clip starts 0.45 s after its chapter mark


def marker(clipd, name):
    return next((t for t, n in clipd["markers"] if n == name), None) if clipd else None


def move_times(mv):
    """(first visible beat, main hit) in seconds from the move's first clip start, from the clip markers."""
    if mv["key"] == "M1":
        hits = mv["clips"]["hits"]
        start, firsts = 0.0, []
        for h in hits:
            firsts.append(start + (marker(h, "HitStart") or 0.2))
            start += h["length"]
        return firsts[0], firsts[-1]
    cl = mv["clips"]["awaken"] if mv["key"] == "Awaken" else mv["clips"]["tap"]
    st = mv.get("strike") or {}
    t = (marker(cl, st.get("at")) or mv.get("release_at") or 0.3) + (st.get("times") or [0])[0]
    h = mv["recipe"]["hero"]
    if h and marker(cl, h["at"]) is not None:
        t = max(t, min(marker(cl, h["at"]) + (h["strike"] or 0), cl["length"] + 1.5))
    return t * 0.65, t


def make_stills(reel, chapters, duration, kit):
    """Decode the reel once at 10 fps; per move take the wind-up (before the hit, from the markers), the impact (the
    most colourful, least blown-out frame just after the hit) and the aftermath (the best frame after that)."""
    fps = 10.0
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", reel, "-vf", "fps=%g" % fps, "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, 480, 854, 3)
    idx = lambda t: int(np.clip(round(t * fps), 0, len(frames) - 1))   # noqa: E731
    moves = {m["key"]: m for m in kit["moves"]}

    def best(lo, hi):
        js = list(range(idx(lo), max(idx(lo) + 1, idx(hi) + 1)))
        return js[int(np.argmax([score(frames[j]) for j in js]))] / fps

    out = {}
    for i, c in enumerate(chapters):
        key = "Awaken" if c["key"] == "AWAKEN" else c["key"]
        t0 = c["t"]
        t1 = chapters[i + 1]["t"] if i + 1 < len(chapters) else duration
        w, hit = move_times(moves[key])
        cs = t0 + REEL_PRE
        th = cs + hit
        tp = best(min(th, t1 - 0.9), min(th + 0.8, t1 - 0.6))
        hi = min(cs + max(hit * 0.85 - 0.08, 0.15), tp - 0.25)
        tw = best(cs + 0.1, hi) if hi > cs + 0.15 else min(cs + max(w, 0.12), tp - 0.1)
        ta = best(min(tp + 0.7, t1 - 0.3), max(min(tp + 2.2, t1 - 0.15), min(tp + 0.7, t1 - 0.3)))
        tiles = [cv2.resize(frames[idx(t)], (320, 180), interpolation=cv2.INTER_AREA) for t in (tw, tp, ta)]
        gap = np.full((180, 3, 3), 255, np.uint8)
        strip = np.hstack([tiles[0], gap, tiles[1], gap, tiles[2]])
        p = "%s%s_%s.jpg" % (STILLS, kit["slug"], key)
        cv2.imwrite(p, strip, [cv2.IMWRITE_JPEG_QUALITY, 74])
        out[key] = {"still": os.path.relpath(p, ROOT), "times": [round(tw, 2), round(tp, 2), round(ta, 2)]}
    return out


# ----------------------------------------------------------------------------------------------------- records
def recipe_summary(a):
    lay = a.get("layers") or [l for h in a.get("hits", []) for l in h]
    hero = next((l for l in lay if l["fx"] == "hero"), None)
    by_mark = {}
    for l in lay:
        if l["fx"] == "hero":
            continue
        by_mark.setdefault(l["at"], [])
        if l["fx"] not in by_mark[l["at"]]:
            by_mark[l["at"]].append(l["fx"])
    pal = a["palette"]
    return {"element": a["element"], "motif": a["motif"], "inverted": bool(a.get("inverted")),
            "palette": {k: hexc(pal[k]) for k in ("main", "second", "accent", "rim")},
            "hero": hero and {k: hero.get(k) for k in ("shape", "species", "size", "dist", "at", "strike", "dur")},
            "layers_by_marker": by_mark, "text": a.get("text", "")}


def build_records():
    cons = json.load(open(R + "data/constellations_v3.json"))
    man = json.load(open(ANIM + "Spec/Powers_Manifest.json"))
    vfx = json.load(open(ANIM + "Spec/Powers_VFX.json"))["kits"]
    chap = json.load(open(CHAPTERS))
    kits = []
    for c in cons:
        name = c["name"]
        me, ve, ch = man["kits"][name], vfx[name], chap[name]
        folder = me["folder"]
        reel = "Animations/Previews/%s/%s" % (folder, ch["file"])
        moves_by_key = {m["key"]: m for m in c["moves"]}
        reel_t = {("Awaken" if x["key"] == "AWAKEN" else x["key"]): x["t"] for x in ch["chapters"]}
        kit = {"name": name, "slug": me["slug"], "grade": c["grade"], "type": c["type"], "weapon": me["weapon"],
               "folder": "Animations/Data/" + folder, "signature_color": c["signature_color"],
               "mechanic": c["signature"]["name"] if isinstance(c.get("signature"), dict) else "",
               "reel": reel, "reel_duration": ch["duration"], "moves": []}
        for key in KEYS:
            mm, a = me["moves"][key], ve["abilities"][key]
            rec = {"key": key, "name": mm["name"], "kind": mm["kind"], "choreo": mm.get("choreo") or "",
                   "reel_t": reel_t.get(key),
                   "recipe": recipe_summary(a), "motion": a.get("motion")}
            if key in ("Z", "X", "C", "V", "F"):
                d = moves_by_key[key]
                rec.update({"tier": d["damage_tier"], "range_studs": d["range_studs"], "cooldown_s": d["cooldown_s"],
                            "cc": d["cc"], "effect": d["effect"], "hold": d.get("hold", ""), "vfx_text": d["vfx"],
                            "clips": {"tap": clip(folder, mm["tap"]), "charge": clip(folder, mm["charge"]),
                                      "release": clip(folder, mm["release"])},
                            "release_at": mm.get("release_at"), "aerial": mm.get("aerial"),
                            "strike": a.get("strike")})
            elif key == "M1":
                rec.update({"effect": c["m1"], "clips": {"hits": [clip(folder, n) for n in mm["clips"]]},
                            "strikes": a.get("strikes")})
            else:
                aw = c["awakening"]
                rec.update({"effect": aw["effect"], "clips": {"awaken": clip(folder, mm["clips"][0])},
                            "strike": a.get("strike")})
            kit["moves"].append(rec)
        kits.append(kit)
    return kits


# ----------------------------------------------------------------------------------------------------- wording
def hero_words(h):
    if not h:
        return ""
    sp = h.get("species") or h["shape"]
    what = "giant copy of the caster" if sp == "avatar" else sp if sp == h["shape"] else "%s (%s)" % (sp, h["shape"])
    where = "on the caster" if not h.get("dist") else "lands %g studs ahead" % h["dist"]
    return "%s, %g studs, forms on %s, strikes +%.2f s, %s" % (what, h["size"], h["at"], h["strike"], where)


def strike_words(s):
    if not s:
        return ""
    sh = s["shape"]
    geo = {"cone": "cone %g studs, %g deg" % (s.get("reach", 0), s.get("angle", 0)),
           "line": "line %g studs x %g wide" % (s.get("reach", 0), s.get("width", 0)),
           "circle": "circle r %g studs around the caster" % s.get("radius", 0),
           "point": "circle r %g studs, %g studs ahead" % (s.get("radius", 0), s.get("centre", 0))}[sh]
    t = s.get("times", [0])
    hits = "" if len(t) <= 1 else ", %d hits at +%s s" % (len(t), "/".join("%g" % x for x in t))
    kn = "no knock" if s["knock"] == "none" else "knock %s %g" % (s["knock"], s["power"])
    return "%s from %s%s, %s" % (geo, s["at"], hits, kn)


def motion_words(m):
    if not m:
        return ""
    t = m["type"]
    if t in ("dash", "teleport"):
        return "%s %g studs forward, %s to %s" % (t, m.get("dist", 0), m.get("from"), m.get("to"))
    if t in ("leap", "hop"):
        return "%s %g studs forward, %g high" % (t, m.get("dist", 0), m.get("height", 0))
    return "rise %g studs from %s, hang %.1f s after %s" % (m.get("height", 0), m.get("from"), m.get("hold", 0),
                                                          m.get("to"))


def layers_words(by_mark):
    return " | ".join("%s: %s" % (k, ", ".join(v)) for k, v in by_mark.items())


def m1_words(mv):
    hs = mv["clips"]["hits"]
    parts = []
    for i, h in enumerate(hs):
        hit = next((t for t, n in h["markers"] if n == "HitStart"), None)
        parts.append("%d) %.2f s, hit %.2f" % (i + 1, h["length"], hit if hit is not None else -1))
    st = mv.get("strikes") or []
    fin = st[-1] if st else None
    tail = ""
    if st:
        tail = "; each hit: %s; finisher: knock %s %g" % (strike_words(st[0]).split(" from ")[0], fin["knock"],
                                                           fin["power"])
    return " / ".join(parts) + tail


def choreo_words(mv):
    c = mv.get("choreo") or ""
    if isinstance(c, list):
        return " / ".join("%d) %s" % (i + 1, x.rstrip(".")) for i, x in enumerate(c) if x)
    return c


def short(s, n):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0] + "…"


# ----------------------------------------------------------------------------------------------------- markdown
def write_md(kits, fx_doc):
    L = ["# AFTERSKY v3: power animations, v4 choreography (design file, text version)", "",
         "Generated by `_Source/redesign/make_power_animations.py`; the illustrated version is "
         "`AFTERSKY_Power_Animations.pdf`, the data is `data/power_animations.json`, the build instructions are "
         "`BUILD_POWER_ANIMATIONS.md`. Every move of the v4 animation pack: 57 kits x Z X C V F, the M1 string and "
         "the Awakening (399 animations, %d clips), each one individually choreographed (no shared base animations; "
         "source: `_Source/animation/authoring/v4/kits/<Slug>.py`). Times are seconds from the clip start; sizes are "
         "studs." % sum(len(m["clips"]["hits"]) if m["key"] == "M1" else len([c for c in m["clips"].values() if c])
                        for k in kits for m in k["moves"]), "",
         "Per move: what the body does (choreography), the clips with length and markers, the hit (`Strike`) and movement "
         "(`Motion`) the game must apply, the set-piece and effects `PowerVFX` plays on the markers, and where to "
         "see it in the kit's showcase reel.", ""]
    for k in kits:
        L += ["## %s (%s, %s, %s)" % (k["name"], k["grade"], k["type"], k["weapon"].replace("_", " ")), "",
              "Clips: `%s/` . Reel: `%s` (%.1f s). Colours: %s." % (k["folder"], k["reel"], k["reel_duration"],
                                                                     k["signature_color"]), ""]
        for mv in k["moves"]:
            r = mv["recipe"]
            L.append("### %s %s: %s" % (k["name"], mv["key"], mv["name"]))
            L.append("")
            L.append("- **Choreography:** %s (kind %s)" % (choreo_words(mv), KIND_WORD.get(mv["kind"], mv["kind"])))
            if mv["key"] in ("Z", "X", "C", "V", "F"):
                L.append("- **Numbers:** range %s studs, tier %s, cooldown %s s, CC: %s" % (
                    mv["range_studs"], mv["tier"], mv["cooldown_s"], mv["cc"]))
                cl = mv["clips"]
                if cl["charge"] and cl["release"]:
                    L.append("- **Clips:** `%s` %.2f s (effect at %.2f s); hold: `%s` loop %.2f s, then `%s` %.2f s" % (
                        cl["tap"]["name"], cl["tap"]["length"], mv["release_at"] or 0, cl["charge"]["name"],
                        cl["charge"]["length"], cl["release"]["name"], cl["release"]["length"]))
                    L.append("- **Markers:** tap: %s; release: %s" % (mk_list(cl["tap"]["markers"]),
                                                                     mk_list(cl["release"]["markers"])))
                else:
                    L.append("- **Clips:** `%s` %.2f s (effect at %.2f s); no hold version (holding the key plays "
                             "the same clip)" % (cl["tap"]["name"], cl["tap"]["length"], mv["release_at"] or 0))
                    L.append("- **Markers:** %s" % mk_list(cl["tap"]["markers"]))
                L.append("- **Hit (Strike):** %s" % strike_words(mv["strike"]))
            elif mv["key"] == "M1":
                L.append("- **Clips:** %s" % ", ".join("`%s`" % h["name"] for h in mv["clips"]["hits"]))
                L.append("- **Hits:** %s" % m1_words(mv))
            else:
                aw = mv["clips"]["awaken"]
                L.append("- **Clip:** `%s` %.2f s; markers: %s" % (aw["name"], aw["length"], mk_list(aw["markers"])))
                L.append("- **Hit (Strike):** %s" % strike_words(mv["strike"]))
            if mv.get("motion"):
                L.append("- **Movement (Motion):** %s" % motion_words(mv["motion"]))
            if r["hero"]:
                L.append("- **Set-piece:** %s" % hero_words(r["hero"]))
            L.append("- **Effects by marker:** %s" % layers_words(r["layers_by_marker"]))
            L.append("- **Look:** %s element, %s particles%s; main %s, second %s, accent %s" % (
                r["element"], r["motif"], ", inverted (black core, bright rim)" if r["inverted"] else "",
                r["palette"]["main"], r["palette"]["second"], r["palette"]["accent"]))
            L.append("- **Design:** %s" % " ".join(mv["effect"].split()))
            if mv.get("hold"):
                L.append("- **Hold version:** %s" % " ".join(mv["hold"].split()))
            if mv.get("vfx_text"):
                L.append("- **Effect brief:** %s" % " ".join(mv["vfx_text"].split()))
            L.append("- **Reel:** %.2f s; stills `%s`" % (mv["reel_t"] or 0, mv.get("still", "")))
            L.append("")
    L += ["## Effect types", "", "| fx | what it draws |", "|---|---|"] + ["| `%s` | %s |" % x for x in fx_doc]
    open(MD, "w").write("\n".join(L) + "\n")


# ----------------------------------------------------------------------------------------------------- PDF
CSS = """
@page { size: A4 landscape; margin: 10mm 11mm 12mm 11mm; }
* { box-sizing: border-box; }
body { font-family: 'Inter', sans-serif; font-size: 7.2pt; line-height: 1.36; color: #1d1f27; margin: 0; }
h1, h2, h3 { font-family: 'Caladea', serif; margin: 0; line-height: 1.12; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 6.6pt; color: #3a3d4a; }
.page { page-break-after: always; position: relative; }
.cover { height: 186mm; background: #0b0d14; color: #f6f2ea; border-radius: 4mm; padding: 12mm 14mm; overflow: hidden; }
.cover .k { color: #f3c46e; font-weight: 700; letter-spacing: .14em; font-size: 9pt; text-transform: uppercase; }
.cover h1 { font-size: 34pt; margin: 3mm 0 3mm; }
.cover .s { font-family: 'Caladea', serif; font-size: 12.5pt; color: #e3dccd; max-width: 150mm; }
.cover img { position: absolute; right: 12mm; bottom: 12mm; width: 150mm; border-radius: 2mm; }
.cover .facts { position: absolute; left: 14mm; bottom: 14mm; font-size: 9pt; color: #c9c3b6; line-height: 1.7; }
.cover .facts b { color: #fff; font-size: 13pt; margin-right: 2mm; }
.intro h2 { font-size: 17pt; margin-bottom: 3mm; }
.intro h3 { font-size: 11pt; margin: 4mm 0 1.5mm; }
.intro p { margin: 0 0 2mm; max-width: 270mm; }
.cols { columns: 2; column-gap: 9mm; }
.cols3 { columns: 3; column-gap: 7mm; }
table { border-collapse: collapse; width: 100%; }
tr { break-inside: avoid; }
table.tight td { padding: .75mm 1.6mm; font-size: 6.7pt; line-height: 1.3; }
td, th { text-align: left; vertical-align: top; padding: 1.1mm 1.6mm; border-bottom: .25mm solid #e3e0d8; }
th { font-size: 6.6pt; text-transform: uppercase; letter-spacing: .05em; color: #6b6a64; }
.kh { display: flex; align-items: baseline; gap: 4mm; padding: 2.4mm 4mm; border-radius: 2.2mm; color: #fff; margin-bottom: 2.4mm; }
.kh h2 { font-size: 16pt; }
.kh .g { font-weight: 700; font-size: 7.2pt; padding: .6mm 2.2mm; border-radius: 9mm; color: #111; }
.kh .m { font-size: 7.4pt; opacity: .85; }
.kh .r { margin-left: auto; font-size: 7pt; opacity: .8; }
.mv { display: grid; grid-template-columns: 136mm 1fr; gap: 4mm; padding: 1.6mm 0 1.8mm; border-bottom: .3mm solid #e3e0d8; break-inside: avoid; font-size: 6.5pt; line-height: 1.3; }
.mv:last-child { border-bottom: 0; }
.mv img { width: 136mm; display: block; border-radius: 1.2mm; }
.mv code { font-size: 6.1pt; }
.cap { display: grid; grid-template-columns: 1fr 1fr 1fr; font-size: 5.8pt; color: #8a867e; margin-top: .4mm; }
.t1 { display: flex; align-items: baseline; gap: 2mm; margin-bottom: .5mm; }
.key { font-weight: 800; font-size: 8.4pt; min-width: 9mm; text-align: center; padding: .3mm 1.4mm; border-radius: 1.2mm; background: #1d1f27; color: #fff; }
.nm { font-family: 'Caladea', serif; font-weight: 700; font-size: 10.6pt; }
.ty { color: #6b6a64; margin-bottom: .4mm; }
.row { margin: .25mm 0; }
.row b { color: #1d1f27; font-weight: 700; }
.lab { display: inline-block; min-width: 14mm; color: #8a867e; font-size: 5.9pt; text-transform: uppercase; letter-spacing: .04em; }
.sw { display: inline-block; width: 2.4mm; height: 2.4mm; border-radius: .6mm; vertical-align: -.35mm; margin-right: .4mm; border: .2mm solid rgba(0,0,0,.25); }
.hero { color: #7a4f00; font-weight: 600; }
.desc { color: #4a4a52; margin-top: .7mm; }
.desc i { color: #8a867e; font-style: normal; font-size: 5.9pt; text-transform: uppercase; letter-spacing: .04em; margin-right: 1mm; }
.note { color: #6b6a64; font-size: 6.6pt; }
"""


def card(k, mv):
    r = mv["recipe"]
    pal = r["palette"]
    sw = "".join('<span class="sw" style="background:%s"></span>' % pal[x] for x in ("main", "second", "accent"))
    rows = []
    if mv["key"] in ("Z", "X", "C", "V", "F"):
        cl = mv["clips"]
        top = "%s studs &middot; tier %s &middot; cooldown %s s" % (mv["range_studs"], mv["tier"], mv["cooldown_s"])
        hold = ("hold: <code>_Charge</code> loop, <code>_Release</code> %.2f s" % cl["release"]["length"]
                if cl["charge"] and cl["release"] else "no hold version")
        rows.append(("Clips", "<code>%s</code> %.2f s, effect at <b>%.2f s</b> &middot; %s" % (
            e(cl["tap"]["name"]), cl["tap"]["length"], mv["release_at"] or 0, hold)))
        rows.append(("Markers", e(mk_list(cl["tap"]["markers"]))))
        rows.append(("Hit", e(strike_words(mv["strike"]))))
        rows.append(("CC", e(short(mv["cc"], 110))))
    elif mv["key"] == "M1":
        top = "%d hits" % len(mv["clips"]["hits"])
        rows.append(("Clips", "<code>%s_M1_1</code> .. <code>_M1_%d</code>" % (e(k["slug"]), len(mv["clips"]["hits"]))))
        rows.append(("Hits", e(m1_words(mv))))
    else:
        aw = mv["clips"]["awaken"]
        top = "Mastery 500"
        rows.append(("Clip", "<code>%s</code> %.2f s &middot; %s" % (e(aw["name"]), aw["length"], e(mk_list(aw["markers"])))))
        rows.append(("Hit", e(strike_words(mv["strike"]))))
    if mv.get("motion"):
        rows.append(("Moves", e(motion_words(mv["motion"]))))
    if r["hero"]:
        rows.append(("Set-piece", '<span class="hero">%s</span>' % e(hero_words(r["hero"]))))
    rows.insert(0, ("Body", "<b>%s</b>" % e(short(choreo_words(mv), 230))))
    look = "%s%s, %s particles%s" % (sw, e(r["element"]), e(r["motif"]), ", inverted" if r["inverted"] else "")
    rows.append(("Effects", e(short(layers_words(r["layers_by_marker"]), 200))))
    body = "".join('<div class="row"><span class="lab">%s</span> %s</div>' % (a, b) for a, b in rows)
    desc = short(mv.get("vfx_text") or r.get("text") or mv["effect"], 250)
    still = mv.get("still")
    img = ('<img src="file://%s%s">' % (ROOT, still)) if still else ""
    tt = "reel %.1f s" % (mv["reel_t"] or 0)
    return ('<div class="mv"><div>%s<div class="cap"><span>1 &middot; wind-up</span><span>2 &middot; impact</span>'
            '<span>3 &middot; aftermath &middot; %s</span></div><div class="desc"><i>Looks like</i>%s</div>'
            '</div><div><div class="t1"><span class="key">%s</span>'
            '<span class="nm">%s</span></div><div class="ty">%s &middot; %s &middot; %s</div>%s</div></div>') % (
        img, tt, e(desc), e(mv["key"] if mv["key"] != "Awaken" else "AWK"), e(mv["name"]),
        e(KIND_WORD.get(mv["kind"], mv["kind"])), top, look, body)


def kit_pages(k):
    fg, bg = GRADE[k["grade"]]
    head = ('<div class="kh" style="background:%s"><h2>%s</h2><span class="g" style="background:%s">%s</span>'
            '<span class="m">%s &middot; %s</span><span class="r">%s &middot; <code style="color:#ddd">%s</code></span>'
            '</div>') % (bg, e(k["name"]), fg, e("??? (Outer God)" if k["grade"] == "Outer God" else k["grade"]),
                         e(k["type"]), e("bare-handed" if k["weapon"] == "none" else k["weapon"].replace("_", " ")),
                         e(short(k["signature_color"], 70)), e(k["reel"].split("/")[-1]))
    mv = k["moves"]
    p1 = '<section class="page">%s%s</section>' % (head, "".join(card(k, m) for m in mv[:4]))
    p2 = '<section class="page">%s%s</section>' % (head.replace("<h2>", "<h2>").replace("</h2>", " <span style='font-size:9pt;opacity:.7'>(continued)</span></h2>", 1),
                                                  "".join(card(k, m) for m in mv[4:]))
    return p1 + p2


def intro_pages(kits, fx_doc, report):
    n_clips = sum(len([c for c in m["clips"].values() if c]) if m["key"] != "M1" else len(m["clips"]["hits"])
                  for k in kits for m in k["moves"])
    heroes = {}
    for k in kits:
        for m in k["moves"]:
            h = m["recipe"]["hero"]
            if h:
                heroes[h["shape"]] = heroes.get(h["shape"], 0) + 1
    cover = ('<section class="page cover"><div class="k">AFTERSKY &middot; v4 choreography &middot; design file</div>'
             '<h1>Power Animations</h1><div class="s">Every constellation move, individually choreographed: '
             'Z X C V F, the M1 string and the Awakening for all 57 kits, each with what the body does, its clips, '
             'markers, hit, movement, set-piece and effects, and three frames from its showcase reel.</div>'
             '<div class="facts"><div><b>57</b>kits</div><div><b>399</b>animations</div><div><b>%d</b>clips</div>'
             '<div><b>%d</b>set-pieces</div></div><img src="file://%sAnimations/Spec/Powers_VFX_Samples.png"></section>'
             ) % (n_clips, sum(heroes.values()), ROOT)
    how = """
<section class="page intro"><h2>How to read this file</h2>
<div class="cols">
<p>Each kit has two pages: Z X C V on the first, F, the M1 string and the Awakening on the second. Every move is one
row. The three frames on the left come from the kit's showcase reel (<code>&lt;Kit&gt;_Showcase.mp4</code>, in the
kit's preview folder; the time under the frames is where the move starts in the reel): the <b>wind-up</b>, the
<b>impact</b> and the <b>aftermath</b>. The reels show every move at its real range: the floor grid is 10 studs,
the faint rings are 25 studs apart, and training dummies take the hit the way the game should apply it.</p>
<p><b>Clips</b> live in <code>ReplicatedStorage.AFTERSKY_Animations.Data/Constellations/&lt;Grade&gt;/&lt;Kit&gt;/</code>.
Quick press: <code>&lt;Kit&gt;_&lt;Key&gt;</code>. Held key: <code>_Charge</code> loops, then <code>_Release</code>
plays on key-up. M1: <code>&lt;Kit&gt;_M1_1..n</code>. Awakening: <code>&lt;Kit&gt;_Awaken</code>. "Effect at" is the
marker where the power goes off (<code>Release</code>, <code>HitStart</code>, <code>VFX_Impact</code>,
<code>VFX_Ultimate</code>, <code>Teleport</code> or <code>ModelSwap</code>), in seconds from the clip start.</p>
<p><b>Markers</b> (times in seconds): <code>VFX_Windup</code> telegraph starts; <code>VFX_Gather</code> an
ultimate gathers; <code>Release</code> a shot or power leaves the body; <code>HitStart</code> /
<code>HitEnd</code> the hitbox is live between them; <code>VFX_Impact</code> a slam lands;
<code>VFX_Ultimate</code> the ultimate detonates; <code>Teleport</code> the blink frame; <code>ParryStart</code>
/ <code>ParryEnd</code> the counter window; <code>ModelSwap</code> transform or Awakening;
<code>VFX_ChargeLoop</code> on the hold loop. SFX_ markers mark sounds.</p>
<p><b>Hit</b> is the move's <code>Strike</code> data: where the damage lands and what it does to targets. Shapes:
<b>cone</b> (reach, angle) in front, <b>line</b> (reach x width) forward, <b>circle</b> (radius) round the caster,
<b>point</b> (radius, centre studs ahead). It starts at the named marker, plus the listed offsets for multi-hit
moves. Knock: <b>back</b> (push away by power), <b>up</b> (launch), <b>down</b> (knock flat), <b>pull</b> (drag in),
<b>none</b>. Damage comes from the tier (spec section 8) and CC from the kit text, not from this file.</p>
<p><b>Moves</b> is the <code>Motion</code> data: <b>dash</b> / <b>teleport</b> (studs forward between two markers),
<b>leap</b> / <b>hop</b> (forward and up), <b>rise</b> (lift off the ground for an ultimate or Awakening, then hang).
The clips are keyed in place; the game moves the HumanoidRootPart.</p>
<p><b>Set-piece</b> is the big shape the move summons (a serpent, colossus, crown of lightning, falling peak, the
caster's own giant avatar...): its size, the marker it forms on, how long until it strikes and where it lands.
<b>Effects</b> lists what <code>PowerVFX</code> spawns on each marker. <b>Look</b> is the element, particle motif and
palette (main, second, accent); "inverted" kits draw black cores with a bright rim.</p>
<p>All of this is also in <code>AFTERSKY_Power_Animations.md</code> (text) and
<code>data/power_animations.json</code> (data). <b>How to build it is in <code>BUILD_POWER_ANIMATIONS.md</code>.</b></p>
</div></section>"""
    lens = {}
    for k in kits:
        for m in k["moves"]:
            if m["key"] == "M1":
                lens.setdefault("M1 hit", []).extend(h["length"] for h in m["clips"]["hits"])
            elif m["key"] == "Awaken":
                lens.setdefault("Awakening", []).append(m["clips"]["awaken"]["length"])
            else:
                g = "F" if m["key"] == "F" else "Z X C V"
                lens.setdefault(g, []).append(m["clips"]["tap"]["length"])
                if m["clips"]["release"]:
                    lens.setdefault(g + " release", []).append(m["clips"]["release"]["length"])
    lrows = "".join("<tr><td><b>%s</b></td><td>%d</td><td>%.2f s</td><td>%.2f s</td><td>%.2f s</td></tr>" % (
        e(g), len(v), min(v), sorted(v)[len(v) // 2], max(v)) for g, v in lens.items())
    close = report.get("closest_pairs", [])[:12]
    crows = "".join("<tr><td>%.1f&deg;</td><td><code>%s</code></td><td><code>%s</code></td></tr>" % (
        c[0], e(c[1]), e(c[2])) for c in close)
    base_pg = ('<section class="page intro"><h2>v4: every move choreographed on its own</h2><div class="cols">'
               '<p>No move borrows a shared base animation. Each clip is written beat by beat in '
               '<code>_Source/animation/authoring/v4/kits/&lt;Kit&gt;.py</code>: a stance, where each hand goes, the '
               'weapon, the gaze, spins, flips and airborne tucks, with its own timing, hit-stop, tremble and snap on '
               'every beat, and its own effect cues (<code>VFX_&lt;cue&gt;_&lt;n&gt;</code> markers) on the exact '
               'frames they belong to. The compiler solves the arms with IK, keeps feet out of the floor, adds the '
               'hold version (a breathing <code>_Charge</code> loop round the gather pose and a bigger, slower '
               '<code>_Release</code>) and checks every marker.</p>'
               '<p><b>Body</b> on each move is the choreographer&apos;s one-line summary of what the body does. The '
               'moves are long on purpose: taps run about 2 to 4.5 s, F moves 4.5 to 9 s and Awakenings 6 to 10.5 s, '
               'with several strikes and set-pieces each.</p>'
               '<p><b>Uniqueness.</b> Every clip is sampled at 32 moments; the distance between two clips is the mean '
               'angle between their body parts (mirror-aware). v3 clips from one shared base sat 6 to 14&deg; apart; '
               'every v4 pair of different moves must be at least 22&deg; apart (%d pairs fall short). The closest '
               'pairs in the pack:</p><table class="tight"><tr><th>apart</th><th>clip</th><th>clip</th></tr>%s</table>'
               '<h3>Clip lengths</h3><table class="tight"><tr><th>clips</th><th>n</th><th>shortest</th><th>median</th>'
               '<th>longest</th></tr>%s</table></div></section>') % (len(report.get("pairs_under_threshold", [])),
                                                                     crows, lrows)
    frows = "".join("<tr><td><code>%s</code></td><td>%s</td></tr>" % (
        e(a), re.sub(r"`([^`]+)`", r"<code>\1</code>", e(b).replace("**", ""))) for a, b in fx_doc)
    hrows = ", ".join("%s %d" % (k, v) for k, v in sorted(heroes.items(), key=lambda x: -x[1]))
    fx_pg = ('<section class="page intro"><h2 style="margin-top:6mm">Effect types</h2><p>Set-pieces by shape: %s.</p><div class="cols">'
             '<table><tr><th>fx</th><th>What PowerVFX draws</th></tr>%s</table></div></section>') % (e(hrows), frows)
    return cover + how + base_pg + fx_pg


def print_pdf(page):
    js = os.path.join(WORK, "print.js")
    open(js, "w").write("""
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2], { waitUntil: 'load', timeout: 300000 });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: process.argv[3], printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
    headerTemplate: '<div></div>', footerTemplate: '<div style="font-size:6.5pt;color:#999;width:100%;text-align:center;font-family:Inter,sans-serif">AFTERSKY power animations v4 &middot; <span class="pageNumber"></span> / <span class="totalPages"></span></div>' });
  await b.close();
})();
""")
    subprocess.run(["node", js, page, PDF], check=True, timeout=1200)


def main():
    kits = build_records()
    chap = json.load(open(CHAPTERS))
    for k in kits:
        ch = chap[k["name"]]
        if "--no-stills" in sys.argv:    # reuse the stills (and their reel times) from the last full run
            old = {x["name"]: x for x in json.load(open(JSN))["kits"]} if os.path.exists(JSN) else {}
            prev = {m["key"]: m for m in old.get(k["name"], {}).get("moves", [])}
            st = {m["key"]: {"still": "Redesign_v3/Power_Animations/stills/%s_%s.jpg" % (k["slug"], m["key"]),
                             "times": prev.get(m["key"], {}).get("times")} for m in k["moves"]}
        else:
            st = make_stills(ROOT + k["reel"], ch["chapters"], ch["duration"], k)
        for m in k["moves"]:
            m.update(st.get(m["key"], {}))
        print("[stills] %s" % k["name"], flush=True)
    fx_doc = load_fx_doc()
    rp = ANIM + "Spec/powers_v4_report.json"
    report = json.load(open(rp)) if os.path.exists(rp) else {}
    json.dump({"about": "Every v4 constellation power animation (57 kits x Z X C V F, M1 string, Awakening): choreography, "
                        "clips, markers, Strike (hit), Motion (movement), effect recipe summary, reel time and stills. "
                        "Generated by _Source/redesign/make_power_animations.py; see BUILD_POWER_ANIMATIONS.md.",
               "kits": kits}, open(JSN, "w"), indent=1)
    write_md(kits, fx_doc)
    body = intro_pages(kits, fx_doc, report) + "".join(kit_pages(k) for k in kits)
    page = os.path.join(WORK, "power_animations.html")
    open(page, "w").write("<!doctype html><html><head><meta charset='utf-8'><title>AFTERSKY Power Animations</title>"
                          "<style>%s</style></head><body>%s</body></html>" % (CSS, body))
    print_pdf(page)
    print(PDF, round(os.path.getsize(PDF) / 1e6, 1), "MB;", MD, JSN)


if __name__ == "__main__":
    main()
