# Splice a Mutant: UI redesign and motion

The new look for every HUD item, panel, small window, pop-up, reward screen, toast and world label, and how each
one moves. It turns `UI_Spec.md` section 21 (the recommended art pass) into finished designs, and replaces it where
the two differ.

- **Design canvas:** <https://claude.ai/artifact/UstqiYPgcqavdsVey9FPUx>. It has 8 boards, and most of them animate.
  It is private to its owner until shared.
- **Animation code:** `roblox/ui/UIAnim.lua`, a ModuleScript with every animation below (section 12).

Sizes are in **pt on a phone in landscape** (844×390 pt, `UIScale` about 1, see `UI_Spec.md` 21.5). The canvas
draws the phone at 1266×585, so 1 pt = 1.5 canvas px.

## 1. The boards

| Board | What's on it | Moves on the canvas |
|---|---|---|
| **HUD** (`Main`) | The whole HUD on the lab street at phone size: top bar, bonus chips, travel buttons, banners, toast, quest tracker, side menu, storage strip, bottom-left row, Splicer dock, SMASH and AUTO | Biomass counts up, badges bounce, CLAIM! wobbles, banners shine. Travel buttons, menu tiles and AUTO can be clicked. Tweaks: safe zones on/off, storage strip "count" or "garden" |
| **HUD moments** | The "only in certain situations" items: hit flash and sprint, sky climb timer, trade pill, fishing reel, tutorial hint, egg stand card, placement mode | All loop. TAP! reels and Turn rotates |
| **Panel kit** | My Mutants as the model panel (header, tabs, card grid, detail pane), then every shared part: buttons in all states, 6 rarity cards, toggle, badge, timer, progress bar | Open animation (with a replay button), tabs filter, cards can be selected, close and reopen |
| **Panels** | All 27 panels at half size, each with its own header colour, icon and content | |
| **Pop-ups** | The automatic pop-up line (Daily Reward, Welcome back, Gift from a player) with its rules, 14 small windows, 4 odds tables | Click to move through the line; the small windows loop their animation |
| **Rewards** (`Celebrations`) | 10 reward screens: splice reveal, crate reveal, prestige, rebirth, egg hatch, wheel result, fish catch, thank you card, LEVEL N!, QUEST COMPLETE! | Each loops every 5 s; "Replay all" |
| **Toasts and world** | Banners (4 kinds × countdown and active), toasts (a live stack and all 10 kinds), world labels in the lab and the Wilds, 13 Press-E prompts | Timers tick, toasts stack, the boss bar drains, the Like Lab ring fills |
| **Motion and tokens** | Colours, rarity frames, type and shape rules, the 4 easings side by side, and the motion table (section 10) | The easing balls |

## 2. Look

The toy look from `Art_Style_Guide.md`: chunky shapes, candy colours, thick ink outlines, a darker lip under each
face so buttons look pressable.

### 2.1 Colours (face / lip)

| Use | Face | Lip |
|---|---|---|
| Ink (outlines, dark text) | #302858 | #13102A |
| Cream panel body | #FFF6DF | #E8D9B5 |
| Go, claim, place (primary) | #7ED957 | #4FA83A |
| Biomass, buy with Biomass | #FFD23F | #E0A21B |
| Splice | #A27BFF | #6E4FC9 |
| Spin, gifts | #FF7AC8 | #D94A9C |
| Robux, info | #4FA8FF | #2F74C9 |
| Danger (dissolve, abandon) | #FF6B6B | #C94545 |
| Lab teal | #46C2C6 | #2A8E9B |
| Event orange | #FF8A3D | #C9561B |
| Badge red | #FF3B5C | #C42C55 |
| Disabled | #D9DCE8 | #A9AEC2 |
| HUD pills | #302858 at 90 % | — |

Rarity frames: Common #9EA3B8, Uncommon #5CC23A, Rare #4FA8FF, Epic #A27BFF, Legendary #FFB020,
Mythic #FF4F7B. Legendary and Mythic cards get a moving shine.

Panel headers take the colour of their panel (section 5), so each panel is easy to tell apart at a glance.

### 2.2 Type and shape

| Rule | Value |
|---|---|
| Titles, numbers, buttons | Titan One if Roblox's font library has it, else `Enum.Font.FredokaOne`. 16–28 pt with a 2–3 ink `UIStroke` |
| Body and labels | Fredoka One (or Builder Sans Bold), 14 pt minimum |
| Outline | Ink, `UIStroke` 2 on parts, 3 on panels |
| Corners | panels 20, cards 12, buttons full pill or 14 |
| Lip | a 3 pt darker band under each face; pressed, the face moves down 3 pt onto it |
| Icons | the 3D renders in `previews/icons/` (512×512), or white line icons with an ink outline. No emoji |
| Tap targets | 44 pt minimum; the close button is 36 pt plus padding |

## 3. Shared parts

| Part | Design | Moves |
|---|---|---|
| Button | Pill face on a lip, ink outline, icon left, Titan One label. States: normal, pressed, disabled (grey, no lip), busy (spinner), locked ("Lv 40" with a lock). Colour by job (2.1) | Press: scale 0.92 and face down 3 pt, springs back |
| Panel | Cream body, coloured header band with the title and an icon badge that overlaps the edge, count chip ("24 / 30"), red 36 pt close button. Backdrop: 55 % ink over the game | Opens from 0.85 with a bounce, closes to 0.9 with a fade |
| Tabs | Pill tabs; the chosen one is coloured and raised 2 pt | Lift 0.12 s |
| Mutant card | White body in a rarity frame, 3D render, name, place chip ("IN GARDEN", "SPLICING"), income "+3,400/s" | Selected: gold ring, bumps to 1.06 and settles at 1.02 |
| Detail pane | Big render over turning rays, rename pencil, rarity, age, income and power, trait chips, action buttons | Rays turn slowly |
| Red badge | Count or "!" on a red circle with a white ring | Bounces with a wiggle every 2.2 s |
| Countdown pill | Ink pill with a clock icon | Last 10 s: turns red and pulses |
| Progress bar | Outlined pill, striped fill in the bar's colour, number inside | Fill slides; stripes scroll |
| Toggle | Pill switch, green when on | Knob slides |
| Small window | Like a panel but smaller, no header band: icon badge on top, title, content, one or two buttons | Opens from 0.8, 0.3 s |

## 4. HUD

Positions are from the HUD board.

| Item | Where (pt) | Design | Moves |
|---|---|---|---|
| Level | top bar, from x 156 (clear of the Roblox buttons) | Gold badge "Lv. 42", striped XP bar with "1,240 / 2,000", "+3 pts" tag when there are stat points. Tap: Level & Stats | XP fills; "+N pts" bounces |
| Biomass | top bar | Biomass render, amount, "+3,400/s"; green wrench "+" chip when an upgrade is affordable. Tap: Lab Upgrades | Counts up to each new value and the pill bumps; the "+" chip breathes |
| DNA Shards, Best Rank | top bar | Shard render and number; crown and "#12" | Count up |
| Bonus chips | under Biomass (x 343, y 53) | Small ink chips with an icon and colour each: ONLINE ×2 (green), friends +20 %, pets +10 %, decor +5 %, night +15 % (only at night), rebirth ×2 | Pop in when they appear |
| Travel buttons | top centre, y 80 | Shop, My Lab, Showcase, Visit, Travel. Round icon buttons with a label; the place you are in is gold with a pin | Press; the gold and the pin move to the new place |
| Banners | under the travel buttons, y 133, 280 wide | Meteor Shower, Lab Event, Mutation Event, 2x Biomass Boost or Community 2x. Countdown first ("in 0:42"), then the active state ("6 meteors left") | Drop in with a bounce; shine every 3 s |
| Toasts | under the banners, y 208 | See section 9 | |
| Quest tracker | top right (8 from the edge, y 56, 167 wide) | Board icon, quest text, bar "18/25". Tap: Quest Board | "+1" floats up on progress; flashes green when done |
| Side menu | left, from y 61: 3 × 4 grid of 47 pt tiles | Mutants, Stats, Recycle, Dex, Store, Quests, Codes, Gifts, Wheel, Board, Orders, Rebirth (from Lv 40). Coloured icon tiles; Gifts and Wheel carry a countdown pill. Splicer and Trips stay hidden, as in the code | Red badges bounce; the open panel's tile stays lit |
| Storage strip | bottom left, y 304 | "18 / 30 in storage", or green "3 empty garden slots! Tap to fill" | The green state breathes |
| Bottom-left row | bottom left | Music, Sound (each shows a slash when off), Invite with a "+10%" tag, Ride | Press |
| Splicer dock | bottom centre, from x 288 | One chip per splicer: a progress bar and time, or a green CLAIM!; then a purple "Splice!" chip | CLAIM! wobbles and shines |
| SMASH [F] | right, 69 pt circle, above-left of Jump | Fist icon with a halo, key hint on PC | Press; halo pulses when a target is in range |
| AUTO [G] | right, 52 pt, above Jump | Target icon; on = green with a turning dashed ring | Ring turns while on |
| Combat hint | next to SMASH | "Click crystals · F to smash" | |

Safe zones (switch them on with the HUD board's tweak): Roblox buttons top left, thumbstick bottom left, Jump at
about x 749–819, y 300–370. SMASH and AUTO stay clear of Jump. The storage strip, the bottom-left row and the lower
menu tiles are in the thumbstick area, where the game already puts them. A tap on them presses the button instead of
starting the stick, so keep them small and close to the edge.

### 4.1 Only in certain situations (HUD moments board)

| Item | Design | Moves |
|---|---|---|
| Hit flash | Red glow around the screen edge, damage number | 0 → 0.8 → 0 in 0.45 s; short camera shake |
| Sprint (touch only) | Round button with a running icon and a stamina ring | Ring drains while held, refills after |
| Sky climb timer | Cloud pill with the time and the Sky Chest | At 10 s or less: turns red and shakes |
| Trade pill | "Trade with Mia · Open" with a red "!" | Badge bounces |
| Fishing reel | A bar with a moving green zone and a fish, a reel meter, a big TAP! area | Zone drifts; each tap adds to the meter |
| Tutorial hint | Professor Helix, "STEP 2/4", text, progress dots, Skip, an arrow at the target | Arrow nudges toward the target |
| Egg stand card | Egg render, name, price, Buy and Odds (within 15 studs) | Slides up; the egg wiggles |
| Placement mode | Ghost feeder or decor on a footprint; Cancel, Turn, "Place here" | Ghost bobs, footprint pulses (red when blocked); Turn rotates 90° |

## 5. Panels

All 27 share the panel frame (section 3). Header colours and content:

| # | Panel | Header | Content |
|---|---|---|---|
| 1 | Specimen Shop | gold | Item cards (render, name, price, SOLD OUT stamp), restock timer |
| 2 | My Mutants | green | Tabs All / Garden / Storage, sort, 5-column card grid, detail pane (the full design is on the Panel kit board) |
| 3 | The Splicer | purple | Two parent pods with "+", odds line, Splice button, timer |
| 4 | DNA Recycler | teal | Pick cards to dissolve, total shards, Dissolve button |
| 5 | Mutant Dex | orange | Grid of found bodies; unfound ones are dark silhouettes |
| 6 | Store | blue | Essence Pack R$ 79 and Catalyst R$ 49 (each with an Odds link), 2x Biomass 30 m R$ 59, Instant Splice R$ 25 |
| 7 | Codes | lilac | Big text box, Redeem |
| 8 | Prestige | gold | Portal render, checklist of requirements, Prestige button |
| 9 | Daily Quests | gold | Quest rows with bars and Claim |
| 10 | Achievements | yellow | Rows with bars and Claim |
| 11 | Free Gifts | pink | 8 gifts with timers; ready ones are gold and pulse |
| 12 | Gift or Trade | pink | Player list with Gift and Trade |
| 13 | VIP Lab | night blue | +10 % luck on spins, +10 % Biomass forever, VIP tag and lab door, R$ 499 |
| 14 | Level & Stats | red | Power, Vitality, Fortune with bars and "+1" |
| 15 | Quest Board | purple | Board quests with bars |
| 16 | Mutant Wheel | yellow | Wheel with slices sized by the odds, "1 spin · R$ 49", odds list |
| 17 | Mutant Dealer | brown | Rare offers, "Leaves in 12:00" |
| 18 | Travel | blue | Island cards with a level chip or "You are here" |
| 19 | Feeding Boxes | orange | Feeders with fill bars; Move or Refill |
| 20 | Expeditions | grey | Shown faded: turned off |
| 21 | Mutant Orders | brown | Orders with bars and Deliver |
| 22 | Lab Decor | pink | Decor cards; "Decor adds +% income" |
| 23 | Egg Nest | green | Eggs with timers; ready eggs wobble with "Hatch!" |
| 24 | Food Market | orange | Food cards, restock timer |
| 25 | Rebirth | rainbow | Requirements, what stays and what starts over, "Rebirth for ×2" |
| 26 | Lab Upgrades | teal | Upgrade rows with level bars and Biomass prices |
| 27 | Trade Pop-ups | pink | Both offers side by side, Ready or Picking, Accept |

## 6. Small windows and odds

Small windows (Pop-ups board): Visit a Lab, Pick a mutant (used by the Splicer, Orders and other panels),
Age & Evolve, Rename mutant (with a name-filter note), Manage garden mutant, Hats, Quest slots are full, Fish Log,
Fishing Rods, Lost Specimens, Starter Pet offer (R$ 4), Trade request (a 10 s bar drains), Trip is back (loot), and
one "Are you sure?" box for dissolve, abandon, evolve and swap. The box always names what is lost and what is
gained ("Dissolve Night Wing for 480 DNA Shards?").

Odds windows are plain tables (a Roblox rule for paid random items: show the odds before buying):

| Window | Values |
|---|---|
| New-trait odds | By the number of traits a mutant already has: 0 → 35 %, 1 → 25 %, 2 → 15 %, 3 → 10 %, 4 → no roll. A Catalyst makes a new trait certain, or a stronger swap on a full mutant (`logic/03_Splicing.md`) |
| Specimen Crate odds | Placeholders ([x] %) until the crate table is final |
| Catalyst and New Stock | The Catalyst rule above; New Stock odds are placeholders |
| Essence Pack | 25 % for each element, R$ 79 |

## 7. Automatic pop-ups

Daily Reward (7-day track, today glowing), Welcome back (offline Biomass counting up; 8 h cap, 24 h with the pass)
and Gift from a player (Accept / Decline) wait in a line so they never stack:

1. Only one shows at a time. The next waits until this one is closed.
2. The line pauses while a panel, a reward screen or the tutorial is open.
3. Order: Daily Reward, then Welcome back, then gifts from players.
4. A 0.4 s gap between pop-ups, so each one gets its own entrance.

The window shows "1 of 3 in line" while more are waiting. `UIAnim.newPopupQueue` does all four.

## 8. Reward screens

Full screen, above panels and toasts, tap to skip. Times are in section 10.

| Screen | Sequence |
|---|---|
| Splice reveal | The two parents slide together, white flash, the new card pops with a twist, the rarity word ("MYTHIC!") pops last, rays turn behind. Confetti for Epic and up |
| Crate reveal | The crate shakes 3 times, flash, the item rises out with a glow in its rarity colour |
| Prestige | Stars twinkle, the portal turns, "PRESTIGE!" drops in, reward chips rise |
| Rebirth | A rainbow ring turns, "REBIRTH!" drops in, "×2 Biomass, forever" |
| Egg hatch | The egg wiggles harder, a crack, the top flies off, the mutant rises |
| Wheel spin result | The wheel spins and slows (Quart Out), then the result card pops |
| Fish catch | Splash, the fish jumps out, a card with its name and a NEW! tag on a first catch |
| Thank you card | Slides in from the right after any purchase, the heart beats, slides out after 3 s |
| LEVEL N! | Letters pop in one by one, a ribbon stretches in, "+1 stat point" chip, confetti |
| QUEST COMPLETE! | Ribbon, a DONE! stamp slams down, the reward chips fly to their HUD counters, which pop |

## 9. Toasts and banners

Toasts are short cream pills under the banners: an icon in a circle of the kind's colour, the kind in small
letters and one line of text. Up to 3 on screen. Each drops in, stays 3 s, then floats up and fades while the
others slide up. The 10 kinds, with the board's example text:

| Kind | Example | Icon colour |
|---|---|---|
| Shop | "Shop restocked! 6 new specimens" | gold #FFC93C |
| Splicer | "Splice done! Tap CLAIM on the dock" | purple #A27BFF |
| Event | "Meteor Shower starts in 1 minute!" | orange #FF8A3D |
| Achievement | "Achievement: Hatch your first Mythic" | dark gold #E0A21B |
| Gift | "A free gift is ready!" | pink #FF7AC8 |
| Rebirth | "You can rebirth now!" | deep purple #6E4FC9 |
| Combat | "Auto attack ON (press G to stop)" | blue #4FA8FF |
| Loot | "+1,250 Biomass · +2 DNA Shards" | green #5CC23A |
| Error | "Not enough Biomass: you need 25K" | red #FF4F5E on a pink body with dark red text |
| Shout-out | "Mia hatched a MYTHIC Phoenix!" | ink on a yellow body |

Banners: one per event, two states each (countdown, then active). They drop in, shine every 3 s and stack under
each other when two are on.

## 10. Motion

Every value here is `UIAnim.Info` in the module. "Back Out" is `Enum.EasingStyle.Back, Enum.EasingDirection.Out`.

| Moment | What moves | Time | Easing | Notes |
|---|---|---|---|---|
| Panel open | UIScale 0.85 → 1, backdrop fades to 55 % ink | 0.26 s | Back Out | Backdrop 0.2 s Quad Out |
| Panel close | UIScale → 0.9, GroupTransparency → 1 | 0.12 s | Quad In | Then Visible = false |
| Small window | UIScale 0.8 → 1, same close as panels | 0.3 s | Back Out | Confirm boxes too |
| Button press | UIScale 0.92 and face down 3 pt; back up on release | 0.08 / 0.15 s | Quad Out / Back Out | The action still goes on `Activated` |
| Tab or card select | Tab lifts 2 pt; card 1.06 then settles at 1.02 | 0.12 / 0.3 s | Quad Out / Back Out | Gold ring on the card |
| Number change | Biomass and shards count up to the new value; the pill bumps to 1.18 | 0.4 s | Quad Out | |
| XP bar | Fill to the new value; stripes scroll | 0.35 s | Quad Out | A full bar plays LEVEL N! |
| Red badge | Scale 1 → 1.35 → 1 with a ±12° wiggle | 0.5 s every 2.2 s | Back Out | |
| Affordable chip | Wrench "+" breathes 1 ↔ 1.12 | 0.6 s each way | Sine InOut | Loops while affordable |
| Countdown pill | Last 10 s turns red and pulses | 0.25 s each way | Sine InOut | Gifts, Wheel, events |
| Banner | Drops in from −46 pt with overshoot; shine sweeps across | 0.35 s; shine 0.9 s | Back Out; Sine InOut | Shine every 3 s |
| Toast | Drops in from −30 pt, stays 3 s, floats up 16 pt and fades | 0.3 / 0.25 s | Back Out / Quad In | At most 3 |
| Pop-up line | The next opens after the last one closes | 0.4 s gap | — | Paused while a panel is open |
| CLAIM! chip | Wobble ±5° with a 1.06 bump, shine | 0.6 s every 2.4 s | Sine InOut | Also on the egg's "Hatch!" |
| Splice reveal | Parents together, flash, card pops with a twist, rarity word last, rays turn | 2.2 s | Quad In; Back Out | Confetti for Epic and up |
| Crate reveal | 3 shakes, flash, item rises with a glow | 1.8 s | Sine; Back Out | |
| Egg hatch | Wiggle grows, crack, top flies off, mutant rises | 2.2 s | Sine; Back Out | |
| Wheel spin | 5 turns plus the slice angle, then the card | 2.5 s + 0.4 s | Quart Out; Back Out | Tick sound per slice |
| Prestige / Rebirth | Title drops, portal or ring turns, chips rise | 1.2 s | Back Out | |
| LEVEL N! | Letters 0.06 s apart, ribbon stretches | 1.0 s | Back Out | Stays 1.5 s |
| QUEST COMPLETE! | Ribbon, stamp from 2.6×, rewards fly to the counters | 1.6 s | Back Out; Quad In | Counters pop when they land |
| Fish catch | Splash, fish jumps, card pops | 1.4 s | Sine; Back Out | |
| Thank you card | Slides in from the right, heart beats, slides out after 3 s | 0.35 / 0.3 s | Back Out / Quad In | |
| Hit flash | Red edge 0 → 0.8 → 0, camera shake 0.2 s | 0.45 s | Quad Out | Damage number floats up |
| Health bars | Red bar drops at once; yellow follows 0.25 s later | 0.15 / 0.4 s | Quad Out | Enemies and bosses |
| Press-E hold | The key fills over the hold time; pops when done | HoldDuration | Linear | Like Lab, Sky Chest |
| Placement | Ghost bobs 3 pt, footprint pulses; Turn rotates 90° | 0.8 s each way; 0.25 s | Sine; Back Out | Red footprint if blocked |

Reduced Motion (Roblox setting): skip loops, shakes, shines and confetti, numbers jump to their value, and panels
open with a quick fade. The module does this by itself.

## 11. In the world

| Label | Design |
|---|---|
| Garden mutant tag | Pill over the mutant: name in its rarity colour, "+3,400/s" chip. Only in the owner's lab, within 40 studs |
| Feeder tag | Fill bar and percentage; under 30 % a red "Refill!" pulses |
| Splicer screen | On the machine's own screen: the two parents, a filling bar and the time left |
| Enemy health | "Lv. 12 Goo Slime": level pill coloured by danger (green easier, yellow close, red much higher), outlined bar with the yellow lag bar, damage numbers |
| Boss bar | Top of the screen while fighting: crown, "The Abomination", phase chip, wide segmented bar with the lag bar |
| Meteor marker | Fire icon on a ring on the ground and "32 studs" |
| Emote bubbles | Speech bubble over the player: GG!, heart, music note |
| Press-E prompts | One custom `ProximityPrompt` style: round key ("E" on PC, a tap circle on touch), icon and action in a pill. Hold actions fill the key. The 13 prompts: Manage, Refill / Move, Like Lab, Shop, Recycler, Craft, Gift Booth, Rods, Fish Log, Specimen, Sky Chest, Store, zone unlocks |

## 12. Building it in Roblox

1. **ScreenGui order.** HUD (DisplayOrder 1), panels and small windows (2), pop-up line (3), toasts and banners (4),
   reward screens (5), fade (10). This fixes the old bug where toasts and banners drew behind panels.
2. **Panels as CanvasGroups** so one `GroupTransparency` fades the whole panel. Put a full-screen ink Frame behind
   each as the backdrop; tapping it closes the panel.
3. **Faces and lips.** Each button is a lip Frame with the face Frame inside, 3 pt higher. `UIAnim.press(button, face)`
   moves the face onto the lip.
4. **Icons.** The renders in `previews/icons/` (512×512) go up as Decals. Use 128×128 copies for menu tiles and chips.
5. **The module.** Require `UIAnim` from the client UI code:

```lua
local UIAnim = require(ReplicatedStorage.UIAnim)

-- panels
UIAnim.open(panel, { backdrop = dim })
UIAnim.close(panel, { backdrop = dim })
UIAnim.press(spliceButton, spliceButton.Face)

-- HUD numbers
UIAnim.countTo(hud.Biomass.Amount, state.biomass)
UIAnim.pop(hud.Biomass)
UIAnim.fill(hud.Level.XPFill, state.xp / state.xpNeed)
local stopBadge = UIAnim.badge(menu.Gifts.Badge)   -- call stopBadge() when it is claimed
local stopPlus = UIAnim.breathe(hud.Biomass.Plus)  -- while an upgrade is affordable
local stopClaim = UIAnim.wobble(dock.Splicer2)     -- while CLAIM! shows

-- toasts and the pop-up line
local toasts = UIAnim.newToastStack(hud.ToastHolder)
toasts:push(makeToast("Shop restocked!", "shop"))

local popups = UIAnim.newPopupQueue()
popups:add(function(done)
	showDailyReward(done) -- open with UIAnim.open(w, { small = true }); call done() after it closes
end, 1, "daily")
popups:setPaused(true) -- while a panel, a reward screen or the tutorial is open

-- rewards
UIAnim.spinTo(wheel, sliceAngle)               -- 5 turns, lands on the slice
UIAnim.letters(banner.Letters, letterTemplate, "LEVEL 43!")
UIAnim.health(enemyBar.Fill, enemyBar.Lag, hp / maxHp)
UIAnim.flash(hitVignette)
```

The module was tested in plain Luau against a mock of the Roblox classes it uses (47 checks: open and close,
press, counting, the loops and their stop functions, toast slots, the pop-up order, pause and gap). It has not been
run in Studio yet.

## 13. Values still to fill in

| Where | Placeholder |
|---|---|
| Specimen Crate odds window | every [x] % |
| New Stock odds | every [x] % |
| Prestige panel | "Reach level [N]", "[Second requirement]", "[What prestige resets]" |
| Example names and numbers | Names like "Night Wing", "Sunny Carp" and "Mia", and amounts like 1,254,320 Biomass, are examples only |

The odds, prices and VIP perks that are shown come from `logic/03_Splicing.md`, `06_Spin.md` and
`10_Monetization.md`.

## 14. Changes from UI_Spec section 21

| Item | Section 21 | Now |
|---|---|---|
| Lip and press | 6 px lip, down 4 px | 3 pt lip, down 3 pt (in pt on the phone, so it reads the same) |
| Panel open | 0.22 s | 0.26 s Back Out (the bounce needs the extra time to read) |
| Toasts | slide 20 pt, fade 0.18 s | drop 30 pt with a bounce, float up 16 pt to leave, at most 3 |
| Side menu | 3 × 3 grid, 48 pt | 3 × 4 grid, 47 pt, to fit the 12 buttons in the current game |
| Currency | coins | Biomass, as in the current game |
| Panel corners | 24 | 20 |
