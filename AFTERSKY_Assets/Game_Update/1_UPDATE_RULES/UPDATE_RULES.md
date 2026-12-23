# AFTERSKY: update rules

This file says what "finished" means. The goal: AFTERSKY should feel like a professional game from the first second to
the last, with complete screens, combat that feels good, and beasts and objects that are the size they would be in real life.

**How to read it**

- Every rule has an ID and can be checked. If you can't check it, it isn't done.
- **MUST** = the update isn't finished without it. **SHOULD** = do it unless there is a reason not to, and write the
  reason in `PROGRESS.md`.
- "Script: X" means the code already exists in `3_SCRIPTS/`. Wire it in; don't write it again.
- If two files disagree: this file wins, then `7_GAME_CONTENT/Redesign_v3/AFTERSKY_v3_Design.md`, then everything older.

**What this update changes in older files**

| Older rule or file | Now |
|---|---|
| v3 `InputController.client.lua` | Replaced by `3_SCRIPTS/Client/InputController.client.lua` (same messages to the server, plus changeable keys and menu safety) |
| v2 `SettingsMenu.lua`, `MainMenu` ideas and any older pause or death screen | Replaced by the screens in section 2 |
| Any size for a monster or prop in an older text ("truck-sized alpha wolf") | `REAL_SCALE_TABLE.csv` wins. Ashborn Alpha is 4 m long |
| Sizes in `ASSET_LIST.csv` | Still right for **importing**. The real-life factor is applied after import (section 8) |
| Everything else in the v3 design (formulas, kits, missions, prices) | Unchanged |

---

## 1. From launch to playing (F)

```
Loading screen -> Title screen -> (closes to black) -> wake up in the world
                      ^                                     |
                      +---- Pause menu "Leave to title" <---+
```

| ID | Rule |
|---|---|
| F1 | **MUST** The player never sees the default Roblox loading screen, a grey sky, a falling character, missing textures popping in at spawn, or another screen flashing between two screens. |
| F2 | **MUST** Loading screen: key art, logo, progress star, changing status lines. It stays at least 4 s and offers "press any key" after 25 s even if something is still loading. Script: `AfterskyLoading`. |
| F3 | **MUST** Preload only what the first minute needs: loading and title art, HUD icons, menu sounds, the spawn area. Never the whole game. |
| F4 | **MUST** If the save cannot be loaded, say so in plain words with a "Try again" button. Never start a player with an empty profile because a load failed: that would overwrite their progress. |
| F5 | **MUST** Title screen: the loading picture stays and moves slowly, so loading turns into the menu without a cut. It shows the logo, the player's level, race and constellation, and Continue / Settings / What's new / Enter a code / Invite friends / Credits. New players see "Begin", returning players see "Continue". Script: `MainMenu`. |
| F6 | **MUST** While a player is on the loading or title screen, they can't be hurt, targeted, pushed or seen as a standing target. Script: `SessionService` (attribute `InMenu`). Monsters check that attribute in their target search. |
| F7 | **MUST** Play closes to black, moves the player, and opens on them: first-time players get the entrance scene, returning players wake at their last campfire. |
| F8 | **MUST** Every teleport (fast travel, Underway, rifts, Colosseum) goes through a closing and opening transition with the destination's name, holds until the ground under the player exists, and never drops them through the map. Script: `Transitions`. |
| F9 | **MUST** Going between places (Colosseum) shows the same art as the loading screen, saves first, and returns the player to where they were. If the teleport fails: a message, and the player keeps playing. |
| F10 | **SHOULD** A returning player is in control within 10 s on a PC and 20 s on a mid-range phone, not counting time spent on the title screen. |

---

## 2. Menus and screens (M)

The finished look of these screens is in `4_SCREENS/` for PC, phone and tablet. Those pictures were drawn from the scripts.

| ID | Screen | Rule |
|---|---|---|
| M1 | Settings | **MUST** All 7 tabs work: Gameplay, Controls, Graphics, Audio, Interface, Accessibility, Privacy. **Every setting changes something you can see or hear at once.** One that does nothing gets connected or removed. They save on the server and return in the next session. Scripts: `SettingsMenu`, `SettingsClient`, `SettingsService`, `SettingsSchema`. |
| M2 | Key bindings | **MUST** Every action can be changed for keyboard and gamepad. A taken key swaps. Reserved keys are refused with a reason. Every on-screen key hint follows the change (`Bindings.Label`). No key name is typed by hand in any other script. |
| M3 | Pause | **MUST** Opens with P, a held View button, or the touch menu button. Resume, Bag, Constellations, Map, Journal, Settings, I'm stuck, Leave to title. The world keeps running, and the screen says so. Script: `PauseMenu`. |
| M4 | Death | **MUST** What killed you, its level, what you dropped, where you rise, one calm line of advice, a Rise button after 3 s, automatic after 20 s, then 10 s of protection that ends when you attack. Script: `DeathScreen`. |
| M5 | Questions | **MUST** Anything that can't be undone (bond over a physical star, drop, sell a rare item, spend Robux, leave during a fight) asks first. The question names the thing and the cost. The safe button is selected first. Script: `Dialog`. |
| M6 | Notices | **MUST** At most 3 at once, repeats are counted ("Bronze Scrap x4"), nothing covers the middle of the screen, and notices wait while a menu is open. Script: `Toasts`. |
| M7 | HUD | **MUST** Hidden on loading, title, death and full-screen menus. Give every HUD ScreenGui the tag `AfterskyHud` and it follows by itself. It obeys HUD size and HUD strength. |
| M8 | Bag, Constellations, Star Seer, Forge, Character, Colosseum, Map | **MUST** Same parts as the new screens (`UIKit` and `Theme`): same buttons, sounds, motion, back button and corner radius. Content per screen: v3 design section 11. |
| M9 | Shop | **MUST** Every price and every chance is visible before paying. Owned things say "Owned". A failed or cancelled purchase says what happened. No countdown pressure, no fake discounts. |
| M10 | News, Codes, Credits | **MUST** News shows the version and what changed (fill `GameInfo.lua` each release). Codes work once per player, and answer clearly when wrong, used or expired. |
| M11 | Party, trade, leaderboards | **SHOULD** Party frames with health and distance; trade with a two-step confirm and a lock if either side changes the offer; leaderboards for level, mastery and Glory that refresh at most once a minute. Trade and duel requests obey the Privacy tab (`SettingsService.Allows`). |

**Rules for every screen**

| ID | Rule |
|---|---|
| M12 | **MUST** Works completely with mouse and keyboard, with a gamepad only (visible selection, B goes back), and with touch only. |
| M13 | **MUST** Touch targets are at least 44 px, and text is at least 14 px on a phone. Nothing is under the notch, the Roblox menu button, the move stick or the jump button. |
| M14 | **MUST** No cut-off text, no overlap and no empty box at 1920x1080, 1366x768, 1024x768 (tablet) and 844x390 (phone). |
| M15 | **MUST** Every button has five looks: normal, hover, pressed, selected, disabled. A disabled button says why. |
| M16 | **MUST** Opening and closing takes 0.15 to 0.3 s and can be interrupted. Reduced motion turns slides into short fades. |
| M17 | **MUST** Lists that can be empty have an empty state with one helpful line. Anything that waits for the server shows it is waiting after 0.3 s and gives up with a message after 10 s. |
| M18 | **MUST** Only one big menu is open at a time. Closing it always returns control, camera and mouse. Dying, teleporting or being attacked with a menu open never locks the player. |

---

## 3. Learning the game (L)

| ID | Rule |
|---|---|
| L1 | **MUST** The first five minutes teach by doing, in this order: move, attack, dash, block, first kill, first level, the walk to Kindle, meeting the Star Seer. One small tip at a time, shown when it is needed, gone once done. |
| L2 | **MUST** Tips show the right button for the device in use and can be switched off in Settings. |
| L3 | **MUST** A player always knows the next step. If the mission panel is empty, it says where to go. |
| L4 | **MUST** Nothing reveals a secret: no hint about the ???, hidden doors or unmarked triggers. |
| L5 | **SHOULD** The first new move or item arrives within 5 minutes and the first constellation within 25. Test it with someone who has never played. |

---

## 4. Combat and movement feel (C)

Numbers for damage, stun, blocks and dashes are in the v3 design, section 7. These rules are about how they feel.

| ID | Rule |
|---|---|
| C1 | **MUST** Pressing a button shows a result on the same frame on the player's own screen: the animation starts at once, and the server confirms after. |
| C2 | **MUST** A button pressed up to 0.15 s too early is remembered and used as soon as it can be. This covers M1, moves, dash and block. |
| C3 | **MUST** Dash cancels the recovery of any M1 or move. Block cancels M1 recovery. The hit part of a move can't be cancelled. |
| C4 | **MUST** Every hit that lands has all six: hit-stop, a reaction on the target, a white flash, a sound for the weapon and material, a number (if the setting allows), and knockback you can predict. Scripts: `PowerHitstop`, `PowerVFX`, `PowerSFX`, `Feel`. |
| C5 | **MUST** A miss feels like a miss: no hit-stop, no impact sound, no shake. |
| C6 | **MUST** Heavier is slower and stronger: light hits freeze 0.04 s, medium 0.07, heavy 0.10, ultimate 0.16. A dagger and a greatsword must never feel the same. |
| C7 | **MUST** What you see is what hits. The effect's edge and the hitbox differ by less than 1 stud, and the hit falls within 0.05 s of the frame where the weapon passes. Check with hitboxes drawn. |
| C8 | **MUST** Every enemy attack that takes over 15% of a same-level player's health has a visible warning of at least 0.4 s, and at least 0.8 s for a boss's big moves. Ground warnings show the true area. They are never hidden by effect settings, and they use shape as well as colour. |
| C9 | **MUST** Nothing keeps a player helpless for over 1.2 s, and Breakaway always works. |
| C10 | **MUST** Dodging a hit you clearly dodged works at 150 ms ping (rewind, v3 design 7.5). |
| C11 | **MUST** Jumping forgives 0.12 s: late off an edge, or early before landing. Script: `JumpFeel`. |
| C12 | **MUST** The character never gets stuck, slides on flat ground, climbs a wall that isn't climbable, floats, or is thrown away. Fix all four root causes in `BUG_FIXES.md` before adding anything new. |
| C13 | **MUST** Feet match the ground speed for walk, run and sprint. Transitions blend over 0.1 to 0.2 s; no T-pose or snap at any time, including respawn and equip. |
| C14 | **MUST** Cooldowns, energy and "can't do that" are visible on the hotbar and audible. A button press never silently does nothing. |
| C15 | **SHOULD** Aim assist on gamepad and touch turns the player at most 25 degrees toward the enemy they already face, and never through walls. |

---

## 5. Beasts, monsters and people (E)

| ID | Rule |
|---|---|
| E1 | **MUST** Every enemy has these states and shows each one: idle, wander, notice (0.5 s with a sound), chase, attack, recover, hurt, return home, die. |
| E2 | **MUST** An animal moves like its real animal. Wolves circle and take turns, rats scatter when hit, crows flush upward, boars charge in a line and need time to turn, moths drift toward light, bats swoop. |
| E3 | **MUST** Turning has a speed. Nothing with legs spins on the spot or slides sideways. |
| E4 | **MUST** In a group, at most 2 attack one player at the same moment; the rest move around them. |
| E5 | **MUST** Health bars appear when fighting, show name, level and rank, and fade after 6 s. "TOO STRONG" shows from a gap of 12 levels. |
| E6 | **MUST** Leash, sleeping far away, and healing follow the v3 design, section 9. No instant full heal. |
| E7 | **MUST** Small beasts spawn in the groups given in section 8, with the health and reward of one normal monster **split** across the group. |
| E8 | **MUST** Small beasts keep an invisible hitbox of at least 2.5 studs, so that real size never means "impossible to hit". |
| E9 | **MUST** Bosses have an entrance, a name plate, at least 2 phases with a clear change, their own music, a slow final hit, and a reward moment. They reset cleanly when everyone dies. |
| E10 | **SHOULD** Townspeople look at you, have a line when you pass, and don't stand in rows. |

---

## 6. Camera and effects (V)

| ID | Rule |
|---|---|
| V1 | **MUST** The camera never shows the inside of a wall, the ground or the character's head. Large things between camera and player fade to 70%. |
| V2 | **MUST** One system owns the camera at a time (play, title, cutscene, death) and always gives it back with the same field of view (`BaseFieldOfView`). |
| V3 | **MUST** All camera shake goes through `PowerVFX.Shake`, so the Camera shake setting and Reduced motion control every one of them. No other script may move the camera to shake it. |
| V4 | **MUST** Reduce flashes keeps every full-screen flash below a quarter of its normal strength. Never more than 3 flashes in a second, on any setting. |
| V5 | **MUST** Effects never hide the enemy's warning or the player. Other players' effects can be turned down separately. |
| V6 | **MUST** Glow belongs to starlight, rarity and magic. Ordinary things don't glow. |
| V7 | **MUST** Region light, sky and fog blend over 3 s or more when you walk from one region to another. |

---

## 7. Sound (A)

No game audio is included except the entrance scene. Use sounds you have the rights to (Roblox's own library is safe),
and paste the IDs in the marked places.

| ID | Rule |
|---|---|
| A1 | **MUST** Every sound plays in one of five groups: Music, Effects, Ambience, Voice, Interface, all under Master. A sound outside them ignores the player's volume settings, which is a bug. |
| A2 | **MUST** These have sound: every button, menus opening and closing, footsteps by material, every weapon swing and hit, block, parry, guard break, dash, jump, land, pickups by rarity, level up, a warning per enemy, death, rising, campfires. |
| A3 | **MUST** Music: title, each region (calm and fight versions that fade over 2 s), each boss, the Colosseum. |
| A4 | **MUST** The same sound twice in a row varies in pitch by 5%. No more than 6 copies of one sound at once. |
| A5 | **MUST** World sounds come from their place and fade with distance. |
| A6 | **SHOULD** Loudness, by ear on a phone speaker and on headphones: voices > warnings > your hits > other hits > music > ambience. |

---

## 8. Real-life size (S)

**The standard: 1 metre = 3 studs.** A person of 1.75 m is 5.25 studs, which is how tall a Roblox avatar is. Roblox's
own physics uses about 3.6 studs per metre, but then everything looks too big next to the avatar, and the avatar is what
the player compares with.

| Real thing | Real size | In studs |
|---|---|---|
| Player | 1.75 m | 5.25 |
| Door | 2.1 m tall | 6.3 (openings up to 8, so the camera fits) |
| Table | 0.75 m | 2.25 |
| Storey of a home | 3.5 m | 10.4 |
| Storey of an office tower | 4.3 m | 13 |
| Car | 4.0 to 4.8 m long | 12 to 14.4 |
| Truck cab | 3.7 m tall | 11 |
| Lamp post | 6 to 9 m | 18 to 27 |

| ID | Rule |
|---|---|
| S1 | **MUST** `REAL_SCALE_TABLE.csv` is the only source of sizes. It lists all 1,053 models: the real thing each was compared with, its factor, and its size before and after. 64 models change. The others are right already, or stay as they are on purpose (S6, S9, S10). |
| S2 | **MUST** Use the tool, not your eye: `ScaleAudit.Report`, then `ScaleAudit.Fix` on the templates, then on the map. After that, `Report(workspace)` prints zero wrong sizes. |
| S3 | **MUST** Scale a template **once**, in Edit mode. Never scale while spawning, never scale a mesh inside its model, never stretch one side only. |
| S4 | **MUST** Player bodies stay in the range the world was built for: in Game Settings > Avatar, height 90% to 105%, width, head and proportions 90% to 100%, body type 0% to 30%. |
| S5 | **MUST** Real animals, objects, furniture, vehicles and buildings are real size. "Real" for an altered animal means the largest one ever recorded or found. |
| S6 | **MUST** These stay larger than life **on purpose**, because the story says so: region and world bosses, gods, giants and creatures of myth. Nothing else may use that excuse. |
| S7 | **MUST** Ordinary people are 1.65 to 1.9 m. Townspeople and the Forgotten are up to 2.6 m, hats, lamps and crests included. Elite and mission enemies in human shape are at most 2.7 m, except the Bull-Headed Forgotten (3.0 m) and the Demon General with its crest (2.75 m). |
| S8 | **MUST** When a monster changes size, its attack reach, walk speed feel, health bar height, camera focus, sounds and shadow change with it. Use `ScaleAudit.Reach` for the reach (never below 4 studs) and `ScaleAudit.AddHitbox` for E8. |
| S9 | **MUST** Weapons keep their size. Every attack animation, trail and hitbox was built around them, and slightly large weapons read better. The table has a real length factor for each kind if the owner ever wants it. |
| S10 | **MUST** Pickups on the ground are 1 to 2 times real size, so they can be seen. Anything worn is never scaled here: it fits the avatar. |
| S11 | **MUST** Kits (shanties, residential towers) are scaled as one finished building, never piece by piece, or walls stop meeting. |
| S12 | **MUST** After scaling: everything stands on the ground, doors can be walked through, stairs can be climbed, picket fences are placed again every 8.6 studs, and no gap in the map edge has opened. |
| S13 | **SHOULD** Trees and rocks may vary between 0.85 and 1.5 for a natural look, dunes up to 2.5. |
| S14 | **SHOULD** Things that belong together agree: a cup fits on the table, the table fits in the room, a horse fits its rider, a person fits the car seat. Walk through each region once and look only for this. |

**Everything that changes size.** Pictures beside a person: `scale_charts/beasts.png`, `missions.png`, `people.png`, `items.png`.

**Beasts and monsters**

| Model | Compared with | Factor | Before (studs) | After | Group |
|---|---|---|---|---|---|
| Lighthouse Echo | Very tall person in a sou'wester, 2.3 m | 0.804 | 8.58 height | 6.9 (2.3 m) |  |
| Tide Wraith | Very tall person, 2.2 m | 0.871 | 7.58 height | 6.6 (2.2 m) |  |
| Aurora Fox | Large fox, 1.2 m nose to tail tip | 0.645 | 5.58 length | 3.6 (1.2 m) | 2-3 |
| Glass backed Wolf | Large grey wolf, 2.0 m nose to tail tip | 0.791 | 7.59 length | 6.0 (2 m) |  |
| Glass Crow | Large raven, 1.5 m wingspan | 0.477 | 9.44 width | 4.5 (1.5 m) | 3-5 |
| Rust Rat | Largest rats ever found (giant rats, about 1.2 m nose to tail tip) | 0.587 | 6.13 length | 3.6 (1.2 m) | 3-5 |
| Crane Stalker | Sarus crane, the tallest flying bird, 1.8 m tall | 0.527 | 10.25 height | 5.4 (1.8 m) |  |
| Barkback Boar | Largest wild boars, 2.1 m long | 0.894 | 7.05 length | 6.3 (2.1 m) |  |
| Lantern Moth | Largest flying insect ever found, 0.7 m wingspan | 0.214 | 9.8 width | 2.1 (0.7 m) | 4-6 |
| Paper Dryad | Very tall person, 2.3 m | 0.855 | 8.07 height | 6.9 (2.3 m) |  |
| Thorn Wolf | Large grey wolf, 2.0 m nose to tail tip, 0.85 m at the shoulder | 0.787 | 7.62 length | 6.0 (2 m) |  |
| Storm Harpy | Human body with a feather crest, 2.1 m; wings follow | 0.783 | 8.05 height | 6.3 (2.1 m) |  |
| Unwritten Knight | Knight in full plate with a crest, 2.2 m | 0.824 | 8.01 height | 6.6 (2.2 m) |  |
| Echo Bat | Giant flying fox, 1.7 m wingspan | 0.51 | 10 width | 5.1 (1.7 m) | 3-4 |
| Signal Wraith | Very tall person with a railway signal for a head, 2.4 m | 0.831 | 8.66 height | 7.2 (2.4 m) |  |
| Stationmaster | Very tall person in a peaked cap, 2.3 m | 0.864 | 7.99 height | 6.9 (2.3 m) |  |
| Tunnel Rat Swarm | Brown rats, 0.45 m each nose to tail tip (the model is a pack of six) | 0.3 | 4.5 length | 1.3 (0.45 m) | 2-3 |

**Mission creatures, people and props**

| Model | Compared with | Factor | Before (studs) | After | Group |
|---|---|---|---|---|---|
| Ballroom Clock | Tall longcase clock, 2.6 m | 0.761 | 10.25 height | 7.8 (2.6 m) |  |
| Witch Echo | Adult in a tall hat, 2.15 m | 0.867 | 7.44 height | 6.5 (2.15 m) |  |
| Bull Headed Forgotten | Bull-headed man, 3.0 m to the horns | 0.791 | 11.38 height | 9.0 (3 m) |  |
| Golden Goose | Goose, 0.9 m tall | 0.525 | 5.14 height | 2.7 (0.9 m) |  |
| Lake Hand with Blade | Forearm holding a sword with a 0.9 m blade | 0.551 | 4.9 height | 2.7 (0.9 m) |  |
| Momotaro Pheasant | Long-tailed pheasant, 1.2 m | 0.721 | 4.99 length | 3.6 (1.2 m) |  |
| Ghostly Flagon | Large ale flagon, 0.35 m | 0.547 | 1.92 height | 1.1 (0.35 m) |  |
| Ninepin | Bowling ninepin, 0.42 m | 0.553 | 2.28 height | 1.3 (0.42 m) |  |
| Ninepin Ball | Bowling ball, 0.3 m (rounded up so it can be aimed) | 0.523 | 1.72 width | 0.9 (0.3 m) |  |
| Kings Executioner | Very large man, 2.35 m to the top of the head | 0.849 | 8.3 height | 7.0 (2.35 m) |  |
| Grandmothers Bed | Double bed, 2.15 m long | 0.827 | 7.8 length | 6.5 (2.15 m) |  |
| The Big Bad Wolf | A wolf the size of a brown bear, 3.0 m nose to tail tip | 0.705 | 12.76 length | 9.0 (3 m) |  |
| Ashborn Alpha | The largest land predators ever found, 4.0 m | 0.575 | 20.87 length | 12.0 (4 m) |  |
| Great Grey Wolf | A wolf the size of a horse, because it is ridden, 3.3 m | 0.685 | 14.46 length | 9.9 (3.3 m) |  |
| Kashchei the Deathless | The tallest person ever recorded, 2.7 m with crown | 0.817 | 9.92 height | 8.1 (2.7 m) |  |
| Needle Egg | Ostrich-sized egg, 0.2 m, so it can be hit | 0.492 | 1.22 height | 0.6 (0.2 m) |  |
| The Frog | Goliath frog, the largest frog, 0.32 m | 0.627 | 1.53 length | 1.0 (0.32 m) |  |
| Horsemans Skull | Human skull, 0.23 m tall | 0.627 | 1.1 height | 0.7 (0.23 m) |  |
| The Headless Horseman | Rider without a head on a large horse, 2.5 m | 0.842 | 8.91 height | 7.5 (2.5 m) |  |
| The Kitsune | A fox the size of a large wolf, 2.4 m with its tails | 0.682 | 10.55 length | 7.2 (2.4 m) |  |
| Piper Echo | Adult in a tall hat, 2.2 m | 0.908 | 7.27 height | 6.6 (2.2 m) |  |
| Pipers Pipe | Wooden pipe, 0.6 m | 0.65 | 2.77 height | 1.8 (0.6 m) |  |
| The Hare | Large hare, 0.75 m long | 0.377 | 5.97 length | 2.3 (0.75 m) |  |
| Ballgame Ball | Rubber game ball, 0.3 m | 0.439 | 2.05 width | 0.9 (0.3 m) |  |
| Riddle Owl | Large eagle owl, 0.75 m tall | 0.846 | 2.66 height | 2.3 (0.75 m) |  |
| Chariot Wheel | Chariot wheel, 1.0 m | 0.633 | 4.74 height | 3.0 (1 m) |  |
| Giant Asp | The largest snakes ever found, 15 m of body | 0.75 | 60 length | 45.0 (15 m) |  |
| Forgotten King | The tallest person ever recorded, 2.7 m with crest | 0.935 | 8.66 height | 8.1 (2.7 m) |  |
| Carved Oar Sword | Sword carved from an oar, 1.5 m | 0.738 | 6.1 height | 4.5 (1.5 m) |  |
| Chamber Door | Steel door in its frame, 2.35 m | 0.82 | 8.6 height | 7.1 (2.35 m) |  |
| White Pigeon | Pigeon, 0.33 m beak to tail | 0.733 | 1.35 length | 1.0 (0.33 m) |  |
| Forgotten Demon General | The tallest person ever recorded, 2.75 m with helmet horns | 0.896 | 9.21 height | 8.3 (2.75 m) |  |

**Map pieces**

| Model | Compared with | Factor | Before (studs) | After | Group |
|---|---|---|---|---|---|
| Drowned Coast Picket Fence Broken | Garden picket fence, 1.15 m tall | 0.719 | 4.8 height | 3.5 (1.15 m) |  |
| Drowned Coast Picket Fence Section | Garden picket fence, 1.15 m tall | 0.719 | 4.8 height | 3.5 (1.15 m) |  |
| Sky Skyline Residential | Same factor as the residential kit, 14 storeys of 3.5 m | 0.8 | 190.6 height | 152.5 (50.83 m) |  |

**Kits, scaled as one finished building:** all `Shanty_` pieces 0.8, all `Sky_Resi_` pieces 0.8 (12 models).

---

## 9. World and items (W)

| ID | Rule |
|---|---|
| W1 | **MUST** Nothing floats, sinks, flickers (two surfaces in the same place) or shows a hole. Walk every path in every region once. |
| W2 | **MUST** Collision matches what you see: Box or Hull for props, precise only where players walk through or on it, none for grass and small litter. |
| W3 | **MUST** Everything that can be used looks usable from 10 studs: the same soft outline and one prompt with the right button. Things that can't be used never look like it. |
| W4 | **MUST** Light comes from something: a lamp, a fire, a star, the moon. |
| W5 | **MUST** Repeated pieces are turned, tinted or mixed, so that no three identical ones stand in view together. |
| W6 | **MUST** Items on the ground show their rarity by beam and sound, can't fall through the map, and belong to the right player for 30 s. |
| W7 | **SHOULD** Each region has one sight you remember, visible from its entrance, and moving life in the distance. |

---

## 10. Saves, connection and safety (D)

| ID | Rule |
|---|---|
| D1 | **MUST** One save per player with session locking: a profile open on one server can't be written by another. Save every 60 to 120 s, on leaving, and when the server closes. |
| D2 | **MUST** Saves have a version number and a step that upgrades old ones. Test with a save from before this update. |
| D3 | **MUST** Purchases are handled once each, are recorded before they are confirmed, and survive a server crash. |
| D4 | **MUST** The server decides damage, drops, currency, levels, positions after a teleport, and purchases. The client only sends what the player pressed. |
| D5 | **MUST** Every remote checks type, range, distance, cooldown and rate, and ignores bad input without an error. Numbers that aren't numbers (NaN) are refused. |
| D6 | **MUST** Speed, teleport and reach are checked with room for lag. First correct, then remove; never ban automatically. |
| D7 | **MUST** Losing connection, a failed teleport, a failed save and a closing server each have a plain message. Before an update restarts servers, players get a warning in the game. |
| D8 | **MUST** Text typed by a player goes through Roblox's text filter before anyone else sees it. |
| D9 | **MUST** No errors in the output during a full play session, on the client or the server. |

---

## 11. Speed and devices (P)

| ID | Rule |
|---|---|
| P1 | **MUST** 60 fps on an average PC and at least 30 fps on a mid-range phone, in Kindle at its busiest and in a boss fight with 8 players. |
| P2 | **MUST** Memory on a phone stays below 1.2 GB after 30 minutes and doesn't keep growing. |
| P3 | **MUST** StreamingEnabled is on. Monsters stream as whole models. Far skyline models are cheap versions without shadows or collision. |
| P4 | **MUST** Budgets on screen: 1,500 draw calls on PC and 700 on a phone; 400 particle emitters running at most; 40 parts per effect layer (`PowerVFX`). |
| P5 | **MUST** The server stays above 55 heartbeats per second with 20 players and full monster areas. |
| P6 | **MUST** Nothing is created every frame. Numbers, notices, hit effects and corpses are reused or cleaned up. Connections end when their owner is gone. |
| P7 | **MUST** Auto quality picks Low, Medium or High from the device, and the player can overrule it. |
| P8 | **MUST** The phone is locked to landscape. All combat buttons can be reached with two thumbs. |

---

## 12. Words, languages and accessibility (T)

| ID | Rule |
|---|---|
| T1 | **MUST** One name for each thing everywhere: Star Dust, Will, Constellation, Bond, Rumor, Kindle. |
| T2 | **MUST** Buttons say what happens ("Leave to title"), not "OK". Errors say what happened and what to do next. |
| T3 | **MUST** Text in the interface is real text, never part of an image, so it can be translated. Turn on automatic translation, then check that German still fits. |
| T4 | **MUST** Colour is never the only sign. Rarity has a name, warnings have a shape, health has a number. |
| T5 | **MUST** Larger text, Reduced motion, Reduce flashes, colour help and subtitles work everywhere, and the first start follows the player's own Roblox and device settings. |
| T6 | **MUST** Family friendly: no blood, no swearing, no gambling with anything that can be bought with Robux. |

---

## 13. Ready to release

Tick every line. "Probably" is no.

- [ ] A person who has never played starts, reaches Kindle and gets their first constellation without help.
- [ ] The whole loop works on a PC with keyboard, on a PC with only a gamepad, and on a real phone.
- [ ] `ScaleAudit.Report(workspace)` prints zero wrong sizes.
- [ ] A person stood next to one of each beast, vehicle and building, and nothing looks wrong.
- [ ] Every setting was changed and its effect seen or heard, then it was still there after rejoining.
- [ ] Every key was rebound once; hints followed.
- [ ] All 34 bugs in `BUG_FIXES.md` were tried again and don't happen.
- [ ] Died, teleported, opened every menu and lost connection at bad moments: never stuck.
- [ ] Left during a fight, a trade, a purchase and a save: nothing lost or doubled.
- [ ] 30 minutes with 8 players: no errors, no growing memory, steady speed.
- [ ] Every ID that was 0 is filled in or on the owner's list; no placeholder text is visible.
- [ ] Icon, thumbnails, description, age questionnaire and `GameInfo.lua` news are up to date.
- [ ] The owner played it and agreed.
