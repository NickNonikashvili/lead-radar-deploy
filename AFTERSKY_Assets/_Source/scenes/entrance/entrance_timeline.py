"""Shared timing for the entrance scene: the same model EntranceScene.lua plays (lead-in per beat, subtitle fade-out,
gap between lines, written pauses). Uses the real voice-line lengths from VO/vo_manifest.json when they exist."""
import json, os
from entrance_script import BEATS, line_seconds

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
VO_DIR = ROOT + "Story/EntranceScene/VO/"
MANIFEST = VO_DIR + "vo_manifest.json"
FADE_IN, LEAD_IN, GAP, SUB_OUT = 1.2, 0.6, 0.2, 0.35
NARRATION = "Split"          # "Split": Wren's six lines in Wren's voice, the rest narrator. "NarratorOnly": all narrator.


def speaker(beat, line):
    return line.get("speaker") or beat.get("speaker") or "narrator"


def manifest():
    if os.path.exists(MANIFEST):
        return json.load(open(MANIFEST))
    return None


def apply_durations(mode=NARRATION):
    m = manifest()
    durs = (m or {}).get("lines", {})
    for b in BEATS:
        for l in b["lines"]:
            l["speaker"] = speaker(b, l)
            d = durs.get(l["id"], {})
            use_voice = mode == "Split" and l["speaker"] == "voice" and d.get("voice")
            real = d.get("voice") if use_voice else d.get("narrator")
            l["est"] = round(real, 2) if real else line_seconds(l)
    return m is not None


def timeline(cut):
    t = FADE_IN
    out = []
    for b in BEATS:
        lines = [l for l in b["lines"] if cut == "Full" or l.get("short")]
        if not lines:
            continue
        bt = t
        t += LEAD_IN
        rows = []
        for l in lines:
            rows.append((t, t + l["est"], l))
            t += l["est"] + SUB_OUT + GAP + l.get("after", 0)
        pan_dur = LEAD_IN + sum(l["est"] + 0.7 + GAP + l.get("after", 0) for l in lines)
        out.append(dict(b=b, t0=bt, t1=t, rows=rows, pan_dur=pan_dur))
    return out, t
