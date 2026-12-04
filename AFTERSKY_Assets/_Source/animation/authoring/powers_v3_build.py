"""AFTERSKY v3: build every constellation ability's animations from the 25 base animations.

    AK_OUT=<root> python3 powers_v3_build.py            # writes Animations/Data/Constellations/... under <root>
    python3 powers_v3_build.py --table                  # print the ability -> base table only (no files)

Each of the 57 kits gets:
  <Kit>_M1_1..n       its basic string (M1_STRIKE bare-handed, M1_WEAPON armed), n = the hits its M1 text names
  <Kit>_<Key>         Z X C V F tap clip
  <Kit>_<Key>_Charge  hold loop (every Z X C V; F only when the move has a hold version)
  <Kit>_<Key>_Release played when the hold is let go
  <Kit>_Awaken        its Awakening (Mastery 500) transformation
The canonical bases themselves are written to Constellations/_Base/ for reference and as fallbacks.
Outputs besides the clips: Animations/Spec/Powers_Manifest.json, Animations/Spec/Constellation_Powers.md and the
Luau map Animations/Roblox/PowerAnimationMap.lua (ability -> clip names), all regenerated each run.
"""
import json
import os
import re
import sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from powers_v3_lib import Variant, GROUP_ROOT, BASE_GROUP, slug, STYLE_TAG  # noqa: E402
from powers_v3_bases import BASES, ORDER  # noqa: E402

REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
DATA = os.path.join(REPO, "Redesign_v3", "data", "constellations_v3.json")

GRADE_DIR = {"Historical": "Historical", "Fable": "Fable", "God Tier": "God_Tier", "Outer God": "Outer_God"}

# ---------------------------------------------------------------------------------------------- weapons
# What each kit holds in its right hand, read from its v3 M1 text. Everything not listed fights bare-handed
# (elements, claws, wings, ribbons, sparks), which is most of the cast, Blox Fruits style.
WEAPON = {
    "Musashi": "katana", "Leonidas": "spear", "Joan of Arc": "spear", "Archimedes": "staff", "Boudica": "spear",
    "Hannibal": "sword_shield", "Spartacus": "sword", "Nzinga": "axe", "Alexander": "sword", "Rasputin": "staff",
    "Galileo": "staff", "Mansa Musa": "staff", "Ching Shih": "sword", "Tomoe Gozen": "spear",
    "The Monkey King": "staff", "The Boy Who Cried Wolf": "staff", "Baba Yaga": "staff",
    "The Headless Horseman": "sword", "The Pied Piper": "staff", "Rip Van Winkle": "musket", "King Arthur": "sword",
    "Jack and the Beanstalk": "axe", "Cinderella": "staff", "Momotaro": "katana", "John Henry": "hammer",
    "The One-Eyed Wanderer": "spear", "The Lord Below": "spear", "The Grey-Eyed Strategist": "spear",
    "The Smith of the Burning Mountain": "hammer", "The Shapeshifting Trickster": "dagger", "???": "staff",
}

ONE_HAND = {"???"}      # the scepter is a short one-handed rod: never two-hand it

# ------------------------------------------------------------------------------------------ classification
W = lambda *ws: re.compile(r"\b(" + "|".join(ws) + r")", re.I)   # noqa: E731

MOUNT = W("horse", "steed", "chariot", "sleigh", "mortar", "saddle", "rides", "riding", "mounted", "gallop",
          "war elephant", "elephant", "barque", "rowboat", "junk", "longship")
AERIAL_F = W("throne", "somersault", "rises into", "rise into", "soars", "ascend", "into the sky", "takes flight",
             "flies up", "hovers", "hovering", "above the battlefield", "from high above", "from the sky")
TRANSFORM = W("transform", "becomes a", "becomes an", "turns into", "takes the form", "takes his true", "true form",
              "colossus", "giant form", "shape of")
BLINK = W("teleport", "blink", "vanish", "swap", "swaps", "shadow step", "step through", "reappear", "dives? into the",
          "sinks into", "disappear", "phase")
LEAP = W("leap", "leaps", "jump", "pounce", "vault", "bound", "dive", "divebomb", "drops? down", "crash(es)? down",
         "comes down", "lands", "hop")
SPIN = W("spin", "spins", "spinning", "whirl", "whirls", "whirlwind", "cyclone", "vortex", "twirl", "pirouette",
         "tornado", "around (him|her|them|itself)", "in a ring around", "360")
BEAM = W("beam", "breath", "breathes", "ray", "torrent", "stream", "laser", "jet of", "channel", "gout", "spray",
         "line of", "wave of light")
THROW = W("throw", "throws", "hurl", "hurls", "toss", "tosses", "fling", "flings", "lob", "lobs", "launches a",
          "rolls a", "kick(s)? a", "bowls?")
SKY = W("meteor", "falls? from", "falling", "rain(s)? (down|of)", "from above", "lightning", "thunderbolt",
        "strikes down", "crashes down from", "drop(s)? from the sky", "comet", "star(s)? fall", "descends?", "column of")
RISE = W("wall", "pillar", "tower", "rises? from", "erupts? from the ground", "bursts? from the ground",
         "grows?", "sprouts?", "beanstalk", "grove", "barricade", "fortress", "pine", "tree", "statue",
         "raises", "spire")
ERUPT = W("launch", "launches", "launched", "pops?", "erupt", "erupts", "geyser", "flips? (it|them|the target) up",
          "knocks? up", "uppercut", "rising", "upward")
POUND = W("slam", "slams", "stomp", "stomps", "quake", "earthquake", "crater", "pound", "smash", "shockwave",
          "shock wave", "ground ring", "fault", "fissure", "tremor")
CRY = W("roar", "roars", "scream", "shout", "howl", "song", "sings", "sing", "melody", "tune", "plays", "whistle",
        "gaze", "stare", "cry", "cries", "bell", "laugh", "curse", "story", "tale", "speaks", "voice", "horn",
        "chant", "drum", "lullaby", "riddle", "word")
SWEEP = W("cone", "cut", "cuts", "slash", "sweep", "sweeps", "arc", "crescent", "cleave", "swing", "swipe", "rake",
          "lash", "fan")
PLANT = W("plant", "plants", "place", "places", "mark", "marks", "sigil", "circle", "trap", "snare", "rune",
          "zone", "dome", "field", "pool", "seal")
DASH = W("dash", "charge", "charges", "lunge", "rush", "drive", "dart", "sprint", "skid", "slide")


def text(m):
    return " ".join([m["name"], m.get("effect", "")])


def classify(kit, m):
    t = text(m)
    head = m["name"] + " " + m.get("effect", "")[:160]       # the first clause carries the main motion
    k = m["kind"]
    if m["key"] == "F":
        if k == "transform" or TRANSFORM.search(head):
            return "TRANSFORM_BURST"
        if AERIAL_F.search(head):
            return "ULT_ASCEND"
        return "ULT_GROUND"
    if MOUNT.search(head) and k in ("dash", "aoe", "summon", "construct"):
        return "MOUNT_CHARGE"
    if k == "counter":
        return "COUNTER_GUARD"
    if k == "stance":
        return "COUNTER_GUARD"
    if k == "transform":
        return "TRANSFORM_BURST"
    if k == "swap":
        return "FLASH_STEP"
    if k == "buff":
        return "WAR_CRY" if CRY.search(head) else "POWER_SURGE"
    if k == "grab":
        return "GRAB_HAUL"
    if k == "summon":
        if SKY.search(head):
            return "SKY_CALL"
        if RISE.search(head):
            return "EARTH_RAISE"
        return "SUMMON_COMMAND"
    if k == "dash":
        if BLINK.search(head):
            return "FLASH_STEP"
        if LEAP.search(head):
            return "LEAP_SLAM"
        if SPIN.search(head):
            return "CYCLONE_SPIN"
        return "LUNGE_DASH"
    if k == "projectile":
        if SKY.search(head):
            return "SKY_CALL"
        if BEAM.search(head):
            return "TWIN_BEAM"
        if THROW.search(head):
            return "HURL_OVERHEAD"
        return "PALM_BLAST"
    if k == "construct":
        if RISE.search(head):
            return "EARTH_RAISE"
        return "PLANT_SIGIL"
    if k in ("zone", "trap"):
        if SKY.search(head):
            return "SKY_CALL"
        if RISE.search(head):
            return "EARTH_RAISE"
        if CRY.search(m["name"]):
            return "WAR_CRY"
        return "PLANT_SIGIL"
    # aoe
    if LEAP.search(head):
        return "LEAP_SLAM"
    if POUND.search(head):
        return "GROUND_POUND"
    if SPIN.search(head):
        return "CYCLONE_SPIN"
    if ERUPT.search(head) or RISE.search(head):
        return "RISING_LAUNCH"
    if SKY.search(head):
        return "SKY_CALL"
    if CRY.search(head):
        return "WAR_CRY"
    if BEAM.search(head):
        return "TWIN_BEAM"
    if DASH.search(head):
        return "LUNGE_DASH"
    return "SWEEP_ARC"


# Hand-checked corrections where the first clause misleads the keyword rules (kit, key) -> base.
OVERRIDES = {
    ("Musashi", "V"): "EARTH_RAISE", ("Musashi", "F"): "ULT_GROUND",
    ("Leonidas", "X"): "PALM_BLAST", ("Leonidas", "C"): "COUNTER_GUARD",
    ("Joan of Arc", "V"): "PLANT_SIGIL", ("Joan of Arc", "F"): "ULT_GROUND",
    ("Tesla", "F"): "ULT_ASCEND",
    ("Archimedes", "Z"): "RISING_LAUNCH", ("Archimedes", "V"): "TWIN_BEAM",
    ("Boudica", "V"): "HURL_OVERHEAD",
    ("Sun Tzu", "V"): "SKY_CALL",
    ("Hannibal", "Z"): "SUMMON_COMMAND",
    ("Spartacus", "Z"): "POWER_SURGE", ("Spartacus", "C"): "GRAB_HAUL",
    ("Nzinga", "C"): "GRAB_HAUL", ("Nzinga", "F"): "ULT_GROUND",
    ("Alexander", "X"): "MOUNT_CHARGE",
    ("Rasputin", "C"): "FLASH_STEP", ("Rasputin", "V"): "WAR_CRY",
    ("Houdini", "V"): "SKY_CALL",
    ("Leonardo", "Z"): "SUMMON_COMMAND", ("Leonardo", "X"): "CYCLONE_SPIN",
    ("Galileo", "V"): "SKY_CALL",
    ("Ada Lovelace", "C"): "SWEEP_ARC", ("Ada Lovelace", "V"): "SKY_CALL",
    ("Mansa Musa", "X"): "FLASH_STEP", ("Mansa Musa", "V"): "SUMMON_COMMAND",
    ("Ching Shih", "V"): "SUMMON_COMMAND",
    ("The Tortoise", "X"): "SUMMON_COMMAND", ("The Tortoise", "C"): "LEAP_SLAM",
    ("Icarus", "C"): "POWER_SURGE", ("Icarus", "V"): "SKY_CALL", ("Icarus", "F"): "ULT_ASCEND",
    ("The Big Bad Wolf", "Z"): "WAR_CRY", ("The Big Bad Wolf", "C"): "TWIN_BEAM",
    ("The Boy Who Cried Wolf", "Z"): "WAR_CRY",
    ("Baba Yaga", "X"): "SWEEP_ARC", ("Baba Yaga", "C"): "WAR_CRY",
    ("The Snow Queen", "C"): "POWER_SURGE",
    ("The Headless Horseman", "C"): "WAR_CRY", ("The Headless Horseman", "V"): "SUMMON_COMMAND",
    ("The Pied Piper", "X"): "WAR_CRY", ("The Pied Piper", "C"): "SUMMON_COMMAND",
    ("Rip Van Winkle", "Z"): "PALM_BLAST", ("Rip Van Winkle", "X"): "HURL_OVERHEAD",
    ("Rip Van Winkle", "V"): "SUMMON_COMMAND",
    ("The Kitsune", "X"): "POWER_SURGE", ("The Kitsune", "V"): "SKY_CALL",
    ("The Little Match Girl", "Z"): "SWEEP_ARC", ("The Little Match Girl", "X"): "TWIN_BEAM",
    ("The Little Match Girl", "V"): "EARTH_RAISE",
    ("King Arthur", "Z"): "HURL_OVERHEAD", ("King Arthur", "X"): "SWEEP_ARC", ("King Arthur", "C"): "SKY_CALL",
    ("Anansi", "X"): "PALM_BLAST", ("Anansi", "V"): "HURL_OVERHEAD",
    ("Medusa", "C"): "LEAP_SLAM", ("Medusa", "V"): "SWEEP_ARC",
    ("Jack and the Beanstalk", "X"): "HURL_OVERHEAD", ("Jack and the Beanstalk", "V"): "PLANT_SIGIL",
    ("Hansel and Gretel", "Z"): "FLASH_STEP", ("Hansel and Gretel", "X"): "SUMMON_COMMAND",
    ("Hansel and Gretel", "V"): "EARTH_RAISE",
    ("Rumpelstiltskin", "X"): "HURL_OVERHEAD", ("Rumpelstiltskin", "C"): "GRAB_HAUL",
    ("Rumpelstiltskin", "V"): "EARTH_RAISE",
    ("Cinderella", "Z"): "SWEEP_ARC",
    ("Momotaro", "Z"): "SWEEP_ARC", ("Momotaro", "X"): "GROUND_POUND",
    ("John Henry", "Z"): "CYCLONE_SPIN", ("John Henry", "X"): "HURL_OVERHEAD", ("John Henry", "C"): "SWEEP_ARC",
    ("John Henry", "V"): "GROUND_POUND",
    ("The Firebird", "X"): "HURL_OVERHEAD", ("The Firebird", "C"): "GRAB_HAUL", ("The Firebird", "V"): "CYCLONE_SPIN",
    ("The Firebird", "F"): "ULT_ASCEND",
    ("The Thunder Sovereign", "Z"): "TWIN_BEAM", ("The Thunder Sovereign", "X"): "LEAP_SLAM",
    ("The Thunder Sovereign", "C"): "EARTH_RAISE", ("The Thunder Sovereign", "V"): "HURL_OVERHEAD",
    ("The One-Eyed Wanderer", "Z"): "HURL_OVERHEAD", ("The One-Eyed Wanderer", "C"): "EARTH_RAISE",
    ("The One-Eyed Wanderer", "V"): "SKY_CALL",
    ("The Weigher of Hearts", "X"): "EARTH_RAISE",
    ("The Broken Moon", "C"): "POWER_SURGE",
    ("The Fire-Thief", "C"): "PALM_BLAST",
    ("The Lord Below", "X"): "FLASH_STEP", ("The Lord Below", "V"): "GROUND_POUND",
    ("The Grey-Eyed Strategist", "Z"): "PALM_BLAST", ("The Grey-Eyed Strategist", "X"): "LUNGE_DASH",
    ("The Grey-Eyed Strategist", "V"): "SUMMON_COMMAND",
    ("The Smith of the Burning Mountain", "X"): "LEAP_SLAM",
    ("The Feathered Serpent", "X"): "FLASH_STEP", ("The Feathered Serpent", "C"): "WAR_CRY",
    ("The Feathered Serpent", "V"): "RISING_LAUNCH",
    ("The Shapeshifting Trickster", "C"): "WAR_CRY", ("The Shapeshifting Trickster", "V"): "HURL_OVERHEAD",
    ("The Sun Who Sails", "V"): "EARTH_RAISE",
    ("???", "Z"): "WAR_CRY", ("???", "V"): "SKY_CALL", ("???", "F"): "ULT_ASCEND",
}

AERIAL = W("altitude", "midair", "mid-air", "in the air", "airborne", "while flying", "hovering", "hovers", "soars", "glides",
           "from above", "on (his|her|its) wings", "wings? (beat|spread)")


def m1_hits(kit):
    """Hits in the kit's basic string, read from its M1 text ("three cuts and a crossing X-cut" = 4)."""
    s = kit["m1"].lower()
    nums = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
    mm = re.search(r"(\d)-hit", s) or re.search(r"\b(two|three|four|five|six)[- ]hit", s)
    if mm:
        g = mm.group(1)
        return max(3, min(5, int(g) if g.isdigit() else nums[g]))
    first = re.split(r";|\.\s", s)[0]
    first = re.sub(r"\([^)]*\)", "", first)
    if ":" in first[:40]:
        first = first.split(":", 1)[1]
    n = 0
    for part in re.split(r",\s*(?:then\s+|and\s+)?|\s+and\s+|\s+then\s+", first):
        w = part.strip().split(" ", 1)[0]
        if w in nums:
            n += nums[w]
        elif w in ("a", "an"):
            n += 1
    return max(3, min(5, n or 4))


def kit_slug(kit):
    name = kit["name"]
    if kit["grade"] == "God Tier" and name.startswith("The "):
        name = name[4:]
    if name == "???":
        return "Outer_God"
    return slug(name)


def variant_for(kit, key, t, tier, base_id):
    weapon = WEAPON.get(kit["name"], "none")
    aerial = bool(AERIAL.search(t)) and base_id in ("PALM_BLAST", "TWIN_BEAM", "HURL_OVERHEAD", "SKY_CALL",
                                                     "SWEEP_ARC", "CYCLONE_SPIN", "WAR_CRY")
    hold_long = 1.4 if base_id == "TWIN_BEAM" and re.search(r"\bfor (\d(\.\d)?|\d+) s\b|channel", t) else 1.0
    kneel = tier >= 4 and base_id in ("GROUND_POUND", "EARTH_RAISE", "PLANT_SIGIL", "ULT_GROUND")
    seed = kit["name"] + "/" + key
    mirror = (sum(map(ord, seed)) % 2 == 1) and weapon == "none" and key not in ("M1", "Awaken")
    return Variant(grade=kit["grade"], weapon=weapon, mirror=mirror, tier=tier, aerial=aerial, seed=seed,
                   hold_long=hold_long, kneel=kneel, one_hand=kit["name"] in ONE_HAND)


def plan():
    kits = json.load(open(DATA))
    rows = []
    for kit in kits:
        ks = kit_slug(kit)
        weapon = WEAPON.get(kit["name"], "none")
        rows.append(dict(kit=kit, slug=ks, key="M1", base="M1_WEAPON" if weapon != "none" else "M1_STRIKE",
                         name="M1 string", kind="m1", hits=m1_hits(kit), weapon=weapon))
        for m in kit["moves"]:
            b = OVERRIDES.get((kit["name"], m["key"])) or classify(kit, m)
            rows.append(dict(kit=kit, slug=ks, key=m["key"], base=b, name=m["name"], kind=m["kind"], move=m,
                             weapon=weapon, hold=bool(m.get("hold"))))
        rows.append(dict(kit=kit, slug=ks, key="Awaken", base="AWAKEN", name=kit["awakening"]["name"], kind="awaken",
                         weapon=weapon))
    return rows


def print_table(rows):
    c = Counter()
    for r in rows:
        if r["key"] in ("M1", "Awaken"):
            continue
        c[r["base"]] += 1
        print("%-28s %s %-11s %-16s %-36s | %s" % (r["kit"]["name"][:28], r["key"], r["kind"], r["base"],
                                                   r["name"][:36], r["move"]["effect"][:90]))
    print()
    for b in ORDER:
        print("%-16s %d" % (b, c[b]))


# ------------------------------------------------------------------------------------------------ build
def build_bases():
    from powers_v3_clips import power_clips, m1_clips, awaken_clip
    out = []
    for bid in ORDER:
        notes = "BASE %s (%s): %s Used for: %s." % (bid, BASES[bid]["title"], BASES[bid]["desc"], BASES[bid]["use"])
        if bid in ("M1_STRIKE", "M1_WEAPON"):
            v = Variant(weapon="none" if bid == "M1_STRIKE" else "sword", seed="base", accent=0.0)
            out += m1_clips(BASE_GROUP, "Base_" + bid, bid, v, 5, notes)
        elif bid == "AWAKEN":
            out += awaken_clip(BASE_GROUP, "Base", Variant(seed="base", accent=0.0), notes)
        else:
            out += power_clips(BASE_GROUP, "Base_" + bid, bid, Variant(seed="base", accent=0.0), notes)
    return out


def build(rows):
    from powers_v3_clips import power_clips, m1_clips, awaken_clip
    manifest = OrderedDict()
    anims = []
    for r in rows:
        kit = r["kit"]
        group = "%s/%s/%s" % (GROUP_ROOT, GRADE_DIR[kit["grade"]], r["slug"])
        entry = manifest.setdefault(kit["name"], OrderedDict(
            grade=kit["grade"], type=kit["type"], folder=group, slug=r["slug"], weapon=r["weapon"], moves=OrderedDict()))
        b = BASES[r["base"]]
        head = "%s %s '%s'" % (kit["name"], r["key"], r["name"])
        if r["key"] == "M1":
            v = variant_for(kit, "M1", kit["m1"], 2, r["base"])
            clips = m1_clips(group, r["slug"], r["base"], v, r["hits"],
                             "%s | base %s | %s" % (head, r["base"], kit["m1"][:220]))
            entry["moves"]["M1"] = OrderedDict(name="M1 string", kind="m1", base=r["base"], hits=r["hits"],
                                               clips=[a.name for a in clips])
        elif r["key"] == "Awaken":
            v = variant_for(kit, "Awaken", kit["awakening"].get("effect", ""), 5, "AWAKEN")
            clips = awaken_clip(group, r["slug"], v, "%s | base AWAKEN | %s" % (head, kit["awakening"].get("effect", "")[:220]))
            entry["moves"]["Awaken"] = OrderedDict(name=r["name"], kind="awaken", base="AWAKEN",
                                                   clips=[a.name for a in clips])
        else:
            m = r["move"]
            v = variant_for(kit, r["key"], text(m), m.get("damage_tier", 3), r["base"])
            with_hold = r["hold"]
            notes = "%s (%s) | base %s (%s) | %s" % (head, m["kind"], r["base"], b["title"], m.get("effect", "")[:200])
            if with_hold:
                notes += " | hold: " + m["hold"][:160]
            clips = power_clips(group, "%s_%s" % (r["slug"], r["key"]), r["base"], v, notes, with_hold=with_hold)
            names = [a.name for a in clips]
            entry["moves"][r["key"]] = OrderedDict(
                name=m["name"], kind=m["kind"], base=r["base"], tap=names[0],
                charge=names[1] if len(names) > 1 else None, release=names[2] if len(names) > 2 else None,
                mirrored=v.mirror, aerial=v.aerial, tier=m.get("damage_tier"),
                length=round(clips[0].length, 3), release_at=_first_marker(clips[0], ("Release", "HitStart", "Teleport", "ModelSwap", "ParryStart")))
        anims += clips
    return manifest, anims


def _first_marker(a, names):
    ts = [m["t"] for m in a.markers if m["name"] in names]
    return round(min(ts), 3) if ts else None


def write_manifest(manifest, root):
    spec = os.path.join(root, "Animations", "Spec")
    os.makedirs(spec, exist_ok=True)
    doc = OrderedDict(
        about="AFTERSKY v3 constellation power animations: every ability -> its base animation type and clip names. "
              "Generated by _Source/animation/authoring/powers_v3_build.py; do not edit by hand.",
        bases=OrderedDict((b, OrderedDict(title=BASES[b]["title"], desc=BASES[b]["desc"], use=BASES[b]["use"]))
                          for b in ORDER),
        kits=manifest)
    with open(os.path.join(spec, "Powers_Manifest.json"), "w") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False)
        f.write("\n")


def lua_s(x):
    return '"' + str(x).replace("\\", "\\\\").replace('"', '\\"') + '"'


def write_luau(manifest, root):
    out = os.path.join(root, "Animations", "Roblox")
    os.makedirs(out, exist_ok=True)
    L = ["-- AFTERSKY v3 PowerAnimationMap (ModuleScript, ReplicatedStorage.AFTERSKY_Animations.PowerAnimationMap)",
         "-- GENERATED by _Source/animation/authoring/powers_v3_build.py from Redesign_v3/data/constellations_v3.json.",
         "-- Which animation each constellation ability plays. Every ability uses one of 25 base animation types",
         "-- (Base), and its own clips are derived from that base, so names here are real AnimationIndex names.",
         "--   Map.Get(kitName, key)            -> { Base, Tap, Charge, Release, ... } for \"Z\" \"X\" \"C\" \"V\" \"F\"",
         "--   Map.M1(kitName, hitIndex)        -> clip name for hit i of the kit's basic string (wraps)",
         "--   Map.Awaken(kitName)              -> the kit's Awakening clip",
         "--   Map.Clip(kitName, key, phase)    -> phase \"Tap\" | \"Charge\" | \"Release\" (falls back to Tap)",
         "-- Play the tap clip on a quick press; on hold play Charge (looped) and then Release when the key is let go.",
         "local Map = {}",
         "Map.Kits = {"]
    for kname, e in manifest.items():
        L.append("\t[%s] = {" % lua_s(kname))
        L.append("\t\tGrade = %s, Folder = %s, Weapon = %s," % (lua_s(e["grade"]), lua_s(e["folder"]), lua_s(e["weapon"])))
        m1 = e["moves"]["M1"]
        L.append("\t\tM1Base = %s, M1 = { %s }," % (lua_s(m1["base"]), ", ".join(lua_s(c) for c in m1["clips"])))
        L.append("\t\tAwaken = %s," % lua_s(e["moves"]["Awaken"]["clips"][0]))
        for key in ("Z", "X", "C", "V", "F"):
            mv = e["moves"].get(key)
            if not mv:
                continue
            parts = ["Name = %s" % lua_s(mv["name"]), "Base = %s" % lua_s(mv["base"]), "Tap = %s" % lua_s(mv["tap"])]
            if mv["charge"]:
                parts += ["Charge = %s" % lua_s(mv["charge"]), "Release = %s" % lua_s(mv["release"])]
            if mv["release_at"] is not None:
                parts.append("ReleaseAt = %s" % mv["release_at"])
            L.append("\t\t%s = { %s }," % (key, ", ".join(parts)))
        L.append("\t},")
    L += ["}",
          "",
          "function Map.Get(kitName, key)",
          "\tlocal k = Map.Kits[kitName]",
          "\treturn k and k[key] or nil",
          "end",
          "",
          "function Map.Clip(kitName, key, phase)",
          "\tlocal m = Map.Get(kitName, key)",
          "\tif not m then",
          "\t\treturn nil",
          "\tend",
          "\treturn m[phase or \"Tap\"] or m.Tap",
          "end",
          "",
          "function Map.M1(kitName, i)",
          "\tlocal k = Map.Kits[kitName]",
          "\tif not k then",
          "\t\treturn nil",
          "\tend",
          "\treturn k.M1[((i - 1) % #k.M1) + 1]",
          "end",
          "",
          "function Map.Awaken(kitName)",
          "\tlocal k = Map.Kits[kitName]",
          "\treturn k and k.Awaken or nil",
          "end",
          "",
          "return Map",
          ""]
    with open(os.path.join(out, "PowerAnimationMap.lua"), "w") as f:
        f.write("\n".join(L))


def write_spec(manifest, root, counts):
    spec = os.path.join(root, "Animations", "Spec")
    L = ["# Constellation Powers: Animation Types (v3)", "",
         "Generated by `_Source/animation/authoring/powers_v3_build.py`. Every v3 ability (Z X C V F), each kit's M1",
         "string and its Awakening is assigned **one base animation type** below and gets its own clips derived from",
         "that base (side, weapon, grade style, power tier, airborne, small seeded accents). The style target is a",
         "snappy anime-fighter feel: fast anticipation, a held trembling windup, a near-instant release with",
         "overshoot and hit-stop, a long held release pose for the VFX, and a quick recovery.", "",
         "Clip names: `<Kit>_<Key>` (tap), `<Kit>_<Key>_Charge` (hold loop), `<Kit>_<Key>_Release` (on key-up),",
         "`<Kit>_M1_<i>`, `<Kit>_Awaken`. Canonical bases: `Constellations/_Base/Base_<TYPE>*`. In Luau, use",
         "`PowerAnimationMap` (`Animations/Roblox/PowerAnimationMap.lua`). Full data: `Spec/Powers_Manifest.json`.", "",
         "![All 25 base types, looping](Powers_Showcase.gif)", "",
         "Particles and effects for every ability (fired on these clips' markers): `Spec/Powers_VFX.md`, runtime "
         "`Roblox/PowerVFX.lua`; per-kit showcase reels (arena, dummies, every move at full range): `<Kit>_Showcase.mp4`.", "",
         "## Grade style", "",
         "| Grade | Feel |", "|---|---|",
         "| Historical | grounded and quick: shortest windups, crisp recoveries |",
         "| Fable | floaty: a small hover bob on releases and holds, slightly longer holds |",
         "| God Tier | heavy: 35% longer windups, slower snaps, a hit-stop freeze on every release |",
         "| ??? (Outer God) | wrong: always hovering, head tilted, some transitions skip frames (Constant easing) |", "",
         "## The 25 base types", "",
         "| # | Type | Name | Motion | Used for | Abilities |", "|---|---|---|---|---|---|"]
    for i, b in enumerate(ORDER, 1):
        B_ = BASES[b]
        L.append("| %d | `%s` | %s | %s | %s | %d |" % (i, b, B_["title"], B_["desc"], B_["use"], counts.get(b, 0)))
    L += ["", "## Every ability", ""]
    grade_order = ["Historical", "Fable", "God Tier", "Outer God"]
    for g in grade_order:
        L += ["### %s" % (g if g != "Outer God" else "??? (Outer God)"), "",
              "| Kit | Key | Ability | Kind | Base | Clips |", "|---|---|---|---|---|---|"]
        for kname, e in manifest.items():
            if e["grade"] != g:
                continue
            for key, mv in e["moves"].items():
                if key == "M1":
                    clips = "`%s` .. `%s`" % (mv["clips"][0], mv["clips"][-1])
                    L.append("| %s | M1 | %d-hit string | m1 | `%s` | %s |" % (kname, mv["hits"], mv["base"], clips))
                elif key == "Awaken":
                    L.append("| %s | Awaken | %s | awaken | `AWAKEN` | `%s` |" % (kname, mv["name"].replace("|", "/"), mv["clips"][0]))
                else:
                    clips = "`%s`" % mv["tap"] + (" + Charge/Release" if mv["charge"] else "")
                    L.append("| %s | %s | %s | %s | `%s` | %s |" % (kname, key, mv["name"].replace("|", "/"), mv["kind"],
                                                                   mv["base"], clips))
        L.append("")
    with open(os.path.join(spec, "Constellation_Powers.md"), "w") as f:
        f.write("\n".join(L))


def _build_kit(kname):
    """Worker: build and save one kit's clips. Returns (kit name, manifest entry, [(group, name, warnings)])."""
    rows = [r for r in plan() if r["kit"]["name"] == kname]
    manifest, anims = build(rows)
    for a in anims:
        a.save(quiet=True)
    return kname, manifest[kname], [(a.group, a.name, a.warnings) for a in anims]


def _build_bases_saved(_=None):
    out = build_bases()
    for a in out:
        a.save(quiet=True)
    return [(a.group, a.name, a.warnings) for a in out]


if __name__ == "__main__":
    from multiprocessing import Pool
    rows = plan()
    if "--table" in sys.argv:
        print_table(rows)
        sys.exit(0)
    root = os.environ.get("AK_OUT", REPO)
    kits = list(OrderedDict.fromkeys(r["kit"]["name"] for r in rows))
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    with Pool(os.cpu_count() or 2) as pool:
        base_job = pool.apply_async(_build_bases_saved)
        results = pool.map(_build_kit, [k for k in kits if not only or k in only], chunksize=1)
        base_res = base_job.get()
    manifest = OrderedDict((k, e) for k, e, _ in results)
    allw = base_res + [w for _, _, ws in results for w in ws]
    if not only:
        counts = Counter(r["base"] for r in rows)
        write_manifest(manifest, root)
        write_luau(manifest, root)
        write_spec(manifest, root, counts)
    bad = [x for x in allw if x[2]]
    print("[powers] %d clips (%d base) for %d kits; %d with warnings"
          % (len(allw), len(base_res), len(manifest), len(bad)))
    kinds = Counter()
    for g, n, w in bad:
        for x in w:
            kinds[re.sub(r"(?<![A-Z])[-\d.]+", "#", x)[:60]] += 1
    for k, c in kinds.most_common(12):
        print("   %4d  %s" % (c, k))
    if "--warnings" in sys.argv:
        with open(os.path.join(root, "powers_warnings.json"), "w") as f:
            json.dump(bad, f, indent=0)
