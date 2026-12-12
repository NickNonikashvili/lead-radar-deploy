# Splice a Mutant: Story and Intro ("The Mutant Revolution")

The game's story, the first-join intro, and the short story lines that appear while playing. Readers: the
game owner, writers, UI and gameplay scripters. Everything here is **new** (v0.2 has no story, no NPC and no
intro); nothing changes the game's numbers.

Players are kids aged 8+, mostly on phones, with a short attention span. So the story is told in **tiny
bites**: a 20-second intro they can skip, then one line at a time when something new happens. Never a wall
of text, never more than 20 seconds without control of the character.

---

## 1. The story in one breath

> **The mutants started a revolution!** Led by the giant **Abomination**, wild **Feral** mutants took over every
> island except one: the **Splice Lab**. Splice friendly mutants, make them stronger, and lead them into the
> **Feral Wilds** to win the islands back!

This is the line for the loading screen, the game page and the trailer.

## 2. Backstory (for the team; players only ever see pieces of it)

1. **Before.** The Splice Isles were a happy place. Scientists spliced friendly mutants that helped everyone:
   Glow mutants lit the streets, Slime mutants watered the gardens, Crab mutants carried the crates.
2. **The spill.** Under the old main lab the scientists kept a big vat of **Chaos Goo**: raw, wild DNA. One
   stormy night the biggest mutant ever spliced, a giant Worm, knocked the vat over and splashed around in it.
   It grew huge, spiky and very grumpy. Everyone started calling it **The Abomination**.
3. **The revolution.** The Abomination splashed Chaos Goo on the other lab mutants. They turned **Feral**:
   wild, grumpy, with thick angry brows. They broke out of their glass tanks, chased the scientists away and
   took over the islands. The old main island, overgrown and wild now, became the **Feral Wilds**.
4. **The last safe place.** The scientists escaped to the smallest island, the **Splice Lab**, and switched
   on the **Gene Shield**, a shimmering bubble that ferals can't get through.
5. **Now.** **Professor Helix** is looking for new **Splicers** (the player) to splice mutants stronger than
   the ferals, train them in the Mutant Simulator, and win the islands back, one area at a time.

### 2.1 Rules of the world (keep every line consistent with these)

| Rule | Why it matters |
|---|---|
| **Friendly mutants live free.** The revolution started in tanks, so the Splice Lab never uses tanks: friendly mutants walk around the Mutant Zone. | Explains the no-tank lab design. Line for the zone sign: "No tanks here. Friends roam free!" |
| **Spliced mutants can't catch Chaos Goo.** Splicing makes a mutant stronger and loyal. | Why the player splices, and why only a spliced team can win. |
| **Ferals aren't evil, they're goo-sick.** A defeated feral goes **"poof"**: the Chaos Goo pops out as a puff of green smoke, it leaves its element essence behind and hops away calm. | Matches the cartoon "poof" in `Audio_Spec.md` (C04), the essence drops in `08_Combat.md`, and the feral look (grumpy brows but still smiling, `Mutant_Visual_Spec.md` section 6). Keeps the violence "mild fantasy", as declared in the maturity questionnaire. |
| **A calmed feral can join you.** | Explains the Legendary mutant The Abomination can drop, and why a captured feral loses its brows. |
| **Never say:** kill, die, dead, blood, destroy, hurt. **Say:** defeat, beat, poof, calm down, win back, rescue. | The quest names already say "Defeat". |
| **Funny, not scary.** The Abomination is grumpy and silly (a big worm with too many eyes), never a horror monster. No jump scares, no dark horror music. | We answered "Fear: No" on the questionnaire. The Wilds music is already "never scary" (`Audio_Spec.md` M3). |

### 2.2 Every place and thing has a story job

| In the game | Its story job | One line players can see |
|---|---|---|
| Splice Lab island | The last safe island, inside the Gene Shield | "The Splice Lab: the last safe island." |
| Your lab (one of 6) | Your own base; you're one of the six Splicers on the island | Lab sign stays "<Name>'s Lab" |
| Splicer machine | Makes friendly mutants stronger and goo-proof | "Two in, one stronger out!" |
| Mutant Zone | Where your mutants live free | "No tanks here. Friends roam free!" |
| Mutant Simulator | The scientists' training ground: crystals and goo pods are practice targets; the Treasure Vault is the old lab's treasure | "Training time! Smash to get stronger." |
| Feral Wilds | The old main lab island, taken over by ferals | "Feral territory! Stay with your team." |
| Shore / Jungle / Crater | Front line / deep wilds / where the Chaos Goo spilled | see section 5 |
| Big Goo | The revolution's first general: a Blob that drank too much Chaos Goo | "Big Goo, general of the revolution!" |
| The Abomination | The leader of the revolution, in the Crater | "The Abomination is awake!" |
| Specimen Shop | Plain specimens rescued from the old labs | "Rescued specimens, ready for a home." |
| Mutant Dealer | A travelling trader who sneaks mutants past the ferals once an hour (matches the hourly restock) | "Fresh mutants, smuggled past the ferals!" |
| Mutant Wheel | Finds lost friendly mutants that hid during the revolution; rarer ones hid better | "Spin to find a lost mutant!" |
| Quest Board | Professor Helix's mission board | "Missions from the Professor" |
| Leaderboard | The bravest Splicers | "Top Splicers" |

## 3. Characters

| Character | Who | How they appear |
|---|---|---|
| **Professor Helix** | The friendly head scientist. Huge round goggles, a lab coat with slime stains, a hair curl shaped like a DNA twist. Excited, kind, talks in short bursts. Catchphrase: **"Splice-tastic!"** | A **portrait** in the intro and in story toasts: `marketing/intro/Professor_Helix_Portrait.png` and `_Talk.png` (mouth open, swap them while he talks). 3D model: `NPC_ProfessorHelix` (`fbx/Story/`), optional, next to the Quest Board. |
| **The player** | The newest **Splicer** | Called "Splicer" in every line, never by a role like "soldier". |
| **Your starter Blob and Slug** | Your first two friends | "your Slug", "your Blob" |
| **Big Goo** | General of the revolution, guards the Shore (Lv 12 boss) | Boss announcements |
| **The Abomination** | Leader of the revolution, lives in the Crater (Lv 40 boss) | Intro shot 1, boss announcements, the ending |

Feral roster lines (for a later bestiary, loading tips or quest-board subtitles):

| Feral | Area | One line |
|---|---|---|
| Goo Slime | Shore | "Just a bit of goo with a bad mood." |
| Lab Rat | Shore | "Escaped the old lab and never looked back." |
| Escaped Specimen | Shore | "Used to live in a tank. Very grumpy about it." |
| Acid Toad | Jungle | "Spits sour goo. Bring Fire!" |
| Spark Beetle | Jungle | "Buzzing with lightning. Bring Acid!" |
| Ember Imp | Jungle | "Small, hot-headed, and fast. Bring Water!" |
| Tide Serpent | Crater | "Swam up from the sea to join the revolution." |
| Storm Bat | Crater | "Flaps up thunderstorms." |
| Magma Crab | Crater | "Its shell is literally lava. Pinchy." |

The "Bring …" hints follow the element wheel in `02_Mutants.md` (Fire beats Acid, Acid beats Lightning,
Lightning beats Water, Water beats Fire), using each enemy's element from `08_Combat.md`. Check each hint
against `Config` when the elements are final.

## 4. The intro (first join only, about 20 seconds, skippable)

### 4.1 Rules

* Plays **once per account**, on the very first join, right after loading. Never again (see 6.2 for the flag).
* A big **SKIP** button (top right, 120×48 px) is visible from the first frame. Tapping anywhere else
  goes to the next card at once.
* Each card moves on by itself after its time. Total **19 seconds**. No reading test, no "press E".
* The character is frozen (anchored) during the intro and is free the moment it ends.
* It ends at the spawn with the camera behind the player and the first goal hint (4.4).
* Text: GothamBlack, white with a dark stroke, max **2 lines / 70 characters** per card, so it reads
  on a phone at the 0.54 UI scale (`UI_Spec.md` 3.3).

### 4.2 The cards

| # | Camera (Roblox coordinates, y up) | On screen | Time | Sound |
|---|---|---|---|---|
| 1 | **Crater.** Camera at (387, 30, -183), looking at the Abomination arena (437, 14, -206). The Abomination roars at the camera (silly roar, shakes its head, eyes wobble). Orange lava glow, sunny sky. | Big title, bouncing in: **"THE MUTANTS STARTED A REVOLUTION!"** | 3 s | Drum hit + silly roar |
| 2 | **Fly over the Feral Wilds.** Camera tweens to (224, 80, -106), looking at the island centre (360, 4, -170). Ferals hop around in all three areas. | "Led by The Abomination, Feral mutants took over every island…" | 4 s | Whoosh, Wilds music starts |
| 3 | **The Splice Lab.** Cut (white flash) to (0, 95, 150), looking at (0, 4, 0). The Gene Shield shimmers once over the island. | "…except this one. **The Splice Lab** is the last safe place!" | 4 s | Shield shimmer, Lab music starts |
| 4 | **Your lab.** Camera tweens to the player's own lab: (lab x, 16, 8) for a north lab, (lab x, 16, -8) for a south lab, looking at (lab x, 8, lab z). Professor Helix's portrait slides in on the left. | **Professor Helix:** "Welcome, Splicer! Splice friendly mutants to make them stronger…" | 4 s | Professor "blip" talk sound |
| 5 | **You.** Camera tweens back behind the player at the spawn, the Slug bouncing next to them. Portrait stays. | **Professor Helix:** "…then lead them into the Wilds and win our islands back!" | 4 s | Short heroic sting |

Lab centres come from `WorldProps.lua` (labs at x = -44.5, 0, 44.5; north labs have negative z). Arena and
island positions are from `World_Layout.md`. Tweens are 1.2 s, `Quad` / `InOut`.

![Intro storyboard](../../marketing/intro/Intro_Storyboard.png)

**The intro as a video:** `marketing/intro/Intro_Revolution.mp4` (1280×720, 21.6 s with sound) shows all five
cards and a logo card, rendered from the real models (`blender/make_intro_video.py`). Use it as the reference
for the in-game cutscene, as a trailer, or upload it and play it in a `VideoFrame` instead of building the
camera cutscene. The in-game version should still be a live camera cutscene if you can: it's sharper,
it shows the player's own avatar and lab, and it costs nothing to load.

### 4.3 What it needs

| Item | Status | Notes |
|---|---|---|
| Professor Helix portrait | **done** | `marketing/intro/Professor_Helix_Portrait.png` (smile) and `Professor_Helix_Portrait_Talk.png` (open mouth), 720×720, transparent. |
| Intro LocalScript | **needed** | Plays the 5 cards with `Camera.CameraType = Scriptable`, then `Custom`. |
| Gene Shield | optional | A big dome of `ForceField` material, transparency 0.85, `CanCollide = false`, `CanQuery = false`, over the 212×168 island. Shown only during card 3, or always if it looks good. |
| 3 sounds | **needed** | Revolution drum hit, silly roar (also usable for the boss), Professor talk "blip". Add them to `Audio_Spec.md`. |
| The Abomination in the Crater | already there | If the boss isn't alive when the intro plays, show a local client-only copy of the boss model for card 1. |

### 4.4 Right after the intro: the first goal

A story toast (6.1) and a bouncing arrow over the Quest Board:

> **Professor Helix:** "First, let's train your Slug. Grab a mission from the Quest Board!"

The arrow goes away when the player accepts any quest.

## 5. Story beats while playing (one line each, each shown only once)

Each line is a **story toast** (6.1) the first time it happens for that player. After that, the game
behaves exactly as today.

| # | When (first time) | Where it hooks in the code | Line |
|---|---|---|---|
| B1 | Accepts the first quest | `Quests.accept` | "The Simulator is our training ground. Smash crystals to toughen up your team!" |
| B2 | Arrives on the Mutant Simulator | `travel()` | "Training time! Every crystal makes your team stronger." |
| B3 | Starts the first splice | `Actions.StartSplice` | "Two mutants in, one stronger mutant out. Spliced mutants can't catch Chaos Goo!" |
| B4 | Claims the first splice | `Actions.ClaimSplice` | "Splice-tastic! Put it in your Mutant Zone or take it along as a pet." |
| B5 | First spin | `Spin.spin` | "The Mutant Wheel finds lost mutants hiding from the ferals. Welcome home, little one!" |
| B6 | Reaches Lv 5 (Wilds open) | `Progression.addXP` (level-up) | Level banner as today, then: "Your team is ready! Take the travel pad to the Feral Wilds. Stay together!" |
| B7 | Arrives on the Feral Wilds | `travel()`; also check on arrival by swimming, which is allowed | "This was our old lab. Now the ferals rule it. Let's win it back!" |
| B8 | Defeats the first feral | `Combat.onDeath` | "Poof! The Chaos Goo popped right out. It's a calm mutant again." |
| B9 | First walks into the Jungle | **new** area check: distance to the area's centre (`World.areaAnchor`) under its radius (`Config.Areas`), every 1 s | "Jungle ferals are fiery and sparky. Use elements to beat them!" |
| B10 | Reaches Lv 10 (Big Goo quest) | `Progression.addXP` (level-up) | "Big Goo is the revolution's general. Beat it and the Shore is ours!" |
| B11 | Helps defeat Big Goo the first time | `Combat.onDeath` (boss, player is a contributor) | "You beat Big Goo! The Abomination won't be happy about this…" |
| B12 | First walks into the Crater | the same area check | "This is where the Chaos Goo spilled. The Abomination lives here. Be brave!" |
| B13 | Helps defeat The Abomination the first time | `Combat.onDeath` (boss) | Plays **the ending** (5.1) |

### 5.1 The ending (after the first Abomination win, 3 cards, about 10 s, skippable)

| # | On screen |
|---|---|
| 1 | "**POOF!** The Abomination is just a big, sleepy worm again." |
| 2 | **Professor Helix:** "You did it, Splicer! The islands are safe!" |
| 3 | **Professor Helix:** "But… Chaos Goo is still bubbling under the Crater. Keep splicing. Something's coming!" |

Card 3 is the hook for v0.3 (PvP, new islands). Change it when the next update is planned.

### 5.2 Server-wide boss lines (replace the current ones)

| Now (`08_Combat.md`) | New |
|---|---|
| "Big Goo (Lv. 12) has appeared in the Shore!" | "Big Goo, general of the revolution, oozed onto the Shore! (Lv. 12)" |
| "Big Goo has been defeated!" | "Big Goo went POOF! The Shore is safe… for now." |
| "Big Goo slipped back into the wild…" | unchanged |
| (Abomination spawn) | "The Abomination is awake in the Crater! (Lv. 40)" |
| (Abomination defeated) | "The Abomination went POOF! Splicers win this round!" |

## 6. How it works (for the scripter)

### 6.1 Story toasts

A new toast kind **`story`**: Professor Helix's portrait (40×40) on the left, colour `T.accent` #6EE6A0,
"big" size (46 px, lives **6 s** instead of 5 because kids read slowly), sent with
`ctx.toast(player, line, "story")`. On phones only one `story` toast shows at a time; a second one waits.

### 6.2 Save data

Add one table to the save in `defaultData()`:

```lua
story = { intro = false, beats = {} },   -- beats["B3"] = true once that line has been shown
```

* **Existing players** (their save has no `story` yet): set `intro = true` when their level is 2 or more,
  so they don't get the intro on their next join. New players at Lv 1 still get it.
* The client asks to play the intro when `story.intro` is false, and calls a new action
  `Actions.FinishIntro` at the end or on Skip. The server sets `story.intro = true`.
* A beat helper on the server: `Story.beat(player, data, id)` sends the line only if `beats[id]` is not set,
  then sets it. Each hook in section 5 is one line: `Story.beat(player, data, "B8")`.
* All lines live in one module (`Config.Story`), so the text can be changed or translated in one place.

## 7. Outside the game

**Loading screen:** title "SPLICE A MUTANT", under it "The mutants started a revolution. Splice yours
stronger!" Rotating tips:

1. "Spliced mutants can't catch Chaos Goo. Splice, splice, splice!"
2. "Water beats Fire, Fire beats Acid, Acid beats Lightning, Lightning beats Water."
3. "Your mutants earn coins in your Mutant Zone, even while you're away."
4. "Big Goo appears on the Shore every few minutes. Team up!"
5. "The Mutant Dealer smuggles in new mutants every hour."
6. "Defeated ferals drop element essences. Use them in your splices!"
7. "Professor Helix says: the stronger your team, the deeper into the Wilds you can go."

**Game page description, new opening** (put it before the current text):

> 🧬 **THE MUTANTS STARTED A REVOLUTION!** 🧬
> Feral mutants took over every island. Only the Splice Lab is still safe.
> Splice friendly mutants, make them STRONGER, and lead your team into the Feral Wilds to win the islands back!

## 8. Writing rules

* One idea per line, **12 words or fewer** where possible, never more than 70 characters.
* Words kids know: "strong", "team", "win back", "poof". Not "genetic", "hostile", "eliminate".
* Always kind: the Professor cheers, never scolds. Ferals are grumpy, never cruel.
* No line may block play. Every card can be skipped, every toast disappears by itself.
* Any new line must follow section 2.1, so the questionnaire answers (mild fantasy violence, no fear,
  no blood) stay true.
