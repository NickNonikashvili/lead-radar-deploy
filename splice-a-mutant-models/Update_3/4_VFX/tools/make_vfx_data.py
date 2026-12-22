"""Update 3 VFX data: every effect's layers and numbers -> ../vfx_data.json and the effect tables in ../VFX.md.

    python3 make_vfx_data.py

Property names and value forms follow Roblox (ParticleEmitter, Beam, Trail, Highlight, PointLight, Decal):
  NumberRange [min, max]; NumberSequence [[time, value], ...]; ColorSequence [[time, "#RRGGBB"], ...];
  Vector2 / Vector3 as arrays; enums as their item names ("Grid4x4", "OneShot", "VelocityPerpendicular").
Counts: `burst` = ParticleEmitter:Emit(n) once; `rate` = Rate while the effect runs. Both are given per quality
(High / Medium / Low) and checked here against the caps: alive particles per emitter <= 120 / 40 / 10.
"""
import json
import math
import os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CAPS = {"High": 120, "Medium": 40, "Low": 10}
QSCALE = {"High": 1.0, "Medium": 0.33, "Low": 0.08}

# colours
FIRE = ["#FFF1B0", "#FFD23F", "#FF7A1A", "#C2260B"]
LIGHT = ["#FFFFFF", "#FFE83D", "#7FDBFF"]
WATER = ["#FFFFFF", "#BDF4FF", "#3DA9FF", "#1F6FD0"]
ACID = ["#E2FFB0", "#86FF3D", "#3FA81E", "#0E4A2B"]

T = "textures/"
TG = "telegraphs/"
HZ = "hazards/"


def seq(*pairs):
    return [[round(t, 3), round(v, 3)] for t, v in pairs]


def cseq(*pairs):
    return [[round(t, 3), c] for t, c in pairs]


def fade(a=0.0, b=1.0, hold=0.6):
    return seq((0, a), (hold, a + (b - a) * 0.35), (1, b))


def pe(name, tex, burst=0, rate=0, life=(0.4, 0.6), speed=(0, 0), size=None, transp=None, color="#FFFFFF",
       light=0.0, rot=(0, 360), rotspeed=(0, 0), drag=0.0, accel=(0, 0, 0), spread=(180, 180), shape="Box",
       shape_style="Volume", direction="Top", orient="FacingCamera", flip=None, flip_fps=None, flip_mode=None,
       squash=None, zoffset=0.0, lock=False, note="", min_count=1, flat=False):
    """One ParticleEmitter layer. `flat=True` makes it lie flat on the ground (see VFX.md, 'flat particles')."""
    d = {"type": "ParticleEmitter", "name": name, "Texture": tex}
    d["count"] = {}
    for q, s in QSCALE.items():
        c = {}
        if burst:
            c["burst"] = max(min_count, int(round(burst * s))) if s < 1 else burst
        if rate:
            c["rate"] = max(1, round(rate * s, 1)) if s < 1 else rate
        d["count"][q] = c
    d["Lifetime"] = list(life)
    d["Speed"] = list(speed)
    d["Size"] = size or seq((0, 1), (1, 1))
    d["Transparency"] = transp or fade()
    d["Color"] = color if isinstance(color, list) else cseq((0, color), (1, color))
    d["LightEmission"] = light
    d["Rotation"] = list(rot)
    d["RotSpeed"] = list(rotspeed)
    d["Drag"] = drag
    d["Acceleration"] = list(accel)
    d["SpreadAngle"] = list(spread)
    d["Shape"] = shape
    d["ShapeStyle"] = shape_style
    d["EmissionDirection"] = direction
    d["Orientation"] = orient
    if flat:
        d["Orientation"] = "VelocityPerpendicular"
        d["EmissionDirection"] = "Top"
        d["Speed"] = [0.01, 0.01]
        d["SpreadAngle"] = [0, 0]
        d["Acceleration"] = [0, 0, 0]
        d["LockedToPart"] = True
    if flip:
        d["FlipbookLayout"] = flip
        d["FlipbookMode"] = flip_mode or "OneShot"
        if flip_fps:
            d["FlipbookFramerate"] = list(flip_fps)
    if squash:
        d["Squash"] = squash
    if zoffset:
        d["ZOffset"] = zoffset
    if lock:
        d["LockedToPart"] = True
    if note:
        d["note"] = note
    return d


def beam(name, tex, width=(1, 1), color="#FFFFFF", light=1.0, transp=None, mode="Stretch", length=1.0, speed=0.0,
         segments=10, curve=(0, 0), face_camera=True, life=None, note=""):
    d = {"type": "Beam", "name": name, "Texture": tex, "Width0": width[0], "Width1": width[1],
         "Color": color if isinstance(color, list) else cseq((0, color), (1, color)), "LightEmission": light,
         "Transparency": transp or seq((0, 0), (1, 0)), "TextureMode": mode, "TextureLength": length,
         "TextureSpeed": speed, "Segments": segments, "CurveSize0": curve[0], "CurveSize1": curve[1],
         "FaceCamera": face_camera}
    if life:
        d["lifetime"] = life
    if note:
        d["note"] = note
    return d


def trail(name, tex, life=0.2, width=1.0, color="#FFFFFF", light=0.8, transp=None, note=""):
    d = {"type": "Trail", "name": name, "Texture": tex, "Lifetime": life, "WidthScale": seq((0, 1), (1, 0)),
         "Color": color if isinstance(color, list) else cseq((0, color), (1, color)), "LightEmission": light,
         "Transparency": transp or seq((0, 0.1), (1, 1)), "FaceCamera": True, "MinLength": 0.05,
         "attachments": "two attachments %s studs apart across the moving part" % width}
    if note:
        d["note"] = note
    return d


def light(color, brightness, rng, time, note=""):
    return {"type": "PointLight", "Color": color, "Brightness": brightness, "Range": rng, "Shadows": False,
            "time": time, "note": note or "tween Brightness to 0 over `time` s"}


def mesh(name, file, note=""):
    return {"type": "Mesh", "name": name, "file": file, "note": note}


def decal(name, tex, size, life, color="#FFFFFF", note=""):
    return {"type": "GroundDecal", "name": name, "Texture": tex, "size": size, "lifetime": life, "Color3": color,
            "note": note or "flat Part (Transparency 1, CanCollide/CanQuery/CanTouch false) with a Decal on Top; "
                            "fade Decal.Transparency 0 -> 1 over the last 30%"}


def highlight(color, fill, time, outline=1.0, note=""):
    return {"type": "Highlight", "FillColor": color, "FillTransparency": fill, "OutlineColor": color,
            "OutlineTransparency": outline, "DepthMode": "Occluded", "time": time, "note": note}


def shake(amp, dur, freq=18):
    return {"amplitude": amp, "duration": dur, "frequency": freq}


def fx(cat, title, layers, sound, shake_=None, reduced="", trigger="", sizes="", **extra):
    d = {"category": cat, "title": title, "trigger": trigger, "layers": layers, "sound": sound,
         "cameraShake": shake_, "reducedMotion": reduced or "Particles x0.5, no camera shake, no light flash."}
    if sizes:
        d["sizes"] = sizes
    d.update(extra)
    return d


# shared building blocks ------------------------------------------------------------------------------
def hitstar(color="#FFFFFF", size=3.0):
    return pe("HitStar", T + "VFX_HitStar.png", burst=1, life=(0.12, 0.14), size=seq((0, size * 0.6), (1, size * 1.4)),
              transp=seq((0, 0), (0.6, 0.2), (1, 1)), color=color, light=1, rot=(0, 360), zoffset=1.5)


def sparks(color, n=8, speed=(12, 20), size=0.5):
    return pe("Sparks", T + "VFX_SparkStreak.png", burst=n, life=(0.18, 0.32), speed=speed,
              size=seq((0, size), (1, 0.05)), transp=seq((0, 0), (1, 1)), color=color, light=1, drag=6,
              spread=(180, 180), shape="Sphere", orient="VelocityParallel")


def dust(n=5, size=(1.5, 3.5), color="#C9BFAE"):
    return pe("Dust", T + "VFX_Smoke_4x4.png", burst=n, life=(0.45, 0.65), speed=(4, 8),
              size=seq((0, size[0]), (1, size[1])), transp=seq((0, 0.35), (1, 1)), color=color, light=0, drag=4,
              spread=(90, 90), shape="Disc", direction="Top", flip="Grid4x4", flip_mode="OneShot", rot=(0, 360),
              rotspeed=(-40, 40))


def ring(color, s0, s1, life=0.35, light_=1.0, tex="VFX_Shockwave.png"):
    return pe("GroundRing", T + tex, burst=1, life=(life, life), size=seq((0, s0), (1, s1)),
              transp=seq((0, 0.1), (0.7, 0.5), (1, 1)), color=color, light=light_, rot=(0, 0), flat=True)


EFFECTS = {}

# ------------------------------------------------------------------ combat feedback
EFFECTS["Hit_Flash"] = fx(
    "Combat", "Hit flash on the target (every hit)",
    [highlight("#FFFFFF", 0.35, 0.12, note="Pool at most 8 Highlights per client (Roblox draws only 31); tween "
                                           "FillTransparency 0.35 -> 1 over 0.12 s, then park the Highlight."),
     hitstar(), sparks("#FFFFFF", 6)],
    "short soft smack; pitch up 5% per combo hit", None,
    "Highlight at 0.6 only, no star or sparks.", trigger="the `Hit` marker of any attack animation")
EFFECTS["Knockback_Puff"] = fx(
    "Combat", "Dust puff at the feet when a target is knocked back",
    [dust(5), dust(3, (1, 2.4))],
    "light whoosh + scuff", None, "One puff of 2 particles.", trigger="when the knockback starts")
EFFECTS["Death_Dissolve"] = fx(
    "Combat", "Calm-down dissolve: the monster falls asleep and fades into soft sparkles (never called a 'death' "
              "in player text)",
    [pe("Sparkles", T + "VFX_Mote.png", burst=30, life=(0.8, 1.3), speed=(1, 3), size=seq((0, 0.6), (1, 0.1)),
        transp=seq((0, 0), (1, 1)), color="#BDF4FF", light=1, accel=(0, 6, 0), shape="Box",
        note="Shape Box sized to the model's bounding box; Color = the mutant's main colour"),
     pe("DissolveCard", T + "VFX_Dissolve_4x4.png", burst=1, life=(0.8, 0.8), size=seq((0, 4), (1, 4.5)),
        transp=seq((0, 0.2), (1, 0.6)), color="#FFFFFF", light=0.6, rot=(0, 0), flip="Grid4x4", flip_mode="OneShot",
        note="Size = model height; optional, it reads best on small monsters"),
     ring("#BDF4FF", 2, 6, 0.6, 0.8, "VFX_RingThin.png")],
    "soft chime going down + small 'poof'", None,
    "Fade the parts only (Transparency 0 -> 1 over 0.8 s) with 5 sparkles.",
    trigger="the end of the Death animation (it ends lying still): fade all parts 0 -> 1 over 0.8 s with the sparkles")
EFFECTS["DamageNumber_Pop"] = fx(
    "Combat", "Damage number (pooled BillboardGui, 20 per client)",
    [{"type": "Billboard", "pool": 20, "font": "FredokaOne (Enum.Font.FredokaOne)", "size": "UDim2 4 x 2 studs",
      "StudsOffset": [0, 2.5, 0], "AlwaysOnTop": True, "MaxDistance": 120,
      "anim": "TextLabel scale 0 -> 1.25 in 0.08 s (Back out) -> 1.0 in 0.08 s; rise 3 studs and fade over 0.6 s; "
              "random X offset +-1 stud",
      "colors": {"normal": "#FFFFFF", "crit_or_weakpoint": "#FFD23F", "essence": "essence main colour",
                 "poison_tick": "#86FF3D (70% size)", "pet": "#BDF4FF (80% size)", "player_hurt": "#FF5B5B"},
      "stroke": "UIStroke 2 px #14121C", "numbers": "short form: 1.2K, 3.4M, 5.6B"}],
    "none (the hit sound covers it)", None, "No scale pop: fade in place, rise 1 stud.",
    trigger="every damage event on the client that sees it (merge hits on the same target within 0.1 s)")
EFFECTS["Poison_Tick"] = fx(
    "Combat", "Poison damage over time (Strike attacks, Acid essence)",
    [pe("PoisonBubbles", T + "VFX_AcidBubble_4x4.png", rate=6, life=(0.5, 0.7), speed=(1, 2),
        size=seq((0, 0.6), (1, 0.9)), transp=seq((0, 0.1), (1, 0.6)), color="#86FF3D", light=0.4,
        accel=(0, 2, 0), shape="Box", flip="Grid4x4", flip_mode="OneShot", lock=True),
     highlight("#86FF3D", 0.85, 0, outline=0.4, note="while poisoned; outline green")],
    "tiny fizz on each tick", None, "Outline only, no bubbles.", trigger="while the DoT runs")
EFFECTS["Slow_Debuff"] = fx(
    "Combat", "Web slow (-30% for 2 s)",
    [decal("WebSplat", T + "VFX_WebSplat.png", "1.6 x target width", 2.0, "#F4F4FF"),
     pe("WebBits", T + "VFX_WebSplat.png", burst=3, life=(2.0, 2.0), size=seq((0, 1.5), (1, 1.5)),
        transp=seq((0, 0.2), (0.85, 0.3), (1, 1)), color="#F4F4FF", rot=(-40, 40), lock=True, shape="Box"),
     highlight("#D8DEE6", 0.7, 0, note="while slowed")],
    "sticky stretch", None, "Decal only.", trigger="when a Web hit lands")

# ------------------------------------------------------------------ the 12 mutant attack types
MUT_SIZE_NOTE = "Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4)."
EFFECTS["Atk_Default"] = fx(
    "MutantAttack", "Headbutt / body slam (Default)",
    [hitstar("#FFFFFF", 2.6), dust(4), sparks("#FFF4DC", 5)],
    "cartoon 'bonk' thump", None, trigger="Attack1 / Attack2 `Hit` marker", sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_ClawBite"] = fx(
    "MutantAttack", "Claw swipe + bite lunge (ClawBite)",
    [pe("ClawMarks", T + "VFX_SparkStreak.png", burst=3, life=(0.16, 0.2), size=seq((0, 2.6), (1, 2.2)),
        transp=seq((0, 0), (0.5, 0.2), (1, 1)), color=cseq((0, "#FFFFFF"), (1, "#FF5B5B")), light=1,
        rot=(-38, -32), squash=seq((0, -0.4), (1, -0.4)), shape="Box", zoffset=1.5,
        note="spawn 3 marks side by side 0.5 studs apart (Attack1 = claws)"),
     pe("BiteSnap", T + "VFX_HitStar.png", burst=1, life=(0.1, 0.12), size=seq((0, 1.6), (1, 3.0)),
        transp=seq((0, 0), (1, 1)), color="#FF5B5B", light=1, zoffset=1.5, note="Attack2 = bite"),
     sparks("#FF8A7A", 6)],
    "swipe 'shhk' (claw), wet chomp (bite)", None, trigger="Attack1 = claw, Attack2 = bite lunge; `Hit` marker",
    sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Tongue"] = fx(
    "MutantAttack", "Tongue whip (Tongue): pulls small targets",
    [beam("Tongue", T + "VFX_TongueBeam.png", width=(0.55, 0.4), color="#FFFFFF", light=0, mode="Stretch",
          segments=12, curve=(1.5, -1.0), face_camera=True,
          note="Attachment0 = the `Mouth` attachment, Attachment1 = a tip Attachment that the code moves: "
               "out to the target in 0.12 s, holds 0.05 s, back in 0.15 s. Tween CurveSize0 1.5 -> 0 while it goes out."),
     pe("TipSplat", T + "VFX_SlimeSplat.png", burst=1, life=(0.25, 0.25), size=seq((0, 0.8), (1, 1.6)),
        transp=seq((0, 0), (1, 1)), color="#FF7B93", rot=(0, 360), zoffset=1),
     hitstar("#FF7B93", 2.0)],
    "elastic 'thwip' out, wet 'slurp' back", None, "Beam only, no splat.", trigger="Attack1 `Release` -> `Hit`",
    sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Web"] = fx(
    "MutantAttack", "Web shot (slows 30% for 2 s) + bite (Web)",
    [mesh("Projectile", "fbx/VFX_Projectiles/Proj_WebBall.fbx", "flies 45 studs/s from the mouth `Release` marker; "
                                                               "spin 360 deg/s; pooled (8)"),
     trail("WebTrail", T + "VFX_WebStrandBeam.png", life=0.25, width=0.4, color="#F4F4FF", light=0.2),
     pe("ImpactStrands", T + "VFX_SparkStreak.png", burst=6, life=(0.3, 0.4), speed=(6, 10),
        size=seq((0, 1.2), (1, 0.6)), transp=seq((0, 0), (1, 1)), color="#F4F4FF", orient="VelocityParallel",
        shape="Sphere"),
     {"type": "Effect", "name": "Slow_Debuff", "note": "on hit, play Slow_Debuff"}],
    "'pfft' shot, sticky splat", None, "Projectile only; decal on hit.",
    trigger="Attack1 = web shot (`Release`), Attack2 = bite (use Atk_ClawBite's BiteSnap)", sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Strike"] = fx(
    "MutantAttack", "Fast strike + poison (Strike)",
    [pe("LungeLines", T + "VFX_SparkStreak.png", burst=6, life=(0.12, 0.18), speed=(20, 30),
        size=seq((0, 1.2), (1, 0.2)), transp=seq((0, 0.1), (1, 1)), color="#E2FFB0", light=0.8,
        orient="VelocityParallel", direction="Back", spread=(10, 10), note="emitted backwards from the head"),
     hitstar("#86FF3D", 2.4),
     pe("VenomBurst", T + "VFX_AcidBubble_4x4.png", burst=5, life=(0.35, 0.5), speed=(4, 8),
        size=seq((0, 0.5), (1, 0.8)), transp=seq((0, 0), (1, 1)), color="#86FF3D", light=0.5, shape="Sphere",
        flip="Grid4x4", flip_mode="OneShot"),
     {"type": "Effect", "name": "Poison_Tick", "note": "the DoT that follows"}],
    "hiss + snap", None, trigger="Attack1 / Attack2 `Hit` marker", sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Pincer"] = fx(
    "MutantAttack", "Pincer / blade snap (Pincer)",
    [pe("SnapArcs", T + "VFX_SparkStreak.png", burst=2, life=(0.12, 0.14), size=seq((0, 2.0), (1, 1.4)),
        transp=seq((0, 0), (1, 1)), color="#FFD3B4", light=1, rot=(60, 60), squash=seq((0, -0.3), (1, -0.3)),
        zoffset=1.5, note="two marks mirrored: Rotation 60 and -60 (second emitter)"),
     hitstar("#FF8B6A", 2.4), sparks("#FFD3B4", 6)],
    "hard 'clack'", None, trigger="Attack1 / Attack2 `Hit` marker", sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Dive"] = fx(
    "MutantAttack", "Dive from the air (Dive)",
    [trail("DiveTrail", T + "VFX_EnergyBeam.png", life=0.22, width=1.4, color=cseq((0, "#FFFFFF"), (1, "#8FE3FF")),
           light=0.8),
     pe("SpeedLines", T + "VFX_SparkStreak.png", rate=30, life=(0.12, 0.2), speed=(25, 35),
        size=seq((0, 1.4), (1, 0.2)), transp=seq((0, 0.2), (1, 1)), color="#FFFFFF", light=0.6,
        orient="VelocityParallel", direction="Back", spread=(15, 15), note="only while diving"),
     ring("#8FE3FF", 1, 7, 0.35), dust(6), hitstar("#8FE3FF", 2.6)],
    "rising whistle, then thud", None, "Trail and ring only.", trigger="Attack1 starts the dive; `Hit` at the ground",
    sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Ram"] = fx(
    "MutantAttack", "Charge / ram + bite (Ram)",
    [pe("ChargeDust", T + "VFX_Smoke_4x4.png", rate=20, life=(0.4, 0.6), speed=(2, 4), size=seq((0, 1.2), (1, 2.6)),
        transp=seq((0, 0.4), (1, 1)), color="#C9BFAE", drag=3, direction="Back", spread=(30, 30),
        flip="Grid4x4", flip_mode="OneShot", note="at the feet while charging"),
     ring("#FFB020", 1, 6, 0.3), hitstar("#FFB020", 3.0), sparks("#FFE58A", 8)],
    "hoof drum roll, heavy thump", None, trigger="Attack1 = charge (impact `Hit`), Attack2 = bite (ClawBite BiteSnap)",
    sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Electric"] = fx(
    "MutantAttack", "Electric sting AoE (Electric)",
    [pe("Arcs", T + "VFX_Electric_4x4.png", burst=8, life=(0.12, 0.2), size=seq((0, 2.0), (1, 2.6)),
        transp=seq((0, 0), (1, 1)), color=cseq((0, "#FFFFFF"), (1, "#7FDBFF")), light=1, shape="Sphere",
        shape_style="Surface", flip="Grid4x4", flip_mode="Random", note="Shape radius = AoE radius (base 6)"),
     ring("#7FDBFF", 1, 12, 0.3), light("#7FDBFF", 3, 12, 0.15)],
    "electric crackle + zap", None, "Ring only, no light flash.", trigger="Attack1 `Hit` marker",
    sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Slam"] = fx(
    "MutantAttack", "Ground slam AoE (Slam)",
    [pe("Crack", T + "VFX_GroundCrack.png", burst=1, life=(1.2, 1.2), size=seq((0, 8), (1, 8)),
        transp=seq((0, 0.1), (0.7, 0.2), (1, 1)), color="#FFFFFF", rot=(0, 360), flat=True,
        note="Size = AoE diameter (base 8)"),
     ring("#FFE6C2", 1, 9, 0.35), dust(12, (1.5, 4)),
     pe("Rocks", T + "VFX_Spike.png", burst=6, life=(0.5, 0.7), speed=(10, 16), size=seq((0, 0.6), (1, 0.4)),
        transp=seq((0, 0), (0.8, 0), (1, 1)), color="#8A7B6A", accel=(0, -50, 0), spread=(35, 35), rotspeed=(-200, 200))],
    "deep 'whump' + rubble", None, "Crack and ring only.", trigger="Attack1 `Hit` marker", sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Spikes"] = fx(
    "MutantAttack", "Spike volley (Spikes)",
    [mesh("Projectile", "fbx/VFX_Projectiles/Proj_Spike.fbx", "5 spikes in a 30-degree fan, 60 studs/s, pooled (20)"),
     trail("SpikeTrail", T + "VFX_EnergyBeam.png", life=0.12, width=0.25, color="#E9E2CF", light=0.5),
     hitstar("#E9E2CF", 1.6)],
    "quick 'fft-fft-fft'", None, "3 spikes, no trails.", trigger="Attack1 `Release` marker", sizes=MUT_SIZE_NOTE)
EFFECTS["Atk_Sword"] = fx(
    "MutantAttack", "Blade combo, 3 hits, the last one wide (Sword: Reaper, Sentinel)",
    [trail("BladeTrail", T + "VFX_EnergyBeam.png", life=0.18, width="blade length", color=cseq((0, "#FFFFFF"), (1, "#B04DFF")),
           light=1, note="Attachments at the blade's base and tip (Reaper scythe, Prop_Sentinel_Blade). Enable from "
                         "the wind-up end to the `Hit` marker."),
     hitstar("#E8DAFF", 2.6), sparks("#E8DAFF", 6),
     ring("#B04DFF", 1, 10, 0.3)],
    "steel swish x3, the last one heavier", None, "Trail only.",
    trigger="Attack1/2/3, AttackHeavy (wide arc: add the ring)", sizes=MUT_SIZE_NOTE)

# ------------------------------------------------------------------ the 20 essence abilities
R_NOTE = "Sizes are for the base radius named here; scale Size and Shape by (config radius / base radius)."


def fire_trail_pe(rate=40, size=1.6):
    return pe("FlameTrail", T + "VFX_FireMask_4x4.png", rate=rate, life=(0.25, 0.35), speed=(1, 3),
              size=seq((0, size), (1, 0.2)), transp=seq((0, 0.05), (1, 1)),
              color=cseq((0, FIRE[1]), (0.5, FIRE[2]), (1, FIRE[3])), light=0.9, rot=(0, 360),
              flip="Grid4x4", flip_mode="Loop", flip_fps=(24, 32))


def fire_burst(n=10, size=(1.5, 3.5)):
    return pe("FireBurst", T + "VFX_Fire_4x4.png", burst=n, life=(0.35, 0.55), speed=(8, 14),
              size=seq((0, size[0]), (1, size[1])), transp=seq((0, 0), (1, 1)), color="#FFFFFF", light=0.8,
              drag=5, shape="Sphere", flip="Grid4x4", flip_mode="OneShot", rot=(0, 360))


def smoke(n=0, rate=0, size=(2, 5), color="#4A4552", life=(0.9, 1.3)):
    return pe("Smoke", T + "VFX_Smoke_4x4.png", burst=n, rate=rate, life=life, speed=(2, 5),
              size=seq((0, size[0]), (1, size[1])), transp=seq((0, 0.4), (1, 1)), color=color, drag=2,
              accel=(0, 3, 0), flip="Grid4x4", flip_mode="OneShot", rot=(0, 360), rotspeed=(-30, 30))


EFFECTS["Fire_1"] = fx(
    "Essence", "Blaze Shot: fireball",
    [pe("CastFlash", T + "VFX_SoftGlow.png", burst=1, life=(0.15, 0.15), size=seq((0, 1.5), (1, 3)),
        transp=seq((0, 0), (1, 1)), color=FIRE[1], light=1, note="at the RightHand attachment"),
     mesh("Projectile", "fbx/VFX_Projectiles/Proj_Fireball.fbx", "80 studs/s, range 70; pooled (6)"),
     fire_trail_pe(40), smoke(rate=10, size=(0.8, 2.2), life=(0.5, 0.8)), light(FIRE[2], 2, 10, 0,
                                                                                note="on the projectile, steady"),
     fire_burst(10), sparks(FIRE[1], 12), ring(FIRE[2], 1, 8, 0.3),
     decal("Scorch", T + "VFX_GroundCrackGlow.png", "5 x 5", 1.5, FIRE[2])],
    "whoosh on cast, soft boom on hit", shake(0.15, 0.1), trigger="P_Fire_1 `Release` marker", sizes=R_NOTE + " Base hit radius 4.")
EFFECTS["Fire_2"] = fx(
    "Essence", "Flame Dash: dash with a fire trail",
    [trail("DashTrail", T + "VFX_EnergyBeam.png", life=0.35, width=2.5, color=cseq((0, FIRE[1]), (1, FIRE[3])), light=1,
           note="on the UpperTorso, 2.5 studs between the attachments"),
     pe("FirePatch", T + "VFX_FireMask_4x4.png", rate=12, life=(0.5, 0.8), speed=(2, 4), size=seq((0, 1.8), (1, 0.4)),
        transp=seq((0, 0.1), (1, 1)), color=cseq((0, FIRE[1]), (1, FIRE[3])), light=0.9, shape="Disc",
        rot=(-10, 10), flip="Grid4x4", flip_mode="Loop", flip_fps=(24, 30),
        note="one emitter per patch: drop a patch every 2.5 studs along the dash (8 patches max), each lives 2 s"),
     dust(4), light(FIRE[2], 2, 12, 0.4)],
    "roaring whoosh", shake(0.1, 0.15), trigger="P_Fire_2 `Release`", sizes="Dash 20 studs in 0.25 s.")
EFFECTS["Fire_3"] = fx(
    "Essence", "Fire Pillar: eruption under the target",
    [pe("Warn", T + "VFX_RingThin.png", burst=1, life=(0.35, 0.35), size=seq((0, 10), (1, 9)),
        transp=seq((0, 0.6), (1, 0.2)), color=FIRE[2], light=1, rot=(0, 0), flat=True,
        note="0.35 s warning ring; player abilities never use the red boss telegraph"),
     pe("Pillar", T + "VFX_Fire_4x4.png", rate=110, life=(0.55, 0.7), speed=(30, 40), size=seq((0, 4), (1, 1.2)),
        transp=seq((0, 0), (0.7, 0.2), (1, 1)), color="#FFFFFF", light=0.9, shape="Cylinder",
        rot=(-10, 10), flip="Grid4x4", flip_mode="Loop", flip_fps=(24, 32), note="runs 0.6 s; Shape radius 5"),
     sparks(FIRE[1], 20, (20, 35)), ring(FIRE[2], 2, 12, 0.4), light(FIRE[2], 5, 18, 0.6),
     decal("Scorch", T + "VFX_GroundCrackGlow.png", "10 x 10", 2.0, FIRE[2])],
    "rumble, then a roaring burst", shake(0.3, 0.2), trigger="P_Fire_3 `Release` (+0.35 s)", sizes=R_NOTE + " Base radius 5.")
EFFECTS["Fire_4"] = fx(
    "Essence", "Blaze Barrage: hold to fire rapid fireballs",
    [pe("HandFlame", T + "VFX_FireMask_4x4.png", rate=20, life=(0.25, 0.4), speed=(1, 2), size=seq((0, 1.2), (1, 0.2)),
        transp=seq((0, 0), (1, 1)), color=cseq((0, FIRE[1]), (1, FIRE[3])), light=1, lock=True, rot=(-10, 10), flip="Grid4x4",
        flip_mode="Loop", flip_fps=(24, 30), note="on both hands while held"),
     mesh("Projectile", "fbx/VFX_Projectiles/Proj_Fireball.fbx", "scale 0.7; one every 0.12 s while held (max 2.4 s "
                                                               "= 20 shots); 90 studs/s; pooled (10)"),
     fire_trail_pe(20, 1.1), fire_burst(4, (1, 2.4)), sparks(FIRE[1], 6)],
    "rapid 'fwoom' loop, small pops", shake(0.05, 0.05), "Every 2nd fireball has a trail; no shake.",
    trigger="P_Fire_4_Hold loop; one shot per 0.12 s", sizes="Hit radius per fireball 2.5.")
EFFECTS["Fire_5"] = fx(
    "Essence", "Inferno Meteor: a huge meteor",
    [pe("Warn", T + "VFX_RingThin.png", burst=1, life=(1.0, 1.0), size=seq((0, 30), (1, 28)),
        transp=seq((0, 0.7), (1, 0.2)), color=FIRE[2], light=1, rot=(0, 0), flat=True),
     mesh("Meteor", "fbx/VFX_Projectiles/Proj_Meteor.fbx", "starts 60 studs up and 35 degrees back, lands in 0.9 s, "
                                                          "spins 90 deg/s"),
     pe("MeteorFlames", T + "VFX_FireMask_4x4.png", rate=80, life=(0.4, 0.6), speed=(4, 8), size=seq((0, 6), (1, 1)),
        transp=seq((0, 0), (1, 1)), color=cseq((0, FIRE[1]), (0.5, FIRE[2]), (1, FIRE[3])), light=1, shape="Sphere",
        flip="Grid4x4", flip_mode="Loop", flip_fps=(24, 32)),
     smoke(rate=30, size=(3, 8), life=(1.0, 1.4)), light(FIRE[2], 6, 40, 0, note="on the meteor"),
     ring(FIRE[1], 3, 32, 0.45), fire_burst(40, (3, 7)), smoke(n=30, size=(4, 10)),
     sparks(FIRE[1], 40, (30, 55), 1.2),
     decal("Crater", T + "VFX_GroundCrackGlow.png", "28 x 28", 3.0, FIRE[2]),
     pe("LingerFire", T + "VFX_FireMask_4x4.png", rate=10, life=(0.6, 0.9), speed=(2, 4), size=seq((0, 2.5), (1, 0.5)),
        transp=seq((0, 0.1), (1, 1)), color=cseq((0, FIRE[1]), (1, FIRE[3])), light=0.9, shape="Cylinder",
        rot=(-10, 10), flip="Grid4x4", flip_mode="Loop", flip_fps=(24, 30), note="3 s after the impact, Shape radius 12")],
    "falling roar that grows, then a huge boom", shake(0.8, 0.5), "No shake; 50% particles; the light does not flash.",
    trigger="P_Fire_5 `Release`", sizes=R_NOTE + " Base radius 14.")

EFFECTS["Lightning_1"] = fx(
    "Essence", "Spark Bolt: instant bolt",
    [beam("Bolt", T + "VFX_BoltBeam_A.png", width=(1.2, 0.5), color=cseq((0, "#FFFFFF"), (1, LIGHT[1])), light=1,
          segments=1, life=0.2, note="hand -> target; swap Texture between VFX_BoltBeam_A and _B every 0.05 s; "
                                     "tween Width0 1.2 -> 0.3 and Transparency 0 -> 1 over 0.2 s"),
     pe("ImpactArcs", T + "VFX_Electric_4x4.png", burst=3, life=(0.12, 0.18), size=seq((0, 2.5), (1, 3)),
        transp=seq((0, 0), (1, 1)), color=cseq((0, "#FFFFFF"), (1, LIGHT[2])), light=1, shape="Sphere",
        flip="Grid4x4", flip_mode="Random"),
     sparks(LIGHT[1], 10, (15, 25)), light(LIGHT[2], 4, 14, 0.12)],
    "sharp crack", shake(0.1, 0.08), trigger="P_Lightning_1 `Release`", sizes="Range 60, instant.")
EFFECTS["Lightning_2"] = fx(
    "Essence", "Thunder Step: flash dash",
    [pe("Flash", T + "VFX_SoftGlow.png", burst=1, life=(0.15, 0.15), size=seq((0, 6), (1, 9)),
        transp=seq((0, 0.2), (1, 1)), color=LIGHT[1], light=1, note="at the start point and again at the end point"),
     pe("Arcs", T + "VFX_Electric_4x4.png", burst=4, life=(0.12, 0.2), size=seq((0, 2.5), (1, 3)),
        transp=seq((0, 0), (1, 1)), color=cseq((0, "#FFFFFF"), (1, LIGHT[2])), light=1, shape="Box",
        flip="Grid4x4", flip_mode="Random"),
     beam("Streak", T + "VFX_BoltBeam_B.png", width=(2, 2), color=LIGHT[1], light=1, segments=1, life=0.15,
          note="start -> end point"),
     {"type": "Ghost", "count": 2, "note": "2 afterimages: clone the avatar's visible parts (pooled), Material "
                                           "ForceField, Color #FFE83D, fade 0.25 s, 0.06 s apart"},
     light(LIGHT[2], 3, 12, 0.15)],
    "'zip' + small thunder pop", shake(0.12, 0.1), "No ghosts; one flash.", trigger="P_Lightning_2 `Release`",
    sizes="Teleport-dash 25 studs.")
EFFECTS["Lightning_3"] = fx(
    "Essence", "Chain Lightning: jumps to 4 targets",
    [beam("ChainBolt", T + "VFX_BoltBeam_A.png", width=(1.0, 0.8), color=cseq((0, "#FFFFFF"), (1, LIGHT[1])), light=1,
          segments=1, life=0.25, note="one beam per jump, 0.08 s apart: hand -> 1 -> 2 -> 3 -> 4; swap A/B textures "
                                      "every 0.05 s"),
     pe("ImpactArcs", T + "VFX_Electric_4x4.png", burst=3, life=(0.12, 0.18), size=seq((0, 2.2), (1, 2.8)),
        transp=seq((0, 0), (1, 1)), color=cseq((0, "#FFFFFF"), (1, LIGHT[2])), light=1, shape="Sphere",
        flip="Grid4x4", flip_mode="Random", note="on every target"),
     sparks(LIGHT[1], 8), light(LIGHT[2], 3, 12, 0.12, note="one per target")],
    "crackle that jumps (4 quick zaps, rising pitch)", shake(0.12, 0.15), trigger="P_Lightning_3 `Release`",
    sizes="Jump range 18 studs.")
EFFECTS["Lightning_4"] = fx(
    "Essence", "Storm Strike: lightning rain",
    [pe("StormCloud", T + "VFX_FogSheet.png", rate=8, life=(2.0, 3.0), speed=(0.5, 1), size=seq((0, 12), (1, 18)),
        transp=seq((0, 1), (0.2, 0.35), (0.8, 0.35), (1, 1)), color="#2A3670", rot=(0, 360), rotspeed=(-10, 10),
        shape="Disc", note="30 studs above the target point; Shape radius 14; runs 2 s"),
     beam("StrikeBolt", T + "VFX_BoltBeam_B.png", width=(1.6, 1.0), color=cseq((0, LIGHT[2]), (1, "#FFFFFF")), light=1,
          segments=1, life=0.12, note="every 0.15 s for 2 s: cloud -> a random point within radius 12 (13 bolts)"),
     ring(LIGHT[2], 1, 6, 0.25), sparks(LIGHT[1], 6), light(LIGHT[2], 4, 16, 0.12, note="per bolt")],
    "rolling thunder + crack per bolt", shake(0.15, 2.0, 10), "5 bolts, no light flashes, no shake.",
    trigger="P_Lightning_4 `Release`", sizes=R_NOTE + " Base radius 12.")
EFFECTS["Lightning_5"] = fx(
    "Essence", "Storm Form: 6 s form, every attack chains",
    [ring(LIGHT[1], 2, 20, 0.45), pe("EnterFlash", T + "VFX_SoftGlow.png", burst=1, life=(0.25, 0.25),
                                     size=seq((0, 6), (1, 14)), transp=seq((0, 0.3), (1, 1)), color=LIGHT[1], light=1),
     pe("BodyArcs", T + "VFX_Electric_4x4.png", rate=14, life=(0.15, 0.25), size=seq((0, 2), (1, 3)),
        transp=seq((0, 0), (1, 1)), color=cseq((0, "#FFFFFF"), (1, LIGHT[2])), light=1, shape="Box", lock=True,
        flip="Grid4x4", flip_mode="Random", note="Shape = the avatar's box; 6 s"),
     pe("Motes", T + "VFX_Mote.png", rate=10, life=(0.6, 1.0), speed=(1, 3), size=seq((0, 0.5), (1, 0.1)),
        transp=seq((0, 0), (1, 1)), color=LIGHT[1], light=1, accel=(0, 4, 0), shape="Box"),
     highlight(LIGHT[1], 0.85, 6, outline=0.2, note="for the 6 s"),
     light(LIGHT[1], 2, 14, 0, note="steady for 6 s"),
     {"type": "Effect", "name": "Lightning_3", "note": "every attack in the form adds a 2-jump chain"}],
    "power-up roar of thunder, then a buzzing hum loop", shake(0.4, 0.3), "Outline only plus 3 arcs per second.",
    trigger="P_Lightning_5 `Release`; P_Lightning_5_Form loops")

EFFECTS["Water_1"] = fx(
    "Essence", "Water Whip: 2-hit lash",
    [beam("Whip", T + "VFX_WaterTrailBeam.png", width=(1.0, 0.35), color=cseq((0, WATER[1]), (1, WATER[2])), light=0.3,
          mode="Wrap", length=6, speed=3, segments=16, curve=(6, -4), life=0.3,
          note="hand -> a tip attachment the code swings through the arc; tween CurveSize0 6 -> -4 over 0.18 s; the "
               "2nd hit mirrors the curve"),
     pe("TipSplash", T + "VFX_WaterSplash_4x4.png", burst=1, life=(0.3, 0.3), size=seq((0, 2), (1, 3)),
        transp=seq((0, 0), (1, 1)), color=WATER[2], light=0.2, rot=(0, 0), flip="Grid4x4", flip_mode="OneShot"),
     pe("Droplets", T + "VFX_Bubble.png", burst=6, life=(0.3, 0.5), speed=(8, 14), size=seq((0, 0.35), (1, 0.2)),
        transp=seq((0, 0), (1, 1)), color=WATER[1], accel=(0, -40, 0), shape="Sphere")],
    "wet whip-crack x2", shake(0.08, 0.06), trigger="P_Water_1 `Hit` markers (2)", sizes="Reach 14 studs.")
EFFECTS["Water_2"] = fx(
    "Essence", "Tidal Push: wave knockback",
    [pe("WaveWall", T + "VFX_WaterSplash_4x4.png", rate=60, life=(0.3, 0.4), speed=(2, 4), size=seq((0, 3), (1, 4.5)),
        transp=seq((0, 0), (1, 1)), color=WATER[2], light=0.2, rot=(0, 0), shape="Box", flip="Grid4x4",
        flip_mode="OneShot", note="on an invisible Part (12 x 1 x 1) that moves forward 30 studs/s for 0.5 s"),
     pe("Foam", T + "VFX_SoftGlow.png", rate=40, life=(0.3, 0.4), speed=(1, 3), size=seq((0, 1.5), (1, 0.4)),
        transp=seq((0, 0.3), (1, 1)), color="#FFFFFF", light=0.3, shape="Box"),
     {"type": "Effect", "name": "Knockback_Puff", "note": "on every target hit"}],
    "rushing wave whoosh", shake(0.15, 0.2), trigger="P_Water_2 `Release`", sizes="Wave 12 wide, travels 15 studs.")
EFFECTS["Water_3"] = fx(
    "Essence", "Ice Spikes: freezing line (slow)",
    [mesh("Spikes", "fbx/VFX_Projectiles/Proj_IceSpike.fbx", "8 spikes pointing up along a 30-stud line, 0.05 s apart; "
                                                            "each rises out of the ground in 0.1 s, tilt +-15 deg, "
                                                            "scale 1.2-1.8; shatter after 1.0 s"),
     pe("FrostPuff", T + "VFX_FrostMist_4x4.png", burst=4, life=(0.6, 0.9), speed=(1, 3), size=seq((0, 2), (1, 4)),
        transp=seq((0, 0.3), (1, 1)), color=WATER[1], flip="Grid4x4", flip_mode="OneShot", note="per spike"),
     pe("Shatter", T + "VFX_IceShard.png", burst=8, life=(0.4, 0.6), speed=(10, 18), size=seq((0, 0.6), (1, 0.3)),
        transp=seq((0, 0), (1, 1)), color="#FFFFFF", accel=(0, -40, 0), rotspeed=(-300, 300), shape="Sphere",
        note="per spike when it breaks"),
     highlight("#8FE3FF", 0.7, 0, outline=0.3, note="on slowed targets for the slow time")],
    "crackling freeze, glassy shatter", shake(0.12, 0.15), "4 spikes, no shatter shards.", trigger="P_Water_3 `Release`",
    sizes="Line 30 studs long, 5 wide.")
EFFECTS["Water_4"] = fx(
    "Essence", "Water Orbs: orbiting orbs, fire on release",
    [mesh("Orbs", "fbx/VFX_Projectiles/Proj_WaterOrb.fbx", "up to 5 orbs orbit the player (radius 4, 1 turn/s, one "
                                                          "more every 0.4 s while held); on release each flies to the "
                                                          "aim point at 70 studs/s, 0.05 s apart"),
     trail("OrbTrail", T + "VFX_WaterTrailBeam.png", life=0.2, width=0.8, color=WATER[1], light=0.3),
     pe("OrbBubbles", T + "VFX_Bubble.png", rate=4, life=(0.4, 0.6), speed=(0.5, 1.5), size=seq((0, 0.3), (1, 0.1)),
        transp=seq((0, 0.2), (1, 1)), color=WATER[1], shape="Sphere", note="per orb"),
     pe("Splash", T + "VFX_WaterSplash_4x4.png", burst=1, life=(0.35, 0.35), size=seq((0, 2.5), (1, 3.5)),
        transp=seq((0, 0), (1, 1)), color=WATER[2], rot=(0, 0), flip="Grid4x4", flip_mode="OneShot", note="per hit"),
     pe("SplashDrops", T + "VFX_Bubble.png", burst=6, life=(0.3, 0.5), speed=(8, 14), size=seq((0, 0.35), (1, 0.2)),
        transp=seq((0, 0), (1, 1)), color=WATER[1], accel=(0, -40, 0), shape="Sphere")],
    "bubbling hum while held, 'plip' per orb, splash on hits", None, "Orbs and splash only.",
    trigger="P_Water_4_Hold loop, release on key up")
EFFECTS["Water_5"] = fx(
    "Essence", "Tsunami: a giant wave",
    [pe("WaveWall", T + "VFX_WaterSplash_4x4.png", rate=90, life=(0.35, 0.5), speed=(4, 8), size=seq((0, 6), (1, 9)),
        transp=seq((0, 0), (1, 1)), color=WATER[2], light=0.2, rot=(0, 0), shape="Box", flip="Grid4x4",
        flip_mode="OneShot", note="on an invisible Part 32 x 2 x 2 moving forward 40 studs over 1.2 s"),
     pe("Spray", T + "VFX_FogSheet.png", rate=30, life=(0.6, 0.8), speed=(4, 8), size=seq((0, 6), (1, 12)),
        transp=seq((0, 0.4), (1, 1)), color="#FFFFFF", shape="Box", accel=(0, 6, 0)),
     pe("Drops", T + "VFX_Bubble.png", rate=40, life=(0.4, 0.6), speed=(10, 18), size=seq((0, 0.5), (1, 0.25)),
        transp=seq((0, 0), (1, 1)), color=WATER[1], accel=(0, -40, 0), shape="Box"),
     decal("WetGround", HZ + "HZ_IcePool.png", "32 x 40 (stretched)", 2.0, "#9FD8FF",
           note="optional: a fading wet sheet on the path, Transparency 0.6 -> 1")],
    "deep rumble rising into a crash", shake(0.5, 0.6), "Half the wall particles, no spray, no shake.",
    trigger="P_Water_5 `Release`", sizes=R_NOTE + " Base width 32.")

EFFECTS["Acid_1"] = fx(
    "Essence", "Acid Spit: a puddle that burns",
    [mesh("Projectile", "fbx/VFX_Projectiles/Proj_AcidOrb.fbx", "lobbed arc, 60 studs/s; pooled (6)"),
     pe("SpitTrail", T + "VFX_AcidBubble_4x4.png", rate=15, life=(0.3, 0.5), speed=(1, 2), size=seq((0, 0.6), (1, 0.3)),
        transp=seq((0, 0.1), (1, 1)), color=ACID[1], light=0.4, flip="Grid4x4", flip_mode="OneShot"),
     pe("Puddle", T + "VFX_SlimeSplat.png", burst=1, life=(3.0, 3.0), size=seq((0, 2), (0.06, 6), (1, 6)),
        transp=seq((0, 0.1), (0.8, 0.2), (1, 1)), color=ACID[1], light=0.3, rot=(0, 360), flat=True,
        note="the burning puddle, 3 s"),
     pe("PuddleBubbles", T + "VFX_AcidBubble_4x4.png", rate=6, life=(0.5, 0.7), speed=(0.5, 1), size=seq((0, 0.7), (1, 1)),
        transp=seq((0, 0.1), (1, 0.6)), color=ACID[1], light=0.4, shape="Disc", flip="Grid4x4", flip_mode="OneShot",
        note="3 s, Shape radius 2.5")],
    "wet 'ptoo', sizzle loop for the puddle", shake(0.06, 0.06), trigger="P_Acid_1 `Release`", sizes="Puddle radius 3.")
EFFECTS["Acid_2"] = fx(
    "Essence", "Corrosion Cloud: damage cloud, armour shred",
    [pe("Cloud", T + "VFX_PoisonCloud_4x4.png", rate=12, life=(2.0, 2.6), speed=(0.5, 1.5), size=seq((0, 6), (1, 9)),
        transp=seq((0, 0.9), (0.2, 0.35), (0.8, 0.45), (1, 1)), color=cseq((0, ACID[1]), (1, ACID[2])), light=0.2,
        rot=(0, 360), rotspeed=(-20, 20), shape="Cylinder", flip="Grid4x4", flip_mode="OneShot",
        note="4 s; Shape radius 8, height 3"),
     pe("Motes", T + "VFX_AcidBubble_4x4.png", rate=8, life=(0.6, 0.9), speed=(1, 2), size=seq((0, 0.5), (1, 0.7)),
        transp=seq((0, 0.1), (1, 1)), color=ACID[0], light=0.5, accel=(0, 2, 0), shape="Cylinder", flip="Grid4x4",
        flip_mode="OneShot"),
     highlight(ACID[1], 0.85, 0, outline=0.3, note="on shredded targets while the shred lasts")],
    "hissing cloud loop", None, "Half the cloud particles.", trigger="P_Acid_2 `Release`", sizes=R_NOTE + " Base radius 8.")
EFFECTS["Acid_3"] = fx(
    "Essence", "Toxic Geyser: knock-up and damage over time",
    [pe("Warn", T + "VFX_AcidBubble_4x4.png", burst=6, life=(0.4, 0.4), speed=(0.5, 1), size=seq((0, 1), (1, 1.4)),
        transp=seq((0, 0.1), (1, 0.5)), color=ACID[1], light=0.4, shape="Disc", flip="Grid4x4", flip_mode="OneShot",
        note="0.4 s bubbling before the burst"),
     pe("Jet", T + "VFX_WaterSplash_4x4.png", rate=80, life=(0.4, 0.6), speed=(35, 45), size=seq((0, 2.5), (1, 4)),
        transp=seq((0, 0), (1, 1)), color=ACID[1], light=0.4, rot=(0, 0), shape="Cylinder", spread=(8, 8),
        flip="Grid4x4", flip_mode="OneShot", note="0.5 s; Shape radius 3"),
     pe("Drops", T + "VFX_Bubble.png", burst=20, life=(0.6, 0.9), speed=(20, 35), size=seq((0, 0.6), (1, 0.3)),
        transp=seq((0, 0), (1, 1)), color=ACID[1], accel=(0, -60, 0), spread=(35, 35)),
     pe("Splat", T + "VFX_SlimeSplat.png", burst=1, life=(2.0, 2.0), size=seq((0, 3), (0.1, 8), (1, 8)),
        transp=seq((0, 0.1), (0.8, 0.2), (1, 1)), color=ACID[1], light=0.3, rot=(0, 360), flat=True)],
    "bubbling, then a big 'fwoosh' blast", shake(0.25, 0.2), trigger="P_Acid_3 `Release` (+0.4 s)", sizes=R_NOTE + " Base radius 4.")
EFFECTS["Acid_4"] = fx(
    "Essence", "Melt Beam: channelled beam, damage ramps up",
    [beam("Core", T + "VFX_EnergyBeam.png", width=(1.2, 1.2), color=ACID[0], light=1, mode="Wrap", length=8, speed=2,
          segments=1, note="hand -> hit point, up to 3 s; Width x (1 + 0.5 x time / 3) as damage ramps"),
     beam("Outer", T + "VFX_EnergyBeam.png", width=(3.0, 3.0), color=ACID[1], light=0.8,
          transp=seq((0, 0.5), (1, 0.5)), mode="Wrap", length=10, speed=-1.5, segments=1),
     pe("HitBubbles", T + "VFX_AcidBubble_4x4.png", rate=20, life=(0.3, 0.5), speed=(3, 6), size=seq((0, 0.8), (1, 1.2)),
        transp=seq((0, 0), (1, 1)), color=ACID[1], light=0.6, shape="Sphere", flip="Grid4x4", flip_mode="OneShot"),
     pe("Drips", T + "VFX_Bubble.png", rate=10, life=(0.4, 0.6), speed=(0, 1), size=seq((0, 0.4), (1, 0.25)),
        transp=seq((0, 0), (1, 1)), color=ACID[1], accel=(0, -30, 0), shape="Box",
        note="on a thin Part stretched along the beam"),
     light(ACID[1], 2, 12, 0, note="at the hit point")],
    "sizzling hum, pitch rises with the ramp", shake(0.04, 3.0, 25), "Core beam only, no drips.",
    trigger="P_Acid_4_Channel loop", sizes="Range 40.")
EFFECTS["Acid_5"] = fx(
    "Essence", "Acid Apocalypse: acid rain",
    [pe("Cloud", T + "VFX_FogSheet.png", rate=6, life=(3.0, 4.0), speed=(0.5, 1), size=seq((0, 18), (1, 26)),
        transp=seq((0, 1), (0.2, 0.3), (0.8, 0.3), (1, 1)), color="#1E5A2A", rot=(0, 360), rotspeed=(-8, 8),
        shape="Disc", note="28 studs above the area; Shape radius 18; 5 s"),
     pe("Rain", T + "VFX_SparkStreak.png", rate=100, life=(0.4, 0.6), speed=(60, 70), size=seq((0, 1.2), (1, 1.2)),
        transp=seq((0, 0.2), (1, 0.4)), color=ACID[1], light=0.5, shape="Disc", direction="Bottom",
        orient="VelocityParallel", spread=(5, 5), note="from the cloud; 5 s"),
     pe("GroundHits", T + "VFX_AcidBubble_4x4.png", rate=20, life=(0.3, 0.5), speed=(1, 2), size=seq((0, 0.8), (1, 1.2)),
        transp=seq((0, 0.1), (1, 1)), color=ACID[1], light=0.4, shape="Disc", flip="Grid4x4", flip_mode="OneShot",
        note="on the ground, Shape radius 18"),
     decal("Puddles", T + "VFX_SlimeSplat.png", "5 decals, 5-8 studs, random", 5.0, ACID[1])],
    "thunder rumble + heavy acid rain hiss", shake(0.3, 0.3), "Rain x0.3, no ground hits, no shake.",
    trigger="P_Acid_5 `Release`", sizes=R_NOTE + " Base radius 18.")

# ------------------------------------------------------------------ bosses
for shape_, tex_, how in (("Circle", "Circle", "Fill Part scales from 0 to full size about the centre"),
                          ("Line", "Line", "Fill Part grows from the start edge to the far end (scale Z 0 -> 1 and "
                                           "move its centre forward by half the growth)"),
                          ("Cone", "Cone90", "Fill Part scales from the apex (pivot the Part at the apex); use "
                                             "TG_Cone60_* for 60-degree cones"),
                          ("Ring", "Ring", "Fill stays full size; tween its Decal.Transparency 0.9 -> 0.35 (a ring "
                                           "cannot grow from the centre)")):
    EFFECTS["Telegraph_" + shape_] = fx(
        "Boss", "Boss telegraph: %s" % shape_,
        [{"type": "Telegraph", "outline": TG + "TG_%s_Outline.png" % tex_, "fill": TG + "TG_%s_Fill.png" % tex_,
          "outline_cb": TG + "TG_%s_Outline_CB.png" % tex_, "fill_cb": TG + "TG_%s_Fill_CB.png" % tex_,
          "parts": "two flat Parts 0.05 thick on the ground (Transparency 1, no collisions, no queries) with a Decal on "
                   "Top; the fill Part sits 0.01 above the outline",
          "timing": "outline fades in over 0.12 s; the fill grows over the wind-up (0.8-1.2 s, from the boss config); "
                    "at the hit the fill goes to Transparency 0 for 0.06 s, then both fade out in 0.15 s",
          "grow": how,
          "colourBlind": "Settings toggle 'Colour-blind telegraphs' swaps to the _CB textures"}],
        "rising whine during the wind-up; a tick at 0.3 s left", None,
        "Same telegraph (it is gameplay information); no pulsing.", trigger="the boss attack's wind-up start")
for hz, tex_, layers_extra, snd in (
        ("Fire", "HZ_FirePool.png",
         [pe("Flames", T + "VFX_FireMask_4x4.png", rate=10, life=(0.6, 0.9), speed=(2, 4), size=seq((0, 2.2), (1, 0.5)),
             transp=seq((0, 0.1), (1, 1)), color=cseq((0, FIRE[1]), (1, FIRE[3])), light=0.9, shape="Cylinder",
             rot=(-10, 10), flip="Grid4x4", flip_mode="Loop", flip_fps=(24, 30)), light(FIRE[2], 1.5, 14, 0, note="steady")],
         "crackling fire loop"),
        ("Ice", "HZ_IcePool.png",
         [pe("Mist", T + "VFX_FrostMist_4x4.png", rate=4, life=(1.5, 2.0), speed=(0.5, 1), size=seq((0, 4), (1, 7)),
             transp=seq((0, 0.6), (1, 1)), color=WATER[1], shape="Cylinder", flip="Grid4x4", flip_mode="OneShot"),
          pe("Glints", T + "VFX_Mote.png", rate=3, life=(0.5, 0.8), size=seq((0, 0.6), (0.5, 1), (1, 0)),
             transp=seq((0, 0), (1, 1)), color="#FFFFFF", light=1, shape="Cylinder")],
         "cold wind + ice creak"),
        ("Acid", "HZ_AcidPool.png",
         [pe("Bubbles", T + "VFX_AcidBubble_4x4.png", rate=6, life=(0.5, 0.7), speed=(0.5, 1), size=seq((0, 0.8), (1, 1.2)),
             transp=seq((0, 0.1), (1, 0.6)), color=ACID[1], light=0.4, shape="Cylinder", flip="Grid4x4",
             flip_mode="OneShot"), light(ACID[1], 1, 12, 0, note="steady")],
         "bubbling hiss loop")):
    EFFECTS["Hazard_" + hz] = fx(
        "Boss", "Area denial pool: %s" % hz,
        [decal("Pool", HZ + tex_, "pool diameter (config)", "pool time (config)", "#FFFFFF",
               note="flat Part + Decal on Top; Decal.Transparency pulses 0.1 <-> 0.3 at 1 Hz; fade in 0.3 s, out 0.5 s")]
        + layers_extra, snd, None, "No pulse; half the particles.", trigger="when the pool lands",
        sizes="Shape radius = pool radius.")
EFFECTS["Boss_IntroRoar"] = fx(
    "Boss", "Boss intro roar (with the name banner from the UI)",
    [ring("#FFFFFF", 4, 60, 0.6), dust(30, (4, 10)),
     pe("MouthGlow", T + "VFX_SoftGlow.png", burst=1, life=(0.8, 0.8), size=seq((0, 4), (0.3, 8), (1, 6)),
        transp=seq((0, 0.3), (1, 1)), color="#FF7A1A", light=1, note="at the head; colour = island accent")],
    "deep roar + low bass hit", shake(1.0, 0.6, 14), "Ring only; no shake.", trigger="the boss Intro animation `Roar` marker")
EFFECTS["Boss_Enrage"] = fx(
    "Boss", "Enrage look (phase 3 and enraged Monster Arena bosses)",
    [mesh("Shell", "fbx/VFX_Boss/Aura_Enrage.fbx", "Material ForceField, Color #FF2846, Transparency 0.4; scale to "
                                                   "1.2 x the boss; spin 20 deg/s"),
     pe("RageFlames", T + "VFX_FireMask_4x4.png", rate=20, life=(0.5, 0.8), speed=(3, 6), size=seq((0, 3), (1, 0.5)),
        transp=seq((0, 0.2), (1, 1)), color=cseq((0, "#FF8A7A"), (1, "#B8302C")), light=0.9, shape="Box", lock=True,
        rot=(-10, 10), flip="Grid4x4", flip_mode="Loop", flip_fps=(24, 30)),
     light("#FF2846", 2, 24, 0, note="steady"),
     {"type": "Recolor", "note": "eye and neon parts -> NeonRed (#FF2846)"}],
    "low growl loop under the music", None, "Shell without spin; flames x0.3.", trigger="phase 3 starts (25% HP)")
EFFECTS["Boss_PhaseBurst"] = fx(
    "Boss", "Phase change burst (at 60% and 25% HP)",
    [ring("#FFFFFF", 4, 50, 0.5), sparks("#FFD23F", 40, (30, 50), 1.4),
     pe("Flash", T + "VFX_SoftGlow.png", burst=1, life=(0.25, 0.25), size=seq((0, 10), (1, 22)),
        transp=seq((0, 0.3), (1, 1)), color="#FFFFFF", light=1, note="local to the boss, never full-screen")],
    "roar + heavy bass hit", shake(0.6, 0.4), "Ring only, no shake.", trigger="HP crosses 60% or 25%")
EFFECTS["Boss_WeakPoint"] = fx(
    "Boss", "Glowing weak points",
    [mesh("WeakPoint", "fbx/VFX_Boss/WeakPoint_<Feral|Frozen|Abyss>.fbx",
          "weld 2-4 per boss with up (+Y in Roblox) out of the skin; pulse the Neon parts' Transparency 0 <-> 0.25 at "
          "1.5 Hz"),
     pe("Motes", T + "VFX_Mote.png", rate=3, life=(0.8, 1.2), speed=(1, 2), size=seq((0, 0.6), (1, 0.1)),
        transp=seq((0, 0), (1, 1)), color="#FFE15C", light=1, shape="Sphere"),
     {"type": "Effect", "name": "Hit_Flash", "note": "on a weak-point hit use HitStar x1.5 and the crit damage colour"}],
    "a glassy 'ting' on weak-point hits", None, "No pulse.", trigger="always on while the boss is alive")
EFFECTS["Boss_Summon"] = fx(
    "Boss", "Minion summon circle",
    [pe("Circle", T + "VFX_SummonCircle.png", burst=1, life=(1.2, 1.2), size=seq((0, 2), (0.2, 8), (1, 8)),
        transp=seq((0, 0.2), (0.8, 0.3), (1, 1)), color="#FF3B3B", light=1, rot=(0, 360), rotspeed=(90, 90), flat=True,
        note="one per minion; Color = island accent (Feral #8CF06E, Frozen #AAE1FF, Abyss #3DFFB5)"),
     smoke(n=8, size=(2, 5), color="#2A2A33")],
    "rising magical hum, pop as the minion appears", None, "No rotation.", trigger="the boss Summon attack")

# ------------------------------------------------------------------ Monster Arena
EFFECTS["Event_LowGravity"] = fx(
    "Arena", "Low gravity event",
    [pe("FloatMotes", T + "VFX_Mote.png", rate=20, life=(4.0, 6.0), speed=(0.5, 1), size=seq((0, 0.4), (0.5, 0.7), (1, 0.2)),
        transp=seq((0, 1), (0.2, 0.2), (0.8, 0.2), (1, 1)), color="#BDF4FF", light=1, accel=(0, 1.5, 0), shape="Box",
        note="Shape = the arena floor box, 6 studs tall")],
    "airy chime on start; quiet whoosh loop", None, "Rate 8.", trigger="event start; ends with the event",
    note="Workspace.Gravity 196.2 -> 70 over 1 s (gameplay, not VFX)")
EFFECTS["Event_LavaFloor"] = fx(
    "Arena", "Lava floor event",
    [{"type": "Texture", "Texture": HZ + "HZ_LavaTile.png", "StudsPerTileU": 16, "StudsPerTileV": 16,
      "note": "on the arena floor's Top face; 3 s warning: Transparency 1 -> 0.4, then 0; scroll OffsetStudsU by "
              "1.5 studs/s; safe platforms get VFX_RingThin rings tinted #8CF06E"},
     pe("Embers", T + "VFX_Mote.png", rate=8, life=(1.5, 2.5), speed=(2, 4), size=seq((0, 0.4), (1, 0.1)),
        transp=seq((0, 0), (1, 1)), color=FIRE[1], light=1, accel=(0, 3, 0), shape="Box"),
     light(FIRE[2], 1, 30, 0, note="2-3 steady lights spread over the floor")],
    "warning rumble, then lava bubbling loop", None, "No scrolling, no embers.", trigger="event start (after a 3 s warning)")
EFFECTS["Event_DoubleDamage"] = fx(
    "Arena", "Double damage event",
    [pe("PowerAura", T + "VFX_SoftGlow.png", rate=4, life=(0.6, 0.9), speed=(1, 2), size=seq((0, 2), (1, 3)),
        transp=seq((0, 0.6), (1, 1)), color="#FF7A1A", light=1, shape="Box", lock=True, note="on every player"),
     pe("RisingSparks", T + "VFX_SparkStreak.png", rate=6, life=(0.5, 0.8), speed=(3, 6), size=seq((0, 0.6), (1, 0.1)),
        transp=seq((0, 0), (1, 1)), color="#FFD23F", light=1, orient="VelocityParallel", shape="Box")],
    "power-up sting on start", None, "Aura only.", trigger="event start",
    note="damage numbers turn orange and 20% bigger while it lasts")
EFFECTS["Event_Fog"] = fx(
    "Arena", "Fog event",
    [{"type": "Atmosphere", "Density": 0.45, "Haze": 2, "Color": "#9AA6B8", "tween": "2 s in, 2 s out"},
     pe("FogBanks", T + "VFX_FogSheet.png", rate=6, life=(6.0, 8.0), speed=(0.5, 1), size=seq((0, 30), (1, 40)),
        transp=seq((0, 1), (0.3, 0.75), (0.7, 0.75), (1, 1)), color="#C8D0DC", rot=(0, 360), rotspeed=(-3, 3),
        shape="Box")],
    "soft wind loop", None, "Atmosphere only.", trigger="event start")
EFFECTS["Arena_EnemySpawn"] = fx(
    "Arena", "Enemy spawn at the arena gates",
    [pe("Circle", T + "VFX_SummonCircle.png", burst=1, life=(1.0, 1.0), size=seq((0, 2), (0.2, 6), (1, 6)),
        transp=seq((0, 0.2), (0.8, 0.3), (1, 1)), color="#B04DFF", light=1, rot=(0, 360), rotspeed=(120, 120), flat=True),
     smoke(n=6, size=(2, 4), color="#2A2A33")],
    "short portal 'vwoom'", None, "No rotation.", trigger="each enemy spawn")


# ------------------------------------------------------------------ checks and output
def check():
    problems = []
    for eid, e in EFFECTS.items():
        for L in e["layers"]:
            if L.get("type") != "ParticleEmitter":
                continue
            lmax = L["Lifetime"][1]
            for q, cap in CAPS.items():
                c = L["count"][q]
                alive = c.get("burst", 0) + c.get("rate", 0) * lmax
                if alive > cap + 1e-6:
                    problems.append("%s/%s %s: %.0f alive > %d" % (eid, L["name"], q, alive, cap))
            for key in ("Texture",):
                p = os.path.join(ROOT, L[key])
                if not os.path.exists(p):
                    problems.append("%s/%s missing %s" % (eid, L["name"], L[key]))
        for L in e["layers"]:
            for key in ("Texture", "outline", "fill", "outline_cb", "fill_cb"):
                if key in L and isinstance(L[key], str) and L[key].endswith(".png"):
                    if not os.path.exists(os.path.join(ROOT, L[key])):
                        problems.append("%s missing %s" % (eid, L[key]))
            if L.get("type") == "Mesh" and "<" not in L["file"]:
                if not os.path.exists(os.path.join(ROOT, L["file"])):
                    problems.append("%s missing %s" % (eid, L["file"]))
    return problems


def main():
    data = {
        "version": "Update3-VFX-1",
        "units": "studs, seconds; sizes for the base size named in each effect",
        "caps": {"aliveParticlesPerEmitter": CAPS, "qualityScale": QSCALE},
        "rules": {
            "lod": "Full effects only within 120 studs of the camera (LOD0). 120-250 studs: only Beams, the "
                   "projectile mesh and the hit flash. Beyond 250: nothing (damage numbers have MaxDistance 120).",
            "pooling": "Pool emitters, beams, projectile meshes and damage numbers; never Instance.new in a hit.",
            "reducedMotion": "Settings toggle: no camera shake, no light flashes, particle counts x0.5, the listed "
                             "per-effect changes.",
            "noFullScreenFlash": "No effect covers the screen or flashes it; flashes stay local to the world point.",
            "flatParticles": "flat=True layers lie on the ground: Orientation VelocityPerpendicular, "
                             "EmissionDirection Top, Speed 0.01, SpreadAngle 0 and the emitter's part level.",
            "cameraShake": "Only for the local player's own abilities and boss events; amplitude in studs of "
                           "camera offset with a decaying random shake at `frequency` Hz.",
        },
        "effects": EFFECTS,
    }
    with open(os.path.join(ROOT, "vfx_data.json"), "w") as fh:
        json.dump(data, fh, indent=1)
    probs = check()
    print("effects:", len(EFFECTS), "| problems:", len(probs))
    for p in probs:
        print("  ", p)
    return data


if __name__ == "__main__":
    main()
