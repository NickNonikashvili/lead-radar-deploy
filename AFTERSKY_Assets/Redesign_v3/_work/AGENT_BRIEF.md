# Brief: AFTERSKY v3 constellation kits and missions

You're writing game-design content for **AFTERSKY v3**, a Roblox open-world action RPG being redesigned to play like a
hit Roblox game (think the feel of Blox Fruits: flashy, readable abilities, fast PvP, exploration), while keeping the
existing world, story and models. Constellations are the game's "fruits": a fallen star you bond to gain a full moveset.

## Your inputs
- `/workspace/lead-radar-deploy/AFTERSKY_Assets/Reference/constellations.json`: every constellation's name, epithet,
  grade, style, region, one-line legend (`blurb`) and its OLD powers (v2). Use the legend and theme; the old powers
  are boring, so redesign them, but keep what is iconic (Musashi's two swords and oar, Tesla's lightning...).
- `/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/AFTERSKY_GDD.txt`: the
  full v2 design document (sections 15-17 hold each constellation's page and old secret mission). Read the old mission
  for flavor and reuse good ideas, but the v3 missions are new.
- `/workspace/lead-radar-deploy/AFTERSKY_Assets/Redesign_v3/_work/anchors.json`: every region with its level range,
  PvP rule and named landmarks. **Missions must be placed at these landmarks** (quote or shorten the landmark name).

## What changed in v3 (read this)
- **Colorful world.** Only Kindle and the Graveyard of Trucks stay ashy and dark. Every other region is vivid. So a
  constellation's VFX are no longer limited to its grade color: each kit has a grade **rim color** (Historical amber,
  Fable silver-blue, God Tier white-gold) plus its own **signature color** (Tesla: electric cyan; The Snow Queen: ice
  blue and violet...). Make them gorgeous and readable.
- **Controls (Blox Fruits model).** The player holds either their weapon or their constellation in the hotbar. When the
  constellation is held, its moves are on **Z, X, C, V and F**. M1 (click) with the constellation held is a basic
  combo the kit also defines. Moves unlock with **Mastery** (gained by hitting things with the constellation):
  Z at 1, X at 25, C at 75, V at 150, F at 300. At Mastery 500 the kit **Awakens** (upgrades 2-3 moves).
- **Three constellation types.** Every kit has exactly one:
  - `Valor`: weapons and martial arts. Strong close-range combos and counters.
  - `Element`: the user can turn into or command an element. Passive: basic (M1) attacks from players without
    **Will** active pass through them (costs a little stamina each time). Strong zoning.
  - `Form`: transforms into a beast or mythic shape (F is usually the full transformation). Big health and reach.
- **Power by grade.** Historical is the baseline (budget 100), Fable 130, God Tier 170. Spend budget on damage,
  range, mobility, control and survivability. God Tier F moves are true screen-filling ultimates.
- **PvP rules every move must respect.** Max hard stun 1.2 s; max root 2 s; every big move has a telegraph (a glow,
  a windup, a ground marker) that matches its power; every kit has at least 1 mobility move and at least 1 combo
  starter; nothing one-shots a same-level player at full health. No gore (hits spark light, ash or ink).
- **Missions are randomized and started by an NPC.** A player pays the Star Seer (an NPC in Kindle) Star Dust for a
  random **rumor**. The rumor names a constellation, shows a circle on the map (the "vicinity") and gives clues.
  Each constellation has **4 mission variants**; the rumor picks one at random. Clues are allowed and wanted now
  (v3 removes the old "no clues" rule), but the best ones still make you think.
- When a mission is finished, the player receives the star as a **physical star item**.

## Mission templates (use these ids; each constellation's 4 variants must use at least 3 different templates)
- `T1_TRIAL`: a duel against a legend-themed guardian in a private arena pocket.
- `T2_GAUNTLET`: survive or defend through waves at a place.
- `T3_HUNT`: track a roaming legendary elite across the region by following signs (tracks, sounds, a trail of light).
- `T4_RITUAL`: collect or perform things in order, often with a time-of-day or weather condition.
- `T5_ESCORT`: protect or chase something or someone from A to B.
- `T6_RUN`: a timed parkour or traversal route.
- `T7_RIDDLE`: solve a riddle by doing a specific action at a specific landmark.
- `T8_RAID`: a party boss for 2-5 players (God Tier only, at most one variant per God Tier).

## Output
Write **one JSON file** at the path given in your task: a JSON array with one object per constellation, in the same
order as your list. Schema (all fields required unless marked optional):

```json
{
  "name": "Musashi",
  "grade": "Historical",
  "type": "Valor",
  "signature_color": "steel white with amber rim",
  "fantasy": "One sentence: what playing this constellation feels like.",
  "passive": {"name": "Two Heavens", "effect": "What it does, with numbers."},
  "m1": "The basic combo while the constellation is held (one line).",
  "moves": [
    {"key": "Z", "name": "...", "input": "tap | hold | aim | tap-or-hold", "kind": "projectile | dash | aoe | grab | buff | summon | counter | transform | zone",
     "effect": "What happens, with numbers (damage tier 1-5, range in studs, durations in s).",
     "damage_tier": 3, "cooldown_s": 8, "range_studs": 25, "cc": "e.g. 0.6 s stun, knockback 12 studs, or none",
     "vfx": "What it looks like (colors, shapes, sound).", "counter": "How to beat it."},
    "... X, C, V, F (F is the ultimate or signature finisher) ..."
  ],
  "awakening": "What changes at Mastery 500 (2-3 move upgrades).",
  "combo": "A sample combo string, e.g. M1 x3 > Z > dash cancel > C.",
  "missions": [
    {"variant": 1, "template": "T1_TRIAL", "title": "...", "region": "exact region name from anchors.json",
     "landmark": "a landmark from that region", "min_level": 30, "time_condition": "optional: night, dawn, storm, any",
     "rumor": "What the Star Seer says when selling it (1-2 sentences, evocative, names the region).",
     "clues": ["Clue 1 (given with the rumor, vague)", "Clue 2 (revealed when you enter the vicinity)", "Clue 3 (revealed after 15 min in the vicinity, or with a Lantern Oil; specific)"],
     "trigger": "The exact action at the place that starts the mission.",
     "steps": ["2-4 short steps"],
     "final": "The final challenge.",
     "fail": "What failing does (the rumor stays active; retry rules).",
     "minutes": 15}
  ]
}
```
Min levels: Historical 30-80, Fable 150-400, God Tier 700-1200; use the region's level range from anchors.json
when it's higher. Every mission's region must be a real region from anchors.json; spread the 4 variants over at
least 2 regions, with the constellation's home region used at least once.

## Quality bar
Write like a lead designer of a top Roblox game: specific, punchy, fun, buildable. Every move should make a player
say "I want that one". Avoid copying the old v2 powers verbatim; evolve them. Keep text tight (an effect is 1-3
sentences). Use plain characters (no emoji). When done, run the validator and fix every error:

`python3 /workspace/lead-radar-deploy/AFTERSKY_Assets/Redesign_v3/_work/validate_kits.py <your_output.json>`
