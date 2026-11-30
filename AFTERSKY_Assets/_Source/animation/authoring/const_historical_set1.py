"""Historical constellations, set 1: Musashi, Leonidas, Joan of Arc, Tesla, Archimedes."""
from const_historical_lib import Anim, Pose, stance, two_hand, upper, unit, write_all, mod, seed
from const_historical_moves import style_loop, throw, astride, jump_mount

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
    P = stance(y=-0.42, ry=10, r=(0.05, 0.5, 0), l=(0, -0.5, 0), w=0.12, ut=(-8, 25, 0)); seed(P, Q)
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



# =============================================================================================== LEONIDAS
LEONIDAS = dict(
    folder="Leonidas", name="Leonidas", epithet="The Last Stand", style="Shield and spear, anchor",
    weapon="sword_shield preview prop: the shield on the left forearm is the aspis; the right-hand blade stands in "
           "for his dory (spear), held overhand. No shield+spear prop exists in the preview set.",
    style_anim="An anchor that does not step back. Wide, low, left-shoulder-forward stance; the shield covers chin "
               "to knee and the spear rides overhand above the rim, tip angled down at the opponent's face. Motion is "
               "minimal and heavy: weight sinks rather than bounces, the head stays low behind the rim. Every action "
               "starts from the legs (stomp, drive, kick). Light: bronze rim-light on the shield face.",
    passive="Phalanx. Allies standing within 8 studs behind you take 30% less damage from projectiles in front of you. "
            "(No animation: it is an aura; VFX only, a faint bronze arc in front of the shield.)",
    abilities=["Shield Wall. Plant your shield as a physics wall for 4 s. It blocks everything from the front but can be "
               "shoved back by heavy attacks.",
               "Spartan Kick. A front kick with massive knockback. Near a ledge, it is a kill.",
               "Hold the Line. For 6 s you can't be knocked back, ragdolled or posture-broken, but you can't sprint."],
    counterplay="Get behind him. The shield only faces one way. Hold the Line makes him slow; kite him.",
)


def leo_arms(P, bob=0.0, tip=0.0, space="chest"):
    P.arm("L", (-0.15, 0.15 + bob, -1.15), None, space, pole=(-1, -0.7, 0.2))
    P.arm("R", (1.25, 1.45 + bob, 0.15), (0.05, -0.28 + tip, -1), space, pole=(1, -0.2, 0.6), wspace="root")
    return P


def leo_base():
    P = stance(y=-0.45, ry=-22, r=(0.15, 0.5, 0), l=(-0.1, -0.6, 0), w=0.18, ut=(-4, 0, 0))
    leo_arms(P)
    return P.head(-6, 0)


def leonidas():
    C = "Leonidas"
    B = leo_base()
    out = []

    def fn(P, s, c):
        P.torso(-4 + 1.5 * s, 0, 0)
        leo_arms(P, bob=0.04 * s, tip=0.03 * c)
        P.head(-6, 0, upper_only=True)
    out.append(style_loop(C, "sword_shield", 3.0, fn, lag=0.12,
                          desc="Upper overlay: shield up from chin to knee, spear overhand above the rim, head low. "
                               "The only motion is a slow, heavy breath that lifts the rim and a slight dip of the tip.",
                          vfx="Bronze rim-light along the shield edge; Phalanx arc VFX shows when allies stand behind.",
                          sfx="Leather creak on the inhale."))

    a = Anim(C, "Style_Flourish", 1.45, weapon="sword_shield", lag=0.04, kind="style",
             desc="Taunt: brings the spear down to strike the face of his own shield twice, then raises it back overhand "
                  "and settles lower into the stance, chin down: 'come and take it'.",
             vfx="Bronze sparks from the shield face on each strike.",
             sfx="Two heavy bronze clangs (SFX_ShieldBang), then a low exhale.")
    a.at(0, B)
    for i, t in enumerate((0.32, 0.66)):
        up = mod(B, dy=0.04, dry=-4, ut=(2, -8, 0), R=((1.3, 1.6, 0.4), (0.1, -0.1, -1), "chest", (1, -0.2, 0.6)))
        a.at(t - 0.16, up, "Cubic", "In")
        hit = mod(B, dy=-0.12, dry=4, ut=(-8, 12, 0), R=((0.15, 0.55, -1.55), (-0.6, -0.4, -1), "chest", (1, -0.5, 0.4)),
                  head=(-8, 0))
        a.at(t, hit, "Cubic", "Out").mark(t, "SFX_ShieldBang", "VFX_BronzeSpark")
    low = mod(B, dy=-0.12, ut=(-6, 0, 0), head=(-8, 0))
    leo_arms(low)
    a.at(1.05, low, "Cubic", "InOut")
    a.at(1.45, B)
    out.append(a)

    a = Anim(C, "Shield_Wall", 1.05, weapon="sword_shield", lag=0.05, phases=(0.5, 0.56),
             desc="Lifts the shield high, steps into it and drives its rim down into the ground in front of him with a "
                  "deep crouch. At Release the shield becomes a large bronze physics wall facing the way he faced; he "
                  "straightens behind it (the prop is hidden for 4 s).",
             tell="0.5 s lift-and-slam with the shield raised above his head; the wall only faces one way, so the read "
                  "is 'circle behind him' rather than 'dodge'.",
             vfx="Shield flares bronze on the lift; dust-and-ash ring on the slam; the wall rises as a translucent "
                  "bronze aspis 6 studs wide.",
             sfx="Bronze scrape on the lift, a deep thud and ringing metal on the slam.",
             cam="Small shake at Release.")
    a.at(0, B)
    up = mod(B, dy=0.05, drx=2, ut=(6, 6, 0), L=((-0.6, 1.65, -0.9), None, "chest", (-1, -0.4, 0.2)),
             R=((1.35, 1.2, 0.5), (0, 0.6, -1), "chest"), head=(4, 0))
    a.at(0.3, up, "Cubic", "In").mark(0.05, "SFX_Scrape")
    down = mod(B, dy=-0.55, drx=-8, ut=(-18, 4, 0), L=((-0.3, -1.25, -1.75), None, "root", (-1, 0.2, 0.2)),
               R=((1.3, 1.1, 0.1), (0.05, -0.4, -1), "chest", (1, -0.2, 0.6)), head=(-6, 0))
    a.at(0.5, down, "Cubic", "Out").mark(0.5, "Release", "VFX_WallRise", "SFX_Slam")
    a.at(0.72, mod(down, dy=0.05, head=(-4, 0)), "Cubic", "InOut")
    a.at(1.05, B)
    out.append(a)

    a = Anim(C, "Spartan_Kick", 1.0, weapon="sword_shield", lag=0.03, phases=(0.4, 0.5),
             desc="Rear-leg push kick. The right knee chambers high behind the shield while he leans back over the "
                  "planted left leg, then the heel drives straight out at belt height with the whole hip behind it. "
                  "Massive knockback (mass-scaled); near a ledge it is a kill.",
             tell="Honest 0.38 s chamber with the knee clearly up above the shield rim before HitStart. Sidestep or "
                  "parry on the extension; never stand with a ledge behind you.",
             vfx="Ash burst from the sole on contact; bronze impact ring.",
             sfx="Grunt on chamber, a deep 'thump' on contact.",
             cam="4-frame hit-stop on hit; strong camera kick for the victim.")
    a.at(0, B)
    ch = mod(B, dy=0.05, drx=7, ut=(6, 4, 0), feet=dict(free=("R",)), legs={"R": ((100, 0, 6), -115, (20, 0, 0))},
             head=(-2, 0))
    a.at(0.36, ch, "Cubic", "In")
    ex = mod(B, dy=-0.05, drx=12, dry=8, ut=(10, 8, 0), feet=dict(free=("R",)), legs={"R": ((92, 0, 4), -4, (-8, 0, 0))},
             L=((-0.05, 0.1, -1.25), None, "chest", (-1, -0.7, 0.2)), head=(-8, 0))
    a.at(0.45, ex, "Cubic", "Out").mark(0.4, "HitStart").mark(0.5, "HitEnd").mark(0.44, "SFX_Thump", "VFX_AshBurst")
    a.at(0.58, ex, "Cubic", "InOut")
    re = mod(B, dy=-0.05, drx=4, feet=dict(free=("R",)), legs={"R": ((38, 0, 4), -100, (62, 0, 0))}, head=(-4, 0))
    a.at(0.78, re, "Cubic", "InOut").mark(0.9, "Footstep")
    a.at(1.0, B)
    out.append(a)

    a = Anim(C, "Hold_The_Line", 0.9, weapon="sword_shield", lag=0.05, phases=(0.42, 0.42),
             desc="Activation. Stamps both feet wider, drives the spear butt toward the ground beside him, sets the "
                  "shield forward and lowers his weight with a short, low shout. For 6 s he cannot be knocked back, "
                  "ragdolled or posture-broken but cannot sprint (locomotion swaps to a heavy walk).",
             tell="A wide, low, unmistakable bracing pose plus a bronze aura on his legs for the whole 6 s: kite him.",
             vfx="Bronze ground-crack ring under his feet at Release; faint bronze glow on the greaves while active.",
             sfx="Double stamp (Footstep), a low 'HA!'.",
             cam="Tiny shake on the stamp.")
    a.at(0, B)
    a.at(0.16, mod(B, dy=0.08, ut=(4, 0, 0), R=((1.3, 1.6, 0.3), (0, -0.1, -1), "chest", (1, -0.2, 0.6)), head=(0, 0)),
         "Cubic", "In")
    a.at(0.29, mod(B, dy=-0.05, ut=(0, 0, 0), R=((1.45, 0.75, -0.75), (0.05, 1, 0.3), "chest", (1, -0.4, 0.5)),
                   head=(-4, 0)), "Linear")
    br = mod(B, dy=-0.25, feet=dict(r=(0.3, 0.55, 0), l=(-0.3, -0.65, 0), w=0.22), ut=(-10, 0, 0),
             R=((1.55, -0.3, -0.6), (0.05, 1, -0.1), "chest", (1, -0.3, 0.6)),
             L=((0.0, 0.25, -1.2), None, "chest", (-1, -0.7, 0.2)), head=(-8, 0))
    a.at(0.42, br, "Cubic", "Out").mark(0.4, "Footstep", "Release", "VFX_BronzeCrack", "SFX_Shout")
    a.at(0.65, br)
    a.at(0.9, B)
    out.append(a)
    return write_all(LEONIDAS, out)


# =============================================================================================== JOAN OF ARC
JOAN = dict(
    folder="Joan_Of_Arc", name="Joan of Arc", epithet="The Maid of Orleans", style="Banner-spear, frontline support",
    weapon="spear (the banner-spear; the banner cloth is a separate cloth/VFX attachment near the spearhead).",
    style_anim="Upright, chin raised, always facing the fight. The banner-spear is held two-handed on a forward diagonal "
               "so the banner flies above her head where allies can see it. Her motions are big and readable: long "
               "pushes from the back leg, lifts that raise the banner, and plants that use her whole body weight. "
               "Light: amber on the banner edge, which brightens whenever she buffs allies.",
    passive="Voices. You hear a faint whisper 0.3 s before an enemy behind you attacks. (No animation: an audio cue for "
            "Joan's player only; a visible reaction would leak information to the attacker.)",
    abilities=["Banner. Plant your banner. Allies near it regain stamina faster and resist slows.",
               "Siege Breaker. A charging lunge that breaks shields and destructible walls.",
               "Relief of Orleans. A rallying cry: allies within 20 studs are cleansed of slows and stuns and gain 15% "
               "speed for 5 s."],
    counterplay="Kill the banner first (it has health). Siege Breaker is a straight line; sidestep it.",
)


def joan_arms(P, sway=0.0, space="chest"):
    P.arm("R", (0.75, -0.45, -0.85), (0.08 * sway - 0.45, 0.65, -1), space, wspace="root")
    gp = P.grip_point("R")
    d = P.tool_dir("R")
    P.arm("L", tuple(g + 0.95 * x for g, x in zip(gp, d)), d, "root", pole=(-0.8, -0.8, 0.5))
    return P


def joan_base():
    P = stance(y=-0.25, ry=-14, r=(0.1, 0.45, 0), l=(-0.05, -0.5, 0), w=0.12, ut=(2, 4, 0))
    joan_arms(P)
    return P.head(2, 0)


def joan():
    C = "Joan_Of_Arc"
    B = joan_base()
    out = []

    def fn(P, s, c):
        P.torso(2 + 1.5 * s, 4 + 2 * c, 0)
        joan_arms(P, sway=c)
        P.head(2, 0, upper_only=True)
    out.append(style_loop(C, "spear", 3.2, fn, lag=0.12,
                          desc="Upper overlay: banner-spear two-handed on a forward diagonal, banner flying high; the "
                               "tip sways a little with her breath, chin up.",
                          vfx="Amber edge-light on the banner cloth; cloth sim does the rest.",
                          sfx="Cloth flutter."))

    a = Anim(C, "Style_Flourish", 1.7, weapon="spear", lag=0.05, kind="style",
             desc="Raises the banner straight up one-handed and waves it in two wide arcs over her head, the free fist "
                  "raised, then brings it back down to the two-handed diagonal.",
             vfx="Amber trail on the banner cloth during the arcs.",
             sfx="Big cloth snaps on each arc.")
    a.at(0, B)
    for t, sx in ((0.42, -0.45), (0.82, 0.45), (1.18, -0.2)):
        P = mod(B, dy=0.06, drx=2, ut=(6, 4 - 10 * sx, 6 * sx), R=((1.15, 2.1, -0.4), (sx, 1, 0.1), "chest", (1, -0.3, 0.4)),
                L=((-1.0, 1.55, -0.9), None, "chest"), head=(10, 0))
        a.at(t, P, "Cubic", "InOut").mark(t, "SFX_ClothSnap")
    a.at(1.7, B)
    out.append(a)

    a = Anim(C, "Banner", 1.15, weapon="spear", lag=0.05, phases=(0.55, 0.6),
             desc="Lifts the banner-spear vertical with both hands, rises onto the balls of her feet, then drives the "
                  "butt down into the ground in front-right of her with her whole weight. A spectral amber copy of the "
                  "banner stays planted (with health) while she draws her own back up.",
             tell="0.55 s lift-and-plant; the planted banner is large, glowing and has a health bar: kill it first.",
             vfx="Amber ring spreads from the planted banner (the aura radius); banner cloth unfurls on Release.",
             sfx="Wooden thud into the ground, cloth unfurl, a soft choir-less hum (no voices).",
             cam="Subtle shake on the plant.")
    a.at(0, B)
    up = mod(B, dy=0.1, drx=3, ut=(6, -10, 0), R=((0.15, 0.45, -1.2), (0.0, 1, -0.05), "chest", (1, -0.6, 0.3)),
             L=((0.0, 1.2, -1.15), None, "chest"), head=(6, 0))
    a.at(0.32, up, "Cubic", "In")
    dn = mod(B, dy=-0.5, drx=-6, ut=(-14, -10, 0), R=((0.2, -0.55, -1.35), (0.0, 1, -0.08), "chest", (1, -0.6, 0.3)),
             L=((0.05, 0.25, -1.35), None, "chest"), head=(-6, 0))
    a.at(0.55, dn, "Cubic", "Out").mark(0.55, "Release", "VFX_BannerPlant", "SFX_Plant")
    a.at(0.78, mod(dn, dy=0.05))
    a.at(1.15, B)
    out.append(a)

    a = Anim(C, "Siege_Breaker", 1.3, weapon="spear", lag=0.04, phases=(0.48, 0.8),
             desc="Couches the banner-spear level under her right arm, sinks onto the back leg, then explodes into a long "
                  "charging lunge with the spear driving straight ahead. Physics carries her ~16 studs in a straight "
                  "line during the active window; breaks shields and destructible walls on contact.",
             tell="0.45 s couch with the spear level and an amber line painted on the ground along the charge path: "
                  "it cannot turn, so a sidestep (even late) beats it.",
             vfx="VFX_ChargeLine on the ground from windup start; amber wake behind her during the charge; wood and "
                  "stone break into ash on impact.",
             sfx="Boots dig in, then a rising shout and a heavy impact crunch.",
             cam="FOV kick +6 during the charge.")
    a.at(0, B)
    w = mod(B, dy=-0.45, drx=-4, dry=-10, ut=(-8, -28, 0), R=((0.95, -0.35, 0.3), (0, 0.06, -1), "chest", None, 0, None, "root"),
            head=(-4, 0))
    gp = w.grip_point("R"); d = w.tool_dir("R")
    w.arm("L", tuple(g + 0.9 * x for g, x in zip(gp, d)), d, "root", pole=(-0.8, -0.8, 0.5))
    a.at(0.45, w, "Cubic", "In").mark(0.0, "VFX_ChargeLine").mark(0.1, "SFX_Dig")
    l = mod(B, dy=-0.7, drx=-12, dry=-12, feet=dict(r=(0.1, 0.9, 0), l=(-0.05, -0.95, 0)), ut=(-14, -26, 0),
            R=((0.45, -0.3, -1.6), (-0.1, 0.04, -1), "root"), head=(-2, 0))
    gp = l.grip_point("R"); d = l.tool_dir("R")
    l.arm("L", tuple(g + 0.95 * x for g, x in zip(gp, d)), d, "root", pole=(-0.8, -0.8, 0.5))
    a.at(0.56, l, "Cubic", "Out").mark(0.48, "HitStart").mark(0.8, "HitEnd").mark(0.5, "SFX_Shout").mark(0.56, "Footstep")
    a.at(0.8, l, "Linear")
    a.at(1.0, mod(l, dy=0.15, drx=6, ut=(-6, -4, 0), head=(0, 0)), "Cubic", "InOut")
    a.at(1.3, B)
    out.append(a)

    a = Anim(C, "Relief_Of_Orleans", 1.25, weapon="spear", lag=0.05, phases=(0.5, 0.55),
             desc="Rallying cry: she plants her back foot, sweeps the banner up to full height one-handed, throws her "
                  "free fist up and shouts. Allies within 20 studs are cleansed of slows/stuns and sped up.",
             tell="0.5 s raise with the banner held straight up; mostly an ally buff, so the enemy read is 'she is "
                  "about to un-stun her team' (interrupt or bait it out before your stun).",
             vfx="Amber shockwave ring (20 studs) from the banner tip; cleansed allies flash amber at the feet.",
             sfx="A clear shout and a bright bell-like chime (no choir).",
             cam="Small upward camera tilt on Release for Joan only.")
    a.at(0, B)
    a.at(0.25, mod(B, dy=-0.15, ut=(-6, 0, 0), head=(-4, 0)), "Cubic", "In")
    up = mod(B, dy=0.08, drx=3, ut=(10, 6, 0), R=((1.2, 2.2, -0.3), (0.05, 1, 0.12), "chest", (1, -0.3, 0.4)),
             L=((-1.3, 2.25, -0.4), None, "chest"), head=(16, 0))
    a.at(0.5, up, "Cubic", "Out").mark(0.5, "Release", "VFX_RallyRing", "SFX_Rally")
    a.at(0.85, up)
    a.at(1.25, B)
    out.append(a)
    return write_all(JOAN, out)


# =============================================================================================== TESLA
TESLA = dict(
    folder="Tesla", name="Tesla", epithet="The Lightning Tamer", style="Ranged electricity, zoning",
    weapon="none (bare hands; arcs come off the fingertips).",
    style_anim="A tall, precise, slightly stiff gentleman: upright spine, left hand tucked behind his back, right hand "
               "raised at chest height with the fingers spread as if feeling the charge in the air. He does not chase; "
               "he plants and zones. Small, quick finger twitches (static) are the only fast motion until he commits "
               "both arms to the Death Ray. Light: amber-white arcs, bronze coil glow.",
    passive="Alternating Current. Your electric hits jump to a second enemy within 6 studs. Water you touch carries your "
            "lightning. (No animation: VFX chain arc.)",
    abilities=["Coil. Deploy a Tesla coil that zaps enemies in range every second. It can be destroyed.",
               "Wireless Power. Tether to an ally to make their melee hits shock, or tether to an enemy to drain them "
               "slowly.",
               "Death Ray. Charge for 2 s, then fire a long-range beam. Huge damage, huge visible telegraph."],
    counterplay="Stay out of water. Break line of sight during the Death Ray charge. Coils die to two heavy hits.",
)


def tesla_arms(P, tw=0.0, space="chest"):
    P.arm("R", (0.85, 0.3 + tw * 0.03, -1.35), None, space, hand=(-35 + 12 * tw, 0, 8 * tw))
    P.arm("L", (-0.6, -0.55, 0.75), None, space, pole=(-1, -0.3, 0.5), hand=(20, 0, 0))
    return P


def tesla_base():
    P = stance(y=-0.17, ry=-10, r=(0.05, 0.3, 0), l=(0, -0.3, 0), w=0.08, ut=(3, 4, 0))
    tesla_arms(P)
    return P.head(0, 0)


def tesla():
    C = "Tesla"
    B = tesla_base()
    out = []

    def fn(P, s, c):
        P.torso(3 + s, 4, 0)
        tesla_arms(P, tw=s * c * 2)
        P.head(0, 6 * c, upper_only=True)
    out.append(style_loop(C, "none", 2.8, fn, lag=0.08,
                          desc="Upper overlay: left hand behind his back, right hand raised with fingers spread; small "
                               "static twitches in the wrist and a slow, measuring head turn.",
                          vfx="Tiny amber arcs jump between the right fingertips every ~0.7 s.",
                          sfx="Faint electrical tick on each arc."))

    a = Anim(C, "Style_Flourish", 1.4, weapon="none", lag=0.04, kind="style",
             desc="Brings both hands together at the chest, snaps the fingers apart so an arc stretches between his "
                  "palms, then smooths both lapels down and returns to the gentleman stance.",
             vfx="VFX_ArcSpan: amber arc between the palms from 0.35 to 0.8 s.",
             sfx="Finger snap, a rising electrical whine, then quiet.")
    a.at(0, B)
    a.at(0.3, mod(B, ut=(0, 0, 0), R=((0.3, 0.45, -1.2), None, "chest", None, 0, (-20, 0, 0)),
                  L=((-0.3, 0.45, -1.2), None, "chest", None, 0, (-20, 0, 0)), head=(-6, 0)), "Cubic", "In").mark(0.3, "SFX_Snap")
    sp = mod(B, dy=-0.06, ut=(4, 0, 0), R=((1.3, 0.55, -1.15), None, "chest", None, 0, (-50, 0, 0)),
             L=((-1.3, 0.55, -1.15), None, "chest", None, 0, (-50, 0, 0)), head=(-2, 0))
    a.at(0.5, sp, "Cubic", "Out").mark(0.35, "VFX_ArcSpan")
    a.at(0.8, sp)
    lap = mod(B, ut=(-2, 0, 0), R=((0.45, 0.2, -0.75), None, "chest", None, 0, (0, 0, 0)),
              L=((-0.45, 0.2, -0.75), None, "chest", None, 0, (0, 0, 0)), head=(-8, 0))
    a.at(1.0, lap)
    a.at(1.4, B)
    out.append(a)

    a = Anim(C, "Coil", 1.15, weapon="none", lag=0.05, phases=(0.52, 0.56),
             desc="Drops to one knee and sets a squat bronze Tesla coil on the ground in front of him with both hands, "
                  "gives it a twist to switch it on, then stands. The coil zaps enemies in range every second.",
             tell="Slow (0.52 s) kneel; the coil is a visible, destructible object: two heavy hits kill it.",
             vfx="Coil unfolds from a bronze case at Release; first amber arc fires up into the air.",
             sfx="Metal clank, a ratchet twist, then a rising hum.")
    a.at(0, B)
    k = stance(y=-1.0, rx=-6, ry=-10, r=(0.1, -0.45, 0), l=(-0.05, 0.85, 0.35), w=0.12, ut=(-22, 4, 0), lpitch=-40)
    k.arm("R", (0.35, -1.75, -1.7), None, "root", hand=(10, 0, 0)); k.arm("L", (-0.35, -1.75, -1.7), None, "root", hand=(10, 0, 0))
    k.head(-30, 0)
    a.at(0.52, k, "Cubic", "Out").mark(0.52, "Release", "VFX_CoilDeploy", "SFX_Clank")
    k2 = k.copy(); k2.torso(-20, 14, 0); k2.arm("R", (0.45, -1.7, -1.75), None, "root", hand=(10, -40, 0)); k2.head(-28, 0)
    a.at(0.72, k2).mark(0.72, "SFX_Ratchet")
    a.at(1.15, B)
    out.append(a)

    a = Anim(C, "Wireless_Power", 0.8, weapon="none", mask="upper", lag=0.04, phases=(0.3, 0.34),
             desc="Upper-body cast (usable while walking). Turns the right shoulder toward the target, thrusts the open "
                  "right hand at them with the left hand clamped on the right wrist as a brace, and holds for a beat "
                  "as the tether locks. Ally = their melee shocks; enemy = slow drain.",
             tell="0.3 s reach with the palm aimed at one target; the tether is a visible amber cable you can see and "
                  "walk out of range of.",
             vfx="Amber cable-arc between his palm and the target from Release while the tether lasts.",
             sfx="Crackle and a low hum that follows the tether.")
    Pa = upper(tesla_base())
    a.at(0, Pa)
    rc = Pose(); rc.torso(-4, -22, 0)
    rc.arm("R", (0.15, 0.6, -1.95), None, "chest", hand=(-60, 0, 0)); rc.arm("L", (-0.1, 0.42, -1.45), None, "chest")
    rc.head(0, 0, upper_only=True)
    a.at(0.3, upper(rc), "Cubic", "Out").mark(0.3, "Release", "VFX_Tether", "SFX_Crackle")
    a.at(0.55, upper(rc))
    a.at(0.8, Pa)
    out.append(a)

    a = Anim(C, "Death_Ray", 3.3, weapon="none", lag=0.06, phases=(2.0, 2.5),
             desc="Plants wide, brings both open hands together straight out in front, and strains for a full 2 s as "
                  "the charge builds (he sinks lower and leans back against it, head dipping). At 2.0 s the beam fires: "
                  "recoil throws his chest and arms up and back, he holds the beam for 0.5 s, then recovers.",
             tell="The biggest telegraph in his kit: a 2.0 s charge with a growing amber glow between his palms and a "
                  "thin aiming line on the target. Break line of sight before 2.0 s.",
             vfx="VFX_Charge grows from 0.1 s; at 1.7 s the glow turns white-hot amber (VFX_ChargePeak). Beam from "
                  "Release to HitEnd; ash scorch along its path.",
             sfx="Rising whine from 0.1 s, a loud crack-boom at Release, a buzzing beam.",
             cam="Shake ramps up over the charge; big kick on Release; 3-frame hit-stop on hit.")
    a.at(0, B)
    st = stance(y=-0.45, ry=-4, r=(0.25, 0.6, 0), l=(-0.2, -0.55, 0), w=0.18, ut=(0, 0, 0))
    st.arm("R", (0.25, 0.55, -1.9), None, "chest", hand=(-65, 0, 0)); st.arm("L", (-0.25, 0.55, -1.9), None, "chest", hand=(-65, 0, 0))
    st.head(-2, 0)
    a.at(0.35, st, "Cubic", "Out").mark(0.1, "VFX_Charge", "SFX_Whine")
    s2 = mod(st, dy=-0.15, drx=3, ut=(4, 0, 0), head=(-6, 0))
    a.at(1.1, s2, "Linear")
    s3 = mod(st, dy=-0.3, drx=5, ut=(8, 0, 2), head=(-10, 0))
    a.at(1.7, s3, "Linear").mark(1.7, "VFX_ChargePeak")
    s3b = mod(st, dy=-0.33, drx=5, ut=(8, 0, -2), head=(-10, 0))
    a.at(1.92, s3b, "Cubic", "In", lag=0.0)
    rec = mod(st, dy=-0.4, drx=8, ut=(16, 0, 0), R=((0.3, 0.95, -1.75), None, "chest", None, 0, (-75, 0, 0)),
              L=((-0.3, 0.95, -1.75), None, "chest", None, 0, (-75, 0, 0)), head=(-4, 0))
    a.at(2.04, rec, "Cubic", "Out", lag=0.02).mark(2.0, "Release", "HitStart", "SFX_Boom").mark(2.5, "HitEnd")
    a.at(2.5, mod(rec, dy=0.02, ut=(12, 0, 0)), "Cubic", "InOut")
    a.at(3.3, B)
    out.append(a)
    return write_all(TESLA, out)


# =============================================================================================== ARCHIMEDES
ARCHIMEDES = dict(
    folder="Archimedes", name="Archimedes", epithet="The Engineer of Syracuse", style="Physics manipulation",
    weapon="staff (a bronze-shod lever rod). Thrown objects come from the environment.",
    style_anim="An old engineer who fights with leverage, not strength. Upright but a little stooped, staff planted "
               "beside his right foot like a fulcrum, left hand up with the index finger working out an angle. Motions "
               "are short and exact: he places the staff, then lets mechanics do the work, so the effort shows in "
               "the legs and the shoulders at the moment of the heave, never in wild swings. Light: bronze on the "
               "staff's shoe, amber trajectory lines.",
    passive="Eureka. Objects you throw or launch hit 25% harder, and you see their trajectory before you throw. "
            "(No animation: trajectory VFX on the standard throw.)",
    abilities=["Lever. Pry the ground: launch a chunk of terrain or any loose object as a projectile, or flip an enemy "
               "upward.",
               "The Claw. A giant hooked arm grabs a target or a heavy object, lifts it high and drops it.",
               "Burning Mirrors. Summon 3 mirrors that focus sunlight on a point. Daylight only. Damage ramps up the "
               "longer the beam stays on target."],
    counterplay="Fight him at night or in a sandstorm. The Claw has a long windup; dash out of the shadow it casts.",
)


def arch_arms(P, k=0.0):
    P.arm("R", (1.45, -0.3, -0.75), (0.02, 1, -0.04), "chest", pole=(1, -0.3, 0.6))
    P.arm("L", (-0.55 + 0.08 * k, 0.65 + 0.05 * k, -1.05), None, "chest", hand=(-15, 0, 0))
    return P


def arch_base():
    P = stance(y=-0.17, ry=-6, r=(0.05, 0.3, 0), l=(0, -0.3, 0), w=0.08, ut=(-6, 4, 0))
    arch_arms(P)
    return P.head(0, 0)


def archimedes():
    C = "Archimedes"
    B = arch_base()
    out = []

    def fn(P, s, c):
        P.torso(-6 + s, 4, 0)
        arch_arms(P, k=c)
        P.head(-2 + 2 * s, 8 * c, upper_only=True)
    out.append(style_loop(C, "staff", 3.6, fn, lag=0.1,
                          desc="Upper overlay: staff upright at his right side like a fulcrum; the left index finger "
                               "traces a small arc in the air as he estimates an angle, head tilting with it.",
                          vfx="Faint amber geometry lines trail the fingertip.",
                          sfx="None."))

    a = Anim(C, "Style_Flourish", 1.45, weapon="staff", lag=0.05, kind="style",
             desc="'Eureka.' Lifts the staff and taps its shoe on the ground, then shoots the left index finger "
                  "straight up as he rises onto his toes, and settles back with satisfaction.",
             vfx="Amber circle drawn on the ground around the tap point.",
             sfx="Wooden tap, then a bright 'ting'.")
    a.at(0, B)
    a.at(0.25, mod(B, dy=0.05, R=((1.45, 0.25, -0.85), (0.02, 1, -0.04), "chest", (1, -0.3, 0.6))), "Cubic", "In")
    a.at(0.4, mod(B, dy=-0.12, ut=(-10, 4, 0), R=((1.45, -0.45, -0.85), (0.02, 1, -0.04), "chest", (1, -0.3, 0.6)),
                  head=(-12, 0)), "Cubic", "Out").mark(0.4, "SFX_Tap", "VFX_Circle")
    up = mod(B, dy=0.14, ut=(4, 0, 0), L=((-1.2, 2.3, -0.5), None, "chest", None, 0, (0, 0, 0)), head=(10, 0))
    a.at(0.7, up, "Cubic", "Out").mark(0.7, "SFX_Ting")
    a.at(1.0, up)
    a.at(1.45, B)
    out.append(a)

    a = Anim(C, "Lever", 1.2, weapon="staff", lag=0.04, phases=(0.62, 0.72),
             desc="Jams the staff's tip into the ground ahead at a low angle with both hands on the back end, sinks his "
                  "hips, then heaves the back end down so the tip pries up: the chunk of terrain (or a loose object, or "
                  "an enemy standing on the spot) launches.",
             tell="0.45 s set with the staff tip visibly jammed at the target spot (an amber trajectory arc shows "
                  "where the chunk will fly); step off the marked spot.",
             vfx="Ground cracks bronze at the tip during the set; rock/ash chunk launches at Release.",
             sfx="Grinding wood and stone, then a heavy crack.",
             cam="Short shake at Release.")
    a.at(0, B)
    jam = mod(B, dy=-0.3, drx=-8, ut=(-14, -6, 0), TH=((0.65, -0.1, -1.4), (0, -0.55, -1), "root", 0.7), head=(-12, 0))
    a.at(0.42, jam, "Cubic", "Out").mark(0.15, "VFX_Trajectory")
    heave = mod(B, dy=-0.6, drx=-14, ut=(-24, -4, 0), TH=((0.55, -0.75, -1.15), (0, 0.3, -1), "root", 0.7), head=(-6, 0))
    a.at(0.64, heave, "Cubic", "Out").mark(0.62, "Release", "HitStart", "SFX_Crack").mark(0.72, "HitEnd")
    a.at(0.85, mod(heave, dy=0.08, head=(-2, 0)))
    a.at(1.2, B)
    out.append(a)

    a = Anim(C, "The_Claw", 2.2, weapon="staff", lag=0.06, phases=(0.9, 1.05),
             desc="Raises the left hand slowly above his head with the fingers hooked while a giant bronze claw "
                  "swings into the sky above the target, then snaps the hand closed and pulls it down (grab), lifts "
                  "the fist high (the claw hauls the target up) and throws the hand down open (drop).",
             tell="Long, honest windup: 0.9 s of a raised hooked hand plus the claw's shadow growing on the ground "
                  "under the target. Dash out of the shadow before HitStart.",
             vfx="VFX_ClawShadow from 0.05 s; bronze claw grabs at HitStart; dust burst where the target lands.",
             sfx="Creaking ropes and timber from 0.1 s, a metal clamp at HitStart, a rope release at Release.",
             cam="Follows the lifted target slightly upward between HitEnd and Release.")
    a.at(0, B)
    a.at(0.45, mod(B, dy=0.0, ut=(4, 6, 0), L=((-1.35, 2.15, -0.6), None, "chest", None, 0, (40, 0, 0)), head=(10, 0)),
         "Cubic", "InOut").mark(0.05, "VFX_ClawShadow", "SFX_Creak")
    hi = mod(B, dy=0.05, drx=3, ut=(9, 8, 0), L=((-1.3, 2.7, -0.25), None, "chest", None, 0, (60, 0, 0)), head=(18, 0))
    a.at(0.82, hi, "Cubic", "In")
    gr = mod(B, dy=-0.25, drx=-4, ut=(-10, 10, 0), L=((-0.7, 0.6, -1.6), None, "chest", None, 0, (85, 0, 0)), head=(-2, 0))
    a.at(0.95, gr, "Cubic", "Out").mark(0.9, "HitStart", "SFX_Clamp").mark(1.05, "HitEnd")
    lift = mod(B, dy=0.05, ut=(8, 8, 0), L=((-1.3, 2.7, -0.3), None, "chest", None, 0, (85, 0, 0)), head=(18, 0))
    a.at(1.5, lift, "Cubic", "InOut")
    drop = mod(B, dy=-0.2, drx=-3, ut=(-8, 6, 0), L=((-1.1, 0.45, -1.55), None, "chest", None, 0, (-20, 0, 0)), head=(-6, 0),
               ref=lift)
    a.at(1.7, drop, "Cubic", "Out").mark(1.68, "Release", "SFX_Rope")
    a.at(2.2, B)
    out.append(a)

    a = Anim(C, "Burning_Mirrors", 1.45, weapon="staff", lag=0.05, phases=(0.95, 1.0),
             desc="Raises the staff and points its tip at three places in the sky in quick succession (left-high, "
                  "overhead, right-high) as the three mirrors appear, then brings the tip down to aim at the target "
                  "point: the focused beam starts there. Daylight only (the cast fizzles at night or in a sandstorm).",
             tell="0.95 s cast with three visible mirrors appearing before the beam; the beam's ramping damage makes "
                  "moving off the bright spot (or into shade) the answer.",
             vfx="Three bronze-framed mirrors flash in at VFX_Mirror1/2/3; a converging amber sun-beam from Release.",
             sfx="Three glassy chimes, then a rising sizzle.")
    a.at(0, B)
    for i, (t, d) in enumerate(((0.3, (-0.6, 1, -0.4)), (0.5, (0.0, 1, -0.2)), (0.7, (0.6, 1, -0.4)))):
        a.at(t, mod(B, ut=(4, 8 - 16 * d[0], 0), R=((1.3, 1.0, -1.1), d, "chest", (1, -0.4, 0.4), 0, None, "root"),
                    head=(24, -20 * d[0])), "Cubic", "InOut").mark(t, f"VFX_Mirror{i + 1}")
    aim = mod(B, dy=-0.1, ut=(-6, 0, 0), R=((1.1, 0.7, -1.5), (0, -0.15, -1), "chest", (1, -0.5, 0.4), 0, None, "root"),
              L=((-0.8, 0.6, -1.2), None, "chest"), head=(-2, 0))
    a.at(0.95, aim, "Cubic", "Out").mark(0.95, "Release", "SFX_Sizzle")
    a.at(1.15, aim)
    a.at(1.45, B)
    out.append(a)
    return write_all(ARCHIMEDES, out)


ALL = [musashi, leonidas, joan, tesla, archimedes]

if __name__ == "__main__":
    import const_historical_lib as L
    for f in ALL:
        f()
    L.report()
