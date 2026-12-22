"""Write ../VFX.md from the effect data (make_vfx_data.py) plus the fixed sections below.

    python3 make_vfx_md.py
"""
import glob
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_vfx_data as D  # noqa: E402

ROOT = D.ROOT


def seqtxt(s):
    vals = [v for _, v in s]
    if len(set(vals)) == 1:
        return "%g" % vals[0]
    return " -> ".join("%g" % v for v in vals)


def coltxt(c):
    if isinstance(c, str):
        return c
    vals = [v for _, v in c]
    if len(set(vals)) == 1:
        return vals[0]
    return " -> ".join(vals)


def rng(r):
    return "%g" % r[0] if r[0] == r[1] else "%g to %g" % (r[0], r[1])


def tex(t):
    return "`%s`" % os.path.basename(t)


def layer_line(L):
    t = L.get("type")
    if t == "ParticleEmitter":
        c = L["count"]
        if "burst" in c["High"]:
            cnt = "burst %s/%s/%s" % (c["High"]["burst"], c["Medium"]["burst"], c["Low"]["burst"])
        else:
            cnt = ""
        if "rate" in c["High"]:
            cnt += ("; " if cnt else "") + "rate %g/%g/%g per s" % (c["High"]["rate"], c["Medium"]["rate"], c["Low"]["rate"])
        bits = ["**%s** (particles): %s" % (L["name"], tex(L["Texture"]))]
        if "FlipbookLayout" in L:
            fb = "%s %s" % (L["FlipbookLayout"], L["FlipbookMode"])
            if "FlipbookFramerate" in L:
                fb += " %s fps" % rng(L["FlipbookFramerate"])
            bits.append(fb)
        bits += [cnt + " (High/Med/Low)", "life %s s" % rng(L["Lifetime"])]
        if L["Speed"] != [0, 0] and L["Speed"] != [0.01, 0.01]:
            bits.append("speed %s" % rng(L["Speed"]))
        bits.append("size %s" % seqtxt(L["Size"]))
        bits.append("transp %s" % seqtxt(L["Transparency"]))
        bits.append("colour %s" % coltxt(L["Color"]))
        if L["LightEmission"]:
            bits.append("light %g" % L["LightEmission"])
        if L.get("LockedToPart") and L.get("Orientation") == "VelocityPerpendicular":
            bits.append("flat on the ground")
        elif L["Orientation"] != "FacingCamera":
            bits.append(L["Orientation"])
        if L["Shape"] != "Box":
            bits.append("shape %s" % L["Shape"])
        if L["Drag"]:
            bits.append("drag %g" % L["Drag"])
        if any(L["Acceleration"]):
            bits.append("accel %s" % ",".join("%g" % a for a in L["Acceleration"]))
        if L["RotSpeed"] != [0, 0]:
            bits.append("rotspeed %s" % rng(L["RotSpeed"]))
        if L["Rotation"] != [0, 360]:
            bits.append("rotation %s" % rng(L["Rotation"]))
        if L["EmissionDirection"] != "Top":
            bits.append("emit %s" % L["EmissionDirection"])
        if L["SpreadAngle"] not in ([180, 180], [0, 0]):
            bits.append("spread %g" % L["SpreadAngle"][0])
        if "Squash" in L:
            bits.append("squash %s" % seqtxt(L["Squash"]))
        if L.get("LockedToPart") and L.get("Orientation") != "VelocityPerpendicular":
            bits.append("locked to part")
        s = " · ".join(bits)
        if L.get("note"):
            s += ". *%s*" % L["note"]
        return s
    if t == "Beam":
        s = "**%s** (Beam): %s · width %g -> %g · colour %s · light %g · %s" % (
            L["name"], tex(L["Texture"]), L["Width0"], L["Width1"], coltxt(L["Color"]), L["LightEmission"],
            L["TextureMode"])
        if L["TextureSpeed"]:
            s += " · TextureSpeed %g, TextureLength %g" % (L["TextureSpeed"], L["TextureLength"])
        if L["CurveSize0"] or L["CurveSize1"]:
            s += " · CurveSize %g / %g" % (L["CurveSize0"], L["CurveSize1"])
        s += " · segments %d" % L["Segments"]
        if L.get("lifetime"):
            s += " · lives %g s" % L["lifetime"]
        if L.get("note"):
            s += ". *%s*" % L["note"]
        return s
    if t == "Trail":
        s = "**%s** (Trail): %s · lifetime %g · colour %s · light %g · %s" % (
            L["name"], tex(L["Texture"]), L["Lifetime"], coltxt(L["Color"]), L["LightEmission"], L["attachments"])
        if L.get("note"):
            s += ". *%s*" % L["note"]
        return s
    if t == "PointLight":
        return "**Light** (PointLight): %s, brightness %g, range %g%s. *%s*" % (
            L["Color"], L["Brightness"], L["Range"], (", %g s" % L["time"]) if L["time"] else "", L["note"])
    if t == "Highlight":
        s = "**Highlight**: fill %s at %g, outline %g" % (L["FillColor"], L["FillTransparency"], L["OutlineTransparency"])
        if L["time"]:
            s += ", %g s" % L["time"]
        return s + (". *%s*" % L["note"] if L.get("note") else "")
    if t == "Mesh":
        return "**%s** (mesh): `%s`. *%s*" % (L["name"], L["file"], L["note"])
    if t == "GroundDecal":
        return "**%s** (ground decal): %s · %s · %s s · colour %s. *%s*" % (
            L["name"], tex(L["Texture"]), L["size"], L["lifetime"], L["Color3"], L["note"])
    if t == "Effect":
        return "**+ %s**: %s" % (L["name"], L["note"])
    if t == "Telegraph":
        return ("**Telegraph**: outline `%s`, fill `%s`; colour-blind `%s` / `%s`. %s. Timing: %s. Grow: %s. %s." % (
            os.path.basename(L["outline"]), os.path.basename(L["fill"]), os.path.basename(L["outline_cb"]),
            os.path.basename(L["fill_cb"]), L["parts"], L["timing"], L["grow"], L["colourBlind"]))
    if t == "Billboard":
        cols = ", ".join("%s %s" % (k, v) for k, v in L["colors"].items())
        return ("**Number** (BillboardGui, pool %d): font %s, %s, offset %s, AlwaysOnTop, MaxDistance %d. %s. "
                "Colours: %s. %s. %s." % (L["pool"], L["font"], L["size"], L["StudsOffset"], L["MaxDistance"],
                                          L["anim"], cols, L["stroke"], L["numbers"]))
    if t == "Ghost":
        return "**Afterimages** x%d: %s" % (L["count"], L["note"])
    if t == "Texture":
        return "**Floor texture**: `%s`, %d studs per tile. *%s*" % (os.path.basename(L["Texture"]), L["StudsPerTileU"],
                                                                     L["note"])
    if t == "Atmosphere":
        return "**Atmosphere**: Density %g, Haze %g, Color %s, %s" % (L["Density"], L["Haze"], L["Color"], L["tween"])
    if t == "Recolor":
        return "**Recolour**: %s" % L["note"]
    return "**%s**: %s" % (t, L)


HEAD = """# Update 3: VFX library (for the code session)

Effects for the mutant attacks, hits, calm-downs, the 20 Essence abilities, the bosses and the Monster Arena.
Everything here is original art made for this game (maths, noise and hand-drawn shapes). The feel of the abilities
follows the owner's spec; no names, textures or designs are copied from any game.

The numbers below are also in **`vfx_data.json`** (same ids, machine-readable). Build the effects from that file or
from this page; they say the same thing.

## 1. What is in this folder

| Folder | What | Count |
|---|---|---|
| `textures/` | Particle sprites, flipbooks, beam strips and decals (PNG with alpha) | %(n_tex)d |
| `telegraphs/` | Boss telegraph decals: Circle, Ring, Line, Cone90, Cone60; outline + fill; red and colour-blind (`_CB`) | %(n_tg)d |
| `hazards/` | Pool decals (fire, ice, acid) and tileable floors (fire, ice, acid, lava) | %(n_hz)d |
| `fbx/VFX_Projectiles/` | Proj_Fireball, Proj_Meteor, Proj_IceSpike, Proj_AcidOrb, Proj_WaterOrb, Proj_Spike, Proj_WebBall | 7 |
| `fbx/VFX_Boss/` | WeakPoint_Feral, WeakPoint_Frozen, WeakPoint_Abyss, Aura_Enrage | 4 |
| `fbx/VFX_Orbs/` | Orb_Fire, Orb_Lightning, Orb_Water, Orb_Acid (shop display and the orb by the player's hand) | 4 |
| `icons/abilities/` | `Icon_<Essence>_<1-5>` (20) | 20 |
| `icons/essences/` | `Icon_Essence_<Essence>` (4) | 4 |
| `icons/mastery/` | `Icon_Mastery_<15/30/45/60>`: the badge for each unlock step, with its key | 4 |
| `icons/attacks/` | `Icon_Attack_<Type>`: the 12 MutantAttackTypes, for the Stats and Index UI | 12 |
| `previews/` | Labelled sheets of everything, mesh renders, and `VFX_Montage.mp4` (every ability, mocked in 2D) | |
| `tools/` | The scripts that made all of it (Python + numpy + PIL; icons with a headless browser) | |
| `vfx_data.json` | Every effect: layers, numbers per quality, sounds, camera shake, Reduced Motion | %(n_fx)d effects |

## 2. Rules for every effect

- **Upload** each PNG once as a Decal/Image asset and keep a table `VfxTextures[name] = "rbxassetid://..."`. The
  meshes import with the same FBX pipeline as earlier packs; run `ImportFixup.lua`
  (`9_Earlier_Packs/Walk_Animations/4_Tools/`) once after import (`__Neon_` parts become
  Neon, `__Glass_<Colour>_<NN>` parts become Glass with Transparency NN/100).
- **Pool everything** (emitters, beams, projectile meshes, decal parts, damage numbers). No `Instance.new` in a hit.
  Pre-make the effect templates in `ReplicatedStorage.VFX`, clone them into pools on join.
- **Client only.** The server sends "effect id + position/target + size"; every client draws it. Hits and damage
  stay on the server.
- **LOD:** full effects only within 120 studs of the camera (LOD0). From 120 to 250 studs: only beams, projectile
  meshes and the hit flash. Past 250 studs: nothing. Damage numbers have `MaxDistance` 120.
- **Quality caps** (alive particles per emitter): **High 120 / Medium 40 / Low 10**. Every emitter below has its
  burst or rate for High / Medium / Low, already checked against these caps (alive = burst + rate x max lifetime).
  Use the player's graphics quality (or the game's Performance mode from Update 2: Performance mode = Low).
- **Reduced Motion** (Settings toggle): no camera shake, no light flashes, particles x0.5, plus the change listed
  for each effect. **No effect ever flashes or covers the whole screen.**
- **Camera shake** only for the local player's own abilities and for boss events: offset the camera by a decaying
  random vector (amplitude in studs, `frequency` Hz, over `duration` s). Never for pets or other players.
- **Flat particles** (marked "flat on the ground"): `Orientation = VelocityPerpendicular`, `EmissionDirection =
  Top`, `Speed = 0.01`, `SpreadAngle = 0`, `LockedToPart = true`, on a level part. Then the sprite lies on the
  ground (rings, cracks, splats, summon circles).
- **Flipbooks:** 4x4 grids of 256 px cells in a 1024 px image; set `FlipbookLayout = Grid4x4`. OneShot flipbooks
  play once over the particle's lifetime; Loop uses `FlipbookFramerate`.
- **Beams:** the texture's X axis runs along the beam (left edge at Attachment0, right edge at Attachment1).
  The long strip textures (`*Beam*`) are only for Beams and Trails. Roblox draws every particle on a square, so all
  particle textures here are square (thin shapes such as `VFX_SparkStreak` sit inside a square image).
- **Tinting:** most textures are white or grey; `Color` tints them. Coloured textures (use Color white):
  `VFX_Fire_4x4`, `VFX_TongueBeam`, `VFX_IceShard`, `VFX_GroundCrack` (dark), all `HZ_*` hazards and the red
  telegraphs.
- **Flames:** `VFX_Fire_4x4` and `VFX_FireMask_4x4` point up. Keep Rotation between -10 and 10 for standing
  flames; use a random rotation only for blasts and trails.
- **Mutant sizes:** mutant attack effects are sized for a 4-stud mutant. Multiply Size, Speed and Shape radius by
  (mutant height / 4); giants and bosses use the same effects scaled up.
- **Attachments (mutants):** `2_Mutant_Animations/data/_index/<Body>.json` (key `attach`) gives `Mouth`, `HeadTop`,
  `Chest`, `HitCentre`, `FeetCentre`, `ClawL`, `ClawR`, `TailTip`, `Stinger`, `Spinner` (not every body has all).
  Hit effects go on the target's `HitCentre`; Tongue beam and bites on `Mouth`; Web shots on `Spinner` (else
  `Mouth`); Strike on `Stinger` (else `Mouth`); claw marks on `ClawL`/`ClawR`; slams, dust and ground rings on
  `FeetCentre`; Electric on `Chest`; Spikes on `TailTip` (else `Chest`); Sword trails on the blade prop.
- **Attachments (player):** Player abilities use `RightHand`/`LeftHand` attachments
  (`RightGripAttachment`), and the cast markers in `6_Player_Animations/` (`Release`, `Hit`, `End`).
- **Hit-stop** (0.05 s) and knockback are gameplay (the spec); the matching effects are `Hit_Flash` and
  `Knockback_Puff`.

## 3. Boss telegraphs (spec 5)

Two flat parts on the ground per telegraph, each with a Decal on its Top face: the **outline** (whole danger area,
appears at once) and the **fill** (grows during the wind-up, 0.8-1.2 s from the boss config). At the hit, the fill
goes solid for 0.06 s, then both fade out in 0.15 s.

| Shape | Image | How the fill grows |
|---|---|---|
| Circle | `TG_Circle_*` 512 x 512 | scale about the centre, 0 -> full |
| Ring (donut, safe middle = 45%% of the radius) | `TG_Ring_*` 512 x 512 | full size; Decal.Transparency 0.9 -> 0.35 |
| Line (charge path) | `TG_Line_*` 256 x 1024, far end at the top, chevrons point that way | from the start edge to the far end |
| Cone 90 / Cone 60 | `TG_Cone90_*` 724 x 512, `TG_Cone60_*` 512 x 512; apex at the bottom centre, radius = image height | scale about the apex |

Colour-blind mode (a Settings toggle) swaps every telegraph to its `_CB` texture: yellow and white stripes with a
dark edge, readable without red.

## 4. Meshes

| Mesh | Size (studs) | Pivot | Use |
|---|---|---|---|
| Proj_Fireball | 0.9 x 1.6 x 0.9 | centre; flies -Z | Blaze Shot, Blaze Barrage (x0.7), fire bosses |
| Proj_Meteor | 5.5 across | centre; leading face -Z | Inferno Meteor, boss meteor drops |
| Proj_IceSpike | 0.6 x 2.6 | centre; points -Z | Ice Spikes (stand them up), Frost bosses, frost pistols |
| Proj_AcidOrb | 1.0 x 1.7 | centre; flies -Z | Acid Spit, acid bosses |
| Proj_WaterOrb | 1.3 across | centre | Water Orbs, Water Whip tip, bubble pistols |
| Proj_Spike | 0.3 x 1.5 | centre; points -Z | Spike volleys (mutants and bosses) |
| Proj_WebBall | 1.3 across | centre | Web shots |
| WeakPoint_Feral / _Frozen / _Abyss | 2.6 wide x 1.9 tall / 2.4 x 3.0 / 2.4 x 2.5 | bottom; glow up | weld 2-4 onto each boss, up = out of the skin; scale with the boss |
| Aura_Enrage | 10 across | centre | boss enrage shell: Material ForceField, scale 1.2 x boss |
| Orb_Fire / _Lightning / _Water / _Acid | 1.4 across | centre | Essence Shop display, the orb floating by the hand |

All meshes are small and cheap (124 to 1,840 triangles). Neon parts glow on their own; add the listed emitters.

## 5. Icons

All icons are 512 x 512 PNG with transparent corners, bold enough to read at 64 px and 40 px
(`previews/Sheet_Icons_PhoneSize.png`). The UI puts the key (Z X C V F) and the cooldown sweep on top of the
ability icons; the icons do not include them.

| Key | Fire | Lightning | Water | Acid |
|---|---|---|---|---|
%(icon_rows)s

Mastery badges show the key that unlocks at that step: `Icon_Mastery_15` (X, bronze), `_30` (C, silver), `_45` (V,
gold), `_60` (F, prismatic). Attack-type icons: `Icon_Attack_<Sword|Tongue|Web|ClawBite|Strike|Pincer|Dive|Ram|
Electric|Slam|Spikes|Default>`.

## 6. Effects

Each effect lists its layers. Counts are **High / Medium / Low**. Sizes are in studs. "Sound" is a short brief for
the sound designer (no files in this pack).
"""


def main():
    data = D.main()
    n_tex = len(glob.glob(os.path.join(ROOT, "textures", "*.png")))
    n_tg = len(glob.glob(os.path.join(ROOT, "telegraphs", "*.png")))
    n_hz = len(glob.glob(os.path.join(ROOT, "hazards", "*.png")))
    names = {e: n for e, n in D.__dict__.get("ABIL_NAMES", {}).items()}
    import json
    nm = json.load(open(os.path.join(os.path.dirname(__file__), "_icon_names.json")))["abilities"]
    rows = []
    for i, key in enumerate("ZXCVF"):
        cells = ["%s (%d)" % (key, [0, 15, 30, 45, 60][i])]
        for e in ("Fire", "Lightning", "Water", "Acid"):
            cells.append("`Icon_%s_%d` %s" % (e, i + 1, nm["%s_%d" % (e, i + 1)]))
        rows.append("| " + " | ".join(cells) + " |")
    out = [HEAD % dict(n_tex=n_tex, n_tg=n_tg, n_hz=n_hz, n_fx=len(data["effects"]), icon_rows="\n".join(rows))]
    cats = [("Combat", "6.1 Combat feedback (every fight)"), ("MutantAttack", "6.2 Mutant attack types (spec 4)"),
            ("Essence", "6.3 Essence abilities (spec 7 and 10)"), ("Boss", "6.4 Bosses (spec 5)"),
            ("Arena", "6.5 Monster Arena (spec 8)")]
    for cat, title in cats:
        out.append("\n### %s\n" % title)
        for eid, e in data["effects"].items():
            if e["category"] != cat:
                continue
            out.append("#### `%s`: %s\n" % (eid, e["title"]))
            line = []
            if e.get("trigger"):
                line.append("*When:* %s." % e["trigger"])
            if e.get("sizes"):
                line.append("*Size:* %s" % e["sizes"])
            if e.get("note"):
                line.append("*Note:* %s." % e["note"])
            out.append(" ".join(line) + "\n")
            for L in e["layers"]:
                out.append("- " + layer_line(L))
            sh = e.get("cameraShake")
            out.append("- *Sound:* %s. *Camera shake:* %s. *Reduced Motion:* %s\n" % (
                e["sound"], ("%g studs, %g s, %g Hz" % (sh["amplitude"], sh["duration"], sh["frequency"])) if sh else "none",
                e["reducedMotion"]))
    # texture list
    used = {}
    for eid, e in data["effects"].items():
        for L in e["layers"]:
            for k in ("Texture", "outline", "fill"):
                if isinstance(L.get(k), str) and L[k].endswith(".png"):
                    used.setdefault(os.path.basename(L[k]), set()).add(eid)
    out.append("\n## 7. Texture list\n")
    out.append("| Texture | Size | Kind | Used by |\n|---|---|---|---|")
    for folder in ("textures", "telegraphs", "hazards"):
        for p in sorted(glob.glob(os.path.join(ROOT, folder, "*.png"))):
            b = os.path.basename(p)
            im = Image.open(p)
            n = os.path.splitext(b)[0]
            kind = ("flipbook 4x4" if "_4x4" in n else "beam strip" if "Beam" in n else "telegraph decal" if folder == "telegraphs"
                    else "pool decal" if "Pool" in n else "tileable floor" if "Tile" in n else "sprite / decal")
            u = sorted(used.get(b, []))
            if folder == "telegraphs":
                u = ["Telegraph_*"]
            out.append("| `%s/%s` | %d x %d | %s | %s |" % (folder, b, im.width, im.height, kind,
                                                            ", ".join(u[:6]) + (" ..." if len(u) > 6 else "") or "spare"))
    out.append("\n## 8. Remaking or changing the art\n")
    out.append("All of it is made by the scripts in `tools/` (run from that folder):\n\n"
               "```\npython3 make_textures.py      # textures/\npython3 make_decals.py        # telegraphs/ and hazards/\n"
               "python3 make_icons.py && node render_icons.js   # icons/ (needs Node + Playwright)\n"
               "python3 make_vfx_data.py      # vfx_data.json (checks the particle caps and file paths)\n"
               "python3 make_vfx_md.py        # this page\npython3 sheets.py all && python3 make_montage.py   # previews/\n"
               "```\n\nThe meshes are built by the shared Blender kit: `blender/sam/models_u3_vfx.py` "
               "(`python build.py --modules u3_vfx --render`).\n")
    with open(os.path.join(ROOT, "VFX.md"), "w") as fh:
        fh.write("\n".join(out))
    print("wrote VFX.md")


if __name__ == "__main__":
    main()
