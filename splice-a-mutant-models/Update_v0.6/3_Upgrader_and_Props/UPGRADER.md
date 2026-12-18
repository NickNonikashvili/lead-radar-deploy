# Upgrader machine and props (v0.6)

The **Upgrader** replaces the Splicer (spec Changes 3 and 8). There is one shared machine, or a few copies of it, on **Glowshroom Grove**, the level-50 island. Players stand round it, and each player sees their own UI. This folder also holds the per-player **gate barrier** (spec Change 4) and two small VFX props.

| File | What it is |
|---|---|
| `fbx/Sim_Upgrader.fbx` | the machine (41 named parts) |
| `fbx/Zone_GateBarrier.fbx` | per-player door membrane that fits the existing `Zone_Gate` |
| `fbx/Sim_UpgradeStar.fbx` | chunky gold star, the result VFX |
| `fbx/Sim_UpgraderBeam.fbx` | vertical beam, the upgrade VFX |
| `previews/*.png` | one transparent preview per model |
| `Model_Sheet_Upgrader.png` | hero view, a labelled top view (star order, sockets) and a labelled front view (SurfaceGui faces, prompt) |
| `concept/Concept_Upgraders_Wide.png` | two Upgraders on a Glowshroom Grove patch: one with 6 stars lit and Catalyst used, one mid-upgrade (beam, star flying out, Serum and Essence used) |
| `concept/Concept_Upgrader_Close.png` | close-up of the machine with a mutant in the chamber |
| `manifest.json` | every model with its size, tris and part names |

The Blender source is `blender/sam/models_v06_upgrader.py`. To rebuild: `python build.py --modules v06_upgrader --render --out DIR`. The concept renders come from `blender/render_upgrader_v06.py` and the sheet from `blender/render_upgrader_sheet_v06.py`.

## Models

All sizes are in studs: W × D × H, where D runs front to back. Every model's pivot is at the bottom centre and its front faces −Z. Import them like the other kits (3D Importer, then run `ImportFixup.lua`).

| Model | Size (W × D × H) | Tris | Parts | Notes |
|---|---|---|---|---|
| `Sim_Upgrader` | 14.9 × 15.5 × 12.2 | 16,340 | 41 | round platform (radius 7.45) plus a front step; anchored |
| `Zone_GateBarrier` | 10.3 × 1.26 × 8.7 | 2,860 | 6 | glass membrane 10.3 × 8.7 with a padlock and sign on both faces |
| `Sim_UpgradeStar` | 2.17 × 0.5 × 2.06 | 228 | 2 | gold star plus a glowing rim |
| `Sim_UpgraderBeam` | 2.9 × 2.9 × 12.0 | 964 | 3 | neon core, glass sleeve, 3 gold rings; pivot at the bottom, grows on Y |

Colours come from the shared palette. Neon and glass parts carry their material in their names: `__Neon_<Colour>` and `__Glass_<Colour>_<Opacity%>`. `ImportFixup.lua` (in `Walk_Animations/4_Tools/`) sets Material, Colour and Transparency from those names. It does **not** rename parts, so code must find each part by its base name. Use this helper:

```lua
local function part(model, base)  -- "Star03" finds "Star03__Neon_NeonGold"
	for _, p in model:GetDescendants() do
		if p:IsA("BasePart") and (p.Name == base or p.Name:sub(1, #base + 2) == base .. "__") then
			return p
		end
	end
end
```

## Sim_Upgrader: the part names code must know

| Base name | Full imported name | Use |
|---|---|---|
| `Star01` … `Star10` | `StarNN__Neon_NeonGold` | the 10 star lamps. Light `Star01`…`StarN` for a mutant with N stars (`upgradeLevel`). |
| `Sim_Upgrader_Chamber` | `…__Glass_GlassTint_28` | glass tube where the mutant stands |
| `Sim_Upgrader_Floor` | `…__Neon_NeonMint` | chamber floor. The mutant stands on its top: machine pivot + (0, 1.95, 0). |
| `Sim_Upgrader_Screen` | `Sim_Upgrader_Screen` | flat vertical face on the cap front, 3.1 × 0.78. SurfaceGui `Face = Front`: `Ready in 42:17`, `READY`, or the selected mutant's stars. |
| `Sim_Upgrader_LockSign` | `Sim_Upgrader_LockSign` | flat plate on the console front, 2.6 × 0.8. SurfaceGui `Face = Front`: `Reach level 50 to use the Upgrader`. |
| `PromptAnchor` | `PromptAnchor` | 0.6 cube in front of the console, its centre 1.5 studs above the machine's pivot. Set `Transparency = 1`, `CanCollide = false`, and put the `ProximityPrompt` here. |
| `Socket_Catalyst` | `Socket_Catalyst` | Catalyst socket body (front-left): a vial in a ring |
| `Socket_Catalyst_Glow` | `…__Neon_NeonMagenta` | lights when Catalyst is used |
| `Socket_Catalyst_Flow` | `…__Neon_NeonMagenta` | neon line inside the glass pipe (`Socket_Catalyst_Pipe`) up to the chamber |
| `Socket_RainbowSerum` | `Socket_RainbowSerum` | Rainbow Serum socket body (back): a flask in a rainbow ring |
| `Socket_RainbowSerum_Glow` | 7 parts: `…__Neon_Red/Orange/Yellow/Green/Blue/Purple/NeonWhite` | the rainbow ring segments and the flask core. Light all 7 together. |
| `Socket_RainbowSerum_Flow` | `…__Neon_NeonWhite` | pipe line |
| `Socket_Essence` | `Socket_Essence` | Essence socket body (front-right): a 4-prong claw holding an orb |
| `Socket_Essence_Gems` | `Socket_Essence_Gems` | 4 small gems on the claw (painted, no glow) |
| `Socket_Essence_Glow` | `…__Neon_NeonOrange` | orb core and ring |
| `Socket_Essence_Flow` | `…__Neon_NeonOrange` | pipe line |
| `Socket_<X>_Slot` / `Socket_<X>_Pipe` | `…__Glass_GlassTint_35` | glass vial, flask or orb, and the glass pipe (decor) |
| `Sim_Upgrader_Beacon` | `…__Neon_NeonGold` | up-arrow on top, seen from far away (always on) |
| `Sim_Upgrader_Lamps`, `Sim_Upgrader_Trim` | `…__Neon_NeonMint` | console strips and platform trim (always on) |
| `Sim_Upgrader` | `Sim_Upgrader` | everything else (painted) |

**Star order** (see the top view in `Model_Sheet_Upgrader.png`): `Star01` faces the front, above the screen. Seen by a player standing in front, `Star02`–`Star05` run round the left side, `Star06` is at the back, and `Star07`–`Star10` come back round the right side. That is clockwise seen from above.

**On and off.** The lamps, glows and flows are Neon parts. To turn one off, set `Material = SmoothPlastic` and `Color = Color3.fromRGB(40, 42, 50)`. To turn it on, restore `Material = Neon` and the palette colour, e.g. NeonGold = (255, 201, 61). Store the original colour in an attribute when the machine loads. Do these swaps **on the client** so each player sees their own state:

- The stars show the `upgradeLevel` of the mutant this player has selected. When the player is idle or far away, all stars are off.
- The socket glows show the ingredients this player has put in.

## Placement

- **Upgrader:** on Glowshroom Grove, near the island spawn on a flat, open patch, with the front facing the spawn path. Leave about 6 studs of free ground round the platform so a ring of players fits. Start with **one** machine. Add a second, identical copy (at least 30 studs away) if live servers crowd it. The UI is per player, so many players can use one machine at once. The ProximityPrompt goes on `PromptAnchor`:
  - `MaxActivationDistance` about 10, `RequiresLineOfSight = false`
  - `ActionText = "Upgrade"`, `ObjectText = "Upgrader"`
  - Below level 50, show the LockSign text and let the prompt open a small locked panel. The server re-checks the level on every request.
- **Collision:** players should walk onto the platform and round the chamber, not get stuck on pipes. Turn off `CanCollide`/`CanTouch`/`CanQuery` on every mesh part. Then add one invisible, anchored cylinder Part as the platform collider: 14.9 across and 0.9 tall, top at the platform surface. Optionally add a second cylinder 5.4 across round the chamber, so nobody walks into the glass. A single `CanCollide` mesh would get a convex hull round the whole machine.
- **Mutant in the chamber (client side):** a static copy of the selected mutant (its LOD1 mesh from `5_Performance_LOD` is ideal), pivot at machine pivot + (0, 1.95, 0). Scale it to fit inside the glass, which is 4.9 studs wide and 4.6 tall: `scale = math.min(1, 4.0 / math.max(size.X, size.Z), 4.2 / size.Y)`.
- **Zone_GateBarrier:** one per `Zone_Gate`. Put its pivot at the gate's pivot + (0, 0.45, 0), so it sits on the threshold and fills the 10.3 × 8.7 opening, and give it the gate's rotation. The client shows it (Transparency as imported, `CanCollide = true`) for gates this player has not opened, and hides it (`Transparency = 1`, `CanCollide = false`, glow off) for unlocked gates (spec Change 4: per player, refreshed right after a rebirth). The server still checks positions. `Zone_GateBarrier_Sign` is a plate on both faces: put a SurfaceGui on `Face = Front` and another on `Face = Back` with `Lv 48 · 1.2B` (level needed · price).

## Upgrade VFX timing (client side, local to the player who upgrades)

The server validates and applies the upgrade first, then fires the result to the client, which plays the effect below. Other players only see the machine's ambient state; never broadcast one player's VFX to the whole server. **No full-screen flashing.** All light changes stay on the machine, there is no white-out, and camera shake is at most 0.1 studs.

| Time (s) | Step | What to do |
|---|---|---|
| 0.00–0.50 | **Mutant in** | The mutant copy pops in on the chamber floor: scale 0 → 1, Back-out easing, 0.35 s. The chamber glass Transparency goes 0.72 → 0.6 and back. |
| 0.50–1.30 | **Sockets glow** | Each used ingredient in turn, 0.2 s apart (Catalyst, then Serum, then Essence): its `_Glow` parts switch on with a 0.25 s fade-in, then its `_Flow` lights along the pipe (tween a Beam along the pipe or fade the Flow part in over 0.4 s). With no ingredients, skip to the floor glow. |
| 1.30–1.50 | **Floor charge** | `Sim_Upgrader_Floor` gets brighter: Color lerp to white and back. |
| 1.50–2.70 | **Beam** | `Sim_UpgraderBeam`, pivot at the chamber floor, grows on Y from 0 to full height (12) in 0.35 s, Quad-out. The 3 rings drift up by 2 studs and loop. The mutant bobs 0.3 studs once. |
| 2.70–3.30 | **Star lights** | `Sim_UpgradeStar` pops out of the chamber top (scale 0 → 1, 0.2 s), then flies along a short arc to the next lamp `Star{N+1}` in 0.4 s. On arrival that lamp turns on with one scale punch (1 → 1.25 → 1, 0.2 s), and the flying star is removed. **With Essence (2 stars this upgrade):** a second star follows 0.25 s later and lights `Star{N+2}`. |
| 3.30–3.80 | **Wind down** | The beam fades (Transparency → 1 and Y → 0 over 0.4 s). The socket glows and flows fade off over 0.5 s. With Rainbow Serum, the mutant's palette switches to the Rainbow cycle at 3.30. |
| 3.80–4.50 | **Result** | The UI result card slides in: `★4 → ★5 · +10% stats`; with Catalyst, `+20%`. The mutant copy shrinks away (0.3 s). The screen switches to `Ready in 59:59`. |
| 4.50 | done | UI unlocked. The cooldown counts down on the screen and in the UI. |

**Reduced Motion version** (when the player's Reduced Motion setting is on). It takes about 2.0 s, with no scaling pops, no flying objects, no bobbing, no ring motion and no camera movement:

| Time (s) | Step |
|---|---|
| 0.00 | The mutant copy appears on the floor (no pop). |
| 0.00–0.40 | The used sockets' `_Glow` and `_Flow` fade on together. |
| 0.40–0.80 | The beam fades in at full height (no growth, rings still). |
| 0.80–1.10 | `Star{N+1}` (and `Star{N+2}` for Essence) fades on. No flying star, no punch. |
| 1.20–1.60 | The beam and sockets fade out; the result card appears (fade, no slide). |
| 2.00 | done |

**Idle ambient** (full motion only): while a player is within 30 studs, the local client can run a slow chase on the unlit lamps, one lamp dimly lit at a time, 0.3 s each. Under Reduced Motion, keep the lamps static.

## Notes

- `Sim_Upgrader` is 16k tris in 41 parts. Only one or two exist per server, so the cost is small. Its neon parts do not cast shadows (ImportFixup sets `CastShadow = false`).
- The screen and lock-sign faces are separate flat parts, so a SurfaceGui sits exactly on them. Use `SizingMode = PixelsPerStud` (about 50) and `LightInfluence = 0` so the text stays readable at night.
- Everything here is original art in the game's chunky low-poly style; no third-party assets were used.
