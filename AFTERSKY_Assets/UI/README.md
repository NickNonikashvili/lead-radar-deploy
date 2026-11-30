# AFTERSKY UI

The HUD and menus for AFTERSKY, in the "Ash and Starlight" style from the GDD: the interface is ash, and colour comes only from light (the Lantern's amber, the grade colours) and from item rarity.

```
UI/
  AFTERSKY_UI.rbxmx      one model: the bootstrap LocalScript with every ModuleScript inside it
  Luau/                  the same sources as plain files (Lua 5.1 syntax, checked with luau-syntax-check)
    AFTERSKY_UI.client.lua   bootstrap LocalScript (with a demo mode while the mock DataProvider is active)
    Theme  NumberFormat  Util  Input  KitMap  DataProvider  ControlHints  Hotbar  MenuBar  TouchControls  HUD  Router
    Menus/ StatsMenu  SkillTreeMenu  StarShopMenu  InventoryMenu  ConstellationsMenu  TitlesMenu  JournalMenu  ForgeMenu  SettingsMenu
  Mockups/               rendered PNG mockups (1920x1080, mobile 2400x1080, style guide 1920x2560)
  Kit/                   optional PNG image kit + kit_map.json (SliceCenter for every image) + _KitPreview.png
    ItemIcons/           337 transparent inventory icons cut from the asset previews
    Constellations/      56 star-map icons cut from the Living Sky previews (the ??? map is left out on purpose)
```

The UI is built entirely from native Roblox objects (Frame, UICorner, UIStroke, UIGradient, TextLabel, ViewportFrame). It runs with no uploaded images; the kit is an optional upgrade.

---

## 1. Install

1. In Studio, open your place (an empty Baseplate is fine for a first look).
2. Drag `UI/AFTERSKY_UI.rbxmx` into **StarterPlayer > StarterPlayerScripts**. StarterGui also works. Keep the model together: the modules are children of the `AFTERSKY_UI` LocalScript.
3. Press **Play**. While `DataProvider` is the mock (`DataProvider.IsMock = true`), a demo runs on top of the sample data:
   - The HUD, menu bar and **Movement** hints appear. The first journal line fades in at the left.
   - Press `1`–`4`, `Z` `X` `C` `V`, `F`, `H` to see the cooldown sweeps. On a gamepad use the D-pad for powers, hold `L2` and press a face button for skills, `Y` for the ultimate, `L2`+`R1` for the flask. On touch, tap the arcs.
   - Click (or `R1`, or the attack button) to draw your weapon. **Combat** hints and a target appear, posture builds, and at full posture the target is **Exposed**: the hint turns lantern-coloured and the next hit is a critical.
   - Walk to the glowing post that spawns next to you. A world prompt (`[E] Talk · The Collector`) and a **Nearby** hint appear. On touch a contextual Interact button appears.
   - `I` `P` `K` `N` `Y` `J` `B` `U` `O` open the menus. On a gamepad, `Select` opens the menu wheel.
   - Change the input device mid-game and every glyph switches. Studio's device emulator works for touch and gamepad.
4. When `DataProvider` is wired to the server (section 4), set `DEMO = false` in the bootstrap, or let it follow `DataProvider.IsMock`.

The bootstrap hides Roblox's default Backpack and Health bar, because the hotbar and vitals replace them.

---

## 2. Controls map

Every binding lives in `Input.Actions` (Input.lua). The HUD, hotbar, touch captions, menu footers and Settings preview all read from that table, so changing a key there changes it everywhere.

### Combat and movement

| Action | Keyboard / mouse | Gamepad (glyph from Roblox at runtime) | Touch |
|---|---|---|---|
| Light attack | LMB | R1 / RB | Attack button (tap) |
| Heavy (hold to charge) | R | R2 / RT | Attack button (hold) |
| Block (tap to parry) | RMB | L1 / LB | Shield button |
| Sidestep / landing roll | Q | B | Sidestep button |
| Grab | G | X | Grab button |
| Lock on | MMB | R3 | Lock-on button (soft lock) |
| Ember Flask | H | L2 + R1 | Flask button |
| Break Free (context) | Q | B | Sidestep button |
| Sprint | Left Shift | L3 | Push the thumbstick to the edge |
| Jump / wall-run | Space | A | Jump button |
| Slide | Left Ctrl | B while sprinting | Sidestep button while sprinting |
| Grapple | T | L2 + R2 | Grapple (context) |
| Interact (context only) | E | X | Interact button (appears only when relevant) |
| Class skills 1–4 | 1 2 3 4 | Hold L2 + X / Y / B / A | Inner arc |
| Constellation powers | Z X C V | D-pad up / right / down / left | Outer arc |
| Ultimate | F | Y | Above the arcs |

### Menus (always one step away)

| Menu | Keyboard | Gamepad | Touch |
|---|---|---|---|
| Inventory / Equipment | I | Select → wheel | Menu bar "Bag" |
| Stats | P | Select → wheel | "Stats" |
| Skill Tree | K | Select → wheel | "Skills" |
| Constellations | N | Select → wheel | "Sky" |
| Titles | Y | Select → wheel | "Titles" |
| Journal | J | Select → wheel | "Journal" |
| Star Shop | B | Select → wheel | "Shop" |
| Forge | U | Select → wheel | "Forge" |
| Settings | O | Select → wheel | "Settings" |
| Previous / next menu | Q / E | L1 / R1 | Tap a tab |
| Close | the menu's key, Backspace | B (or Select) | Close button |

The HUD menu bar (top right) is always visible and shows each keybind under its icon. On gamepad the bar shows the Select glyph, and the wheel (`Router.OpenWheel`) is fully navigable with the stick or D-pad. `GuiService.AutoSelectGuiEnabled` is set to false so that Select is free for the wheel.

---

## 3. Control hints

```lua
local ControlHints = require(path.to.ControlHints)

-- one entry, the short form
ControlHints:Set("Nearby", { action = "Talk to the Collector", keycode = Enum.KeyCode.E,
    gamepad = Enum.KeyCode.ButtonX, touch = "t_interact" }, { title = "Nearby", priority = 100, essential = true })

-- a list, filled from Input.Actions by id
ControlHints:Set("Combat", { { id = "LightAttack" }, { id = "Heavy" }, { id = "Block" } }, { title = "Combat", priority = 50 })
ControlHints:Set("BreakFree", { id = "BreakFree", highlight = true }, { title = "Pinned", priority = 95, essential = true })

ControlHints:Clear("Nearby")
ControlHints:SetPrompt(part, { verb = "Talk", target = "The Collector", id = "Interact" })   -- world prompt
ControlHints:ClearPrompt()
```

- **Context-sensitive.** Your systems push and pull contexts. In the demo, Movement hints show while your weapon is sheathed. Drawing it swaps them for Combat hints. Exposed adds a highlighted hint, and walking near an NPC adds Nearby plus a world prompt.
- **Platform-aware.** `Input` follows `UserInputService.PreferredInput` when the engine has it, and `LastInputTypeChanged` otherwise. Keyboard keys are drawn as keycaps. Gamepad buttons use `UserInputService:GetImageForKeyCode`, so the glyph always matches the pad in the player's hands. Touch hints show the icon of the on-screen button, and the touch buttons also carry captions.
- **Settings.** Settings > Interface has **Control hints** (default **ON**, as the user asked), **Hint glyphs** (Auto / Keyboard / Gamepad / Touch), **Hint detail** (Full / Minimal: Minimal keeps only `essential` contexts such as Interact, Break Free and Exposed) and **Show new journal lines on screen**.

### Design note: hints vs. "nothing is marked"

The GDD's first pillar says there are no tutorial pop-ups, no markers and no hint NPCs. The user asked for context-sensitive control hints, and that request takes precedence. The two are reconciled like this:

- Hints describe **controls only**: which button does what right now. They never point at a place, an objective or a secret.
- The toggle defaults to ON, as requested. A player who wants the pure GDD experience can switch it off, which removes the hint list, the touch captions and the glyph on world prompts.
- **"No quest markers" still holds for secrets.** Never call ControlHints or SetPrompt for secret triggers. GDD section 19 already requires secret interactions to use the generic interact key with no prompt, validated on the server, and the server never sends secret interactables to the client. The journal writes first-person lines and shows no progress, and unowned constellations never appear by name.
- The "new journal line" fade-in is quiet: no banner and no "quest started". It can be switched off on its own.

---

## 4. Hooking real data

All reads and actions go through `DataProvider`. The mock holds sample data that mirrors the mockups. Replace the bodies marked **HOOK** and keep the names and data shapes, and no UI code has to change.

**Reads.** `DataProvider.Get(key)` returns a table. Call `DataProvider.Notify(key)` (or fire `DataProvider.Changed`) whenever the server sends new data for that key; the HUD and the open menu refresh themselves.

| Key | Shape (see DataProvider.lua for full examples) | Source in the GDD |
|---|---|---|
| `Player` | Name, Title, Class, Evolution, Level, XP (toward next), XPNext, Zone, ZoneSub, ZoneRule (`Haven`/`PvPOn`/`Deadzone`/`Off`), Hostile (os.clock end), Bounty, Renown, InKindle, AtCampfire | 5, 14 |
| `Vitals` | Health, MaxHealth, Stamina, MaxStamina, Posture (0–1), Exposed, WeaponDrawn | 6, 14.3 |
| `Currency` | Carried, Banked | 11 |
| `Buffs` | { Id, Icon, Label, Detail, EndsAt, Color, Debuff } | — |
| `Target` | nil or { Name, Level, Tag, Health 0–1, Posture 0–1, Exposed } | 14.3 |
| `Stats` | Order, Info, Alloc, Points, Presets, ActivePreset, PresetSlots, ExtraSlotPrice, FreeResetUsed, ResetScrolls, Bonus | 6 |
| `Skills` | Class, Role, Passive, Points, Branches[3]{Name, Sub, Nodes[5]{Kind, Name, Max, Rank, Desc, Icon}}, Evolution, Starborn, Starpath[7], Assigned[1..4] | 7 |
| `Constellations` | TotalInGame, ServerStars, Count, Owned{Id, Name, Grade, Mastery, Epithet}, Bonded[3], Channeled, Realign*, Powers[id] (bonded only), Resonance | 2, 12 |
| `Hotbar` | Flask{Charges, Max} | 11 |
| `Inventory` | Capacity, SlotOrder, SlotInfo, Equipped[slot], Bag[], Sets, GearScore. Item: Uid, Id, Name, Rarity, Slot, Kind, Level, Enhance, Count, Attack, Effect, Substats{{name, value, locked}}, Sockets{"Ruby Perfect", ""}, Source, Set, Locked, New | 9 |
| `Shop` | Tabs, RestockAt, Rare[], Fallen, Consumables[], Services[], Packs[] (ProductId), BoughtToday | 11 |
| `Titles` | Slots, SlotLevels {1, 500, 5000}, SecretUnearned (a count only), List{Id, Name, Category, How, Buff, Earned, Progress, Goal} | 8 |
| `Journal` | Unread, Lines{Text, Where, When, New, Done}, Pages[n], MarginNotes, Contracts, Remembered | 13 |
| `Forge` | Services, Celestial{Ingredients, Result, Cost}, EnhanceChance(n), EnhanceCost(level, n) | 10 |
| `Settings` | ControlHints, HintGlyphs, HintDetail, JournalToasts, MenuBar, BigNumbers, DamageNumbers, HudScale (save to the profile) | — |

**Actions.** Each action returns `ok, message`; the menus show the message as a toast. Replace each one with a `RemoteFunction:InvokeServer` (or a RemoteEvent with a reply), and have the server validate everything, as GDD 19 requires.

```
AllocateStats(pending)   RecommendStats()   LoadPreset(i)   SavePreset(i, name)   ResetStats()
LearnNode(branch, node)  LearnStarpath(id, ranks)   AssignSkill(name, slot)
Buy(wareId)              BuyPack(packId) -> MarketplaceService:PromptProductPurchase; grant in ProcessReceipt (idempotent, GDD 19)
Equip(uid)  ToggleLock(uid)  Salvage(uid)
Realign(id)  SetBonded(slot, id)
EquipTitle(id, slot)     MarkJournalRead()
Forge(service, args)     -- "Celestial", "Enhance", "Craft", "Fuse", "Temper", "Reforge", "Socket", "Salvage"
SetSetting(key, value)
```

**Pushes from your combat and interaction code.**

```lua
HUD.StartCooldown("Z", 8)                 -- when the server confirms a cast (hotbar + touch arcs)
HUD.Hotbar:SetCharge(resonance)           -- ultimate charge 0..1
DataProvider.SetVitals({ Health = h, Posture = p, Exposed = false })
DataProvider.SetTarget({ Name = ..., Level = ..., Health = 0.4, Posture = 1, Exposed = true })  -- nil to clear
DataProvider.SetZone("Old Babel", "Rooftops · Night 03:10", "PvPOn")
DataProvider.PushLoot({ Text = "Glassedge", Sub = "Rare · Lv 1,280", Rarity = "Rare" })
HUD.ShowDamage(worldPosition, amount, isCrit)
ControlHints:Set(...) / :Clear(...)       -- from your interaction and combat states
HUD.Touch.Pressed:Connect(function(action, state, key) end)   -- route touch buttons into your combat input
```

**StatsConfig.** If `ReplicatedStorage/Config/StatsConfig` exists (GDD 19), the UI uses it for the soft cap, max health, level damage and the XP curve. Otherwise it uses a built-in copy.

**Secrets stay on the server.** The client receives only journal lines that have already been written, constellations the player owns (with their powers only while bonded), and titles they have earned, plus a count of secret titles. Nothing in the UI needs mission data.

---

## 5. Uploading the kit images (optional)

1. Browse `Kit/_KitPreview.png`. Upload what you want with **Asset Manager > Bulk Import** (or the Creator Dashboard).
2. Paste each id into `Theme.Images` under its kit path, for example `["Frames/panel.png"] = "rbxassetid://123"` or `["Icons/Stats/vitality.png"] = "rbxassetid://456"`, and set `Theme.UseImages = true`.
3. Slicing is automatic. `KitMap.lua` (generated from `Kit/kit_map.json`) carries each image's `ScaleType` and `SliceCenter`; `Util.kitImage` applies them. White icons and frames are marked `tintable`, and the UI colours them with `ImageColor3`.
4. **Item icons.** Put item art ids in `Theme.ItemImages[itemId]`; the inventory, shop and forge use them in place of the slot glyph.
5. **Constellation art.** Put star-map ids in `Theme.ConstellationImages[id]`. To keep the roster from being datamined, send those ids from the server only for constellations the player owns. The ??? map is not in the kit.
6. **Gamepad glyphs are not in the kit.** They come from Roblox at runtime (`GetImageForKeyCode`), so no controller logos ship with the game. The keyboard keycaps are in `Kit/Keys/`; any key can also be drawn natively with `Frames/keycap.png` plus a TextLabel.

Any id left empty keeps the native look for that piece.

---

## 6. Layout, scaling and navigation

- **Responsive.** Everything is laid out in pixels at a 1920x1080 reference inside a canvas scaled by `UIScale`, and edges are anchored so the layout fits any aspect ratio. Phones get ×1.25 for 44 px+ touch targets, consoles get ×1.1 for TV distance, and Settings > HUD scale multiplies on top. Narrow screens (4:3, 16:10) move the target frame under the top bar. The HUD uses `ScreenInsets.CoreUISafeInsets`, so notches and the Roblox top bar are respected.
- **Gamepad.** Every interactive control is a `GuiButton` with `Selectable` and a lantern focus ring (`SelectionImageObject`). Tabs and wheel items have explicit `NextSelection*` links. When a menu opens it selects its first control (`Menu.FirstSelection` or `GuiService:Select`). `L1`/`R1` switch menus and `B` closes.
- **Touch.** `TouchControls` places the attack button with two arcs: class skills on the inner arc, constellation powers on the outer arc, and the ultimate above. Block, sidestep, jump, grab, lock-on and the flask sit around them. Roblox's dynamic thumbstick handles movement, and the default touch jump button is hidden because ours replaces it.
- **Numbers.** `NumberFormat.short` gives 12.5K, 3.4M, 1.2B, 4.5T, then Qa, Qi, Sx and so on, with scientific notation after Vg. It rounds down, so a balance never shows more than the player has. Settings > Big numbers switches to full numbers with commas.

## 7. Fonts

These fonts all ship with Roblox and are loaded with `Font.fromName`:

| Role | Font | Used for |
|---|---|---|
| Display | Oswald Medium (caps, tracked with thin spaces) | Titles, names, all numbers |
| UI | Montserrat Medium / SemiBold / Bold | Body text, labels |
| Lore | Merriweather Light Italic | Journal lines, Pages, title flavour |
| Fallback glyphs | Builder Sans | Native icon glyphs when no kit image is uploaded |

The mockups use the same families from Google Fonts.

## 8. Mockups

| File | Shows |
|---|---|
| `HUD_PC_Combat.png` | Starfall Rift in the Graveyard of Trucks, God Tier channeled, target Exposed, keyboard hints |
| `HUD_PC_Exploration.png` | Kindle at night, `[E] Talk` world prompt + Nearby hint, journal line, menu bar tooltip |
| `HUD_Gamepad.png` | Gamepad glyph layout (L2 skill layer, D-pad powers), Fable channeled (ultimate locked) |
| `HUD_Gamepad_MenuWheel.png` | Select menu wheel |
| `HUD_Mobile_Landscape.png` | 2400x1080, two arcs around the attack button, touch captions and hints |
| `Menu_*.png` | Stats, Skill Tree, Star Shop, Inventory/Equipment, Constellations, Titles, Journal, Forge, Settings (Interface tab with the hints toggle) |
| `StyleGuide.png` | Colours, light, rarity frames, grade glyphs, type, iconography, spacing, components |

The backdrops are Blender renders of the existing models (Kindle with the Lantern; the Graveyard of Trucks with a Starfall Rift and two Hollowed). The gamepad glyphs in the mockups are neutral placeholders, because the real glyphs come from Roblox at runtime.

## 9. Regenerating

Everything is scripted under `_Source/ui/`:

- `blender/scene_kindle.py`, `blender/scene_graveyard.py`, `blender/scene_portrait.py` and `blender/render_all.sh` render the backdrops. Use `xvfb-run -a blender -b --factory-startup --python ...`.
- `mockups/render.js` renders the HTML mockups. Run `node render.js [nameFilter]`; the HTML sources go to `mockups/html/`.
- `kit/kit_build.js` builds the PNG kit, `kit_map.json` and `UI/Luau/KitMap.lua`. `tools/kit_sheet.py` builds the preview sheet.
- `tools/key_item_icons.py` cuts item and star-map icons out of `_Previews/`.
- `tools/build_rbxmx.py` packs `UI/Luau` into `UI/AFTERSKY_UI.rbxmx`.
- `tools/luatest/` holds the smoke test. Run `node run.js`. It runs the real bootstrap against a mock Roblox API (fengari), opens every menu in keyboard, gamepad and touch modes, presses every button and key, and reports runtime errors and bad property types. The last run pressed 1,255 buttons and logged 0 errors.

## 10. Known limitations

- The UI has not been run inside Roblox Studio; it was written and tested headless. The smoke test catches Lua errors, wrong module paths and wrong property types, but not layout or pixel issues. Expect a short polish pass in Studio, mostly offsets and text sizes.
- Without uploaded kit images, icons fall back to Unicode glyphs or two-letter labels. A few of those glyphs may render as emoji on some devices. Upload `Kit/Icons` for the intended look.
- Text tracking (letter-spacing) uses thin spaces. If a font lacks that glyph, set `Theme.Tracking = false`.
- Forge services other than Celestial and Enhance (Craft, Fuse, Temper, Reforge, Socket, Salvage) are laid out and call `DataProvider.Forge(service, args)`, but their item pickers are minimal until they are hooked to your server's recipes. Appearance (cosmetic) slots are a stub.
- The demo's combat (damage, posture, loot) is a client-side mock for showing the HUD. Real combat must stay server-authoritative (GDD 14.9, 19).
- Roblox's default camera zooms with I and O. Our CAS bindings sink those keys while the game runs, so if your camera script reads them through UserInputService instead, rebind Inventory or Settings in `Input.Actions` and in `Router`'s `MENU_KEYS`.
