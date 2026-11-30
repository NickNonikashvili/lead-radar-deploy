"""??? - The Last Witness (Grade ???). Dev name only; in game everything about it shows as ???.

Style: wrong. Smooth motion is authored first and then resampled by wrongify() into Constant-eased stutter
frames with skipped and repeated frames; impossible holds are exact (zero drift) holds in poses no one can hold.
Run via const_god_build_all.py.
"""
from const_god_lib import *

C = "Last_Witness"
G = "Grade_Unknown/" + C
ST = "???"


def ready():
    p = stand(depth=0.0, width=-0.05).torso(-3, 0, 0).head(-6)
    p.arm("R", S("R", u=-1, o=0.05, f=0.05), S("R", u=-1, f=0.15))
    p.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    return p


def build():
    constellation(C, "??? (The Last Witness)", "???", "Remembered as nobody",
                  "Wrong. Small, ordinary, human gestures (a hand to the chest, a hand over someone's eyes, setting "
                  "down a light) performed by a body that does not obey animation: it never breathes, it snaps "
                  "between poses on Constant frames, frames go missing, a frame from a moment ago comes back, and "
                  "it holds poses no living body can hold (leaning past balance, perfectly still). Black light with "
                  "a thin white edge: every effect reads as an absence, a hole cut in the screen.", G,
                  "Bare hands (`none`); `lantern` for Lantern. Folder/anim names use the dev-only name; in game the "
                  "name, grade and holder are all ???.")
    R = ready()

    # ---------------------------------------------------------------- stance: no breathing, single skipped frames
    A = Anim(C + "_Style_Stance", 4.0, "none", "upper", "Action2", style=ST, loop=True, group=G, kind="Stance",
             const=C)
    n = Pose().torso(-3, 0, 0).head(-6)
    n.arm("R", S("R", u=-1, o=0.05, f=0.05), S("R", u=-1, f=0.15))
    n.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    tilt = n.copy().head(-14, 0, 11)
    twitch = n.copy().nudge("RightHand", (24, 0, 0)).nudge("RightLowerArm", (12, 0, 0))
    look = n.copy().head(-4, 16, 0)
    A.frames([(0.0, n), (1.3, tilt), (1.42, n), (2.55, twitch), (2.6, n), (3.3, look), (3.34, n), (4.0, n)])
    A.timing = "4.0 s loop at Action2, all Constant. No breathing at all; three single-frame snaps (1.30, 2.55, 3.30 s)."
    A.spec("Upper-body overlay: absolute stillness. No breath, no sway. Every second or so one thing changes for a "
           "single frame and snaps back: a head tilt, a finger twitch, a glance.",
           vfx="A thin white outline around the body; the inside of the outline is very slightly darker than it "
               "should be.", sfx="None. The ambient sound near the holder is 10% quieter.")
    A.write()

    # ---------------------------------------------------------------- flourish
    A = Anim(C + "_Style_Flourish", 1.5, "none", style=ST, group=G, kind="Flourish", const=C)
    reach = stand(depth=0.0, width=-0.05).torso(4, 0, 0).head(30)
    reach.arm("R", S("R", f=0.8, u=0.6, o=0.1), S("R", f=0.7, u=0.75))
    reach.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    lean = Pose().root(y=-0.05, rx=-26).legs(r=(0.45, 0.0), l=(-0.45, 0.0)).torso(4, 0, 0).head(34)
    lean.arm("R", S("R", f=0.8, u=0.65, o=0.1), S("R", f=0.7, u=0.8))
    lean.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    A.key(0, R).key(0.45, reach).key(0.6, lean, "Linear", "In").key(1.1, lean, "Constant", "In").key(1.5, R)
    wrongify(A, step=0.07, skip=0.3, repeat=0.15, seed=11, keep=(0.45, 0.6, 1.1))
    A.mark(0.6, "VFX_HoleOpens").mark(1.1, "SFX_NoteMissing")
    A.timing = ("1.5 s, Constant frames only. Head and hand rise toward a star (stutter, frames skipped), then an "
                "impossible hold 0.60-1.10 s leaning 26 degrees forward past balance, then it is simply upright.")
    A.spec("Flourish: looks up and lifts a hand toward a star with stuttering, missing frames; leans past the point "
           "of falling and stays there, perfectly still; then is upright with nothing in between.",
           vfx="A small black star with a white rim where the hand points.", sfx="A single music note that is missing from the score.")
    A.write()

    # ---------------------------------------------------------------- Recall (signature)
    A = Anim(C + "_Recall", 1.2, "none", style=ST, group=G, const=C)
    chest = stand(depth=0.05, width=-0.05).torso(-8, 0, 0).head(-18)
    chest.reach("R", (0.15, 0.35, -0.8), pole=(1, -0.7, 0.4))
    chest.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    m1 = stand(depth=0.0, width=0.1).torso(8, 0, 0).head(20)          # a borrowed raised-arm call
    m1.arm("R", S("R", u=1, o=0.2), S("R", u=1, o=0.1)).arm("L", S("L", u=-0.8, o=0.4), S("L", u=-0.5, o=0.4, f=0.5))
    m2 = stand(depth=0.3, width=0.15, turn=-25).torso(6, -25, 0).head(0, 40)   # a borrowed throw
    m2.arm("R", S("R", u=0.3, o=0.8, f=-0.45), S("R", u=1, f=0.1)).arm("L", D(f=1, u=0.2), D(f=1, u=0.2), world=True)
    m3 = stand(depth=0.7, lean=14, width=0.3).torso(-16, 0, 0).head(10)  # a borrowed ground slam
    m3.arm("R", S("R", f=0.6, u=-0.8), S("R", f=0.3, u=-1)).arm("L", S("L", f=0.6, u=-0.8), S("L", f=0.3, u=-1))
    out = stand(depth=0.1, width=-0.05, stride=0.3).torso(-4, 0, 0).head(-2)
    out.arm("R", D(f=1, u=0.12), D(f=1, u=0.15), world=True)
    out.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    A.key(0, R).key(0.3, chest, "Constant", "In")
    wrongify(A, step=0.06, skip=0.3, repeat=0.1, seed=21, keep=(0.3,), until=0.3)
    A.frames([(0.36, m1), (0.42, m2), (0.48, m3), (0.6, out), (0.92, out), (0.98, lerp_pose(out, R, 0.7)),
              (1.2, R)])
    A.mark(0.0, "VFX_ChestHole").mark(0.36, "VFX_BorrowedMemory").mark(0.6, "Release").mark(0.6, "SFX_Recall")
    A.timing = ("1.2 s. Hand to chest 0-0.30 s (stuttered), three borrowed-pose frames at 0.36 / 0.42 / 0.48 s, "
                "release at 0.60 s, impossible hold to 0.92 s, then it is back at rest with one frame skipped.")
    A.spec("Signature: casts the signature power of any constellation lit in the server's sky at ??? strength. "
           "Hand to the chest, then the body flickers through three poses that belong to other constellations, "
           "then an open palm forward as the borrowed power fires. Game code then spawns that power's own VFX.",
           tell="0.6 s: hand to chest and the three-frame flicker. The recalled power keeps its ORIGINAL tell and "
                "counterplay (its own ground glows, windup VFX), just at x5.0. Catch the Witness in an empty server "
                "and this does nothing (no lit stars to recall). It can't repeat the same power twice in a row.",
           vfx="Black hole in the chest with a white edge, then the borrowed power rendered in black light with a "
               "white rim instead of its usual colour.",
           sfx="A whisper of the original power's sound, played backwards, then the real sound.")
    A.write()

    # ---------------------------------------------------------------- Forget (grab)
    A = Anim(C + "_Forget", 0.9, "none", style=ST, group=G, const=C)
    coil = stand(depth=0.05, width=-0.05).torso(-2, 0, 0).head(-4)
    coil.reach("R", (0.7, 0.6, -0.9), pole=(1, -0.7, 0.3))
    coil.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    grab = stand(depth=0.15, lean=8, width=-0.05, stride=0.45).torso(-6, 0, 0).head(2)
    grab.arm("R", D(f=1, u=0.35), D(f=1, u=0.3), world=True)
    grab.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    A.key(0, R).key(0.18, coil, "Linear", "In").key(0.3, grab, "Linear", "In").key(0.62, grab, "Constant", "In")
    A.key(0.9, R)
    wrongify(A, step=0.05, skip=0.25, repeat=0.1, seed=31, keep=(0.18, 0.3, 0.45, 0.62))
    A.mark(0.3, "HitStart").mark(0.45, "HitEnd").mark(0.3, "VFX_HUDFlicker").mark(0.3, "SFX_Hush")
    A.timing = ("0.9 s, Constant frames. Hand rises 0-0.18 s, grab window 0.30-0.45 s, impossible hold of the "
                "outstretched hand to 0.62 s, back to rest.")
    A.spec("A close-range grab: one hand lifts and is laid over the target's eyes. On hit their constellation is "
           "silenced for 4 s, all their cooldowns reset to full and their HUD flickers out.",
           tell="0.30 s and it is a grab: grabs lose to attacks, so attack into it. The raised hand at chest height "
                "(0.18 s) is the cue.",
           vfx="On hit, a black rectangle with a white edge over the victim's eyes; the victim's HUD blinks out.",
           sfx="Every sound cuts for the victim for 0.5 s.")
    A.write()

    # ---------------------------------------------------------------- Unwrite (line erase)
    A = Anim(C + "_Unwrite", 1.1, "none", style=ST, group=G, const=C)
    coil = stand(depth=0.1, width=-0.05, turn=15).torso(-2, 20, 0).head(-4, -20)
    coil.reach("R", (-0.7, 0.7, -0.9), pole=(1, -0.4, 0.4))
    coil.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    wipe = stand(depth=0.15, width=-0.05, stride=0.35, turn=-5).torso(-4, -8, 0).head(-2, 8)
    wipe.arm("R", D(f=1, u=0.05), D(f=1, u=0.05), world=True)
    wipe.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    A.key(0, R).key(0.3, coil, "Linear", "In").key(0.44, coil, "Linear", "In").key(0.5, wipe, "Linear", "In")
    A.key(0.76, wipe, "Constant", "In").key(1.1, R)
    wrongify(A, step=0.06, skip=0.3, repeat=0.12, seed=41, keep=(0.3, 0.44, 0.5, 0.76))
    A.mark(0.5, "Release").mark(0.5, "VFX_EraseLine").mark(0.5, "SFX_PageTurnReverse")
    A.timing = "1.1 s, Constant frames. Flat hand drawn across the body 0-0.44 s, the wipe lands at 0.50 s, held still to 0.76 s."
    A.spec("Draws a flat hand back across the body, then wipes it straight out along a line. Projectiles, summons, "
           "constructs, traps, walls and shields on that line stop existing.",
           tell="0.5 s; the line is exactly where the flat hand points. Keep your summons and walls off his "
                "forward line, and don't hide behind a shield in front of him.",
           vfx="A straight black band with a white edge, as if the screen were cut; things in it vanish without "
               "any effect, no debris.", sfx="Silence where the line is, a reversed page-turn.")
    A.write()

    # ---------------------------------------------------------------- Night Shift
    A = Anim(C + "_Night_Shift", 0.9, "none", style=ST, group=G, const=C)
    temples = stand(depth=0.0, width=-0.05).torso(2, 0, 0).head(10)
    temples.reach("R", R_TEMPLE, pole=(1, -0.4, 0.2)).reach("L", L_TEMPLE, pole=(-1, -0.4, 0.2))
    awake = stand(depth=0.0, width=-0.05).torso(-3, 0, 0).head(0)
    awake.arm("R", S("R", u=-1, o=0.05, f=0.05), S("R", u=-1, f=0.15))
    awake.arm("L", S("L", u=-1, o=0.05, f=0.05), S("L", u=-1, f=0.15))
    A.key(0, R).key(0.15, temples, "Constant", "In")
    wrongify(A, step=0.05, skip=0.3, repeat=0.1, seed=51, keep=(0.15,), until=0.15)
    A.frames([(0.4, awake), (0.9, R)])
    A.mark(0.4, "Release").mark(0.4, "VFX_NightLines").mark(0.4, "SFX_EyesOpen")
    A.timing = "0.9 s. Fingers to temples by 0.15 s, impossible hold to 0.40 s, then the hands are simply down: on."
    A.spec("Fingertips to both temples, held without a tremor, then the hands are simply down again. For 8 s it sees "
           "every enemy's cooldowns and a faint line toward their next attack.",
           tell="Self-buff; for 8 s its eyes show two tiny white points. It reads attack DIRECTIONS, not feints: "
                "feint and change direction late.",
           vfx="Two white pin-points in the eyes for 8 s.", sfx="A soft click, like a lamp switching on in another room.")
    A.write()

    # ---------------------------------------------------------------- Lantern (the one gentle motion)
    A = Anim(C + "_Lantern", 1.1, "lantern", style=ST, group=G, const=C)
    low = kneel("R", lean=10).torso(-8, 0, 0).head(-14)
    low.arm("L", S("L", f=0.7, u=-0.7, o=0.1), S("L", f=0.35, u=-0.95))
    low.arm("R", S("R", f=0.4, u=-0.9, o=0.1), S("R", f=0.6, u=-0.8))
    half = lerp_pose(low, R, 0.55)
    A.key(0, R).key(0.45, low).key(0.6, low, "Cubic", "Out").key(0.9, half, "Constant", "In").key(1.1, R)
    A.mark(0.6, "Release").mark(0.6, "VFX_LanternLit").mark(0.6, "SFX_LanternSet")
    A.timing = ("1.1 s. The only smooth ??? motion: kneels and sets the light down (planted at 0.60 s), starts to "
                "rise, and one frame is missing at 0.90 s (it is simply standing).")
    A.spec("Kneels and sets a small light on the ground (12-stud radius, 10 s). Allies inside can't be silenced or "
           "erased and regenerate 3%/s; enemies inside are revealed. Deliberately gentle and smooth, the one warm "
           "thing it does, with one missing frame at the end so it still feels wrong. (The preview keeps the "
           "lantern in hand after 0.60 s; in game the prop detaches at Release.)",
           tell="A warm, visible 12-stud circle: don't fight inside it (you are revealed and they regenerate); pull "
                "the fight out of the light.",
           vfx="The only warm light in the kit: a small candle-gold lantern, soft circle; everything else stays "
               "black-and-white.", sfx="Glass set on stone, a quiet flame.")
    A.write()

    # ---------------------------------------------------------------- Ultimate 1: The Sky Remembers
    A = Anim(C + "_Ult_The_Sky_Remembers", 1.5, "none", style=ST, group=G, kind="Ultimate",
             ability="The Sky Remembers", const=C)
    up = Pose().root(y=0.0, rx=12).legs(r=(0.45, 0.0), l=(-0.45, 0.0)).torso(16, 0, 0).head(30)
    up.arm("R", S("R", u=0.8, f=0.6, o=0.3), S("R", u=0.9, f=0.5, o=0.3))
    up.arm("L", S("L", u=0.8, f=0.6, o=0.3), S("L", u=0.9, f=0.5, o=0.3))
    drop = Pose().root(y=0.0, rx=12).legs(r=(0.45, 0.0), l=(-0.45, 0.0)).torso(16, 0, 0).head(30)
    drop.arm("R", S("R", u=-1, o=0.05, f=-0.2), S("R", u=-1, f=-0.1))
    drop.arm("L", S("L", u=-1, o=0.05, f=-0.2), S("L", u=-1, f=-0.1))
    A.key(0, R).key(0.55, up, "Constant", "In")
    wrongify(A, step=0.07, skip=0.3, repeat=0.15, seed=61, keep=(0.55,), until=0.55)
    A.frames([(1.0, drop), (1.18, lerp_pose(drop, R, 0.5)), (1.3, drop), (1.36, R), (1.5, R)])
    A.mark(0.0, "VFX_StarsDim").mark(1.0, "Release").mark(1.0, "VFX_StarsFall").mark(1.0, "SFX_SkyBreath")
    A.timing = ("1.5 s. Stuttering rise 0-0.55 s, impossible hold 0.55-1.00 s (leaning back 28 degrees, zero drift), "
                "release at 1.00 s when the arms simply drop; a frame of the dropped pose comes back at 1.30 s.")
    A.spec("Ultimate (once per in-game night). Looks up and lifts both arms in stuttering frames, then holds a lean "
           "no one could hold, absolutely still, while every lit star in the server sky dims. At release the arms "
           "simply drop and the stars begin to fall onto the chosen area for 6 s.",
           tell="1.0 s windup with the whole sky dimming (server-wide cue). Meteors = lit stars (min 5, max 40) and "
                "EACH has a 1 s ground glow before it lands: read the glows and keep moving. It won't come back "
                "until the next in-game night.",
           vfx="Stars go dark in the skybox; each meteor is a black streak with a white edge, its ground glow a "
               "white ring around a black disc; impacts leave brief holes in the screen, not fire. No blood.",
           sfx="The world's ambience drains during the hold; release = one long low breath; impacts are muffled thumps.",
           cam="Caster: no shake at all during the hold (unnaturally steady). Others in the area: slight "
               "desaturation for 6 s.")
    A.write()

    # ---------------------------------------------------------------- Ultimate 2: Last Light
    A = Anim(C + "_Ult_Last_Light", 1.3, "none", style=ST, group=G, kind="Ultimate", ability="Last Light", const=C)
    cross = Pose().root(y=0.25).legs(rlift=0.3, llift=0.3, rtoe=40, ltoe=40).torso(-6, 0, 0).head(-16)
    cross.reach("R", L_SHOULDER, pole=(1, -0.8, 0.3)).reach("L", R_SHOULDER, pole=(-1, -0.8, 0.3))
    open_ = Pose().root(y=0.25).legs(rlift=0.3, llift=0.3, rtoe=40, ltoe=40).torso(12, 0, 0).head(24)
    open_.arm("R", S("R", o=1, u=0.2, f=0.05), S("R", o=1, u=0.25, f=0.1))
    open_.arm("L", S("L", o=1, u=0.2, f=0.05), S("L", o=1, u=0.25, f=0.1))
    A.key(0, R).key(0.4, cross, "Constant", "In")
    wrongify(A, step=0.06, skip=0.25, repeat=0.12, seed=71, keep=(0.4,), until=0.4)
    A.frames([(0.85, open_), (1.02, lerp_pose(open_, R, 0.6)), (1.14, R), (1.3, R)])
    A.mark(0.0, "VFX_Outline").mark(0.85, "Release").mark(0.85, "VFX_BecomeLight").mark(0.85, "SFX_LastLight")
    A.timing = ("1.3 s. Stuttered rise onto the toes with arms crossed 0-0.40 s, impossible hold (floating on "
                "tiptoe, zero drift) 0.40-0.85 s, release at 0.85 s: arms open in one frame, hit-stop to 1.02 s.")
    A.spec("Ultimate (once per real hour). Crosses its arms over its chest and rises onto its toes, then hangs "
           "there, perfectly still, before the arms are open: it becomes pure light for 10 s (health can't drop "
           "below 1, Recall has no cooldown, attacks leave blinding light).",
           tell="0.85 s hold; then a white silhouette with a black core for 10 s. Survive the 10 s (it can't die, "
                "but it can be kited and blocked) and it won't return for an hour.",
           vfx="Body becomes a white outline filled with black; each attack leaves a white afterimage that blinds "
               "on contact.", sfx="A single sustained high note for 10 s.",
           cam="Caster: slight white vignette.")
    A.write()

    # ---------------------------------------------------------------- Passive: The Last Witness (lockouts halved)
    A = Anim(C + "_Passive_The_Last_Witness", 0.6, "none", style=ST, group=G, kind="Passive",
             ability="The Last Witness", const=C)
    slump = stand(depth=0.3, lean=10, width=-0.05).torso(-20, 0, 6).head(-30, 0, 10)
    slump.arm("R", S("R", u=-1, o=0.05, f=0.25), S("R", u=-1, f=0.2))
    slump.arm("L", S("L", u=-1, o=0.05, f=0.2), S("L", u=-1, f=0.2))
    A.frames([(0.0, slump), (0.22, R), (0.3, slump), (0.34, R), (0.6, R)])
    A.mark(0.22, "VFX_LockoutShrugged").mark(0.22, "SFX_Reassert")
    A.timing = ("0.6 s. Played when a stun / root / freeze / sleep ends early (every lockout on it is halved): from "
                "the stunned slump straight to standing on one frame at 0.22 s; the slump comes back for one frame "
                "at 0.30 s.")
    A.spec("Passive: lockouts on it are halved and it can't be silenced, erased or made to forget. When a lockout "
           "ends early it doesn't recover, it is simply standing again.",
           tell="Your stun lasts half as long as you think: the one-frame snap upright means it can act now. Time "
                "your follow-up for half duration.",
           vfx="A white flash of its outline at the snap; silence/erase attempts show a small white 'x' and fail.",
           sfx="A dry click.")
    A.write()
