"""
Writes the v0.4 roster expansion spec and data files from sam/roster_v04.py, so the numbers in the
documents always match the models.

    python make_spec_v04.py OUT_DIR

OUT_DIR gets:
    Roster_Spec.md        the design spec (bodies, traits, mutations, rules, model contract)
    1_Data/roster_v04.json    the same numbers as data
    1_Data/RosterV04Data.lua  a ModuleScript with the same numbers, for the code session to read or copy

If the mutation builder (sam/mutations_v04.py) can be imported (it needs Blender's bpy), its ROBLOX_FX
table is added to the spec and the data. Without bpy the files are written without it.
"""
import ast
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sam import roster_v04 as R  # noqa: E402

FX = {}
try:  # optional: the mutation builder's particle notes
    import bpy  # noqa: F401
    from sam import mutations_v04 as _mu
    FX = dict(getattr(_mu, "ROBLOX_FX", {}))
except Exception:
    FX = {}

def _palette():
    """name -> hex from sam/core.py PALETTE, read as data (no Blender needed)."""
    for node in ast.parse(open(os.path.join(HERE, "sam", "core.py")).read()).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "PALETTE" for t in node.targets):
            return dict(ast.literal_eval(node.value))
    return {}


PAL = _palette()


def body_hex(b):
    return b.get("hex") or PAL.get(b.get("color"), "")


TRAIT_GROUPS = {}
try:
    from sam import traits_v04 as _tr
    TRAIT_GROUPS = dict(getattr(_tr, "TRAIT_RIG", {}))
except Exception:
    TRAIT_GROUPS = {}


def short(n):
    if n is None:
        return "not sold"
    for div, suf in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")):
        if n >= div:
            v = n / div
            s = ("%.2f" % v).rstrip("0").rstrip(".") if v < 10 else ("%.1f" % v).rstrip("0").rstrip(".")
            return s + suf
    return ("%.2f" % n).rstrip("0").rstrip(".")


def num(n):
    return ("{:,}".format(n) if float(n).is_integer() else str(n)).replace(".0,", ",")


def shown(t):
    return "`%s`" % R.TIER12_NAME if t == "Glitched" else t


# ------------------------------------------------------------------ body mutation pools
EXCLUDED_FROM_POOLS = {"Angel", "Demon", "Axolotl"}  # event and VIP bodies stay out of the draw, as now


def mutation_pools():
    """For each tier: which bodies a body mutation from the tier below can give, with a weight.
    Richer bodies are rarer inside a tier (the live rule); the weight is 100 x sqrt(cheapest income / income)."""
    pools = {}
    for i, t in enumerate(R.TIERS):
        if i == 0:
            continue
        bodies = [b for b in R.ALL_BODIES if b["tier"] == t and b["name"] not in EXCLUDED_FROM_POOLS]
        if not bodies:
            continue
        lo = min(b["income"] for b in bodies)
        pools[t] = [(b["name"], max(5, round(100 * math.sqrt(lo / b["income"]))), b["new"]) for b in bodies]
    return pools


def body_rows():
    rows = []
    for b in R.ALL_BODIES:
        rows.append(dict(name=b["name"], new=b["new"], tier=b["tier"], tier_shown=R.tier_shown(b["tier"]),
                         power=b["power"], income=b["income"], price=b["price"], how=b["how"],
                         family=b.get("family"), color=body_hex(b), concept=b.get("concept")))
    return rows


def write_json(out, pools):
    data = dict(
        version="0.4",
        tiers=[dict(name=t, shown=R.tier_shown(t), power_from=f, color=c, color2=c2)
               for t, f, c, c2 in zip(R.TIERS, R.TIER_FROM, R.TIER_COLOR, R.TIER_COLOR2)],
        bodies=body_rows(),
        body_mutation_pools={t: [dict(body=n, weight=w) for n, w, _ in p] for t, p in pools.items()},
        new_trait_slots=R.NEW_SLOTS,
        traits=[dict(id=i, name=n, rarity=r, slot=s, bonus_pct=b, perk=p, look=l,
                     rig_group=TRAIT_GROUPS.get(i)) for i, n, r, s, b, p, l in R.NEW_TRAITS],
        combos=[dict(name=n, traits=[a, b], bonus_pct=x) for n, a, b, x in R.NEW_COMBOS],
        mutations=[dict(id=i, name=n, income_mult=m, how=h, look=l, fx=FX.get(i))
                   for i, n, m, h, l in R.MUTATIONS],
        event_marks=[dict(id=i, income_mult=m, event=e) for i, m, e in R.EVENT_MARKS],
        weathers=dict(roll="once at the start of each in-game day (20 minutes), for the whole server",
                      clear_chance=R.WEATHER_NONE,
                      list=[dict(id=i, chance=c, minutes=mi, what=wh) for i, c, mi, wh in R.WEATHERS]),
        haunted_hour=R.HAUNTED_HOUR,
        mutation_rules=dict(stack="1 + sum(mult - 1)", max_per_mutant=3, splice_keep_chance=0.25,
                            event_marks_count=True),
    )
    with open(os.path.join(out, "1_Data", "roster_v04.json"), "w") as f:
        json.dump(data, f, indent=1)
    return data


def lua_value(v, ind=""):
    if v is None:
        return "nil"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        if isinstance(v, float) and v.is_integer() and abs(v) < 1e15:
            return str(int(v))
        return repr(v)
    if isinstance(v, str):
        return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
    nxt = ind + "\t"
    if isinstance(v, (list, tuple)):
        if not v:
            return "{}"
        return "{\n" + "".join(nxt + lua_value(x, nxt) + ",\n" for x in v) + ind + "}"
    if isinstance(v, dict):
        if not v:
            return "{}"
        parts = []
        for k, x in v.items():
            key = k if k.isidentifier() else "[" + lua_value(k) + "]"
            parts.append(nxt + key + " = " + lua_value(x, nxt) + ",\n")
        return "{\n" + "".join(parts) + ind + "}"
    raise TypeError(type(v))


def write_lua(out, data):
    head = ("-- RosterV04Data: Grow a Mutant v0.4 roster expansion, as data.\n"
            "-- Generated from blender/sam/roster_v04.py by blender/make_spec_v04.py. Do not edit by hand:\n"
            "-- change the source and run the script again. Tier 12 is always SHOWN as " + R.TIER12_NAME + ".\n")
    with open(os.path.join(out, "1_Data", "RosterV04Data.lua"), "w") as f:
        f.write(head + "return " + lua_value(data) + "\n")


# ------------------------------------------------------------------ the spec
def write_spec(out, pools):
    L = []
    w = L.append
    new = [b for b in R.ALL_BODIES if b["new"]]
    shop_new = [b for b in new if b["price"]]
    w("# Grow a Mutant v0.4: 32 new bodies, 16 traits, 12 mutations")
    w("")
    w("Everything here follows the live game as described in GAME_STATE.md (version 0.9.0): its 12 tiers, its "
      "numbers and its names. This is a spec with art and numbers, not code. The data is also in "
      "`1_Data/roster_v04.json` and `1_Data/RosterV04Data.lua`.")
    w("")
    w("**At a glance**")
    w("")
    w("- **64 bodies** (32 new). Every tier now has at least two bodies of its own, and **Divine finally has "
      "three** (Qilin, Haloray, Sunscarab), which answers open decision 2.")
    w("- **16 new traits** with 4 new trait slots (face, jaw, neck, shoulders), and 10 new secret combos.")
    w("- **12 mutations**: weather and event effects that land on a mutant in the garden, change how it looks "
      "and multiply its income, in the spirit of the 4 event marks you already have. Every kit carries all 12 "
      "as hidden parts.")
    w("- **64 new kits.** The 32 old kits are re-exported too, because they gained the new traits and the "
      "mutation parts.")
    w("- Rules that never change: tier 12 is always shown as `%s`, nothing flashes the full screen, every "
      "effect has a still version for Reduced Motion, and odds are shown exactly." % R.TIER12_NAME)
    w("")
    w("---")
    w("")
    # ---------------------------------------------------------------- 1 bodies
    w("## 1. The 64 bodies")
    w("")
    w("Income and price of a new body sit between the live bodies on either side of its power, on a log scale, "
      "so nothing jumps the economy. **New** bodies are in bold.")
    w("")
    w("| Body | Tier | Power | Base income | Price | How to get it | Colour |")
    w("|---|---|---|---|---|---|---|")
    for b in R.ALL_BODIES:
        nm = "**%s** (new)" % b["name"] if b["new"] else b["name"]
        w("| %s | %s | %s | %s | %s | %s | `%s` |" % (nm, shown(b["tier"]), num(b["power"]), short(b["income"]),
                                                      short(b["price"]), b["how"], body_hex(b)))
    w("")
    w("### 1.1 What each new body looks like")
    w("")
    w("| Body | Walk | Look |")
    w("|---|---|---|")
    for b in new:
        w("| %s | %s | %s |" % (b["name"], b["family"], b["concept"]))
    w("")
    w("Walk families are the ones in `Walk_Animations/Walk_Spec.md`. The models use only colours that "
      "are already on the shared palette texture (it is full), so no texture changes.")
    w("")
    w("### 1.2 Shop")
    w("")
    w("%d new bodies are sold in the Specimen Shop. Commons to Epics restock like the live ones "
      "of their tier. From Legendary up they join the restock odds:" % len(shop_new))
    w("")
    w("| Body | Restock chance | Next to |")
    w("|---|---|---|")
    w("| Yeti | 28% (as now) | |")
    w("| **Basilisk** | 25% | between Yeti and Kraken |")
    w("| Kraken | 22% (as now) | |")
    w("| **Minotaur** | 20% | between Kraken and Griffin |")
    w("| Griffin, Kitsune, Dragon, Unicorn, Phoenix | 18%, 14%, 10%, 6%, 4% (as now) | |")
    w("| **Cerberus** | 3% | after Phoenix |")
    w("| **Thunderbird** | 2% | the rarest shop body |")
    w("")
    w("The shop goes from 20 to 36 bodies. If the window gets too long, show the 20 that rolled in this "
      "restock and keep the rest for the next one (owner's call, see section 6).")
    w("")
    w("**Eggs.** The Lv. 25 Mythic egg can also hold Cerberus, Thunderbird or Wyvern; the Lv. 30 Chromatic egg "
      "can also hold Prismstag, Shardback or Glasswing.")
    w("")
    w("### 1.3 Body mutation")
    w("")
    w("The rule stays: a body mutation gives a body of the next tier, and richer bodies are rarer inside the "
      "tier. What changes:")
    w("")
    w("- **Chromatic now mutates into Divine** (Qilin, Haloray, Sunscarab) instead of skipping to Celestial, "
      "and Divine mutates into Celestial.")
    w("- **Eternal mutates into Glitch or Null.** Null is the second tier-12 body: 210,000 power, 700M income, "
      "1 in 400,000 on any splice (Glitch stays 1 in 250,000).")
    w("- Mutation chances per tier stay as they are.")
    w("")
    w("Suggested weights inside each tier (100 for the poorest body; weight = 100 × √(poorest income ÷ income)). "
      "Angel, Demon and Axolotl stay out of the draw. Use your own curve if you prefer it.")
    w("")
    w("| A body mutation into | Bodies (weight) |")
    w("|---|---|")
    for t, p in pools.items():
        w("| %s | %s |" % (shown(t), ", ".join(("**%s** %d" if isnew else "%s %d") % (n, wt) for n, wt, isnew in p)))
    w("")
    w("---")
    w("")
    # ---------------------------------------------------------------- 2 traits
    w("## 2. The 16 new traits")
    w("")
    w("They work like the live traits: the bonus adds to income and power, the perk works while the mutant is "
      "your pet, at most 4 per mutant, and only the rarest trait in a slot shows on the model.")
    w("")
    w("| Trait | Rarity | Slot | Bonus | Pet perk | Look |")
    w("|---|---|---|---|---|---|")
    for i, n, r, s, b, p, l in R.NEW_TRAITS:
        w("| %s | %s | %s | +%d%% | %s | %s |" % (n, r.capitalize(), s.replace("_", " "), b, p, l))
    w("")
    w("**4 new slots.** Face (Goggles, Cyber Visor), jaw (Tusks), neck (Neck Bolts) and shoulders (Scythes) are "
      "new. They sit next to the old slots, so a mutant can show Horns and Goggles at once. The Minotaur's stone "
      "shoulder plate is its own `BodySlot_shoulders` part and gives way to Scythes. Other body features near a new "
      "slot are part of the body (the Mammoth's tusks, the Owl's face disc): they stay, and the trait is fitted "
      "around them.")
    w("")
    w("**Odds.** Add each new trait to the draw of its rarity with the same weight as the live traits of that "
      "rarity, so the chance of rolling *a* trait of each rarity does not change.")
    w("")
    w("**10 new secret combos** (two traits on one mutant):")
    w("")
    w("| Combo | Traits | Extra bonus |")
    w("|---|---|---|")
    names = {t[0]: t[1] for t in R.NEW_TRAITS}
    for n, a, b, x in R.NEW_COMBOS:
        w("| %s | %s + %s | +%d%% |" % (n, names.get(a, a), names.get(b, b), x))
    w("")
    w("---")
    w("")
    # ---------------------------------------------------------------- 3 mutations
    w("## 3. The 12 mutations")
    w("")
    w("A mutation is a lasting mark a mutant picks up in the garden from the weather or an event. It changes "
      "how the mutant looks and multiplies its income. It is not a body mutation (that one changes the body, "
      "in a splice).")
    w("")
    w("| Mutation | Income | How a mutant gets it | Look |")
    w("|---|---|---|---|")
    for i, n, m, h, l in R.MUTATIONS:
        w("| %s | ×%s | %s | %s |" % (n, ("%g" % m), h, l))
    w("")
    w("**Rules**")
    w("")
    w("- **Income only.** Mutations do not add power, so they never change the shown rarity.")
    w("- **They add up**, like Grow a Garden: total = 1 + the sum of (multiplier − 1). Frozen (×1.5) and Shocked "
      "(×1.8) together make ×2.3.")
    w("- **At most 3 per mutant.** A fourth replaces the weakest one only if it is stronger.")
    w("- **The 4 event marks count as mutations** (Irradiated ×1.5, Drenched ×1.3, Blooming ×1.4, Starlit ×2). "
      "They keep their numbers and join the same limit of 3.")
    w("- **Splicing:** the child keeps the best mutation of either parent with a 25% chance; the others are "
      "lost.")
    w("- **Offline:** chances roll only while the owner is in the server, so nobody farms mutations while away.")
    w("- **Odds shown exactly**: every weather banner says the chance per minute, e.g. \"Snowfall: each mutant in "
      "your garden has a 2% chance per minute to freeze.\"")
    w("- **New weathers:** Snowfall, Sandstorm, Thunderstorm and Solar Eclipse (very rare, 2 minutes). "
      "Haunted Hour is a new lab event every 2 hours for 3 minutes. Thunderstorm lightning hits only mutants, "
      "never players, and the strike is a short bolt and a spark at the mutant, never a full-screen flash.")
    w("- **Where it shows:** the Dex and mutant cards list mutations under the traits, each in its own colour, "
      "with its multiplier.")
    w("- **The rates are a first pass**, set so that the stronger a mutation is, the rarer it is (from a few "
      "percent per mutant per hour for Overgrown and Frozen, down to well under 0.1% for Radiant). Tune them "
      "with real play data.")
    w("")
    w("**Weather.** At the start of each in-game day (20 minutes) the server rolls one weather:")
    w("")
    w("| Weather | Chance per day | Lasts | What happens |")
    w("|---|---|---|---|")
    w("| Clear | %d%% | | nothing |" % round(100 * R.WEATHER_NONE))
    for i, c, mi, wh in R.WEATHERS:
        nm = "Solar Eclipse" if i == "SolarEclipse" else i
        w("| %s | %d%% | %d min | %s |" % (nm, round(100 * c), mi, wh))
    w("")
    w("Weather shows as a tint and a few particles over the island, never a flash. Thunderstorm lightning is a "
      "short bolt at the struck mutant. **Haunted Hour** is a new lab event every %d minutes for %d minutes: %s."
      % (R.HAUNTED_HOUR["every_minutes"], R.HAUNTED_HOUR["minutes"], R.HAUNTED_HOUR["what"]))
    w("")
    if FX:
        w("### 3.1 Effects in Roblox")
        w("")
        w("Each mutation is a mesh overlay part in every kit (section 4) plus the particles and lights below. "
          "Reduced Motion: keep the mesh overlay, turn the particles off and hold every light steady. No light "
          "ever changes brightness more than 3 times a second.")
        w("")
        w("Kept light: with about 150 mutants on screen, each mutant keeps fewer than about 8 particles alive, "
          "lights have Shadows off, and lights are switched on only for mutants near the camera (within about "
          "60 studs, or the player's own garden). Sizes are in studs at Blob scale: multiply by the mutant's "
          "scale. Every setting (colours, rate, lifetime, size, speed, acceleration, attachment) is in "
          "`roster_v04.json` under `mutations[].fx`.")
        w("")
        w("| Mutation | What it does | Particles (per second, lifetime) | Light |")
        w("|---|---|---|---|")
        for i in R.MUTATION_IDS:
            fx = FX.get(i) or {}
            if not isinstance(fx, dict):
                w("| %s | %s | | |" % (i, fx))
                continue
            parts = []
            for pe in fx.get("particles") or []:
                lt = pe.get("lifetime")
                lt = "%g–%g s" % tuple(lt) if isinstance(lt, (list, tuple)) else "%s s" % lt
                parts.append("%s (%g/s, %s)" % (pe.get("texture", "?"), pe.get("rate", 0), lt))
            li = fx.get("light")
            lt = ("%s, brightness %g, range %g" % (li["color"][0], li["brightness"], li["range"])
                  + (" (%s)" % li["note"] if li.get("note") else "")) if li else "none"
            w("| %s | %s | %s | %s |" % (i, fx.get("notes", ""), "; ".join(parts), lt))
        w("")
    w("---")
    w("")
    # ---------------------------------------------------------------- 4 model contract
    w("## 4. What changes in the models")
    w("")
    w("- Every kit is still `Kit_<Body>` with its pivot at the bottom centre, and the same part names: "
      "`Body`, `BodySlot_<slot>`, `Trait_<Id>`, `Aura_<Id>`, `Element_<Id>`, `Feral`, with the `__Neon_` and "
      "`__Glass_` suffixes.")
    w("- **New parts:** `Trait_<Id>` for the 16 new traits and **`Mutation_<Id>`** for the 12 mutations, in every "
      "kit. Hide them all at spawn, like the traits, and show the ones the mutant has.")
    w("- **Auras in kits:** Gold, Diamond, Rainbow, Shadow and Cosmic. The old Toxic and Void aura parts are gone "
      "from the kits, because the live game has neither aura.")
    w("- **`BodySlot_` parts** work as before: a body's own feature in a trait slot hides when a trait takes that "
      "slot. The new bodies use the old slot names (the Minotaur's horns are `BodySlot_horns`, so Antlers replace "
      "them), and one uses a new slot: the Minotaur's stone shoulder plate is `BodySlot_shoulders`.")
    w("- **Icons:** `Body_<Name>.png` for all 64 bodies, `Trait_<Id>.png` for the 16 new traits and "
      "`Mutation_<Id>.png` for the 12 mutations: 512 px, transparent.")
    w("- **Walks:** the 32 new bodies have rigs and walk cycles; all 64 rigged kits and the walk animations are "
      "re-exported, because the kits changed.")
    w("")
    w("---")
    w("")
    w("## 5. Suggested order")
    w("")
    w("1. Swap in the 64 new kits and icons, and add the 16 new bodies to the shop and eggs.")
    w("2. Add the 16 traits, the 4 slots and the 10 combos.")
    w("3. Add the mutation system with the 4 event marks folded in, then the 4 weathers and Haunted Hour.")
    w("4. Point the Chromatic body mutation at Divine and the Eternal one at Glitch or Null.")
    w("")
    w("## 6. Open decisions for the owner")
    w("")
    w("1. **A 36-body shop.** Show all of them, or a rolling 20 per restock?")
    w("2. **Null's odds.** 1 in 400,000 on any splice, next to Glitch's 1 in 250,000. Too rare, or right for a "
      "second tier-12 body?")
    w("3. **Top incomes again** (open decision 4 in GAME_STATE): Worldroot 600M and Null 700M fit between "
      "Ouroboros (400M) and Glitch (750M), but they make the top end fuller.")
    w("4. **Corrupted ×10.** It can only happen when someone in the server rolls tier 12, so it is very rare, but "
      "it is the biggest multiplier in the game.")
    w("")
    with open(os.path.join(out, "Roster_Spec.md"), "w") as f:
        f.write("\n".join(L))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(os.path.join(out, "1_Data"), exist_ok=True)
    pools = mutation_pools()
    data = write_json(out, pools)
    write_lua(out, data)
    write_spec(out, pools)
    print("wrote", out, "fx:", len(FX), "trait groups:", len(TRAIT_GROUPS))


if __name__ == "__main__":
    main()
