# Builder prompt: the slim hotbar and the collapsible mission tracker

Paste everything below the line into the Claude session that is building AFTERSKY in Roblox Studio.

---

Two pieces of the HUD changed. The designer approved both, and they replace what is in the game now:

1. **A slim hotbar.** The old one was too chunky: round move buttons stacked on tall item cards, about 250 px tall.
   The new one is a single 60 px glass rail (items 1-4, a divider, moves Z X C V F), about 90 px tall in all.
2. **A collapsible mission tracker.** Tapping or clicking the rumor/mission panel's header folds it into one 56 px
   line. It also folds itself during fights. There is no keyboard key for it.

Both are designed and coded. Your job: install them, wire them to the real game data, remove the old versions, and
check them on PC, phone and gamepad.

## Files

Pull branch `claude/zen-lovelace-1xnpyw` of `NickNonikashvili/lead-radar-deploy`. Everything is under
`AFTERSKY_Assets/Redesign_v3/`:

| File | What it is |
|---|---|
| `UI_Mockups/png/09_hotbar.png` | Hotbar spec sheet: anatomy and sizes, every slot state, grade colours and modes, the phone layout. This is what "done" looks like |
| `UI_Mockups/png/10_tracker.png` | Tracker spec sheet: open and folded, the folded states, the fight rule, the phone layout |
| `UI_Mockups/png/01_hud.png` | Both in the full HUD |
| `Luau/Client/Hotbar.lua` | ModuleScript that builds the hotbar. Its API is in the header comment |
| `Luau/Client/MissionTracker.lua` | ModuleScript that builds the tracker. Its API is in the header comment |
| `Luau/Client/InputController.client.lua` | Updated: Z X C V F no longer get Roblox touch buttons, because the hotbar's move rail replaces them |
| `Luau/Shared/Theme.lua` | Both modules require it at `ReplicatedStorage.Shared.Theme` |

Both modules pass a syntax check but have **never run in Studio**. Expect small fixes. Make them in the modules and
keep the look of the spec sheets.

## 1. Install

- Put both ModuleScripts next to your HUD LocalScript. If `Theme` is not at `ReplicatedStorage.Shared.Theme`, change
  the one `require` line at the top of each module.
- Create both in one ScreenGui with `IgnoreGuiInset = true`, `ResetOnSpawn = false` and `ZIndexBehavior = Sibling`.
- Sizes are at 1080p. On PC and gamepad call `SetScale(math.clamp(viewportHeight / 1080, 0.75, 1.25))` on both, and
  again when the viewport size changes. On phones use `SetScale(1)`: Roblox measures phone screens in points, so a
  48 px slot is already thumb-sized.
- Call `SetInput("Auto")` on both.

## 2. Remove the old versions

- **Old hotbar.** If the v2 UI kit is installed (`UI/AFTERSKY_UI.rbxmx`), its `HUD.lua` builds `HUD.Hotbar` from
  `UI/Luau/Hotbar.lua` (around line 186), and the bootstrap calls `HUD.Hotbar` (`IsReady`, `SetCharge`,
  `StartCooldown`, `Activated`). Remove the old bar and point those calls at the new one, or delete them. If you built
  a bar by hand from the old `01_hud.png`, delete it. Keep Roblox's default Backpack hidden.
- **Old touch move buttons.** Copy the InputController change into yours: the mobile column of the MoveZ-MoveF rows
  is now `false`. Also remove any arcs of move buttons around Attack (v2 `TouchControls`). Attack, Block, Dash, T and
  G keep their touch buttons.
- **Old tracker.** Replace the rumor/mission panel under the minimap with `MissionTracker`.

## 3. Wire the hotbar

- **One owner for the held slot.** InputController owns `held` and sets the `HeldSlot` player attribute. Drive
  `bar:SetHeld()` from that attribute and its changed signal. A tap or click on an item must go through the same
  `setHeld(i)` as keys 1-4, or InputController's `held` goes stale. The simplest way is to create the bar inside
  InputController (or expose `setHeld` through a BindableEvent) and call `setHeld(i)` on `bar.Activated` `("Item", i)`.
- **A move tap is a key press.** On `bar.Activated` `("Move", key, "down" | "up")`, send exactly what the keys send:
  `Action:FireServer("Move", { Key = key, Slot = held, State = state, Aim = camera.CFrame.LookVector, Mouse =
  UIS:GetMouseLocation() })`. Put this in one `sendMove(key, state)` used by both paths. Keys don't fire `Activated`,
  so nothing is sent twice.
- **The bonded star.** Read the `ConstellationId` and `ConstellationMastery` player attributes (set by
  ConstellationService) and `ConstellationCatalog[id]`:
  - Call `bar:SetStar({ Name = entry.Name, Grade = entry.Grade, Mastery = mastery, Next = <the next unlock above mastery> })`.
  - Then call `bar:SetMove(key, { Name = entry.Moves[key].Name, UnlockAt = Unlocks[key] })` for each of Z X C V F.
  - Unlocks are Z 1, X 25, C 75, V 150, F 300 (`ConstellationService.Unlocks`). Move that table to Shared so the
    client and server read the same numbers.
  - With no star bonded, set all five moves to nil (empty slots).
- **The ???** (`entry.NoMasteryGates`):
  - Call `SetStar({ Name = "???", Grade = "Outer God", Subtitle = "The Emperor of the Outer Night" })` and give his
    moves no `UnlockAt`.
  - He has no star-map icon on purpose. For his item slot, use a small black four-point star with a white rim (shown
    on the spec sheet).
- **Class arts** (spec section 6.1). With the weapon held (slot 1), all five keys switch. Call
  `bar:SetArts({ Name = "<Class> arts", Mastery = weaponMastery, Next = <the next of 50 / 150 / 300>, Moves = { ... } })`:
  - Z X C V are `{ Name, UnlockAt = 1 / 50 / 150 / 300 }`.
  - F is the Starborn Art: `{ Name = "Starborn Art", Locked = level < 2500, LockText = "Lv 2500" }`.
- **Cooldowns come from the server.** Add a RemoteEvent `PowerCooldown`:
  - When PowerCombat starts a cooldown (`BUILD_POWER_ANIMATIONS.md` step 3), call
    `PowerCooldown:FireClient(player, key, seconds, set)`, with the real seconds after passives and `set` = `"star"`
    or `"arts"`. Send 0 when a cooldown is reset.
  - The client calls `bar:StartCooldown(key, seconds, set)`.
- **Hold fill.** If a move is still held 0.2 s after "down", call `bar:SetCharge(key, t / maxHold)` every frame until
  "up" or the maximum hold, then `bar:SetCharge(key, nil)`. The maximum is in the kit's Hold text; use 2 s when it
  doesn't say. Skip the fill when `PowerAnimationMap.Get(kit, key).Charge` is nil (the move has no hold version).
- **XP:** `bar:SetXp(xp / Progression.XpToNext(level))`.
- **Items.**
  - Slot 1 is the equipped weapon's icon (`Rotate = true`).
  - Slot 2 is the bonded star's map icon from `UI/Kit/Constellations/<Name>.png` (`Line = true`).
  - Slots 3-4 are quick items with `Count`.
  - Upload the icons as described in `UI/README.md` section 5.
- **Move icons** don't exist yet. A slot with no `Image` shows the move's first two letters in the grade colour. That
  is fine for now.
- **The Snow Queen's Second Kiss** (her passive): when it lands on a player, the server tells that player's client,
  which calls `bar:Forget(4)`. The move icons and timers vanish for 4 s, but the moves still work.

## 4. Wire the tracker

- **Create it** with `MissionTracker.new(screenGui, { Folded = savedChoice })`.
  - Save `tracker.Toggled` (the player's own taps) with the player's settings in their profile, through a remote.
    Pass it back in on join.
  - Leave it nil for new players: phones then start folded, PC starts open.
- **Data.** On `RumorsChanged` (MissionDirector), take the tracked rumor (the one picked on the map or at the Star
  Seer; otherwise the newest) and call:
  `tracker:Set({ Id = r.Uid, Kind = r.Started and "Mission" or "Rumor", Grade = r.Grade, Title = r.Constellation, Quote = <the rumor's first sentence>, Objectives = ..., Dots = ..., Note = ... })`.
  When nothing is held, call `Set(nil)`.
  - **Before the start.**
    - Objectives: "Reach the vicinity in <Region>" (done once inside the circle), then what the unlocked clues point
      to, then the start.
    - Show only what the player has unlocked. Triggers stay secret until clue 3 says them (START_HERE, rule 2).
    - `Dots` is clues found out of 3.
    - `Note` is "Clue N of 3 · next clue in m:ss inside the circle", from `NextClueIn`.
  - **After the start.** The objectives are the mission's steps, with the current one in `<b>`. `Dots` is steps done
    out of the total.
  - **News.** `Set()` already makes the folded pill glow when an objective or a dot gets done. Use
    `tracker:Notify(text)` for anything else, such as a failed mission or an expired rumor.
- **Fights.** Call `tracker:Combat()` whenever the local player deals damage (your hit confirm or the PowerHit
  event) or takes it (their Humanoid's health drops). The tracker folds, then opens again 6 s after the last hit,
  but only if it was open before.
- **Phones.** The tracker moves to `MissionTracker.TouchPosition`: the top of the screen, left of the minimap. Fit that
  position to your phone HUD so it overlaps neither the player plate, the minimap nor the hotbar's move rail.
- **Gamepad.** There is no button for it, because every button is taken. It keeps the saved choice and the fight rule.

## 5. Checks (all must pass)

**PC (1920x1080)**
- [ ] The hotbar is about 515 x 90 px at the bottom centre. The hotbar and the tracker both match `01_hud.png`.
- [ ] Keys 1-4 and clicks or taps on items change the held slot both ways, and the gold underline follows it. With
  slot 1, Z X C V F turn steel grey (class arts). With slot 2, they show the star in its grade colour.
- [ ] A move used by key and by tap sends the same `Move` payload (print both on the server).
- [ ] The cooldown shade drains top to bottom with whole seconds (one decimal under 1 s) and flashes white when the
  move is ready. It matches the server: a shaded move can't be cast.
- [ ] A fresh bond shows X C V F locked at 25 / 75 / 150 / 300, and they unlock live as mastery grows. Each grade looks
  like the spec sheet: Historical amber, Fable ice blue, God Tier white-gold, the ??? black slots with a white rim.

**Mission tracker**
- [ ] It folds and opens from its header, and the chevron flips.
- [ ] It keeps the choice after a rejoin.
- [ ] It folds when you hit a dummy and comes back 6 s later.
- [ ] It glows when a clue unlocks while it's folded, and hides when nothing is tracked.

**Phone** (Studio's device emulator, one large and one small phone, landscape)
- [ ] The hotbar splits into two rails, and the move rail sits above Attack.
- [ ] Holding a move charges it and releases it on lift, even if the finger slides off the slot.
- [ ] The tracker starts folded beside the minimap.
- [ ] Nothing overlaps the thumbstick, Jump or the player plate, and no old touch move buttons remain.

**Gamepad**
- [ ] The hotbar's key labels read X Y RB LB R3, and the item labels are hidden.

**All devices**
- [ ] Respawning or bonding a different star throws no errors and leaves no duplicate GUIs.

## Open questions (ask the designer, don't invent an answer)

- The gamepad has no button to switch items 1-4 (the spec says "radial", but every button is taken) or to fold the
  tracker.
- There are no move icons yet. The two-letter placeholders stay until icons are drawn.

When you're done, report:
- which checks passed;
- what you changed in the modules, and why;
- PC and phone screenshots.
