# Grow a Mutant: UI design package

Everything for the new UI in one folder: every screen as a picture, short clips of the animations, the intro
video, the splice animation, the animation code, the icons, and the steps to build it in Roblox Studio.

Start with `1_Designs/00_Overview.png` to see all 8 boards at once.

## What's in this folder

| Folder | What | Use it for |
|---|---|---|
| `1_Designs/` | The 8 design boards as PNG pictures, 2532 px wide (twice the canvas size), plus `00_Overview.png` | What every screen looks like |
| `2_Animations/` | 9 MP4 clips of the boards moving (30 fps, no sound) | How every screen moves |
| `3_Intro_Video/` | `Intro_Revolution.mp4` (the intro), its storyboard, and Professor Helix's two portraits | The first-join intro (see "The intro video" below) |
| `4_Roblox_Code/` | Three ModuleScripts: `UIAnim.lua` (every UI animation), `SpliceToss.lua` (the splice animation in the world) and `GlitchName.lua` (the scrambled Glitched tier name) | Paste into Studio (steps 1 and 11b below) |
| `5_Icons/` | The 60 renders the UI uses (all 32 bodies included), 512×512 transparent PNGs | Upload to Roblox (step 2 below) |
| `6_Specs/UI_Redesign.md` | The full UI spec: sizes, colours, every panel, every timing | Exact numbers while you build |
| `6_Specs/Story_and_Intro.md` | The story and the intro, card by card | Building the intro |
| `6_Specs/Splice_Animation.md` | The splice animation, beat by beat: timings, tier effects, body mutation, Glitched, skip | Building the splice |
| `6_Specs/Rarity_Tiers_and_Bodies.md` | The 12 rarity tiers and 32 bodies: colours, odds, how each is unlocked | Rarity colours and cards |
| `7_Splice_Animation/` | `Splice_Toss.mp4` (the splice animation preview, three splices: Epic, a Secret body mutation, Glitched) and its storyboard | How a splice should look and feel |

The files in `3_Intro_Video/`, `4_Roblox_Code/`, `5_Icons/`, `6_Specs/` and `7_Splice_Animation/` are copies. The
originals are in `marketing/intro/`, `roblox/ui/`, `previews/icons/`, `design/specs/` and `marketing/splice/`. If the
two ever differ, the originals win.

The live, clickable version of the designs is the design canvas:
<https://claude.ai/artifact/UstqiYPgcqavdsVey9FPUx> (private to its owner until shared). On the canvas you can
click the buttons, tabs and cards, and every board animates.

## 1_Designs: the 8 boards

| Picture | What's on it |
|---|---|
| `01_HUD.png` | The whole HUD on a phone in landscape, kept small so the game shows: top bar (level, Biomass, DNA Shards, rank), bonus chips, travel buttons, banners, a toast, the quest tracker, the side menu, the storage strip, the bottom-left row, the Splicer dock, SMASH and AUTO |
| `02_HUD_Situational.png` | HUD pieces that only show sometimes: hit flash and sprint, sky climb timer, trade pill, fishing reel, tutorial hint, egg stand card, placement mode |
| `03_Panel_Kit_and_My_Mutants.png` | My Mutants as the model panel, then every shared part: buttons in all states, the 12 rarity cards (Common to Glitched), toggle, badge, timer, progress bar |
| `04_All_27_Panels.png` | All 27 panels at half size, each with its own header colour, icon and content |
| `05_Popups_and_Small_Windows.png` | The automatic pop-up line (Daily Reward, Welcome back, Gift), 14 small windows and 4 odds tables |
| `06_Reward_Screens.png` | 10 reward screens: splice reveal, crate reveal, prestige, rebirth, egg hatch, the Mutant Wheel reveal (case style), fish catch, thank you card, LEVEL N!, QUEST COMPLETE! |
| `07_Banners_Toasts_World_Prompts.png` | Banners, toasts at real HUD size (all 10 kinds), world labels (garden tags, feeder, splicer screen, enemy and boss bars, meteor marker, emotes) and the 13 Press-E prompts |
| `08_Motion_and_Tokens.png` | Colours, rarity frames, type and shape rules, the 4 easings, and the table of every animation's time and easing |

**Reading sizes off the pictures.** The pictures are twice the canvas size, so canvas px = picture px ÷ 2. The
HUD boards (01, 02 and the toast part of 07) are drawn at phone size, where 1 pt = 1.5 canvas px, so there
pt = picture px ÷ 3. Panels (04) are at half size and pop-ups and rewards (05, 06) at two-thirds. For exact
sizes, use the pt values in `6_Specs/UI_Redesign.md` rather than measuring.

**The game in the background** (the lab street, the Wilds) is a render to show the UI in place. It isn't
something to build.

## 2_Animations: the clips

| Clip | What moves |
|---|---|
| `01_HUD_idle.mp4` | The HUD at rest: Biomass counts up, red badges bounce, CLAIM! wobbles, banners shine |
| `02_HUD_situations.mp4` | The situational pieces looping: hit flash, sprint ring, sky climb timer, fishing reel, tutorial arrow, egg card, placement ghost |
| `03_Panel_kit_taps.mp4` | My Mutants being used: two cards picked (the detail pane follows), the Garden tab, back to All, then the panel's open animation |
| `04_Wheel_panel_strip.mp4` | The Mutant Wheel panel: the card strip drifts behind the odds chips (close-up, 2×) |
| `05_Popup_queue.mp4` | The pop-up line: Daily Reward → Claim → Welcome back → Collect → Gift → Accept |
| `06_Celebrations_all.mp4` | All 10 reward screens playing their 5 s loops, twice |
| `07_Wheel_reveal_case_style.mp4` | The Mutant Wheel reveal close-up (2×), twice: the strip slides and slows, stops on the prize, the prize lifts and glows, the rest dim, the plate rises |
| `08_Banners_toasts_world.mp4` | Banners drop in and shine, toasts stack and float away, world labels bob, the boss bar drains, the Like Lab ring fills |
| `09_Easings.mp4` | The 4 easings side by side: Back Out (pops), Quad Out (settles), Sine InOut (loops), Quint Out (the prize strip) |

## Build it in Roblox Studio

Do the steps in order. Each step names the spec section with the exact numbers.

### Step 1: add the animation code

1. In the Explorer, right-click **ReplicatedStorage** → Insert Object → **ModuleScript**. Name it `UIAnim`.
2. Open `4_Roblox_Code/UIAnim.lua`, copy all of it, and paste it over the ModuleScript's text.
3. In any LocalScript that builds UI: `local UIAnim = require(game.ReplicatedStorage.UIAnim)`.

It only runs on the client. If a player turns on Reduced Motion in their Roblox settings, it skips loops, shakes and
shines by itself.

### Step 2: upload the icons

1. View → **Asset Manager** → Images → **Bulk Import**, and pick all 60 PNGs in `5_Icons/`.
2. When they finish uploading, right-click each one → **Copy Asset ID**, and keep the IDs in one ModuleScript
   so the UI code can find them by name:

```lua
-- ReplicatedStorage.Icons
return {
	Biomass = "rbxassetid://0000000000",  -- Item_Biomass.png
	DNAShard = "rbxassetid://0000000000", -- Item_DNAShard.png
	-- ...one line per icon
}
```

New images can take a little while to pass moderation before they show in game.

Where each icon is used: the currencies and items (`Item_Biomass`, `Item_DNAShard`, `Item_SpecimenCrate`,
`Item_SpinTicket`, `Item_EssencePack`, `Item_Catalyst`, `Item_InstantSplice`, `Item_XPBoost`, `Item_RainbowSerum`,
`Item_CoinBag`, `Item_DNAHelix`), the mutant bodies on cards (`Body_*`), Level & Stats (`Icon_Stat_Power`,
`Icon_Stat_Vitality`, `Icon_Stat_Fortune`), the Store and boosts (`Icon_2xBiomass`, `Icon_VIP`), hats and rank
(`Trait_Crown`, `Trait_Halo`), lab items in panels (`Lab_Splicer`, `Lab_SpinWheel`, `Lab_Dissolver`,
`Lab_PrestigePortal`, `Lab_Tank`, `Decor_Flowers`, `Decor_LampPost`, `Breakable_VaultChest`), rebirth
(`Aura_Rainbow`) and the tutorial (`NPC_ProfessorHelix`).

### Step 3: make the ScreenGuis

Make one ScreenGui per layer in **StarterGui**, so toasts and banners never hide behind a panel
(`UI_Redesign.md` section 12):

| ScreenGui | DisplayOrder | Holds |
|---|---|---|
| `HUD` | 1 | Everything on board 01, and board 02's pieces |
| `Panels` | 2 | The 27 panels and the small windows, each with its backdrop |
| `Popups` | 3 | The automatic pop-up line |
| `Toasts` | 4 | Toasts and banners |
| `Rewards` | 5 | The reward screens |
| `Fade` | 10 | The travel fade, and the intro if you play it as a video |

On each one set **ResetOnSpawn** = false, **ZIndexBehavior** = Sibling and **IgnoreGuiInset** = true. The HUD's
positions are measured from the very top of the screen, with the top bar starting at x 156 pt so it sits beside
Roblox's own buttons. (The old single `MutantUI` used IgnoreGuiInset = false; the new HUD doesn't.)

### Step 4: scale for every screen

Everything is designed in pt on a phone in landscape (844 × 390). One **UIScale** in each ScreenGui keeps it the
right size everywhere (`UI_Spec.md` 21.5). A LocalScript in StarterPlayerScripts:

```lua
local Players = game:GetService("Players")
local playerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local camera = workspace.CurrentCamera

local function fit()
	local scale = math.clamp(camera.ViewportSize.Y / 390, 0.9, 1.2)
	for _, gui in ipairs(playerGui:GetChildren()) do
		if gui:IsA("ScreenGui") then
			local s = gui:FindFirstChild("UIScale") or Instance.new("UIScale")
			s.Scale = scale
			s.Parent = gui
		end
	end
end

camera:GetPropertyChangedSignal("ViewportSize"):Connect(fit)
playerGui.ChildAdded:Connect(fit)
fit()
```

Build every size below as **Offset** in pt (for example a 27 pt tall pill is `UDim2.new(0, 117, 0, 27)`).

### Step 5: build the shared parts first

These are on board 03 and in `UI_Redesign.md` sections 2 and 3. Build each once, then copy it everywhere.

- **Colours.** Face and lip pairs are in section 2.1 (Ink #302858, cream panel #FFF6DF, go #7ED957 on
  #4FA83A, and so on). Rarity frames (12 tiers): Common #9EA3B8, Uncommon #5CC23A, Rare #4FA8FF, Epic #A27BFF,
  Legendary #FFB020, Mythic #FF4F7B, Secret #3DFFB5 on a black card, Divine #FFD54A on a white-gold card,
  Celestial #8FE3FF → #B9A2FF, Cosmic #FF4FD8 on an indigo card, Eternal #FF2E4D → #FFB020, and Glitched
  #00F0FF / #FF00D4 on a black card. The Glitched tier's name is never written plainly: put
  `GlitchName.attach(label)` on every label that shows it.
- **Fonts.** Titles, numbers and buttons: **Titan One** if the Studio font picker has it, else **Fredoka One**.
  Body text: Fredoka One. Add a **UIStroke** in Ink (thickness 2 to 3) to titles.
- **Button.** A `TextButton` (the lip colour) with a Frame named `Face` inside it, 3 pt higher, in the face colour.
  Both get a **UICorner** (full pill, or 14) and the Face gets a **UIStroke** in Ink, thickness 2. Then:

```lua
UIAnim.press(button, button.Face)          -- the press feel
button.Activated:Connect(doTheThing)       -- the action itself still goes on Activated
```

- **Panel.** A **CanvasGroup** (cream body, UICorner 20, UIStroke 3 in Ink) with a coloured header Frame, the icon
  badge overlapping the top-left edge, a count chip and a red close button. Behind it, a full-screen Frame in Ink
  named `Backdrop`, BackgroundTransparency 1. Tapping the backdrop closes the panel.

```lua
UIAnim.open(panel, { backdrop = backdrop })    -- pops in from 0.85, backdrop fades to 55 % ink
UIAnim.close(panel, { backdrop = backdrop })   -- shrinks, fades, then hides
UIAnim.open(smallWindow, { small = true })     -- small windows and confirm boxes
```

- **Mutant card.** White body in a rarity-coloured frame, the body render, name, place chip, income. Selected:
  `UIAnim.select(card, true)` (gold ring, bump to 1.06, settles at 1.02).
- **Tabs:** `UIAnim.tab(tab, chosen)`. **Red badge:** `local stop = UIAnim.badge(badge)`; call `stop()` when it
  goes away. **Progress bar:** `UIAnim.fill(bar.Fill, 0.6)`.

### Step 6: the HUD

Place each piece at the position in `UI_Redesign.md` section 4 (it lists x, y and size in pt for every item),
copying board 01. Then hook it to the game state:

```lua
UIAnim.countTo(hud.Biomass.Amount, state.biomass)      -- rolls up to the new value
UIAnim.pop(hud.Biomass)                                -- the pill bumps
UIAnim.fill(hud.Level.XPFill, state.xp / state.xpNeed)
local stopPlus = UIAnim.breathe(hud.Biomass.Plus)      -- while an upgrade is affordable
local stopClaim = UIAnim.wobble(dock.Splicer2)         -- while CLAIM! shows
local stopShine = UIAnim.shine(banner)                 -- light sweep every 3 s
```

Keep the safe zones clear: the thumbstick bottom left, and Jump at about x 749–819, y 300–370 pt. Switch on the
HUD board's "safe zones" tweak on the canvas to see them.

### Step 7: the 27 panels

Every panel is the panel from step 5 with its own header colour, icon and content. Copy each from board 04;
`UI_Redesign.md` section 5 lists every panel's header colour and contents.

### Step 8: pop-ups

Daily Reward, Welcome back and gifts from players wait in a line, one at a time, 0.4 s apart, and wait while a
panel is open (section 7):

```lua
local popups = UIAnim.newPopupQueue()
popups:add(function(done)
	showDailyReward(done)   -- open it with UIAnim.open(w, { small = true }); call done() after it closes
end, 1, "daily")
popups:setPaused(true)      -- while a panel, a reward screen or the tutorial is open
popups:setPaused(false)
```

### Step 9: toasts and banners

Toasts are 20 pt tall cream pills with an icon circle in the kind's colour (section 9 lists all 10 kinds).
Make a transparent Frame named `ToastHolder` under the banners (no UIListLayout in it), then:

```lua
local toasts = UIAnim.newToastStack(hud.ToastHolder)
toasts:push(makeToast("Shop restocked! 6 new specimens", "shop"))   -- drops in, stays 3 s, floats away; max 3
```

Banners: `UIAnim.dropIn(banner)` when one starts and `UIAnim.shine(banner)` while it shows.

### Step 10: reward screens and the Mutant Wheel reveal

Each screen is in section 8 and in clip `06`. The Mutant Wheel opens like a case (section 8.1 and clip `07`):

1. Make a window Frame with **ClipsDescendants** = true, a gold centre line Frame on top, and inside it a Frame
   named `Strip`.
2. Fill `Strip` with 40 cards, 92 × 108 pt each, 100 pt apart (card *n* at x = (n − 1) × 100). Each card has a
   black Frame named `Shade` covering it, BackgroundTransparency 1.
3. Ask the server first, then run the strip:

```lua
local result = App.request("Spin", {})                         -- the server picks the prize first
local cards = UIAnim.reelList(40, 34, result.tier, rollByShownOdds)
fillStrip(wheelUI.Strip, cards)                                -- your code: one card per entry
UIAnim.reel(wheelUI.Strip, 34, 100, { width = 92, onTick = playTick }).Completed:Wait()
UIAnim.prize(wheelUI.Strip.Card34, wheelUI.Strip:GetChildren())  -- the prize lifts and glows, the rest dim
```

`rollByShownOdds` must use the same odds the panel shows (45 / 27 / 16 / 8 / 3.2 / 0.7 / 0.09 / 0.01 %). Don't place rare cards
next to the prize to fake a near miss: kids play this, and it's the honest way.

Other reward pieces: `UIAnim.letters(banner.Letters, letterTemplate, "LEVEL 43!")` for LEVEL N!,
`UIAnim.flash(hitVignette)` for the hit flash, `UIAnim.health(bar.Fill, bar.Lag, hp / maxHp)` for health bars.

### Step 11: labels in the world and Press-E prompts

- World labels (board 07, section 11) are **BillboardGuis** with the same fonts, outlines and colours. Garden tags
  show only in the owner's lab, within 40 studs (`MaxDistance` = 40).
- Press-E prompts: set each **ProximityPrompt**'s `Style` to `Custom`, and draw your own prompt from
  `ProximityPromptService.PromptShown` (a round key with "E", or a tap circle on touch, plus icon and action in a
  pill). For hold prompts, `UIAnim.holdFill(key.Fill, prompt.HoldDuration)` fills the key.

### Step 11b: the splice animation

When a splice starts, the two parents are thrown into the Splicer; when it is opened, the core climbs through
the tier colours, the child bursts out and lands, and a tier card pops over it (`6_Specs/Splice_Animation.md`,
clip `7_Splice_Animation/Splice_Toss.mp4`). It runs in the world, on the client.

1. Put `SpliceToss` and `GlitchName` as ModuleScripts side by side in **ReplicatedStorage** (SpliceToss finds
   GlitchName next to itself).
2. Optional, for exact positions: add Attachments `SAM_PodL`, `SAM_PodR`, `SAM_Core` and `SAM_Top` to the
   Splicer (positions in `Splice_Animation.md` §2). Without them it works them out from the Splicer's size.
3. Hook it to the splice remotes:

```lua
local SpliceToss = require(game.ReplicatedStorage.SpliceToss)

-- StartSplice succeeded: throw the parents in (display copies; they are destroyed), then idle
local stopBrew
SpliceToss.tossIn({
	splicer = splicerModel, parentA = copyA, parentB = copyB,
	onDone = function() stopBrew = SpliceToss.brew(splicerModel) end,
})

-- ClaimSplice succeeded (OPEN): the climb, burst, landing and reveal
if stopBrew then stopBrew() end
local run = SpliceToss.open({
	splicer = splicerModel, child = childModel, tier = result.tier, bodyName = result.bodyName,
	power = result.power, bodyMutated = result.bodyMutated, lowEffects = settings.lowEffects,
	onDone = function(child) child.Parent = myGarden end,
})
-- a tap calls run.skip() (4x faster before the reveal, closes the card after 0.8 s); run.cancel() on reset
```

It respects Reduced Motion, and `lowEffects` turns off particles and the screen tear. Sound ids go in
`SpliceToss.DefaultSounds` (an empty id skips that sound).

### Step 12: test it

- Test tab → **Device**: pick a phone in landscape, and check that nothing covers the thumbstick or Jump.
- Try a small phone and a PC window: the UIScale from step 4 should keep everything readable.
- Turn on Reduced Motion in Roblox's settings: loops and shines should stop, and panels should simply fade.

### Still to fill in

The Specimen Crate and New Stock odds windows show `[x] %`, and the Prestige panel shows `[N]` and two bracketed
lines: put the real values there before release (`UI_Redesign.md` section 13). Names like "Night Wing" and "Mia"
and amounts like 1,254,320 are examples.

## The intro video

`3_Intro_Video/Intro_Revolution.mp4`: 1280 × 720, 24 fps, 21.6 s, with sound. It plays the 5 story cards of the
first-join intro and ends on the logo:

1. The Crater: "THE MUTANTS STARTED A REVOLUTION!"
2. Flying over the Feral Wilds: "Led by The Abomination, Feral mutants took over every island…"
3. The Splice Lab under its shield: "…except this one. The Splice Lab is the last safe place!"
4. The player's lab, Professor Helix: "Welcome, Splicer! Splice friendly mutants to make them stronger…"
5. Behind the player: "…then lead them into the Wilds and win our islands back!"

`Intro_Storyboard.png` shows the 5 cards on one page. The two Professor Helix portraits (smiling and talking, 720 ×
720, transparent) are for the in-game version.

There are three ways to use it:

**A. As the guide for a live in-game cutscene (best).** Build the intro as a camera cutscene, following
`6_Specs/Story_and_Intro.md` section 4: it gives every camera position, the text, the timings, the sounds and the
Skip button. Match the video. A live cutscene is sharper, shows the player's own avatar and lab, and costs
nothing to load.

**B. Play the video itself in game.** Upload the MP4 to Roblox as a video asset. Video uploads have their own
account and size rules, so check Creator Hub's upload page first. Then play it once, on the first join, in the
`Fade` ScreenGui:

```lua
local video = Instance.new("VideoFrame")
video.Size = UDim2.fromScale(1, 1)
video.BackgroundColor3 = Color3.new(0, 0, 0)
video.Video = "rbxassetid://YOUR_VIDEO_ID"
video.Parent = playerGui.Fade

local skip = Instance.new("TextButton")   -- style it like the other buttons: 120 × 48, top right
skip.Text = "SKIP"
skip.Size = UDim2.new(0, 120, 0, 48)
skip.AnchorPoint = Vector2.new(1, 0)
skip.Position = UDim2.new(1, -16, 0, 16)
skip.Parent = video

local finished = false
local function finish()
	if finished then return end
	finished = true
	video:Destroy()
	App.request("FinishIntro", {})   -- the server saves story.intro = true (Story_and_Intro.md 6.2)
end
skip.Activated:Connect(finish)
video.Ended:Connect(finish)
video:Play()
```

Only play it when the player's save says the intro hasn't been seen, and freeze the character while it plays.

**C. As a trailer.** Post it on YouTube, TikTok or the group page to show what the game is about.

## Notes

- The pictures and clips were made from the design canvas in a browser. Titles use Titan One and body text
  Fredoka. In Roblox you may end up with Fredoka One everywhere, so text will look a little different.
- `UIAnim.lua` was tested in plain Luau against a stand-in for the Roblox classes it uses (52 checks). It has not
  been run in Studio yet, so try each animation once as you hook it up.
- `SpliceToss.lua` was run frame by frame in plain Luau against a stand-in for the Roblox world: every tier,
  plain and by body mutation, skip, cancel, low effects, reduced motion, a rotated plot and a Splicer with and
  without attachments (52 runs, no errors or leftovers). It has not been run in Studio yet either.
- The canvas, the pictures and the spec agree. If you change a value, change it in `UI_Redesign.md` so the next
  person builds from the right number.
