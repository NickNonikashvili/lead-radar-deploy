# Grow a Mutant v0.3: handoff for the code session

**Read this first.** You maintain the game's code: the v0.2.0 installer project (`src/`, `tools/lualint.py`,
`tools/sim_economy.py`, `build_installer.py`, `build_rbxlx.py`). This update comes from the art and design
session. It tells you exactly what to change in the code, in which order, and how to test it. Treat this
file, the files next to it and the v0.2.0 handoff together as the project's ground truth. Where this
file and the v0.2.0 handoff disagree, this file wins for the parts it covers.

The owner chose the content of this update. Your job is to put it into the code without breaking the
design rules, rebuild the installer, and test it in Studio with the owner.

---

## 1. What v0.3 is

| Area | v0.2 | v0.3 |
|---|---|---|
| Name | Splice a Mutant | **Grow a Mutant** (the DataStore name does **not** change) |
| Mutant look | cute, round, block-built placeholders | "cool creature" meshes: 32 imported kits |
| Bodies | 6 | **32**, at least one in every tier |
| Rarity tiers | 6 (Common to Mythic) | **12**: + Secret, Divine, Celestial, Cosmic, Eternal, Glitched (shown as `?@$73.gndkx!`, scrambling) |
| Splicing | stronger body wins | the same, then a small chance of **body mutation** into a body of the next tier |
| Spin | 6 tiers | **8 tiers** (+ Secret 0.09%, + Divine 0.01%), new bodies, re-tuned templates |
| Specimen shop | 6 bodies | **13 bodies** |
| Splice reveal | a banner | the **Toss into the Splicer** animation in the world (`5_Splice_Video/Splice_Toss.mp4`) |
| Rare-mutant news | this server, Legendary+ | this server Legendary–Secret, **every server** Divine+ (MessagingService) |
| Glitch born | – | every player on the server sees a 1.5 s **Glitch screen** |

About the version name: the v0.2.0 handoff's roadmap called PvP battles, daily quests and achievements
"v0.3". The owner made this content update v0.3 instead, so move those roadmap items up one version
(PvP to v0.4, and so on) when you next update the roadmap.

## 2. Rules that still hold, and how v0.3 keeps them

The seven design rules of the v0.2.0 handoff do not change. v0.3 was built and tested against them:

1. **A splice never makes things worse.** Body mutation only ever climbs one tier, and the child keeps
   every trait, its aura and its element. Tested: 20,000 random splices, never a weaker body or a lower aura.
2. **Rarity is derived from power, everywhere.** `DNA.rarityIndex` already loops over `Config.Rarities`,
   so 12 tiers need no code change there. A plain body's rarity is always its own tier (tested).
3. **Finite goals that renew.** Unchanged.
4. **The strongest mutants are not sold for Robux.** The wheel never gives Celestial or higher. The Dealer
   still stops at Mythic. Catalysts (sold for Robux) do **not** raise the body-mutation chance.
5. **Paid random items show odds before purchase.** The odds panel loops over `Config.Spin.Tiers`, so it
   shows all 8 tiers with luck applied, with no code change.
6. **No PvP wagering.** Unchanged.
7. **Server decides everything.** The body mutation is rolled in `StartSplice` with the rest of the child
   and stored in `data.splices`. The client only learns it on OPEN.

New rules for this update:

- **Never rename the DataStore.** `Config.DATASTORE` stays `"SpliceAMutant_v2"`, or every player loses
  their save. Old saves need no migration: the six v0.2 bodies keep their names and powers (tested), and a
  splice saved before the update just has no `info.bodyMutated`, so it plays the normal reveal.
- **Spin row i must be rarity i.** `Combat` and `Shop` look up a spin template by its rarity index
  (`Config.Spin.Tiers[DNA.tierIndexByName("Legendary")]`). Keep the 8 rows in rarity order.
- **The player never sees the word "Glitched".** Use `Config.Rarities[12].shown` wherever a tier name is
  displayed. Save data, analytics and code use the key `Glitched`.
- **Code style is unchanged:** plain Lua 5.1 + compound operators, no type annotations, no `if`
  expressions, no string interpolation. Every `.lua` file in `1_Code/` follows it. `SpliceToss.lua`,
  `UIAnim.lua` and `GlitchName.lua` had Luau type annotations, and they were converted for this handoff.
  Their behaviour tests passed before and after. Run `tools/lualint.py` on them anyway.

## 3. The files in this folder

| Path | What it is | Who uses it |
|---|---|---|
| `CLAUDE_HANDOFF.md` | this file | you |
| `README.md` | the same update, explained for the owner | the owner |
| `1_Code/Config_v03.lua` | numbered blocks that replace blocks of `Config` | you, step A1 |
| `1_Code/DNA_v03.lua` | 4 new DNA functions + the new end of `DNA.splice` | you, step A2 |
| `1_Code/MutantServer_v03.lua` | 7 small server edits (MutantServer, Spin, Shop, Combat, World) | you, phase B |
| `1_Code/SpliceFx.lua` | **new** client module: splice animation glue, tier names, Glitch screen | you, phase C |
| `1_Code/Client_v03.lua` | 7 small client edits (MutantClient, Effects, UI) | you, phase C |
| `1_Code/SpliceToss.lua` | the splice animation (client), new ModuleScript | you, phase C |
| `1_Code/GlitchName.lua` | the scrambling Glitched name (client), new ModuleScript | you, phase C |
| `1_Code/UIAnim.lua` | UI motion module from the UI redesign (optional in v0.3) | you, phase F |
| `1_Code/MutantFactory_KitBuild.lua` | plugs the 32 mesh kits into `MutantFactory.build` | you, phase D |
| `1_Code/ImportFixup.lua` | Command Bar script for freshly imported models | the owner, in Studio |
| `1_Code/tests/` | the checks that were run on this code (see section 8) | you |
| `2_Models/MutantKits/` | `Kit_<Body>.fbx` × 32: each kit holds its body and every trait, aura and element part | the owner imports |
| `2_Models/Lab_Splicer.fbx` | the Splicer model the animation uses (same as the v0.2 art) | the owner imports |
| `2_Models/textures/` | `Palette_*.png`: aura palettes for the kits | the owner uploads |
| `2_Models/previews/` | showcase pictures of the new mutants | reference |
| `3_Icons/` | 512 px icons; the 32 `Body_*.png` are new | the UI |
| `4_Branding/` | Grow a Mutant logo (dark and bright backgrounds), game icon, thumbnail, tier sheet, roster | the owner (game page), the UI |
| `5_Splice_Video/` | `Splice_Toss.mp4` + storyboard: how the splice animation must look | reference |
| `6_Specs/` | the design specs this code implements (tiers, bodies, splice animation, visuals, UI) | reference |
| `7_UI_Boards/` | the UI design boards with the 12 tiers | reference |

The specs that matter most: `6_Specs/Rarity_Tiers_and_Bodies.md` (tiers, colours, bodies, body
mutation, spin) and `6_Specs/Splice_Animation.md` (the animation, beat by beat).

## 4. Order of work

Do the phases in order. A and B change the game rules and can be tested without any new art. C needs
the Splicer model. D needs the imported kits. Lint every changed file after every step.

### Phase A: data (Config, DNA)

**A1. Config.** Open `1_Code/Config_v03.lua`. Each numbered block replaces the block of the same name in
`ReplicatedStorage/MutantShared/Config`:

1. `VERSION` and `GAME_NAME` (keep `DATASTORE`)
2. `Config.Bodies` + `Config.BodyOrder` (32 bodies, each with a new `tier` field)
3. `Config.Rarities` (12 tiers with `color`, `edge`, `card`, `fx`, `shown`)
4. new: `ANNOUNCE_TIER`, `GLOBAL_TIER`, `GLOBAL_TOPIC`, `GLOBAL_EVERY`
5. new: body mutation numbers in `Config.Splice`
6. `Config.Specimens` (13 bodies)
7. `Config.Spin.Tiers` (8 rows; every other Spin field stays)
8. `Config.Dealer` stays as it is

`color` in `Config.Rarities` is the readable accent that the existing UI uses for text and outlines,
so the UI keeps working as it is. Secret's black card colour is in `card`, not in `color`.

**A2. DNA.** Open `1_Code/DNA_v03.lua`. Two edits:

1. Add `DNA.bodyTier`, `DNA.bodiesOfTier`, `DNA.bodyMutationChance` and `DNA.rollBodyMutation` after
   `DNA.rarity`.
2. Replace the last two lines of `DNA.splice` with the new ending. It works out the timer before the
   mutation, so a long timer never gives the surprise away. Then it rolls the mutation and sets
   `info.bodyMutated` (and `info.glitch` for the 1-in-250,000 glitch).

Nothing else in DNA changes.

**A3. Check.**

1. Run `tools/lualint.py` on Config and DNA.
2. Run `python 1_Code/tests/spin_check.py`. Every tier must show `exact 100.0%`.
3. If you have the Luau CLI, run `python 1_Code/tests/check_config_dna.py <your Config.lua> <your DNA.lua>`.
   It applies A1 and A2 to your files and runs 40 checks.
4. Run `tools/sim_economy.py` and compare it with the v0.2 milestone table. The early game gets two cheap
   specimens (Beetle 100, Rat 150), which can make the first levels a little faster. Lv 5 should still
   land in 8–15 min.

### Phase B: server

Open `1_Code/MutantServer_v03.lua`. It has 7 edits:

1. `MessagingService`
2. `ctx.effectAll`, the cross-server queue and `ctx.hatchNews`
3. The `GlobalHatch` subscription
4. `StartSplice`: passes the player's luck to `DNA.splice` and returns `slot`
5. `ClaimSplice`:
   - news through `ctx.hatchNews`
   - the Glitch screen when a Glitch is born
   - `tierIndex` and `slot` in the result
6. `Spin`, `Shop` and `Combat` use `ctx.hatchNews` for their news too
7. `World`: two attributes (`OwnerId` on each plot model, `SplicerPad` on each plot Splicer) so the
   client can find its own Splicer

Do not send `bodyMutated` in the `StartSplice` result. The surprise is for OPEN.

### Phase C: client

1. Put `1_Code/SpliceToss.lua` and `1_Code/GlitchName.lua` in **ReplicatedStorage** as ModuleScripts
   named `SpliceToss` and `GlitchName`.
2. Put `1_Code/SpliceFx.lua` in **StarterPlayerScripts/MutantClient** as a ModuleScript named `SpliceFx`.
3. Make the 7 edits in `1_Code/Client_v03.lua`:
   - load and init SpliceFx and keep Splicers brewing (`MutantClient`)
   - the `GlitchScreen` effect (`Effects`)
   - `SpliceFx.started` after START SPLICE
   - `SpliceFx.claimed` on OPEN, with the old banner and toasts moved into its `after` callback
   - a `UI.banner` that scrambles the Glitched name
   - tier names (`r.shown or r.name`) and dark tier cards
   - a big gold toast for the cross-server news

How it behaves (tested on a mock engine, section 8):

- START near your Splicer: the parents are thrown in, then the Splicer glows while the timer runs.
  START from far away: no throw, just the glow.
- OPEN: the panel closes, the brew stops, and the charge-up, burst, landing and reveal play. Then the
  usual banner and toasts appear. A tap or gamepad A skips (a full Epic reveal is 6.5 s, or 2.4 s
  when tapping).
- OPEN from more than 90 studs away: no 3D part, just the banner. Several OPENs in a row play one after
  another, in order.
- SpliceFx finds the player's own plot Splicer through the two World attributes. With the old
  block-built world (no plot Splicers yet) it falls back to the shared Lab machine named `Splicer`.

### Phase D: mesh mutants

The owner imports the kits (section 6). Then install `1_Code/MutantFactory_KitBuild.lua` as its header
says:

1. Rename `function Factory.build(mutant, opts)` to `function Factory.buildShapes(mutant, opts)`.
2. Paste the file just above `return Factory`.
3. Combat builds wild enemies with `feral = true`.

Callers do not change. A body whose kit is missing still gets the built-in shape (each new body has a
`shape` fallback in Config), so the game works while art is being imported. Optional: call
`Factory.startRainbow()` once from the client to animate Rainbow-aura mutants (needs the six Rainbow
palette ids).

Paste the palette ids the owner uploads into `Kits.PALETTE_IDS`. Details:
`6_Specs/Integration_Spec.md` section 2.

**Check your installer's cleanup.** The v0.2 installer "removes old copies first". Make sure that
cleanup only removes the installer's own scripts, never `ReplicatedStorage.MutantAssets` or
`ServerStorage.MutantAssets`. Those folders hold imported meshes the installer cannot recreate.

### Phase E: the name

- `Config.GAME_NAME` is already `"Grow a Mutant"` after A1.
- Search the source for any hard-coded "Splice a Mutant" (window titles, the HUD logo, the intro, code
  comments) and change it. Do **not** change `Config.DATASTORE`.
- The owner changes the game's name, icon and thumbnail on the Roblox site (section 6).

### Phase F: optional, after v0.3 works

- **Tier effects** (shine, pulse, stars, nebula, molten, glitch; the `fx` field):
  `6_Specs/Rarity_Tiers_and_Bodies.md` section 2 and the boards in `7_UI_Boards/`. Cosmetic only.
- **Index:**
  - Secret bodies show as a black silhouette with `???` until owned.
  - The Glitch page is fully scrambled until owned.
  - Check that the Index panel scrolls with 32 entries.
- **Reaper and Golem as Feral Wilds bosses** (spec section 6). This needs two `Config.Bosses` entries and a 0.5%
  body drop in Combat. It is **not** in this code.
- **Axolotl** is listed as a VIP Lab reward in the spec, but v0.2 has no VIP Lab code. Until then it
  comes from body mutation of a Common body.
- **The full UI redesign** (`6_Specs/UI_Redesign.md`, `1_Code/UIAnim.lua`), if you have not done it yet.

## 5. Where everything goes in Studio

```
ReplicatedStorage
├─ MutantShared
│  ├─ Config            ModuleScript  ← A1
│  ├─ DNA               ModuleScript  ← A2
│  └─ MutantFactory     ModuleScript  ← D (KitBuild pasted in)
├─ SpliceToss           ModuleScript  ← 1_Code/SpliceToss.lua (new)
├─ GlitchName           ModuleScript  ← 1_Code/GlitchName.lua (new)
├─ UIAnim               ModuleScript  ← 1_Code/UIAnim.lua (optional, phase F)
└─ MutantAssets
   └─ Kits              Kit_Blob … Kit_Glitch (32 imported models, not code)
ServerScriptService
└─ MutantServer         Script        ← B (and Spin, Shop, Combat, World modules)
StarterPlayer/StarterPlayerScripts
└─ MutantClient         LocalScript   ← C (and Effects, UI modules)
   └─ SpliceFx          ModuleScript  ← 1_Code/SpliceFx.lua (new)
workspace (built by World)
└─ each plot model      attribute OwnerId; its Lab_Splicer models have attribute SplicerPad = 1 or 2
```

Add the three new modules to `src/` and to `build_installer.py` / `build_rbxlx.py` so the installer
creates them.

## 6. What the owner does in Studio and on the Roblox site

You cannot import meshes. Give the owner this list, and help with anything that goes wrong:

1. **Import the kits.** File → Import 3D (or Bulk Import), all 32 files in `2_Models/MutantKits/`.
   Keep each one as a Model, and do not rotate it. Put them in `ReplicatedStorage/MutantAssets/Kits`.
2. Select them and run `1_Code/ImportFixup.lua` in the Command Bar. It sets the neon, glass and
   transparency.
3. **Upload the palettes** in `2_Models/textures/` as Images. Send the ids to the code session for
   `Kits.PALETTE_IDS`.
4. **Facing check** (10 seconds). Drag `Kit_Wolf` into the workspace and select it. Its face should
   point the way the blue Z arrow of the Move tool points (+Z). If it faces the other way, set
   `Kits.FRONT_IS_PLUS_Z = false` and `SpliceToss.FRONT_IS_PLUS_Z = false`. If the v0.2 art install
   already did its facing check (`6_Specs/Integration_Spec.md` section 1, step 4), use the same answer.
5. **The Splicer.** If the plots don't have `Lab_Splicer` yet, import `2_Models/Lab_Splicer.fbx`
   (12.2 studs wide, 8.9 tall). Optional, for exact throw targets: add four Attachments named
   `SAM_PodL`, `SAM_PodR`, `SAM_Core` and `SAM_Top` (positions in `6_Specs/Splice_Animation.md`
   section 2.2). Without them the animation works the positions out from the model's size.
6. **Sounds.** Upload the 9 splice sounds and put their ids in `SpliceToss.DefaultSounds`. The list is
   in `6_Specs/Splice_Animation.md` section 7. An empty id just skips that sound.
7. **Game page.**
   - Rename the experience to *Grow a Mutant*.
   - Upload `4_Branding/GameIcon_1024.png` as the icon.
   - Upload `4_Branding/Thumbnail_1920x1080.png` as a thumbnail.
   - In-game, use `Logo.png` on dark backgrounds and `Logo_OnBright.png` on bright ones.
8. Game Settings → Security → **Enable Studio Access to API Services** (it should already be on for
   saving).

## 7. Testing in Studio

**A Studio-only test code.** This makes testing quick. In `Actions.RedeemCode` (MutantServer), add
this right after the line `local code = string.upper(...)`. It gives one plain mutant of every body,
and it only works in Studio:

```lua
if code == "V03TEST" and game:GetService("RunService"):IsStudio() then
	local added = 0
	for _, body in ipairs(Config.BodyOrder) do
		if Data.addMutant(data, DNA.new(player.UserId, body, {}, 1, nil)) then
			added += 1
		end
	end
	ctx.markFull(player)
	return { ok = true, message = "Studio test: " .. added .. " bodies added" }
end
```

`Data.addMutant` stops at `INVENTORY_LIMIT` (80), so test with a save that has 32 free slots. Remove
the snippet before publishing, or leave it: outside Studio it does nothing.

**Checklist:**

1. Play: no errors in Output.
2. The Specimen shop lists 13 bodies at their levels.
3. The Spin panel shows 8 tiers. The base odds add up to 100% (Secret 0.09%, Divine 0.01%).
4. Splice two mutants next to your Splicer:
   - the toss plays, then the glow
   - OPEN plays the charge-up and reveal, then the banner and toasts
   - a tap skips
5. Splice and OPEN far from the Splicer: just the banner.
6. **Body mutation.** In Studio only, set every `Config.Splice.BODY_MUTATION` value to 1.
   - Every splice should now mutate.
   - The reveal plays its overload version.
   - The toast says "Body mutation!".
   - **Put the values back.**
7. **Glitch.** In Studio only, set `GLITCH_ODDS = 1`.
   - The child is a Glitch.
   - Every player in the test server sees the Glitch screen.
   - The tier name scrambles and never reads "Glitched".
   - **Put it back to 250000.**
8. **News.**
   - A Legendary from the spin: a toast on this server.
   - A Divine: a big gold toast. Cross-server only works in a published game with two servers running;
     in Studio, the fallback shows it on this server.
9. **Old save.** Join with a v0.2 save. Every mutant is still there with the same power.
10. Pets, wild enemies and UI cards use the meshes. Delete one kit: that body falls back to its old
    shape without errors.
11. Run `tools/lualint.py` on every changed file and `tools/sim_economy.py` once.

## 8. What was tested before this handoff

All of this ran outside Roblox. The game itself has not been played with these changes yet. Expect
small runtime fixes on the first Play, as with v0.2.

| Test | Result |
|---|---|
| `tests/check_config_dna.py` against the v0.2.0 Config.lua and DNA.lua from the installer, in the Luau CLI | 40 / 40 |
| `tests/spin_check.py`: each spin tier lands in its own rarity (thousands of spins per tier) | 8 / 8 at 100% |
| `tests/splicefx/`: SpliceFx with the real SpliceToss and GlitchName on a mock Roblox engine | 31 / 31 |
| SpliceToss and UIAnim behaviour tests, before and after removing the Luau types | 52 / 52 and 52 / 52 |
| Every `.lua` in `1_Code/` parsed with the Luau parser: no type annotations, if-expressions, casts, `continue` or interpolation | 0 found |

The 40 checks include:

- 32 bodies, each plain body landing in its own tier
- the 12 tiers in order
- spin rows matching rarities, with weights adding up to 100
- specimen payback never getting shorter as bodies get stronger
- the DataStore name kept
- v0.2 mutants keeping their power
- 20,000 splices never getting worse
- body mutations going exactly one tier up and keeping the un-mutated timer
- the mutation rates (6%, 12% with the same body, ×1.5 with luck 0.5, 4% Mythic, 2% two Ouroboros,
  the luck cap)
- Glitch never mutating
- the forced glitch roll
- the strongest mutant (16,453,125 power, shown as 16.45M, Glitched)

The design review behind this handoff also found and fixed three problems in the first v0.3 spec:

- **Spin templates overshot.** The first Divine row gave Celestial or higher 100% of the time, the
  Secret row overshot 13% of the time, and Griffin never appeared. The new rows were tuned with the
  real `DNA.fromTier`.
- **Body-mutation luck was added, not multiplied.** A lucky player would have had a 25% Glitch chance
  per Ouroboros splice. Catalysts also added +4%, which broke rule 4.
- **Beetle cost the same as Blob** (60) for 1.5× the income. It is now 100.

## 9. Open questions for the owner

1. **Late-game income.** Tank income is power × 0.25 coins/s. The strongest v0.3 mutant has 16.45M
   power, so it earns about 4.1M coins/s in one tank. The v0.2 maximum was about 1,645. Players who reach
   Secret and above will find coin spins (about 490k coins at Lv 40) and the Dealer nearly free.
   `sim_economy.py` does not simulate that range. One option is a soft cap in `DNA.income`:
   `0.25 × power` up to 1,500 power, then `0.25 × 1,500 × (power / 1,500) ^ 0.6`. The top mutant would
   then earn about 100k coins/s instead of 4.1M. Mid-tier mutants barely change. **Ask the owner before
   changing it.** Reaching the top takes a long time, so it is also fine to wait for real data.
2. **Dissolving top mutants** gives many shards (a plain Glitch 1,732, the strongest about 21,400), so
   many Catalysts and Serums. Dissolving one is a big sacrifice, so this is probably fine. Worth a look.
3. **Reaper and Golem bosses, and the Axolotl VIP reward** (phase F): build them now or later?
4. The **intro video** (`marketing/intro/` in the art repo) still shows the old name and the old cute
   mutants. The art session can remake it.
