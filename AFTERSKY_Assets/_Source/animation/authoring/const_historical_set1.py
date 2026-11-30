"""Historical constellations, set 1: Musashi, Leonidas, Joan of Arc, Tesla, Archimedes."""
from const_historical_lib import Anim, Pose, stance, two_hand, upper, unit, write_all

# =============================================================================================== MUSASHI
MUSASHI = dict(
    folder="Musashi", name="Musashi", epithet="The Sword Saint", style="Dual blades, counter-fighter",
    weapon="katana (long sword, right hand). The left hand holds the short sword (wakizashi); the preview prop set "
           "has no paired long+short blade, so the left blade is implied. Oar Blade uses the greatsword prop.",
    style_anim="Niten Ichi-ryu: upright, relaxed, almost motionless. Knees soft, weight centred, long sword one-handed "
               "at middle level aimed at the opponent's throat, short sword low and forward as a second guard. He does "
               "not bounce or feint; the only motion is breath and a slow circling of the long sword's tip (seme). "
               "Everything is economical until the counter, which is instant. Light: thin amber edge on both blades.",
    passive="Two Heavens. You can parry with either blade. A perfect parry gives a free, instant counter-slash.",
    abilities=["Void Step. A silent step forward that passes through an enemy's swing if timed during its windup, "
               "leaving you behind them.",
               "Late Arrival. For 5 s your next attack is delayed by 0.4 s and cannot be parried.",
               "Oar Blade. Draw a huge wooden blade for one slow overhead that breaks posture instantly on hit or block."],
    counterplay="Void Step needs your windup to pass through; throw lights instead of heavies. Late Arrival is beaten "
                "by simply blocking or stepping back.",
)


def musashi_arms(P, tip=(0.0, 0.0), space="chest"):
    """Long sword at middle level aimed at the throat; short (implied) sword low and forward."""
    P.arm("R", (0.75, 0.05, -1.55), (-0.12 + tip[0], 0.42 + tip[1], -1), space)
    P.arm("L", (-0.85, -0.35, -1.25), (0.25, 0.05, -1), space)
    return P


def musashi_base():
    P = stance(y=-0.22, ry=-8, r=(0.05, 0.4, 0), l=(0, -0.45, 0), w=0.1, ut=(0, 6, 0))
    musashi_arms(P)
    return P.head(-3, 0)


def musashi():
    C = "Musashi"
    B = musashi_base()
    out = []

    # --- Style stance: upper overlay, breath + circling tip
    a = Anim(C, "Style_Stance", 3.2, loop=True, priority="Action2", mask="upper", weapon="katana", lag=0.12,
             kind="style",
             desc="Upper-body overlay while Musashi is channeled. Long sword one-handed at middle level, short sword low "
                  "and forward; breath lifts the chest and the long sword's tip draws a slow small circle.",
             vfx="Faint amber edge-light along both blades, brightening slightly on each inhale.",
             sfx="None (silence is the style).")
    for i, (t, tip, br) in enumerate([(0, (0, 0), 0), (0.8, (0.06, 0.05), 2), (1.6, (0, 0.1), 3),
                                      (2.4, (-0.06, 0.05), 1)]):
        P = Pose(); P.torso(br, 6, 0)
        musashi_arms(P, tip)
        P.head(-3, 0, upper_only=True)
        a.at(t, upper(P), "Cubic", "InOut")
    out.append(a)

    # --- Flourish: ash-flick (chiburi) then the two blades crossed before the face
    a = Anim(C, "Style_Flourish", 1.5, weapon="katana", kind="style", phases=None,
             desc="Signature taunt. Raises the long sword, snaps it down-right in a chiburi flick that throws ash off the "
                  "edge, then crosses both blades in an X before his face and returns to guard.",
             vfx="Ash flick off the long-sword edge at VFX_AshFlick; amber X-glint where the blades cross.",
             sfx="Sharp air cut at the flick; a soft steel kiss when the blades cross.",
             cam="No camera move (it is a taunt, not an ability).")
    a.at(0, B)
    P = musashi_base(); P.root(-0.15, ry=-14); P.feet((0.05, 0.4, 0), (0, -0.45, 0), 0.1); P.torso(4, -12, 0)
    P.arm("R", (1.35, 1.15, -0.55), (0.25, 1, 0.25)); P.head(-2, 0)
    a.at(0.28, P, "Cubic", "In")
    P = musashi_base(); P.root(-0.4, ry=-10); P.feet((0.05, 0.4, 0), (0, -0.45, 0), 0.1); P.torso(-8, -18, -4)
    P.arm("R", (1.55, -0.45, -0.85), (0.55, -0.65, -0.55)); P.head(-6, 0)
    a.at(0.44, P, "Cubic", "Out").mark(0.44, "VFX_AshFlick", "SFX_Flick")
    a.at(0.72, P, "Cubic", "InOut")
    P = musashi_base(); P.root(-0.25, ry=-6); P.feet((0.05, 0.4, 0), (0, -0.45, 0), 0.1); P.torso(0, -6, 0)
    P.arm("R", (0.95, 0.35, -1.25), (-0.15, 1, -0.3)); P.head(-3, 0)
    a.at(0.88, P, "Cubic", "InOut")
    P = musashi_base(); P.root(-0.2, ry=-4); P.feet((0.05, 0.4, 0), (0, -0.45, 0), 0.1); P.torso(2, 2, 0)
    P.arm("R", (0.35, 0.75, -1.35), (-0.65, 0.85, -0.25)); P.arm("L", (-0.35, 0.75, -1.35), (0.65, 0.85, -0.25))
    P.head(-2, 0)
    a.at(1.02, P, "Cubic", "Out").mark(1.02, "VFX_CrossGlint")
    a.at(1.18, P, "Cubic", "InOut")
    a.at(1.5, B)
    out.append(a)

    # --- Passive: Two Heavens perfect parry -> free counter-slash
    a = Anim(C, "Two_Heavens", 0.62, weapon="katana", lag=0.02, kind="passive", phases=(0.12, 0.26),
             desc="Plays the instant a perfect parry lands (with either blade). The left (short) blade is still up and "
                  "across from the deflection while the long sword is already chambered at the right hip; one flat "
                  "right-to-left counter-slash at chest height, then back to guard. Free: no stamina, no cooldown.",
             tell="None needed: it only exists because the attacker was perfectly parried. The parry flash itself is "
                  "the read (opponents learn not to throw predictable heavies into him).",
             vfx="Amber parry flare on the left blade at frame 0; ash-and-ink spark burst on hit; thin bronze arc trail.",
             sfx="Parry ring (bright) then a dry, fast cut.",
             cam="2-frame hit-stop on HitStart for the attacker; tiny camera kick toward the cut direction.")
    P = stance(y=-0.32, ry=-22, r=(0.05, 0.45, 0), l=(0, -0.45, 0), w=0.12, ut=(2, -22, 0))
    P.arm("L", (-0.25, 0.95, -1.35), (0.85, 0.55, -0.2)); P.arm("R", (1.15, -0.25, -0.45), (0.95, 0.15, -0.35))
    P.head(-2, 0)
    a.at(0, P, "Cubic", "In")
    Q = P.copy(); Q.torso(0, -28, 0); Q.arm("R", (1.3, -0.15, -0.35), (1, 0.2, 0.15)); Q.head(-2, 0)
    a.at(0.08, Q, "Cubic", "In")
    P = stance(y=-0.42, ry=10, r=(0.05, 0.5, 0), l=(0, -0.5, 0), w=0.12, ut=(-8, 25, 0))
    P.arm("R", (0.15, 0.25, -2.3), (-0.7, 0.05, -0.75), "root"); P.arm("L", (-0.9, 0.4, -1.1), (0.4, 0.4, -1))
    P.head(-4, 0)
    a.at(0.17, P, "Cubic", "Out").mark(0.12, "HitStart").mark(0.26, "HitEnd").mark(0.14, "SFX_Cut")
    P = stance(y=-0.38, ry=16, r=(0.05, 0.5, 0), l=(0, -0.5, 0), w=0.12, ut=(-6, 38, 0))
    P.arm("R", (-0.9, 0.0, -1.6), (-1, -0.1, 0.1), "root"); P.arm("L", (-0.9, 0.2, -1.0), (0.3, 0.3, -1))
    P.head(-4, 0)
    a.at(0.3, P, "Cubic", "InOut")
    a.at(0.62, B)
    out.append(a)

    # --- Void Step
    a = Anim(C, "Void_Step", 0.72, weapon="katana", lag=0.03, phases=(0.08, 0.38),
             desc="A silent, low gliding step. He sinks, turns his shoulder into the line and slides through the "
                  "attacker's swing with both blades trailing low behind him, then rises looking back over his right "
                  "shoulder. Physics carries him ~10 studs forward; on the last frame game code snaps his facing to "
                  "the target he passed (the look-back pose sells the turn). Only passes through if timed during an "
                  "enemy windup.",
             tell="A 0.08 s dip is all the warning there is, so the counter is structural, not reactive: Void Step needs "
                  "your windup to pass through. Lights (0.12-0.2 s windups) leave no window; heavies give him one.",
             vfx="No trail, no flash (silent). A faint amber after-image stays where he started for 0.3 s.",
             sfx="Deliberately none: Footstep SFX are muted for this animation. A low hush on IFrameEnd only.",
             cam="Slight FOV narrowing during the i-frames, release on IFrameEnd.")
    a.at(0, B)
    P = stance(y=-0.6, rx=-6, ry=-20, r=(0.05, 0.45, 0), l=(0, -0.5, 0), w=0.14, ut=(-14, -10, 0))
    P.arm("R", (1.35, -0.6, 0.1), (0.35, -0.35, 1)); P.arm("L", (-1.3, -0.65, 0.05), (-0.35, -0.35, 1))
    P.head(-2, 0)
    a.at(0.08, P, "Cubic", "Out").mark(0.08, "IFrameStart")
    P = stance(y=-0.85, rx=-10, ry=-35, r=(0.1, 0.95, 0), l=(-0.05, -0.95, 0), w=0.14, ut=(-12, -10, 0))
    P.arm("R", (1.45, -0.55, 0.45), (0.3, -0.25, 1)); P.arm("L", (-1.2, -0.6, 0.35), (-0.3, -0.3, 1))
    P.head(-4, 25)
    a.at(0.24, P, "Linear").mark(0.24, "Footstep")
    P = stance(y=-0.6, rx=-4, ry=-40, r=(0.1, 0.85, 0), l=(-0.05, -0.8, 0), w=0.14, ut=(-4, -28, 0))
    P.arm("R", (1.3, -0.3, 0.6), (0.4, 0.1, 1)); P.arm("L", (-1.1, -0.4, 0.3), (-0.2, -0.1, 1))
    P.head(-2, -60, stab=0.9)
    a.at(0.38, P, "Cubic", "Out").mark(0.38, "IFrameEnd", "SFX_Hush")
    P = stance(y=-0.35, ry=-40, r=(0.1, 0.7, 0), l=(-0.05, -0.65, 0), w=0.14, ut=(0, -40, 0))
    P.arm("R", (1.25, 0.1, 0.55), (0.3, 0.55, 1)); P.arm("L", (-0.9, -0.2, -0.6), (0.2, 0.2, 1))
    P.head(-2, -95, stab=0.95)
    a.at(0.56, P, "Cubic", "InOut")
    a.at(0.72, P)
    out.append(a)

    # --- Late Arrival (activation)
    a = Anim(C, "Late_Arrival", 0.9, priority="Action", mask="upper", weapon="katana", lag=0.06, phases=(0.42, 0.42),
             desc="Activation (upper-body, usable while walking). He lets both blades sink to his sides, tips down, "
                  "and exhales; the chin lowers then lifts. For 5 s his next attack becomes Late_Arrival_Strike.",
             tell="The lowered, tip-down blades plus an amber hourglass glint on his long sword stay visible for the "
                  "whole 5 s buff: opponents can see the delayed attack is loaded.",
             vfx="VFX_Hourglass: small amber hourglass rune on the long-sword guard, held until the buff is spent.",
             sfx="Slow exhale; a single low wooden 'tock'.")
    Pa = Pose(); Pa.torso(0, 6, 0); musashi_arms(Pa); Pa.head(-3, 0, upper_only=True)
    a.at(0, upper(Pa))
    P = Pose(); P.torso(4, 4, 0)
    P.arm("R", (1.6, -0.75, -0.5), (0.15, -0.8, -0.55)); P.arm("L", (-1.6, -0.75, -0.45), (-0.15, -0.8, -0.55))
    P.head(-12, 0, upper_only=True)
    a.at(0.42, upper(P), "Cubic", "InOut").mark(0.42, "Release", "VFX_Hourglass", "SFX_Tock")
    P2 = P.copy(); P2.torso(-2, 4, 0); P2.head(-2, 0, upper_only=True)
    a.at(0.68, upper(P2))
    a.at(0.9, upper(Pa))
    out.append(a)

    # --- Late Arrival delayed strike
    a = Anim(C, "Late_Arrival_Strike", 1.25, weapon="katana", lag=0.04, phases=(0.62, 0.78),
             desc="The delayed, unparryable attack. A normal high windup (0.18 s), then a dead-still 0.4 s hold with "
                  "the long sword high, edging forward a few centimetres, then a vertical cut with a left-foot lunge.",
             tell="Honest 0.4 s freeze at the top of the windup, plus the amber hourglass glint flaring on the blade. "
                  "Parrying on reflex at the normal timing whiffs; blocking or one step back beats it cleanly.",
             vfx="Hourglass rune drains during the hold (VFX_LateHold); ash-spark trail on the cut; on hit, ink sparks.",
             sfx="A tight creak of the grip during the hold, then a heavy cut.",
             cam="Very slight push-in during the hold for the attacker only; no hit-stop on whiff.")
    a.at(0, B)
    P = stance(y=-0.18, ry=-10, r=(0.05, 0.45, 0), l=(0, -0.45, 0), w=0.1, ut=(6, -8, 0))
    P.arm("R", (0.7, 1.85, -0.45), (0.05, 0.55, 1), pole=(0.8, 0.2, 0.6)); P.arm("L", (-0.8, -0.1, -1.3), (0.2, 0.2, -1))
    P.head(-2, 0)
    a.at(0.18, P, "Cubic", "Out").mark(0.18, "VFX_LateHold")
    Q = stance(y=-0.26, ry=-10, r=(0.05, 0.5, 0), l=(0, -0.5, 0), w=0.1, ut=(5, -8, 0))
    Q.arm("R", (0.7, 1.85, -0.55), (0.05, 0.6, 1), pole=(0.8, 0.2, 0.6)); Q.arm("L", (-0.8, -0.1, -1.35), (0.2, 0.2, -1))
    Q.head(-2, 0)
    a.at(0.58, Q, "Cubic", "In", lag=0.0)
    P = stance(y=-0.6, ry=-4, r=(0.05, 0.6, 0), l=(0, -0.75, 0), w=0.12, ut=(-22, 0, 0))
    P.arm("R", (0.35, 0.0, -2.35), (0, -0.55, -1), "root"); P.arm("L", (-1.0, -0.3, -1.1), (0.2, -0.2, -1))
    P.head(-4, 0)
    a.at(0.72, P, "Cubic", "Out").mark(0.64, "HitStart").mark(0.78, "HitEnd").mark(0.62, "SFX_Cut")
    P = stance(y=-0.62, ry=-4, r=(0.05, 0.6, 0), l=(0, -0.75, 0), w=0.12, ut=(-26, 0, 0))
    P.arm("R", (0.45, -0.8, -1.9), (0.1, -1, -0.6), "root"); P.arm("L", (-1.0, -0.35, -1.0), (0.2, -0.2, -1))
    P.head(-6, 0)
    a.at(0.86, P, "Cubic", "InOut").mark(0.86, "Footstep")
    a.at(1.25, B)
    out.append(a)

    # --- Oar Blade
    a = Anim(C, "Oar_Blade", 1.55, weapon="greatsword", lag=0.05, phases=(0.72, 0.86),
             desc="Draws a huge wooden blade carved from an oar from over the right shoulder, raises it two-handed "
                  "high behind his head, holds, then brings it straight down in one slow overhead with a deep lunge. "
                  "Breaks posture instantly on hit or on block.",
             tell="Long, honest heavy telegraph: 0.72 s from start to HitStart, including a 0.15 s hold at the top with "
                  "the giant blade silhouetted above him. Blocking does not save you (it breaks posture on block); "
                  "sidestep or back out of its straight vertical line.",
             vfx="VFX_OarDraw: the oar materialises in bronze-lit driftwood splinters; dust-and-ash shock line along "
                  "the ground on impact; the blade dissolves into ash on recovery.",
             sfx="Creak of wet wood on the draw, a low whoosh, then a heavy wooden crack on impact.",
             cam="Camera shake (small) at HitStart; 3-frame hit-stop on hit or block.")
    a.at(0, B)
    P = stance(y=-0.2, ry=-12, r=(0.05, 0.45, 0), l=(0, -0.45, 0), w=0.1, ut=(4, -18, 0))
    P.arm("R", (1.15, 1.6, 0.25), (0.2, 1, 0.35), pole=(0.9, -0.3, -0.3)); P.arm("L", (-0.6, 0.4, -1.2), (0.2, 0.5, -1))
    P.head(-2, 0)
    a.at(0.22, P, "Cubic", "InOut").mark(0.22, "VFX_OarDraw", "SFX_WoodCreak")
    P = stance(y=-0.15, rx=4, ry=-6, r=(0.05, 0.5, 0), l=(0, -0.55, 0), w=0.12, ut=(12, -4, 0))
    two_hand(P, (0.0, 1.45, -0.85), (0.1, 0.75, 1), gap=0.4, rpole=(1, -0.3, 0.3), lpole=(-1, -0.3, 0.3))
    P.head(-10, 0)
    a.at(0.55, P, "Cubic", "Out")
    Q = P.copy(); Q.root(-0.2, rx=5, ry=-6); Q.feet((0.05, 0.5, 0), (0, -0.55, 0), 0.12); Q.torso(15, -4, 0)
    two_hand(Q, (0.0, 1.5, -0.8), (0.1, 0.6, 1), gap=0.4, rpole=(1, -0.3, 0.3), lpole=(-1, -0.3, 0.3)); Q.head(-12, 0)
    a.at(0.68, Q, "Cubic", "In", lag=0.02)
    P = stance(y=-0.8, rx=-4, ry=-2, r=(0.05, 0.75, 0), l=(0, -0.95, 0), w=0.14, ut=(-26, 0, 0))
    two_hand(P, (0.05, -0.05, -2.2), (0, -0.45, -1), "root", gap=0.45)
    P.head(-6, 0)
    a.at(0.8, P, "Cubic", "Out").mark(0.72, "HitStart").mark(0.86, "HitEnd").mark(0.8, "SFX_Impact", "Footstep")
    P = stance(y=-0.85, rx=-5, ry=-2, r=(0.05, 0.75, 0), l=(0, -0.95, 0), w=0.14, ut=(-30, 0, 0))
    two_hand(P, (0.05, -0.6, -1.9), (0, -1, -0.5), "root", gap=0.45)
    P.head(-10, 0)
    a.at(1.0, P, "Cubic", "InOut").mark(1.05, "VFX_OarDissolve")
    a.at(1.55, B)
    out.append(a)
    return write_all(MUSASHI, out)


ALL = [musashi]

if __name__ == "__main__":
    import const_historical_lib as L
    for f in ALL:
        f()
    L.report()
