"""Merge the reworked abilities (Redesign_v3/_work/abilities/*.json) into the kit data, keeping each star's grade and
missions, then rebuild data/constellations_v3.json.

    python3 merge_abilities.py            # merge + write
    python3 merge_abilities.py --check    # only report cross-kit similarity (no writes)
    python3 merge_abilities.py --rebuild  # only rebuild data/constellations_v3.json from data/constellations/*.json

The Outer God (???) lives only in data/constellations/outer_god.json (EXTRA): it has no rework file and no missions,
and is appended last to constellations_v3.json.

The similarity report flags move pairs from DIFFERENT constellations whose effect text is close (TF-IDF cosine), so
a human can confirm every kit stays unique.
"""
import json
import os
import re
import sys

R = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Redesign_v3/"
FILES = ["historical_a", "historical_b", "fable_a", "fable_b", "god_tier"]
EXTRA = ["outer_god"]
ORDER = ["name", "epithet", "grade", "type", "signature_color", "legend", "fantasy", "signature", "passive", "m1", "moves",
         "awakening", "combo", "missions", "acquisition"]
MOVE_ORDER = ["key", "name", "kind", "story_link", "effect", "hold", "damage_tier", "cooldown_s", "range_studs", "cc",
              "vfx", "counter"]


def clean_move(m):
    """Drop 'TAP:'/'HOLD:' prefixes the writers sometimes repeat, and empty holds written as 'None'."""
    m = dict(m)
    m["effect"] = re.sub(r"^\s*TAP\s*[:.]\s*", "", m.get("effect", ""), flags=re.I)
    m["effect"] = re.sub(r"^\s*TAP\s*(\([^)]*\))\s*[:.]?\s*", r"\1 ", m["effect"], flags=re.I)
    hold = re.sub(r"^\s*HOLD\s*[:.]\s*", "", m.get("hold") or "", flags=re.I).strip()
    hold = re.sub(r"^\s*HOLD\s*(\([^)]*\))\s*[:.]?\s*", r"\1 ", hold, flags=re.I)
    if re.fullmatch(r"(none|n/a|-)?\.?(\s*\(.*\))?", hold, flags=re.I):
        hold = ""
    m["hold"] = hold
    for f in ("effect", "hold"):
        if m[f]:
            i = m[f].find(") ") + 2 if m[f].startswith("(") else 0
            m[f] = m[f][:i] + m[f][i:i + 1].upper() + m[f][i + 1:]
    return m


def load_new():
    out = {}
    for f in FILES:
        p = R + "_work/abilities/%s.json" % f
        parts = [R + "_work/abilities/%s%d.json" % (f, i) for i in (1, 2)]
        if not os.path.exists(p) and all(os.path.exists(q) for q in parts):
            json.dump(json.load(open(parts[0])) + json.load(open(parts[1])), open(p, "w"), indent=1, ensure_ascii=False)
            os.makedirs(R + "_work/abilities/parts", exist_ok=True)
            for q in parts:   # keep the halves out of abilities/*.json so names aren't counted twice
                os.replace(q, R + "_work/abilities/parts/" + os.path.basename(q))
        if os.path.exists(p):
            kits = json.load(open(p))
            for k in kits:
                k["moves"] = [clean_move(m) for m in k["moves"]]
            out[f] = kits
    return out


def similarity(kits, threshold=0.34, top=40):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    docs, meta = [], []
    for k in kits:
        for m in k["moves"]:
            docs.append("%s %s %s" % (m["name"], m["effect"], m.get("hold", "")))
            meta.append((k["name"], m["key"], m["name"]))
        docs.append(k["signature"]["name"] + " " + k["signature"]["effect"])
        meta.append((k["name"], "SIG", k["signature"]["name"]))
    vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True, min_df=1)
    X = vec.fit_transform(docs)
    S = cosine_similarity(X)
    pairs = []
    for i in range(len(docs)):
        for j in range(i + 1, len(docs)):
            if meta[i][0] != meta[j][0] and S[i, j] >= threshold:
                pairs.append((S[i, j], meta[i], meta[j]))
    pairs.sort(reverse=True)
    print("cross-kit pairs with similarity >= %.2f: %d" % (threshold, len(pairs)))
    for s, a, b in pairs[:top]:
        print("  %.2f  %s %s '%s'  <->  %s %s '%s'" % (s, a[0], a[1], a[2], b[0], b[1], b[2]))
    return pairs


def load_extra():
    return [c for f in EXTRA if os.path.exists(R + "data/constellations/%s.json" % f)
            for c in json.load(open(R + "data/constellations/%s.json" % f))]


def rebuild():
    allc = [c for f in FILES + EXTRA for c in json.load(open(R + "data/constellations/%s.json" % f))]
    json.dump(allc, open(R + "data/constellations_v3.json", "w"), indent=1, ensure_ascii=False)
    print("rebuilt data/constellations_v3.json:", len(allc), "constellations")


def main():
    if "--rebuild" in sys.argv:
        return rebuild()
    new = load_new()
    allkits = [k for f in FILES for k in new.get(f, [])]
    print("reworked kits found:", len(allkits))
    if allkits:
        similarity(allkits + load_extra())
    if "--check" in sys.argv:
        return
    if len(allkits) != 56:
        sys.exit("expected 56 reworked kits, found %d: not merging" % len(allkits))
    merged_all = []
    for f in FILES:
        path = R + "data/constellations/%s.json" % f
        old = {c["name"]: c for c in json.load(open(path))}
        merged = []
        for k in new[f]:
            o = old[k["name"]]
            c = dict(k)
            c["grade"] = o["grade"]
            c["type"] = o["type"]
            c["missions"] = o["missions"]
            c["moves"] = [{f2: m[f2] for f2 in MOVE_ORDER if f2 in m and (f2 != "hold" or m[f2])} for m in k["moves"]]
            merged.append({f2: c[f2] for f2 in ORDER if f2 in c})
        if [c["name"] for c in merged] != list(old):
            sys.exit("%s: order or names differ from the current data" % f)
        json.dump(merged, open(path, "w"), indent=2, ensure_ascii=False)
        merged_all += merged
    merged_all += load_extra()
    json.dump(merged_all, open(R + "data/constellations_v3.json", "w"), indent=1, ensure_ascii=False)
    print("merged", len(merged_all), "kits into data/constellations/ and data/constellations_v3.json")


if __name__ == "__main__":
    main()
