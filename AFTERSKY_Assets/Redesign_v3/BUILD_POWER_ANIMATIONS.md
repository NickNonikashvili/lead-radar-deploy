# Build the power animations (for the Claude session building the game)

Every constellation move in v3 already has its animation clips, its particles and effects, and data for its hit
and its movement. The clips are the **v5 animation pack** (v4's choreography plus stages, recasts, hitstop, sound and status; see the next section): every move is individually choreographed (no shared base
animations), long and big (quick presses 2.5-4.5 s, F ultimates 5-9 s, Awakenings 6-10 s), with its effects staged
on its own beats. This page is how to turn that into working combat in Roblox. Read it before milestone **M3**
(`BUILD_ORDER.md`); the core animation install belongs to **M1**.

## What you have
| File | What it is | Use it for |
|---|---|---|
| `AFTERSKY_Power_Animations.pdf` | **The design file.** One row per move (57 kits x Z X C V F, the M1 string, the Awakening = 399 animations): 3 frames from the showcase reel (wind-up, impact, aftermath) plus clips, markers, hit, movement, set-piece and effects | What each move must look like and do |
| `AFTERSKY_Power_Animations.md` | The same spec as text, plus the hold version and design text of every move | Reading and grepping while you code |
| `data/power_animations.json` | The same spec as data (one record per move, with clip lengths and every marker time) | Tests and tools |
| `Power_Animations/stills/<Kit>_<Key>.jpg` | The 3-frame strip of every move | Side-by-side checks in Studio |
| `../Animations/Previews/Constellations/<Grade>/<Kit>/<Kit>_Showcase.mp4` | Each kit's showcase reel: every move in an arena with training dummies at real range (floor grid 10 studs, rings 25 studs apart). Chapter times in `Showcase_Chapters.json` | The reference for timing, scale and hit reactions |
| `../Animations/AFTERSKY_Animations.rbxmx` | The runtime and all 2,059 animations (1,684 of them power clips) | Drag into Studio |
| `../Animations/README.md` | Runtime manual: DataAnimator, AnimationReplication, PowerVFX (sections 2, 3, 6) | API details |
| `../Animations/Spec/Constellation_Powers.md`, `Powers_VFX.md` | What every clip does (the choreographer's note), its length and markers; every effect recipe in full | Deep detail |
| `../Animations/Previews/Constellations/<Grade>/<Kit>/` | `<Clip>.jpg` contact sheet of every tap, M1 hit and Awakening (14 frames, times and markers); `<Kit>_Abilities.gif` all moves side by side | Pose-by-pose checks |

**Which of these show v5:** the clips, `Spec/` files, contact sheets, GIFs and the reels of Musashi, The Big Bad Wolf, The
Thunder Sovereign and ??? are v5, and so is the design in `AFTERSKY_v5_Ability_Upgrades.pdf` and
`../Animations/Spec/Ability_Upgrades.md`. The first four rows of the table and the other 53 reels still show the v4 moves: use them
for scale, effects and colours, and v5 for poses, timing and follow-ups.

The design file covers how a move **looks, moves and connects**. The kit rules (signature mechanics, exact CC,
mastery effects, counters) are in `data/constellations_v3.json`, `Luau/Shared/Constellations/<Kit>.lua` and
`AFTERSKY_Constellation_Abilities.pdf`. When the two disagree, **the kit text wins** for gameplay, the design file
wins for presentation.

## How the pieces fit
```
InputController (client) --Action "Move" {Key, Slot, State, Aim}--> PowerCombat (server, YOU BUILD THIS)
   PowerCombat: checks unlock + cooldown + busy, picks the clip (PowerAnimationMap),
                Rep.Server.Play(character, clip)  -------------------> every client plays the clip (DataAnimator)
                schedules the hit at marker times (DataAnimator.GetMarkerTimes + Strike from PowerVFXMap)
                applies damage (Progression), knock and CC; tells clients where hits landed
   every client: PowerVFX (auto mode) sees the clip's markers and spawns its effects and set-piece
```
Nothing about effects is networked: they ride on the replicated animation. The server never creates effect parts.

## v5: what changed (read this first)
The pack is now **v5** (`ABILITY_UPGRADE_PLAN.md`, applied to all 57 kits; per-kit design in
`../Animations/Spec/Ability_Upgrades.md`). The steps below still hold; v5 adds five things on top:

| What | Data | Runtime module | What to do |
|---|---|---|---|
| **Staged moves.** Stage 1 on the press, a recast window, the next stage on a second press, a tail any input cancels | `AnimMap.Get(kit, key).Stages` (`Clip, Lock, Window, RecastOpen, RecastClose, OnHit, Reoffer, RefundIfStopped, TailAt`) | `PowerStages` (client chain + server `Validate`) | Play `Stages[1].Clip` instead of `Tap` on a quick press; the second press inside the window plays `Stages[2].Clip`. A move with one stage behaves like v4 |
| **Variants.** One key, one clip per kit state (Musashi's C per ring) | `AnimMap.Get(kit, key).Selector`, `.Variants[state]`; recipe `FxMap.Get(kit, "C_Water")` | `AnimMap.Variant(kit, key, state)` | Pick the clip from the kit's state (the ring, the form) |
| **Extras.** M1 holds, passives, block/catch loops, upper-body overlays, forms, outcomes | `AnimMap.Extra(kit, name)` (`Clip, Role, Length, Loop, Mask, Key`) | DataAnimator (`mask = "upper"` for overlays) | Play them from the kit's rules (`Role` says when) |
| **Contact hitstop.** `Hitstop_<Tier>` markers at contact, `Payoff` where a setup is cashed in | `PowerHitstop.Schedule(clip)` | `PowerHitstop` (`Confirm` on the server, `Start` on clients) | Require it on the server at start-up (that makes its RemoteEvent). Call `Confirm(caster, victims, tier, payoff, clip)` when a hit lands: it freezes both, plays the impact sound and flashes a payoff. Whiffs do none of that |
| **Sound cue sheet** and **status marks** | `Spec/Powers_SFX.json`, `Spec/Powers_Status.json` | `PowerSFX` (+`PowerSFXMap`), `PowerStatus` (+`PowerStatusMap`) | `PowerSFX.Start()` on clients and fill `PowerSFX.Assets` as audio arrives; apply and consume marks with `PowerStatus` on the server |

**Rules decided for every kit:**
- **Locks:** stage 1 holds the player at most 1.3 s on Z/X and 1.5 s on C/V (F and Awakenings are longer; the Smith of
  the Burning Mountain's X is 3.3 s on purpose: he can't be hit while he falls). After the
  lock (`TailAt`, or `RecastOpen` while a recast is open) a dash, a move or an M1 cancels the rest of the clip.
- **Cooldown starts when the chain ends** (after the last stage, or when a window closes unused). Stopping after a
  stage with `RefundIfStopped = 0.2` refunds 20% of the cooldown. This replaces step 2.3 below.
- **OnHit recasts** (e.g. Musashi's Chasing Spark) open only if the stage before them hit: the server calls
  `ConfirmHit` on the caster's `PowerStages` (fire it to the caster's client) and checks it again in `Validate`.
- **Long recasts:** a stage with `Reoffer = 4` can still be pressed 4 s after the window opened, while the player walks
  or uses other moves (`PowerStages` parks the chain and keeps the prompt up). Its cooldown starts when it is used or
  runs out.
- **Harmless hits:** a strike with `damage = false` marks a moment, not an attack (a nudge, a blessing, a trap arming):
  apply the effect in the kit's text there, deal no damage and don't call `Hitstop.Confirm`.
- **Hold versions** can hit and travel differently from the tap: use `.ReleaseStrike` and `.ReleaseMotion` (nil: the hold
  version stays put).
- **Hits per stage:** `FxMap.Get(kit, key).Stages[i].Strike` / `.Motion` (or `PowerVFX.GetStageStrike(kit, key, i)`);
  schedule them from the stage clip's own markers exactly as in step 2.5.
- **Voice lines:** none recorded; kits show their lines as text cues. **Audio:** none shipped yet; every sound has an
  id and a description for the sound designer.

**Server flow of a staged move** (replaces step 2.2-2.5 for quick presses):
```lua
local Stages = require(Pack.PowerStages)
local Hitstop = require(Pack.PowerHitstop)
local function endChain(player, chain, early)                  -- the cooldown starts here, not at the press
    local mine = chains[player]
    if not mine or mine[chain.key] ~= chain then return end    -- already ended or replaced
    mine[chain.key] = nil
    startCooldown(player, chain.key, early and 0.8 or 1)       -- 20% back when the chain stopped early
end

-- "down" on key, quick press:
chains[player] = chains[player] or {}                          -- [key] = { key, index, startedAt, hit, keep }
local chain = chains[player][key]
if chain then                                                  -- a recast
    local ok = Stages.Validate(kit, key, chain.index + 1, os.clock() - chain.startedAt, chain.hit)
    if not ok then return end
    chain.index += 1
else
    if onCooldown(player, key) then return end
    chain = { key = key, index = 1 }
end
for _, other in pairs(table.clone(chains[player])) do          -- another move ends an open chain,
    if other.key ~= key and not other.keep then                -- unless its recast has a Reoffer
        endChain(player, other, not other.last)
    end
end
chains[player][key] = chain
chain.startedAt, chain.hit = os.clock(), false
local index, stages = chain.index, Stages.StagesFor(kit, key, kitState(player, key))
local st = stages[index]
chain.last = index == #stages
chain.keep = not chain.last and stages[index + 1].Reoffer ~= nil
Rep.Server.Play(char, st.Clip, { fadeTime = 0.05 })
local strike = (FxMap.Get(kit, key).Stages or {})[chain.index]
strike = strike and strike.Strike or FxMap.Get(kit, key).Strike
local schedule = Hitstop.Schedule(st.Clip)                     -- contact times and tiers, in order
for i, dt in ipairs(strike.times or { 0 }) do
    task.delay(markerTime(st.Clip, strike.at) + dt, function()
        local victims = PowerHits.Resolve(player, kit, key, strike, i, #strike.times)
        if #victims > 0 then
            if chain.index == index then chain.hit = true end  -- unlocks an OnHit recast; also tell the caster's
                                                               -- client: caster:ConfirmHit(key)
            if strike.damage == false then return end          -- harmless: Resolve applied the effect only
            local h = schedule[math.min(i, #schedule)]
            if h then Hitstop.Confirm(char, victims, h.tier, h.payoff, st.Clip) end
        end
    end)
end
-- the chain ends when the window (or its Reoffer) closes unused, or when the last stage's lock is over
local seconds, early = Stages.ChainEnd(stages, index)
task.delay(seconds, function()
    if chain.index == index then endChain(player, chain, early) end
end)
```

## Step 1. Install (M1)
1. Drag `Animations/AFTERSKY_Animations.rbxmx` into **ReplicatedStorage** (README section 2). Inside:
   `AnimationIndex`, `DataAnimator`, `AnimationReplication`, `PowerAnimationMap`, `PowerVFXMap`, `PowerVFX`,
   v5: `PowerStages`, `PowerHitstop`, `PowerSFX`, `PowerSFXMap`, `PowerStatus`, `PowerStatusMap`,
   `Data/...` (one ModuleScript per clip).
2. Server bootstrap: `Rep.Server.Start({ Validate = validate })`. `validate(player, name)` must return **false for
   every power clip** (any name in `PowerAnimationMap`, `Map.Kits[kit].M1` or `.Awaken`): only PowerCombat starts
   power clips, so an exploiter can't play them. Weapon and locomotion clips can stay client-requested.
3. Client (StarterPlayerScripts): `Rep.Client.Start()`, then
   ```lua
   local PowerVFX = require(RS.AFTERSKY_Animations.PowerVFX)
   PowerVFX.Start({
       GetTarget = function(character, kitName, key, phase)
           return character:GetAttribute("PowerAim")      -- Vector3 set by PowerCombat; nil = the root's look
       end,
   })
   ```
   Set `PowerVFX.Quality` (0.5 on phones, 1 on PC), `PowerVFX.MaxDistance` (about 350 studs) and
   `PowerVFX.MaxPartsPerHero` (32 on phones, 64 on PC) right after `Start`.
   v5, same LocalScript: `require(Pack.PowerHitstop).Start()` and `require(Pack.PowerSFX).Start()`; on the server
   `require(Pack.PowerStatus).Start()`. A kit state that recolours the kit (Musashi's lit ring) calls
   `PowerVFX.SetPaletteOverride(character, { main = color })` on every client.
4. Check: in Play mode, run `Rep.Server.Play(workspace.YourName, "Musashi_Z")` from the server command bar. Your
   character swings and two white crescents with red maple leaves appear (PDF page "Musashi", row Z).

## Step 2. PowerCombat (server, new module)
Put it in `ServerScriptService/Services/` next to `ConstellationService`. It listens to the existing `Action`
remote (`Action:FireServer("Move", {Key, Slot, State = "down"|"up", Aim, Mouse})` from `InputController`) and to
`"Attack"` for the M1 string. Handle a Move only while the **constellation slot (2)** is held; in slot 1, Z X C V
are the class arts.

**Look-ups:**
- Kit name: `player:GetAttribute("ConstellationId")` (set by `ConstellationService`). It is the display name, the
  same key used by `ConstellationCatalog`, `PowerAnimationMap` and `PowerVFXMap` (`"Musashi"`, `"The Snow Queen"`,
  `"???"`).
- Clips: `AnimMap.Get(kit, key)` gives `{ Name, Tap, Charge, Release, ReleaseAt, Length }`. `Charge`/`Release` are
  **nil for 35 F moves** that have no hold version (the hold then plays `Tap`).
- Hit and movement: `FxMap.Get(kit, key).Strike` and `.Motion`; the hold version uses `.ReleaseStrike` and `.ReleaseMotion`
  (marker and times of the `_Release` clip); for the M1 string `FxMap.M1(kit, i).Strike`.
  Require `PowerVFXMap` (pure data) on the server, not `PowerVFX`.
- Numbers: `Catalog[kit].Moves[key]` gives `DamageTier`, `Cooldown`, `Range`, `CC`, `Hold` (text).
- Marker times: `DataAnimator.GetMarkerTimes(DataAnimator.Resolve(clip), markerName)` gives `{ {t = ...} }`
  (pass the resolved table, not the name). Every `Strike.at` marker exists in its Tap clip and every `ReleaseStrike.at` in its Release clip, and every
  `Motion.from`/`.to` marker exists in the Tap clip (checked for all 399 moves).

**The flow of one move:**
1. **"down":** refuse if `ConstellationService.CanUse(player, key)` is false, the move is on cooldown, the player is
   stunned, or another move is still in its active frames (allow dash-cancelling recovery, spec 7.1). Mark the key
   pressed and note the time.
2. **Tap or hold.** If "up" comes within **0.2 s**, it's a tap: play `Tap`. Otherwise play `Charge` (it loops; its
   `VFX_ChargeLoop` marker makes PowerVFX start the hold aura) and wait for "up" or the maximum hold (the kit's
   `Hold` text gives it, "up to 3 s"; use 2 s when it doesn't), then play `Release`. With no `Charge` clip, play
   `Tap` on "down" straight away.
3. **Start the cooldown** when the clip starts (hold versions: when `Release` starts). Set
   `character:SetAttribute("PowerAim", aimPoint)` first, where `aimPoint` is the payload's `Aim` ray clamped to the
   move's `Range`.
4. **Play it:** `Rep.Server.Play(character, clip, { fadeTime = 0.05 })`. Everyone, the caster included, plays it.
   (Later polish: predict on the caster's client with `Rep.Client.PlayLocal` after a local cooldown check, and pass
   the caster as `exceptPlayer`; on refusal, fire the client a "MoveDenied" so it calls `StopLocal`.)
5. **Schedule the hits:** `tHit = markerTime(clip, strike.at) + strike.times[i]` for each entry of `times`
   (multi-hit moves list several offsets). At each `tHit`, resolve the shape from the caster's root at that moment
   (see Hits below).
6. **Movement:** if `Motion` is set, move the caster (see Movement below).
7. **Busy until** the clip's last `HitEnd` (or the last hit + 0.15 s); the rest is recovery. v4 moves are long
   (several strikes and a held finish), so let a dash or the next move cancel that recovery (spec 7.1) and keep the
   caster rooted only while a `Motion` or a `SuperArmor` window says so.

**Sketch** (untested reference; wire it into your framework):
```lua
local RS = game:GetService("ReplicatedStorage")
local Pack = RS:WaitForChild("AFTERSKY_Animations")
local Rep = require(Pack.AnimationReplication)
local DataAnimator = require(Pack.DataAnimator)
local AnimMap = require(Pack.PowerAnimationMap)
local FxMap = require(Pack.PowerVFXMap)
local Catalog = require(RS.Shared.ConstellationCatalog)

local function markerTime(clip, marker)
    local anim = DataAnimator.Resolve(clip)
    local m = marker and DataAnimator.GetMarkerTimes(anim, marker)[1]
    return m and m.t or 0, anim.length
end

local function cast(player, kit, key, clip, holdVersion)
    local char = player.Character
    local recipe = FxMap.Get(kit, key)
    local strike = (holdVersion and recipe.ReleaseStrike) or recipe.Strike
    local motion = recipe.Motion
    if holdVersion then motion = recipe.ReleaseMotion end      -- nil: the hold version stays put
    Rep.Server.Play(char, clip, { fadeTime = 0.05 })
    if motion then PowerMotion.Start(player, clip, motion) end
    local t0 = markerTime(clip, strike.at)
    for i, dt in ipairs(strike.times or { 0 }) do
        task.delay(t0 + dt, function()
            PowerHits.Resolve(player, kit, key, strike, i, #strike.times, holdVersion)
        end)
    end
end
```

## Step 3. Hits
`Strike = { at, times, shape, reach | radius, angle, width, centre, knock, power }`, all in studs and seconds:
| Shape | Who is hit (from the caster's root at hit time, flattened to the ground plane) |
|---|---|
| `cone` | distance <= `reach` and angle from the look vector <= `angle` / 2 |
| `line` | 0 <= distance along the look vector <= `reach`, sideways distance <= `width` / 2 |
| `circle` | distance <= `radius` around the caster |
| `point` | distance <= `radius` around the point `centre` studs ahead (or the aim point, if closer) |

**Extra fields (v5).** Many strikes carry more than shape and knock, taken from the kit's design. They are numbers for
your code; nothing in the pack reads them. The common ones:
| Field | Meaning |
|---|---|
| `damage = false` | harmless: apply the effect, no damage, no hitstop |
| `launch`, `pull`, `shove`, `throw`, `carry` | studs up, towards the caster, away, thrown, carried along |
| `stun`, `stagger`, `root`, `flinch`, `knockdown`, `blind`, `pin` | seconds (`knockdown = true`: the usual time) |
| `slow` | share of speed lost (0.3 = 30%) |
| `duration`, `delay`, `every`, `ticks`, `over`, and names ending in `_s` | seconds the effect lasts, before it starts, between ticks; tick count; seconds the ticks are spread over |
| `origin`, `aimed`, `homing`, `pierce`, `targets`, `target`, `only` | where the shape starts if not at the caster; aimed by the player; tracks; goes through; how many or who it hits |
| `grab`, `wall_splat`, `reveal` | the hit grabs; walls hurt; shows hidden enemies |
| `trap = { ... }` | the strike lays a trap: these are the trap's own radius, duration and hit |
| `note` | a reminder in words |

Other fields belong to one kit and are named after its rule (`devotion` for Cleopatra, `judged_first` for the Weigher of
Hearts). `../Animations/Spec/Ability_Upgrades.md` describes each move in words.

- Vertical band: +-10 studs, +-20 for circles of radius 40 or more, so launched targets still get juggled.
- **Travel time** (the reels do this; keep it so hits land with the visuals): circles reach a target after
  0.2 s x distance / radius, cones after 0.08 s x distance / reach, projectile lines after distance / the
  projectile layer's `speed` (in the recipe's `Layers`), dash lines when the caster passes the target (check during
  the dash every Heartbeat).
- **Lag compensation:** keep 1 s of position history for every character root (20 Hz); test targets where they
  were `min(ping / 2, 0.25)` s ago. Each target is hit at most once per entry of `times`.
- Use `workspace:GetPartBoundsInRadius` with an `OverlapParams` filter on character roots to gather candidates,
  then the table above to filter. NPCs and monsters use the same code.

**Damage:** per target per cast, `Progression.MoveDamage(casterLevel, tier, grade)` x `Progression.DamageOutMult(gap)`
(then stats and resistances, spec 7.2). `tier` = `DamageTier`, or for the hold version the tier its `Hold` text
names ("(tier 3)"; same as the tap if none). Multi-hit moves split it: the last hit has weight 1, the others 0.6.
F moves against players go through `Progression.ClampUltimateVsPlayer`. M1 hits use the core M1 numbers (spec 7.1).

**Knock** (`power` = strength; the reels used these launch velocities in studs/s, scale them to your gravity):
| knock | Velocity on the target |
|---|---|
| `back` | away from the caster x `power` x 1.6, plus up 6 + `power` x 0.5 |
| `up` | straight up, enough to rise about `power` x 0.8 studs, plus 4 away |
| `pull` | toward the caster x `power` x 1.7, plus up 9 |
| `down` | knocked flat (ragdoll or Knockdown state, small hop of 7 up) |
| `none` | a flinch only |

Only the **last** hit of a multi-hit move uses the full knock; earlier hits use no knock (or a 0.4 x launch for
`up` moves, so juggles hold). Apply knock with `AssemblyLinearVelocity` on the target's root on the machine that
owns it (the player's client for players; the server for NPCs), for example through a "Knock" remote the target
client obeys and the server checks.

**CC** comes from the move's `CC` text: build a status system once (Stun, Stagger, Root, Slow, Silence, Disarm,
Blind, Launch, Knockdown, Pull, Mark) and give each kit a small table that maps its moves to statuses as you
implement it. The caps are absolute: hard stun at most 1.2 s (an F may reach 1.5 s), root at most 2 s, Breakaway
(spec 7.1) ends chains.

**Show the hit:** fire all clients a `PowerHit` event `{ position, kit, key, damage, big }`. Each client calls
`PowerVFX.HitSpark(position, FxMap.Get(kit, key))` (or `FxMap.M1(kit, i)`) and shows the damage number. The hit-stop
is not part of this event: `PowerHitstop.Confirm` (v5, above) already freezes both bodies for every hit.

## Step 4. Movement
`Motion = { type, from, to, dist, height, hold }`. The clips are keyed in place; you move the HumanoidRootPart.
| type | What happens |
|---|---|
| `dash` (34 moves) | move `dist` studs along the look vector between markers `from` and `to` |
| `teleport` (6) | blink `dist` studs forward (or to the aim point, if closer) on the `from` marker |
| `leap` (21) | jump forward `dist` studs in an arc `height` high, from `from`, landing on `to` |
| `hop` (2) | a small hop forward `dist` studs, `height` high, starting at `from` |
| `rise` (12, mostly F and Awakenings) | lift `height` studs from `from`, hang for `hold` s after `to`, then settle |

Airtime inside a clip (jumps up to about 4 studs, somersaults) is keyed into the animation itself; `Motion` is only
the travel the game must apply to the root.

A player's character is owned by their client, so run the motion **on the caster's client** (it knows the clip
and the marker times; listen with `Rep.Client.GetAnimator(character)` and the track's `GetMarkerReachedSignal`).
Shapecast ahead every frame and stop at walls, so there are no flings into props (BUG_FIXES). The server expects the
same path: it lets that displacement through its speed checks for the length of the motion window, and it
resolves dash hits along that path. NPCs move on the server the same way.

## Step 5. The M1 string and the Awakening
- **M1 string** (slot 2 held, `Attack`): hit `i` plays `AnimMap.M1(kit, i)`, strike `FxMap.M1(kit, i).Strike` at
  its `HitStart` (0.16-0.69 s in, median 0.3). Each M1 clip is about 1 s with its follow-through and recovery: chain
  the next hit from the clip's `ComboWindow` marker (most have one, median 0.41 s; else the hit + 0.15 s) by fading
  into the next clip, so the follow-through only plays in full when the string stops. Rules from spec 7.1: reset after
  0.8 s without input, 0.35 s stun per hit, the last hit knocks back 8 studs. The strike data already makes the last
  hit the finisher.
- **Awakening** (Mastery 500): `AnimMap.Awaken(kit)` (one clip, 6-10 s: a whole transformation scene). At its
  `ModelSwap` marker, switch the character to the awakened look the kit text describes (recolours, a Highlight, worn
  parts); PowerVFX plays the burst and starts the kit's **persistent aura** (the recipe's `persist` aura layer, on
  its own cue near the end of the clip; every Awakening has one). Give the caster super armour for the clip, or let
  damage interrupt it before `ModelSwap`, as the designer prefers. Hits: the Awakening `Strike` (a
  circle around the caster). While awakened, set `character:SetAttribute("Awakened", true)` and apply the kit's
  Awakening upgrades. When it ends, set it to false; each client then calls `PowerVFX.StopAura(character)` and
  restores the look.
- **To decide with the designer** (the spec doesn't say yet): the Awakening key (suggestion: `Y` on PC, L1 + R1
  together on gamepad, a button on the constellation ring on mobile), how long it lasts and its cooldown
  (suggestion: 40 s, cooldown 150 s). The ???'s Awakening rules are in the spec, section 3.3.

## Step 6. The ??? (Outer God)
Same pipeline (kit name `"???"`, clips `Outer_God_*`), with the grade rules from spec 3.3: no mastery gates
(`CanUse` already handles it), x2.2 damage, F cap 70%. Emperor's Night (Z) blinds every enemy within 100 studs:
the clip and its darkening effect come from this pack, but the blindness is gameplay you build (each affected
client blacks out its screen and hides its HUD for 6 s; sound stays; the holder's Night Vision ignores it; a
Signal Flare cuts a 12-stud hole). Acceptance boxes are in `BUILD_ORDER.md`, M10. His effects are "inverted"
(black cores, white rim): PowerVFX does that from the recipe, so don't recolour them.

## Step 7. Check every kit against the design file
For each kit you finish (M3: Musashi, Tesla, The Snow Queen, The Big Bad Wolf, The Thunder Sovereign,
The Broken Moon; M10: the rest), open its two PDF pages and its reel, put training dummies at 10, 25, 50 and 90
studs, and tick:
- [ ] Every move plays its clip, and its effects fire on the right marker (compare with the three frames; the
  reel time under the frames jumps straight to it).
- [ ] The set-piece appears at the size and distance the card gives (a 60-stud sword lands 24 studs ahead...).
- [ ] The hit matches the card's Hit row: dummies inside the shape are hit, the ones outside aren't, the knock
  goes the right way, multi-hit moves hit the right number of times.
- [ ] Movement covers the listed distance and stops at walls.
- [ ] Tap and hold both work; a hold auto-releases at its maximum; moves with no hold version still fire.
- [ ] Cooldowns and mastery gates match the catalog; CC respects the caps.
- [ ] The M1 string chains and resets; the Awakening transforms, keeps its aura, and ends cleanly.
- [ ] 4 players casting F moves at once stay at 60 fps on PC and 30+ fps on a mid-range phone.

## Known issues (fix as you meet them)
- **PowerVFX.lua has never run inside Roblox.** It is 5,870 lines, syntax-checked only. Expect first-run errors;
  fix them in `Animations/Roblox/PowerVFX.lua` (the source of truth) and rebuild the rbxmx with
  `python3 _Source/animation/json2luau.py`. Keep it client-only.
- If a set-piece doesn't match its move's text, the text wins: change that beat's `FX("hero", ...)` cue in
  `_Source/animation/authoring/v4/kits/<Kit>.py` and rebuild (see "Changing a move"). PowerVFX has no cat beast
  (the Grey Cat uses `fox`), no wheel emblem (the Sun's Wheel uses `gear`), and a `peak` tower falls back to the
  default tower: add those species to PowerVFX if the art direction wants them.
- Some ultimates wash the whole floor in one colour; tone the `field` layer down if it hides the telegraph.
- The reels come from our own preview renderer with block dummies, not from Roblox: match their timing, sizes and
  reactions, not their pixels. Their damage numbers are illustrative, not the Progression formulas.

## Changing a move
The pipeline is data-first. Gameplay text: `data/constellations_v3.json`. Animation and staged effects: one
choreography file per kit, `_Source/animation/authoring/v4/kits/<Kit>.py` (format and rules in
`v4/V4_AUTHORING.md`; `python3 v4/check_kit.py <Kit> --sheet` compiles it to a scratch folder with contact sheets,
`v4/uniq.py --kit <Kit>` checks it moves unlike every other clip). Then:
`_Source/animation/authoring/powers_v4_build.py` (clips, manifest, `PowerAnimationMap`, effect recipes, `Strike`,
`Motion`, `PowerVFXMap`) -> `_Source/animation/json2luau.py` (rbxmx) -> `v4/render_previews.py` and
`v4/render_gifs.py` (previews) -> `_Source/animation/vfx_reel.py` (reels) ->
`_Source/redesign/make_power_animations.py` (this design file). Change the earliest step that owns the thing,
re-run the steps after it, and never hand-edit generated Luau or JSON.
