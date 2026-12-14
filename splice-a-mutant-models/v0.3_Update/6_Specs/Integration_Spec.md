# Integration spec: putting the art into the v0.2 game

How every model in this folder goes into the v0.2 code. The rules of the game don't change; the art
replaces the block-built placeholders. Each section names the file to touch, what to change, and a
code sketch. All code is plain Lua 5.1 with the compound operators the codebase already uses
(`+=`): no type annotations, no `if` expressions, no string interpolation.

Ready-made scripts in `roblox/`:

| File | What it does | Tested |
|---|---|---|
| `roblox/ImportFixup.lua` | Command Bar script: sets Neon / Glass / SmoothPlastic on freshly imported models | (unchanged) |
| `roblox/v02/MutantFactory_KitBuild.lua` | Plugs the mutant kits into `MutantFactory.build`; built-in shapes stay as the fallback | Parsed, linted and run against a mock of the Roblox API: 31 checks pass (keep/drop parts, feet at y = 0, scale, HoverHeight, Radius, weld, palette swap, particles, fallbacks) |
| `roblox/v02/WorldProps.lua` | Every prop position from `World_Layout.md`, a `place()` helper, board labels, `placeAll()` | Parsed and linted |
| `roblox/MutantWander.lua` | Mutants roam the lab's Mutant Zone (hop, turn, rest) | Parsed and linted |
| `roblox/MutantKits.lua` | The general kit builder (for tools and other projects; the game uses the Factory drop-in) | Parsed and linted |

Nothing here has run in Roblox Studio yet. The first import is also the first real test: follow the checklist at
the end.

---

## 1. Import pipeline

1. **File → Import 3D**, pick the `.fbx`. For many files use the Asset Manager's **Bulk Import**.
   * Keep each file as a **Model** (do not merge into one part).
   * Size check: `Lab_Splicer` must come in about **12.2 studs wide and 8.9 tall**. If not, set
     *File Dimensions → Studs* before importing. Every model uses the same scale, so check once.
   * Keep the importer's *World Forward / World Up* settings the same for every file.
2. Select the imported models and run **`roblox/ImportFixup.lua`** in the Command Bar. It reads the part names
   (`__Neon_<Colour>`, `__Glass_<Colour>_<NN>`) and sets material, colour and transparency.
3. Upload `textures/Palette_*.png` (Normal, Gold, Diamond, Shadow, Cosmic, Rainbow1–6) as Decals/Images and paste
   their ids into `Kits.PALETTE_IDS` in the Factory drop-in. Normal can stay empty: the FBX already carries it.
4. **Facing check** (once, 10 seconds). Import `World_IslandSign`, select its part `World_IslandSign_Sign`
   and look at which side has the flat cream board with the flower trim:
   * board on the **+Z** side (the side the blue Z arrow of the Move tool points to): this is the expected result.
     Change nothing.
   * board on the **−Z** side: set `WorldProps.FRONT_IS_PLUS_Z = false` and `Kits.FRONT_IS_PLUS_Z = false`,
     and `MutantWander.FacingOffset = 180`. Every model shares one convention, so these three switches fix all
     of them.
5. **Do not rotate or move** imported models in storage. `WorldProps.place()` and the Factory drop-in measure
   them as imported.

### Where things go

```
ReplicatedStorage
├─ MutantShared                 (existing code: Config, DNA, MutantFactory, ...)
│  └─ WorldProps                ModuleScript  ← roblox/v02/WorldProps.lua
└─ MutantAssets
   └─ Kits                      Kit_<Body> for all 32 bodies: Kit_Blob, Kit_Beetle, ... Kit_Glitch (v0.3)
ServerStorage
└─ MutantAssets
   ├─ Props                     Plot_Lab, Lab_Splicer, Lab_SpinWheel, Shop_Stall, Shop_DealerStall,
   │                            World_*, Plaza_*, Sim_*, Wilds_*
   ├─ Breakables                Breakable_Crystal ... Breakable_VaultChest
   └─ Decor                     Decor_*
```

Kits sit in ReplicatedStorage because the **client** builds them too: pets (`PetRenderer`, scale 0.62) and the
3D cards in the UI. Everything else is cloned by the server, so it lives in ServerStorage and costs the
client no memory until it is placed.

Items (`Item_Essence_*`, `Item_EssencePack`, `Item_Coin`, `Item_CoinBag`, `Item_SpinTicket*`, `Item_StatReset`, `Item_XPBoost`) and `Icon_*` are for **2D icons**:
use the renders in `previews/icons/` (512 px, transparent). Import the FBX only if you want a 3D drop or a
viewport. `UI_Spec.md` section 22 lists which render goes where.

---

## 2. Mutants (`MutantFactory`)

Install `roblox/v02/MutantFactory_KitBuild.lua` as its header says:

1. In `MutantFactory`, rename `function Factory.build(mutant, opts)` to `function Factory.buildShapes(mutant, opts)`.
2. Paste the whole file just above the last line, `return Factory`.

Nothing else changes for its callers. The kit build keeps the contract:

| Contract | Kit build |
|---|---|
| `model.PrimaryPart` named `Core` | the kit's `Body` part, renamed `Core` |
| feet at y = 0, facing +Z | moved so the body's lowest point is at y = 0 and centred on x/z |
| `HoverHeight` attribute | `Core.Position.Y` after scaling (body centre height) |
| `Radius` attribute | `max(Core.Size.X, Core.Size.Z) / 2 + 1` |
| `opts.scale`, Giant × 1.45, Tiny × 0.7 | same, through the module's own `scaleModel` |
| `opts.weld` | the module's own `weld` (root anchored, the rest welded) |
| `opts.effects = false` | no particles (UI viewports) |
| aura > 1 | the `Aura_<Name>` ring + palette swap + Highlight (fill 0.85) + the same sparkle particles |
| `mutant.element` | the `Element_<E>` badge + the same element particles (the old neon ball is not needed) |

New options:

* `opts.feral = true` shows the grumpy brows. **Combat** should pass it for wild enemies and bosses:

  ```lua
  local model = Factory.build(dna, { scale = def.scale, weld = true, feral = true })
  ```

* `opts.shapes = true` forces the old built-in shapes (handy to compare).
* `Factory.startRainbow()`: call once from a LocalScript to cycle the six Rainbow palettes on Rainbow mutants.

Scales already used by the code, kept as they are:

| Where | Call | Height of a Blob |
|---|---|---|
| Pets following the player | `{ scale = 0.62, weld = true }` | about 2 studs |
| Lab Mutant Zone | `{ scale = 0.75, weld = true }` (see section 3) | about 2.3 studs |
| Wild enemies | `{ scale = def.scale, weld = true, feral = true }` | scale × 3.1 studs |
| UI cards | `{ effects = false }` | — (viewport camera frames it) |

If the kits read too big or small next to a player, change `Kits.SCALE` (one number for all of them).

What each part looks like and which DNA shows which part: `Mutant_Visual_Spec.md`.

---

## 3. Player labs (`World.buildLab`, `World.refreshPlot`)

The Splice Lab island becomes a small 212 × 168 rectangle with one street, and the eight 22 × 22 floors with
16 pedestals become six `Plot_Lab` buildings, three on each side of the street. Positions and facing:
`WorldProps.LABS` (layout and reasons: `World_Layout.md`).

### Island shape (Config and World)

```lua
-- Config.lua
Config.Islands.Lab.size = Vector3.new(212, 0, 168)   -- rectangle, long side east-west (keep center)
Config.LAB_PLOTS = 6
```

In Studio set **Game Settings → Places → Server size = 6**: every player gets a lab, so a server must never hold
more players than labs (`World.assignPlot` returns nil when all six are taken).

```lua
-- World.lua: buildTerrain, inside the island loop (other islands stay round)
if isl.size then
	t:FillBlock(CFrame.new(c.X, TOP - 8, c.Z), Vector3.new(isl.size.X, 16, isl.size.Z), Enum.Material.Sand)
	t:FillBlock(CFrame.new(c.X, TOP - 4, c.Z), Vector3.new(isl.size.X - 16, 8, isl.size.Z - 16), Enum.Material.Grass)
else
	t:FillCylinder(CFrame.new(c.X, TOP - 8, c.Z), 16, isl.radius, Enum.Material.Sand)
	t:FillCylinder(CFrame.new(c.X, TOP - 4, c.Z), 8, isl.radius - 10, Enum.Material.Grass)
end

-- World.islandOf: a rectangle test for the Lab
local dx, dz = position.X - isl.center.X, position.Z - isl.center.Z
local inside
if isl.size then
	inside = math.abs(dx) <= isl.size.X * 0.5 + 12 and math.abs(dz) <= isl.size.Z * 0.5 + 12
else
	inside = dx * dx + dz * dz <= (isl.radius + 12) * (isl.radius + 12)
end
if inside then
	return key
end

-- World.arrival("Lab"): on the spawn pad in the middle of the street
return Vector3.new(c.X, TOP + 4, c.Z)
```

`World.buildLab` also lays the street and the two court floors: `WorldProps.buildFloors(folder)`. Remove the
old `LabFloor` / `LabRing` discs and the plaza `Splicer`, `Shop` and `Spin` machines (the models replace them).

### Build (once, at server start)

```lua
local Assets = game:GetService("ServerStorage"):WaitForChild("MutantAssets")
local WorldProps = require(Shared.WorldProps)
local MutantWander = require(Shared.MutantWander)   -- roblox/MutantWander.lua, ModuleScript in MutantShared

for i = 1, Config.LAB_PLOTS do
	local L = WorldProps.LABS[i]
	local model = Assets.Props.Plot_Lab:Clone()
	model.Name = "Lab" .. i
	WorldProps.place(model, L.x, L.z, L.faceX, L.faceZ)
	model.Parent = plotsFolder

	local title = WorldProps.label(model:FindFirstChild("Plot_Lab_Sign", true), "Free Lab")
	local zoneCount = billboard(model:FindFirstChild("Plot_Lab_ZoneSign", true), "", Color3.fromRGB(255, 255, 255), 120, 3, 60)
	local splicers = {}
	for k = 1, 2 do
		local pad = model:FindFirstChild("Plot_Lab_SplicerPad" .. k, true)
		local other = model:FindFirstChild("Plot_Lab_SplicerPad" .. (3 - k), true)
		local splicer = Assets.Props.Lab_Splicer:Clone()
		-- stand on the pad top, facing the walkway (= towards the other pad)
		WorldProps.place(splicer, pad.Position.X, pad.Position.Z, other.Position.X, other.Position.Z,
			pad.Position.Y + pad.Size.Y * 0.5)
		splicer.Parent = model
		splicers[k] = splicer
	end
	local zoneFolder = Instance.new("Folder")
	zoneFolder.Name = "Zone"
	zoneFolder.Parent = model
	plots[i] = { model = model, title = title, zoneCount = zoneCount, splicers = splicers,
		zone = zoneFolder, roaming = {}, owner = nil }
end
```

* **Splicer prompts:** put the existing `prompt(...)` on each Splicer's `Lab_Splicer_Button`. In the callback,
  only the owner may open it: `if plots[i].owner == player then ctx.open(player, "Splicer") end`.
  Pad 1 is splice slot 1. Pad 2 is slots 2 and 3.
* **Pad 2 without the pass:** when the owner joins and `ctx.Data.hasPass(player, "ExtraSplicer")` is false, make
  every part of `splicers[2]` `Transparency = 0.6` and give its button a prompt "Unlock Triple Splicer" that calls
  the existing pass purchase. After the purchase (or when the owner leaves), set it back to 0.
* **Gate doors** (`Plot_Lab_GateLeft` / `_GateRight`): `CanCollide = false`. Optional client tween: swing them
  70 degrees open when the local player is within 8 studs, closed again after 1 second.
* `World.assignPlot` / `releasePlot`: set `plot.title.Text` exactly as today ("<Name>'s Lab" / "Free Lab").
  `releasePlot` also stops and destroys the roaming mutants (below).
* `World.plotPosition` returns `plots[i].model:FindFirstChild("Plot_Lab_MutantSpawn", true).Position` (it used
  `Floor`, which no longer exists).

### Zone mutants instead of pedestals

`World.refreshPlot(player, data, unlocked)` keeps its inputs. Instead of filling pedestals it keeps one roaming
model per filled zone slot (tank slot in code) and rebuilds a mutant when its look changes. That also fixes the
UI spec's check note 20 (a Serum didn't update the lab model).

```lua
local function looks(m)
	-- everything that changes the model or its nameplate
	return DNA.displayName(m) .. "|" .. tostring(m.aura) .. "|" .. tostring(m.element) .. "|"
		.. table.concat(m.traits or {}, ",") .. "|" .. DNA.short(DNA.income(m))
end

function World.refreshPlot(player, data, unlocked)
	local i = plotOf[player.UserId]
	if not i then
		return
	end
	local plot = plots[i]
	local wanted, count = {}, 0
	for k = 1, unlocked do
		local id = data.tanks[k]
		local m = id ~= "" and data.mutants[id] or nil
		if m then
			wanted[m.id] = m
			count += 1
		end
	end
	for id, entry in pairs(plot.roaming) do
		local m = wanted[id]
		if not m or entry.looks ~= looks(m) then
			MutantWander.Stop(entry.model)
			entry.model:Destroy()
			plot.roaming[id] = nil
		end
	end
	for id, m in pairs(wanted) do
		if not plot.roaming[id] then
			local model = Factory.build(m, { scale = 0.75, weld = true })
			Factory.nameplate(model, DNA.displayName(m),
				"+" .. DNA.short(DNA.income(m)) .. "/s", DNA.rarity(m).color, 50)
			model.Parent = plot.zone
			MutantWander.Spawn(model, plot.model)
			MutantWander.Start(model, plot.model)
			plot.roaming[id] = { model = model, looks = looks(m) }
		end
	end
	plot.zoneCount.Text = count .. " / " .. unlocked
end
```

* Welded models move as one assembly, so `MutantWander` on the server replicates one CFrame per mutant.
  Phase 2 (only if the server is busy): build and animate the zone mutants on each client instead, from the same
  `data.tanks` the client already receives.
* A mutant that the player equips or puts in the Splicer leaves `data.tanks`, so the next refresh removes it.

---

## 4. Street, shop and island props (`World.buildLab`, `buildSim`, `buildWilds`)

Call once, after the islands are built:

```lua
local placed = WorldProps.placeAll(Assets.Props, mapFolder)
```

It clones, places, anchors and labels everything in `WorldProps.PLACEMENTS` (labs excluded) and returns the
models by id. Then hook them up. The old placeholder machines, pads and boards are removed.

| Id(s) | Hook |
|---|---|
| `Lab_SpecimenShop` | prompt on `Shop_Stall_Screen`: `ctx.open(player, "Shop")` (Specimens tab). The 6 counter spots are in the model description. |
| `Lab_MutantDealer` | prompt on `Shop_DealerStall_Sign`: open the Shop panel on the Dealer tab. Each hour, put the four stock mutants on `_Slot1..4` (Factory scale 0.6, `effects = false`), price on `_Tag1..4`, the countdown on `_Timer`. |
| `Lab_MutantWheel` | prompt on `Lab_SpinWheel_Button`: `ctx.open(player, "Spin")`. Client: spin `Lab_SpinWheel_Wheel` around its axle when that player spins (the Star ring is welded to it). |
| `Lab_QuestBoard`, `Sim_QuestBoard`, `Wilds_QuestBoard` | the `questBoard` prompt the code makes today, now on `World_QuestBoard_Board`. |
| `Lab_CodesTerminal` | prompt on `Plaza_CodesTerminal_Screen`: open the Codes panel. |
| `Lab_Leaderboard` | optional: top coins / level on `Plaza_Leaderboard_Screen` (SurfaceGui, refresh every 60 s). |
| `*_TravelPad*` | the `travelPad` touch logic the code makes today, now on `World_TravelPad_Pad` (its top is 0.8 above the ground). The Wilds pads keep their level check. |
| `Lab_Spawn` | make `Plaza_SpawnPad` the SpawnLocation's position: keep the existing invisible `SpawnLocation` and move it on top of the pad, turned to face north (-Z). |
| `Lab_RobuxStore` | prompt on `Shop_StoreStall_Counter`: `ctx.open(player, "Store")`. Labels on `Shop_StoreStall_Tag1..3`: "Passes", "Boosts", "Spins"; the featured deal on `_Screen`. |
| `Lab_MutantMarketArch`, `Lab_LuckyPlazaArch` | nothing to hook: `placeAll` already writes the name on both sides of the board. |
| `Sim_*GateArch`, `Sim_*UnlockKiosk` | section 5 |
| `Wilds_*Arena` | section 6 |

Decor: place the counts from `World_Layout.md` with `WorldProps.place(decor, x, z, x + dx, z + dz)` and a random
`dx, dz` for a random turn. Set `CanCollide = false` on Wilds decor except tree trunks.

---

## 5. Mutant Simulator gates and kiosks

* Keep the code's invisible collision wall per zone and set its `Transparency = 1` (players see the arch instead).
* Add `Sim_ZoneFence` segments (16 studs each) from each arch out to the island edge on both sides, turned like
  the arch.
* **Per player:** the client already knows which zones the player unlocked. When a zone is unlocked, the client
  sets `Transparency = 1` and `CanCollide = false` on that arch's `Sim_ZoneGate_Barrier` and `Sim_ZoneGate_Lock`
  (local only, other players still see their own state).
* Kiosk: `WorldProps.label(kiosk:FindFirstChild("Sim_UnlockKiosk_Screen", true), "Goo Marsh\n2,500 coins")`,
  and a prompt on `Sim_UnlockKiosk_Button` that fires the existing `UnlockZone` request. After the unlock the
  client changes the text to "Unlocked!".

---

## 6. Breakables (`Breakables.build`)

Swap the block visuals for the meshes and keep everything else. The model's `PrimaryPart` must stay a part
that is the visible body, because the code uses `model.PrimaryPart` as the entity's `root`.

```lua
local Art = game:GetService("ServerStorage"):WaitForChild("MutantAssets"):WaitForChild("Breakables")
local WorldProps = require(Shared.WorldProps)

local function buildMesh(key, at)
	local art = Art:FindFirstChild("Breakable_" .. key)
	if not art then
		return nil
	end
	local model = art:Clone()
	local main = model:FindFirstChild("Breakable_" .. key .. "_Main", true)
	if not main then
		model:Destroy()
		return nil
	end
	model.Name = key
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			d.Anchored = true
			d.CanCollide = false
			d.CanTouch = false
		end
	end
	model.PrimaryPart = main
	local a = rng:NextNumber(0, math.pi * 2)
	WorldProps.place(model, at.X, at.Z, at.X + math.sin(a), at.Z + math.cos(a), at.Y)   -- random turn
	return model
end
```

At the top of `build(key, def, at)`: `local mesh = buildMesh(key, at) if mesh then return mesh end`.
The models are made at `Config.Breakables[key].size`, so no scaling is needed. `Breakable_VaultChest` also has a
`_Lid` part: tween it open (hinge at the back) in the break effect before the model is destroyed.

---

## 7. Feral Wilds: arenas and signs

* `placeAll` already puts the island sign, the three area signs (with their level text) and the two arenas at
  the boss spawn points (`World.areaAnchor`).
* Boss timer: every second, write on the arena's `_Timer` board (dark screen, use white text):
  `"Big Goo in 4:12"` while the boss is away, `"BIG GOO IS HERE!"` while it lives. The times are
  `Config.Bosses[...].every` and `.lifetime`; the server already tracks when each boss spawns.
* Bosses are `Factory.build` mutants with `aura = 3` (Diamond) and `feral = true`. Their spawn point is the arena
  centre (`_Spawn` part).

---

## 8. Boards and screens (SurfaceGuis)

* Every board, screen, tag and timer is its **own flat part** named `<Model>_Sign`, `_Screen`, `_Board`, `_Timer`,
  `_Tag<N>` or `_Nameplate`. Put the SurfaceGui on the part's **front side**: `WorldProps.frontFace()`
  (`NormalId.Back` with the default import, see the facing check).
* `WorldProps.label(part, text, color)` makes a scaled TextLabel in **Fredoka One** with the logo ink colour
  `#302858`. Cream and white boards: keep the ink. Dark screens and timers: pass white `Color3.fromRGB(255, 255, 255)`
  or mint `Color3.fromRGB(120, 230, 190)`.
* SurfaceGui `LightInfluence = 0`, `MaxDistance` 150 to 200, `PixelsPerStud` 50. No more than about 20 words on
  any board: young players don't read long text.

---

## 9. Test checklist (first import)

1. Import `Lab_Splicer`: 12.2 × 8.9 studs. Run ImportFixup: glass is see-through, neon glows.
2. Facing check (section 1, step 4).
3. Kits: put `Kit_Blob` in `ReplicatedStorage.MutantAssets.Kits`, start Play. The Blob pet must be the mesh, a Slug
   (no kit yet) the old shapes. The output shows no `[MutantFactory] kit` warning.
4. Pet height: the pet's feet touch the ground while following; the nameplate in the lab doesn't cut into the
   head. If either is off, the kit's `Body` part is not the lowest point: report which body.
5. Run `Factory.build({ body = "Crab", traits = { "Horns", "Wings" }, aura = 3, element = "Fire" }, {})` from the
   Command Bar and look at it: Diamond ring, fire badge on the right of the head, ice-blue body.
6. Lab: walk into a lab, put three mutants in zone slots. They walk the lawn, never cross the divider, and
   leave when taken out.
7. Sim: unlock Goo Marsh. The arch barrier disappears for you only.
8. Wilds: wait for Big Goo. Its timer flips to "BIG GOO IS HERE!" and the boss stands in the arena with brows.
9. Phone: the Lab island with 6 labs and roaming mutants keeps 30+ FPS on a mid phone with StreamingEnabled on.
10. Walk from the spawn to the Specimen Shop and to the Mutant Wheel: about 5 seconds each. A 7th player is
    sent to another server (server size 6).
