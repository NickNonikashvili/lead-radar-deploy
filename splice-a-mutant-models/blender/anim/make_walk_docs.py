"""
Fill the per-body table in Walk_Animations/Walk_Spec.md from 3_Animations/walk_data.json.
    python3 anim/make_walk_docs.py WALK_DIR
The table sits between the lines <!-- BODY TABLE --> and <!-- /BODY TABLE -->.
"""
import json
import os
import sys

MOTION = {
    "quad": "four-legged walk, diagonal pairs together; head nods, tail sways",
    "sprawl": "lizard walk, one foot at a time, body wiggles",
    "insect6": "tripod gait: three legs down, three swinging",
    "insect4": "four walking legs in diagonal pairs; forelegs held up",
    "arach8": "eight legs, four down and four swinging",
    "biped": "two-legged walk with arm swing and a little sway",
    "bird": "bird walk, head bobbing forward and back",
    "march": "heavy two-legged march",
    "flapwalk": "crouched waddle with wing flaps",
    "ape": "knuckle walk: the arms are the front legs",
    "hop": "hops: squash, leap, land",
    "glide": "glides on its foot, eye stalks bob",
    "tentacle": "drifts on rippling tentacles",
    "rear": "slithers upright, swaying",
    "float": "floats and bobs; robes, wings and frills sway",
    "swim": "swims through the air, tail beating",
    "roll": "turns side-on and rolls like a hoop",
}
NOTES = {
    "Unicorn": "one front leg stays raised in a prance and steps in the air",
    "Glitch": "10 poses a cycle, Constant easing (choppy on purpose)",
    "Ouroboros": "rolls; speed = ring circumference per cycle",
    "Frog": "big leap with a leg kick",
    "Blob": "arms fling up on each hop",
    "Hydra": "the three heads sway out of step",
    "Kitsune": "the three tails sway out of step",
    "Spider": "abdomen bobs and sways",
    "Scorpion": "tail segments wave",
    "Moonmoth": "raised forelegs and wings beat slowly",
    "Bat": "wings beat as it waddles",
    "Starwhale": "the stardust ring stays on the ground",
    "Worm": "the sand mound stays on the ground",
    "Hornet": "hovers on buzzing wings, the stinger swings",
    "Piranha": "the tail sweeps side to side like a real fish",
    "Cobra": "rears up, hood swaying",
    "Jellyfish": "the bell rises and sinks, tentacles trail in a wave",
    "Manticore": "the scorpion tail stays curled over its back",
    "Skyserpent": "the long body sweeps side to side like a ribbon",
    "Shardback": "slow and heavy on purpose",
    "Worldroot": "slow and heavy on purpose; the branch arms swing",
    "Null": "jumps between 10 poses a cycle, like Glitch",
}


def main():
    wd = sys.argv[1]
    data = json.load(open(os.path.join(wd, "3_Animations", "walk_data.json")))
    rows = ["| Body | Family | Motion | Cycle (s) | Natural speed (studs/s) | Stride (studs) | Joints | Notes |",
            "|---|---|---|---|---|---|---|---|"]
    for body, d in data.items():
        stride = "%.2f" % d["stride"] if d["stepping"] else "-"
        rows.append("| %s | %s | %s | %.2f | %.2f | %s | %d | %s |" % (
            body, d["family"], MOTION.get(d["family"], ""), d["cycle"], d["naturalSpeed"], stride,
            len(d["bones"]), NOTES.get(body, "")))
    p = os.path.join(wd, "Walk_Spec.md")
    s = open(p).read()
    a, b = s.index("<!-- BODY TABLE -->"), s.index("<!-- /BODY TABLE -->")
    s = s[:a] + "<!-- BODY TABLE -->\n" + "\n".join(rows) + "\n" + s[b:]
    open(p, "w").write(s)
    js = [len(d["bones"]) for d in data.values()]
    sp = sorted(d["naturalSpeed"] for b, d in data.items() if b != "Ouroboros")
    print("bodies", len(data), "joints %d..%d median %d" % (min(js), max(js), sorted(js)[len(js) // 2]),
          "speed %.2f..%.2f (without Ouroboros)" % (sp[0], sp[-1]), "Ouroboros %.2f" % data["Ouroboros"]["naturalSpeed"])


if __name__ == "__main__":
    main()
