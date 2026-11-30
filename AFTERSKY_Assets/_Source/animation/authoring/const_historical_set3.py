"""Historical constellations, set 3: Alexander, Cleopatra, Rasputin, Houdini, Leonardo."""
import math
from const_historical_lib import Anim, Pose, stance, upper, write_all, mod, seed
from const_historical_moves import style_loop, throw, astride, jump_mount


# =============================================================================================== ALEXANDER
ALEXANDER = dict(
    folder="Alexander", name="Alexander", epithet="The Unconquered", style="Conqueror who snowballs",
    weapon="sword (a kopis, one-handed).",
    style_anim="Proud, upright, chest open and chin up, sword held out at the enemy's face like a pointer, the free "
               "fist on his hip. He walks into fights rather than waiting, and every move is decisive and clean: one "
               "cut, one command. Conquest stacks make him physically bigger (+2% size per stack), so the pose is "
               "built to read as dominant at any scale. Light: amber on the blade, bronze on the spectral spears.",
    passive="Conquest. Each player or elite you defeat in a fight gives +4% damage and +2% size until you leave combat "
            "(max 5 stacks). (No animation: a scale change plus an amber laurel VFX per stack.)",
    abilities=["Gordian Cut. A slash that cuts through every bind in a line: roots, nets, tethers, chains and built "
               "shields, on you and your allies.",
               "Bucephalus. Ride your black warhorse for 8 s. Its charges leap over low obstacles.",
               "Hammer and Anvil. Plant a line of spectral spears. Enemies you charge into it take double damage."],
    counterplay="Never feed him kills; focus him first in group fights. Don't stand between him and his spear line.",
)


def alex_arms(P, k=0.0):
    P.arm("R", (0.85, 0.5 + 0.03 * k, -1.55), (-0.05, 0.25 + 0.03 * k, -1), "chest", wspace="root")
    P.arm("L", (-1.75, -0.45, -0.3), None, "chest", pole=(-1, 0, 0.3), hand=(0, 0, 0))
    return P


def alex_base():
    P = stance(y=-0.22, ry=-10, r=(0.08, 0.45, 0), l=(-0.05, -0.45, 0), w=0.12, ut=(4, 4, 0))
    alex_arms(P)
    return P.head(4, 0)


def alex_seat(k=0.0):
    """Gallop: k = 0 seated deep, 1 risen in the stirrups."""
    P = astride(spread=28, hip=58, knee=-80, rx=-6 - 6 * k, ut=(-8 * k, 0, 0), rise=k)
    P.arm("R", (1.0, 0.75 + 0.1 * k, -1.5), (0, 0.3 - 0.2 * k, -1), "chest", (1, -0.4, 0.4), wspace="root")
    P.arm("L", (-0.35, -0.1 - 0.05 * k, -1.3), None, "chest", hand=(30, 0, 0))
    return P.head(2, 0)


def alexander():
    C = "Alexander"
    B = alex_base()
    out = []

    def fn(P, s, c):
        P.torso(4 + 1.2 * s, 4, 0)
        alex_arms(P, k=c)
        P.head(4, 0, upper_only=True)
    out.append(style_loop(C, "sword", 3.2, fn, lag=0.12,
                          desc="Upper overlay: chest open, fist on hip, sword levelled at the opponent's face; slow, "
                               "confident breathing, the blade barely moving.",
                          vfx="Amber edge-light; one laurel glint per Conquest stack.", sfx="None."))

    a = Anim(C, "Style_Flourish", 1.5, weapon="sword", lag=0.05, kind="style",
             desc="Raises the sword straight up to the sky, then sweeps it down to point forward over a half-step: "
                  "'onward'.",
             vfx="Amber flash at the blade tip at the top.", sfx="Short shout of command.")
    a.at(0, B)
    up = mod(B, dy=0.08, drx=3, ut=(8, 0, 0), R=((1.3, 2.3, -0.3), (0.05, 1, 0.1), "chest", (1, -0.3, 0.4)), head=(16, 0))
    a.at(0.42, up, "Cubic", "Out").mark(0.42, "VFX_TipFlash")
    a.at(0.65, up)
    on = mod(B, dy=-0.2, drx=-3, feet=dict(l=(-0.05, -0.7, 0)), ut=(-6, -4, 0),
             R=((0.6, 0.8, -2.0), (0, 0.05, -1), "root"), head=(2, 0), ref=up)
    a.at(0.92, on, "Cubic", "Out").mark(0.92, "SFX_Command", "Footstep")
    a.at(1.15, on)
    a.at(1.5, B)
    out.append(a)

    a = Anim(C, "Gordian_Cut", 1.05, weapon="sword", lag=0.03, phases=(0.36, 0.5),
             desc="One decisive diagonal cut: the sword goes back high over the right shoulder, then drives down and "
                  "across to the left in a straight line. Everything bound along the line (roots, nets, tethers, chains, "
                  "built shields) is cut, for him and his allies; enemies on the line are hit.",
             tell="0.36 s high-shoulder windup and an amber line projected along the cut; the cut is straight, so "
                  "step off its line if you are in front of him.",
             vfx="VFX_CutLine along the ground; severed binds burst into ash; amber arc trail on the blade.",
             sfx="Sharp, ringing cut; snapping ropes/chains along the line.",
             cam="2-frame hit-stop on hit.")
    a.at(0, B)
    w = mod(B, dy=-0.05, dry=-12, ut=(6, -24, 0), R=((1.4, 1.75, 0.35), (0.3, 0.6, 1), "chest", (0.9, -0.2, 0.4)), head=(0, 0))
    a.at(0.32, w, "Cubic", "In").mark(0.0, "VFX_CutLine")
    c = mod(B, dy=-0.45, drx=-4, dry=10, feet=dict(l=(-0.05, -0.65, 0)), ut=(-14, 26, 0),
            R=((-0.35, 0.1, -2.05), (-0.7, -0.4, -0.6), "root"), head=(-4, 0), ref=w)
    a.at(0.42, c, "Cubic", "Out").mark(0.36, "HitStart", "Release").mark(0.5, "HitEnd").mark(0.38, "SFX_Cut")
    a.at(0.6, mod(c, ut=(-16, 32, 0), R=((-1.0, -0.4, -1.4), (-0.8, -0.6, -0.2), "root"), head=(-4, 0)), "Cubic", "InOut")
    a.at(1.05, B)
    out.append(a)

    seat = alex_seat(0)
    out.append(jump_mount(C, "Bucephalus", B, seat, length=1.0, take=0.28, land=0.6, weapon="sword", apex_y=1.2,
                          desc="Whistles; Bucephalus, a black warhorse, gallops in from ash beside him and he vaults "
                               "into the saddle, sword still up. Chains into Alexander_Bucephalus_Ride for 8 s.",
                          tell="The horse arrives at a gallop (loud, obvious); charges leap low obstacles, so walls are "
                               "better cover than barricades.",
                          vfx="Horse forms from black ash with amber eyes at 0.0.",
                          sfx="Whistle and hoofbeats at 0.0; saddle creak on landing.",
                          cam="Camera pulls back to mount distance on SFX_Land.",
                          ).mark(0.0, "Release", "VFX_HorseSummon", "SFX_Whistle"))

    a = Anim(C, "Bucephalus_Ride", 0.5, loop=True, weapon="sword", lag=0.04, kind="loop",
             desc="Gallop loop in the saddle: he rises in the stirrups and sits once per stride, leaning forward, "
                  "sword held out ahead like a lance-point, reins in the left hand. The horse's leap over obstacles "
                  "is a mount animation; the rider rises fully in the stirrups for it (use the k=1 pose).",
             vfx="Mount-side.", sfx="Mount-side (gallop).")
    for i, k in enumerate((0, 0.6, 1, 0.5)):
        a.at(0.125 * i, alex_seat(k), "Cubic", "InOut")
    out.append(a)

    a = Anim(C, "Hammer_And_Anvil", 1.25, weapon="sword", lag=0.04, phases=(0.6, 0.64),
             desc="Sweeps the sword flat across from right to left at waist height to draw the line, then drives the "
                  "point down toward the ground at its end: a line of spectral bronze spears erupts along it. "
                  "Enemies he charges into the line take double damage.",
             tell="The line is drawn by the blade over 0.6 s and the spears stay visible; never stand between him and "
                  "the line.",
             vfx="Amber line traced on the ground during the sweep; VFX_SpearLine erupts at Release (persistent).",
             sfx="Blade hiss, then a rippling clash of rising spears.")
    a.at(0, B)
    r = mod(B, dy=-0.1, dry=-10, ut=(-6, -30, 0), R=((1.7, 0.0, -0.9), (0.9, -0.25, -0.4), "chest", None, 0, None, "root"),
            head=(-6, 0))
    a.at(0.25, r, "Cubic", "InOut")
    l = mod(B, dy=-0.25, dry=10, ut=(-10, 30, 0), R=((-0.9, -0.2, -1.4), (-0.9, -0.25, -0.4), "root"), head=(-8, 0), ref=r)
    a.at(0.5, l, "Cubic", "InOut")
    d = mod(B, dy=-0.45, drx=-4, ut=(-16, 20, 0), R=((-0.6, -0.5, -1.6), (-0.2, -1, -0.3), "root"), head=(-14, 0), ref=l)
    a.at(0.62, d, "Cubic", "Out").mark(0.6, "Release", "VFX_SpearLine", "SFX_Spears")
    a.at(0.85, d)
    a.at(1.25, B)
    out.append(a)
    return write_all(ALEXANDER, out)


# =============================================================================================== CLEOPATRA
CLEOPATRA = dict(
    folder="Cleopatra", name="Cleopatra", epithet="The Last Pharaoh", style="Charm, poison, control",
    weapon="dagger (a small poisoned blade kept low and half-hidden at the right hip).",
    style_anim="Regal and unhurried. Upright, chin raised, weight on one hip, the free hand raised at shoulder height "
               "palm-up as if granting an audience; the dagger is kept low and out of sight. She does not brawl: "
               "every action is a gesture (a beckon, a flick of the wrist, a raised palm) performed slowly enough to "
               "look graceful and read clearly. Light: amber gold on the jewellery, bronze-green poison glints.",
    passive="Regal Presence. Enemies who attack you take 10% more damage from your allies for 4 s. (No animation: an "
            "amber mark VFX on attackers.)",
    abilities=["Charm. The target's next attack is redirected into the nearest other enemy, or wasted if there is none.",
               "Asp. Throw an asp that clings and poisons. If its host dies, it jumps to a new one.",
               "Royal Barge. A golden barge appears on water or sand and carries you and your allies as moving cover."],
    counterplay="Fight her alone: Charm needs a second target. Fire burns the asp off.",
)


def cleo_arms(P, k=0.0):
    P.arm("R", (1.55, -0.7, 0.0), (0.05, -0.5, 1), "chest", (1, -0.3, 0.5), wspace="root")
    P.arm("L", (-1.0, 0.55 + 0.05 * k, -1.2), None, "chest", hand=(-40 + 8 * k, 0, 0))
    return P


def cleo_base():
    P = stance(y=-0.16, ry=-12, rz=-3, r=(0.02, 0.2, 0), l=(0.05, -0.35, 0), w=0.04, ut=(3, 8, 3))
    cleo_arms(P)
    return P.head(5, 0)


def cleopatra():
    C = "Cleopatra"
    B = cleo_base()
    out = []

    def fn(P, s, c):
        P.torso(3, 8, 3 + 2 * s)
        cleo_arms(P, k=c)
        P.head(5, 0, 4 * s, upper_only=True)
    out.append(style_loop(C, "dagger", 3.6, fn, lag=0.15,
                          desc="Upper overlay: chin up, left palm raised as if granting an audience, dagger low and "
                               "hidden; a slow sway of the shoulders and a slight tilt of the head.",
                          vfx="Gold glints on the jewellery.", sfx="Soft jewellery chime.")
               )

    a = Anim(C, "Style_Flourish", 1.4, weapon="dagger", lag=0.06, kind="style",
             desc="A dismissive flick of the left hand, palm out, as she turns her chin away and looks down her nose, "
                  "then turns back to face the opponent.",
             vfx="Gold shimmer trailing the hand.", sfx="Bracelet chime.")
    a.at(0, B)
    fl = mod(B, ut=(4, 18, 4), L=((-1.9, 0.6, -0.6), None, "chest", None, 0, (-70, 0, 0)), head=(12, 40), stab=0.5)
    a.at(0.45, fl, "Cubic", "Out").mark(0.45, "SFX_Chime")
    a.at(0.85, fl)
    a.at(1.4, B)
    out.append(a)

    a = Anim(C, "Charm", 0.95, weapon="dagger", mask="upper", lag=0.05, phases=(0.42, 0.46),
             desc="Upper-body cast (usable while walking). Reaches the left hand toward the target, then curls the "
                  "fingers back toward her chest with a tilt of the head: the target's next attack is redirected into "
                  "the nearest other enemy (or wasted).",
             tell="0.42 s beckon aimed at one target and an amber thread from her hand to them that lingers until "
                  "their next attack. Fight her alone and Charm has nobody to redirect into.",
             vfx="VFX_CharmThread: thin amber-gold thread to the target's weapon hand.",
             sfx="Soft, low laugh; a bell-like shimmer at Release.")
    Pa = Pose(); Pa.torso(3, 8, 3); cleo_arms(Pa); Pa.head(5, 0, upper_only=True)
    a.at(0, upper(Pa))
    re = Pose(); seed(re, Pa); re.torso(0, -6, 0); cleo_arms(re)
    re.arm("L", (-0.55, 0.8, -1.95), None, "chest", hand=(-30, 0, 0)); re.head(0, 0, upper_only=True)
    a.at(0.25, upper(re), "Cubic", "Out")
    cu = Pose(); seed(cu, re); cu.torso(4, 4, 4); cleo_arms(cu)
    cu.arm("L", (-0.7, 0.75, -1.2), None, "chest", hand=(70, 0, 0)); cu.head(4, 0, 10, upper_only=True)
    a.at(0.42, upper(cu), "Cubic", "Out").mark(0.42, "Release", "VFX_CharmThread", "SFX_Laugh")
    a.at(0.65, upper(cu))
    a.at(0.95, upper(Pa))
    out.append(a)

    out.append(throw(C, "Asp", B, length=0.85, wind=0.28, rel=0.34, weapon="dagger", hand="L", style="under",
                     keep_off=True, follow=0.14,
                     desc="Flicks a live asp underhand from the left hand in a low arc at the target; it clings and "
                          "poisons, and jumps to a new host if this one dies.",
                     tell="Short 0.28 s underhand flick (it is a light), but the asp is slow in the air and visible on "
                          "the target afterwards. Fire burns it off.",
                     vfx="Bronze-green asp with an amber eye-glint; poison drips as ink droplets (no blood).",
                     sfx="Hiss on release; hiss and a soft bite on contact."))

    a = Anim(C, "Royal_Barge", 1.3, weapon="dagger", lag=0.05, phases=(0.5, 0.55),
             desc="Raises both hands forward with the palms up as a golden barge rises out of the water or sand in "
                  "front of her, then steps up onto its deck and settles into her regal stance. The barge carries her "
                  "and allies as moving cover.",
             tell="0.5 s summon; the barge is large and slow, so treat it as moving cover and attack from its open "
                  "ends.",
             vfx="VFX_Barge: gilded barge rises with amber shimmer and falling sand/water.",
             sfx="Deep wooden groan, a gong-like shimmer, water or sand pouring.")
    a.at(0, B)
    up = mod(B, dy=-0.05, ut=(6, 0, 0), R=((1.1, 0.6, -1.5), (0, 0.3, -1), "chest", None, 0, None, "root"),
             L=((-1.1, 0.75, -1.5), None, "chest", None, 0, (-60, 0, 0)), head=(10, 0))
    a.at(0.5, up, "Cubic", "Out").mark(0.5, "Release", "VFX_Barge", "SFX_Gong")
    hop = mod(up, dy=0.45, feet=dict(r=(0.02, 0.2, 0.3), l=(0.05, -0.35, 0.3)), head=(4, 0))
    a.at(0.78, hop, "Cubic", "Out").mark(0.92, "Footstep")
    a.at(1.0, mod(B, dy=-0.12, head=(2, 0)), "Cubic", "Out")
    a.at(1.3, B)
    out.append(a)
    return write_all(CLEOPATRA, out)


# =============================================================================================== RASPUTIN
RASPUTIN = dict(
    folder="Rasputin", name="Rasputin", epithet="The Man Who Would Not Die", style="Unkillable mystic",
    weapon="none (bare hands; the hypnotic hand is the weapon).",
    style_anim="Hunched, heavy and unsettling: head pushed forward, eyes looking up from under the brow, one big hand "
               "raised beside his face with the fingers spread, the other hanging loose. He sways slowly like a man "
               "who has drunk too much and cannot be hurt by it, and he lets hits land (they do not stagger him "
               "much). His casts are slow and personal: he leans in close. Light: amber eyes, pale-bronze frost.",
    passive="Poisoned, Shot, Drowned. Immune to poison. Damage over time heals you instead. You can't drown.",
    abilities=["Hypnotic Gaze. Stun a target who is facing you for 1 s.",
               "Mad Blessing. Heal an ally a lot, but they take 10% more damage for 5 s.",
               "Frozen River. Dive into ice or water and burst up under a target in a freezing geyser. Without water, "
               "you punch a hole in the ground that fills with icy water."],
    counterplay="Burst him: damage over time is useless. Look away from his gaze.",
)


def ras_arms(P, k=0.0):
    P.arm("R", (0.55, 1.15 + 0.05 * k, -1.3), None, "chest", hand=(-50, 0, 10 * k))
    P.arm("L", (-1.6, -1.0, -0.35), None, "chest", hand=(10, 0, 0))
    return P


def ras_base():
    P = stance(y=-0.25, rx=-4, ry=-6, r=(0.12, 0.35, 0), l=(-0.1, -0.35, 0), w=0.14, ut=(-14, 0, 0))
    ras_arms(P)
    return P.head(6, 0)


def rasputin():
    C = "Rasputin"
    B = ras_base()
    out = []

    def fn(P, s, c):
        P.torso(-14, 3 * c, 4 * s)
        ras_arms(P, k=s)
        P.head(6, 0, -6 * s, upper_only=True)
    out.append(style_loop(C, "none", 3.6, fn, lag=0.2,
                          desc="Upper overlay: hunched, head forward, right hand raised beside the face with the fingers "
                               "spread; a slow, drunken sway and a counter-tilt of the head.",
                          vfx="Dim amber glow in the eyes; frost breath.", sfx="Low, wet breathing.")
               )

    a = Anim(C, "Style_Flourish", 1.6, weapon="none", lag=0.04, kind="style",
             desc="Throws his head back and laughs, shoulders shaking in short jolts, arms opening wide as if inviting "
                  "another bullet, then sinks back into his hunch.",
             vfx="Frost puffs with each laugh.", sfx="Deep, rolling laugh.")
    a.at(0, B)
    for i, t in enumerate((0.3, 0.48, 0.66, 0.84, 1.02)):
        o = mod(B, dy=0.05, ut=(10 + 6 * (i % 2), 0, 0), R=((2.1, 0.6, -0.8), None, "chest", None, 0, (-30, 0, 0)),
                L=((-2.1, 0.6, -0.8), None, "chest", None, 0, (-30, 0, 0)), head=(22 + 6 * (i % 2), 0), stab=0.4)
        a.at(t, o, "Cubic", "InOut")
    a.mark(0.3, "SFX_Laugh")
    a.at(1.6, B)
    out.append(a)

    a = Anim(C, "Would_Not_Die", 0.9, priority="Action2", mask="upper", weapon="none", lag=0.04, kind="passive",
             phases=(0.3, 0.3),
             desc="Plays when a damage-over-time effect lands on him and starts healing instead (poison, burn, bleed "
                  "equivalents). Upper-body overlay: the chest heaves, the head rolls slowly on the neck, the shoulders "
                  "roll back, and he exhales frost. A visible 'that does nothing' beat.",
             tell="The counterplay hint itself: opponents see their DoT turn into an amber heal pulse on him. Burst "
                  "him instead.",
             vfx="VFX_DotToHeal: the DoT's colour drains out of him and returns as an amber pulse.",
             sfx="Deep inhale, a satisfied grunt.")
    Pa = Pose(); Pa.torso(-14, 0, 0); ras_arms(Pa); Pa.head(6, 0, upper_only=True)
    a.at(0, upper(Pa))
    h1 = Pose(); h1.torso(-4, 0, 0); ras_arms(h1); h1.arm("L", (-1.75, -0.8, 0.1), None, "chest"); h1.head(16, 0, 14, upper_only=True)
    a.at(0.3, upper(h1), "Cubic", "Out").mark(0.3, "Release", "VFX_DotToHeal", "SFX_Inhale")
    h2 = Pose(); h2.torso(-10, 0, 0); ras_arms(h2); h2.head(10, 0, -12, upper_only=True)
    a.at(0.55, upper(h2), "Cubic", "InOut")
    a.at(0.9, upper(Pa))
    out.append(a)

    a = Anim(C, "Hypnotic_Gaze", 1.15, weapon="none", lag=0.04, phases=(0.48, 0.52),
             desc="Brings both spread hands up to frame his eyes and leans his head in as they flare, then pushes "
                  "the right palm out at the target. A target facing him at Release is stunned for 1 s.",
             tell="0.48 s of flaring amber eyes framed by both hands (a silhouette he uses for nothing else) and a rising hum. Turn your camera "
                  "and character away before Release; facing away is immune.",
             vfx="VFX_EyeFlare grows from 0.05 s; amber ripple from the palm at Release; stunned target gets amber "
                  "spirals.",
             sfx="Low rising hum from 0.05 s, a deep 'thrum' at Release.",
             cam="Slight push-in toward Rasputin for the targeted player during the windup.")
    a.at(0, B).mark(0.05, "VFX_EyeFlare", "SFX_Hum")
    w = mod(B, dy=-0.1, drx=-4, ut=(-24, 0, 0), R=((0.55, 1.55, -1.0), None, "chest", None, 0, (-70, 0, -20)),
            L=((-0.55, 1.55, -1.0), None, "chest", None, 0, (-70, 0, 20)), head=(14, 0))
    a.at(0.44, w, "Cubic", "InOut")
    p = mod(B, dy=-0.2, drx=-6, ut=(-16, -12, 0), R=((0.45, 0.95, -1.95), None, "chest", None, 0, (-80, 0, 0)),
            L=((-1.3, 0.3, -0.9), None, "chest", None, 0, (0, 0, 0)), head=(8, 0), ref=w)
    a.at(0.54, p, "Cubic", "Out").mark(0.48, "Release", "SFX_Thrum")
    a.at(0.8, p)
    a.at(1.15, B)
    out.append(a)

    a = Anim(C, "Mad_Blessing", 1.25, weapon="none", lag=0.05, phases=(0.6, 0.64),
             desc="Leans in and lays his right hand on an ally's head while the left hand rises to the sky, mutters, "
                  "and releases: a big heal, but the ally takes 10% more damage for 5 s.",
             tell="Ally-side: the blessed ally glows amber with a cracked-frost outline for 5 s; focus them while it "
                  "lasts.",
             vfx="VFX_Blessing: amber light pours from his palm; cracked-frost outline on the ally for 5 s.",
             sfx="Muttered (unintelligible) words; a warm swell and a cold crack.")
    a.at(0, B)
    bl = mod(B, dy=-0.2, drx=-6, ut=(-20, 0, 0), R=((0.6, -0.2, -2.0), None, "chest", None, 0, (-20, 0, 0)),
             L=((-1.35, 2.3, -0.4), None, "chest", None, 0, (-10, 0, 0)), head=(-10, 0))
    a.at(0.45, bl, "Cubic", "InOut")
    a.at(0.62, mod(bl, dy=-0.05, ut=(-22, 0, 0), head=(14, 0)), "Cubic", "Out").mark(0.6, "Release", "VFX_Blessing", "SFX_Swell")
    a.at(0.85, bl)
    a.at(1.25, B)
    out.append(a)

    a = Anim(C, "Frozen_River_Dive", 0.85, weapon="none", lag=0.03, phases=(0.35, 0.7),
             desc="Crouches, springs up and pitches head-first down into the ice or water (or punches a hole in the "
                  "ground that floods with icy water). He travels under the surface (hidden) and surfaces with "
                  "Rasputin_Frozen_River_Burst under the target.",
             tell="The dive itself is visible; while he travels, the ice/ground under the target cracks and bubbles "
                  "for 0.6 s before the burst (game-side VFX). Move off the cracking spot.",
             vfx="Ice shards and frost spray at VFX_Splash; a frost trail under the surface toward the target.",
             sfx="Crack of ice, plunge, muffled underwater rumble.")
    a.at(0, B)
    cr = mod(B, dy=-0.55, drx=-10, ut=(-20, 0, 0), R=((0.8, -0.6, -0.6), None, "chest"), L=((-0.8, -0.6, -0.6), None, "chest"),
             head=(-6, 0))
    a.at(0.18, cr, "Cubic", "In")
    lp = Pose(cr); lp.root(0.7, -40, -6, 0)
    lp.leg("R", (-20, 0, 4), -30, (30, 0, 0)); lp.leg("L", (-10, 0, -4), -20, (30, 0, 0)); lp.torso(-10, 0, 0)
    lp.arm("R", (0.6, 2.0, -1.2), None, "chest", hand=(0, 0, 0)); lp.arm("L", (-0.6, 2.0, -1.2), None, "chest", hand=(0, 0, 0))
    lp.head(-30, 0, stab=0.3)
    a.at(0.38, lp, "Cubic", "Out").mark(0.35, "SFX_Leap")
    dv = Pose(lp); dv.root(-1.7, -85, -6, 0); dv.leg("R", (-10, 0, 4), -10, (40, 0, 0)); dv.leg("L", (-5, 0, -4), -10, (40, 0, 0))
    dv.head(-20, 0, stab=0.2)
    a.at(0.7, dv, "Cubic", "In").mark(0.7, "Release", "VFX_Splash", "SFX_Plunge")
    a.at(0.85, dv)
    out.append(a)

    a = Anim(C, "Frozen_River_Burst", 1.05, weapon="none", lag=0.03, phases=(0.18, 0.34),
             desc="Explodes up out of the ice/water under the target inside a freezing geyser: a rising two-fisted "
                  "uppercut that launches, an airborne apex, then a heavy landing crouch and a slow straightening.",
             tell="Comes after 0.6 s of cracking/bubbling ice under the target (see Frozen_River_Dive); the burst itself "
                  "is fast.",
             vfx="VFX_Geyser: freezing water column with frost shards and amber light inside; ice crust left behind.",
             sfx="Roaring geyser, a deep impact, ice tinkling down.",
             cam="Big shake for the launched target; 3-frame hit-stop.")
    sub = Pose(ras_base()); sub.root(-1.6, -10, -6, 0)
    sub.leg("R", (95, 0, 10), -140, (40, 0, 0)); sub.leg("L", (95, 0, -10), -140, (40, 0, 0)); sub.torso(-30, 0, 0)
    sub.arm("R", (0.6, -0.6, -0.9), None, "chest", hand=(40, 0, 0)); sub.arm("L", (-0.6, -0.6, -0.9), None, "chest", hand=(40, 0, 0))
    sub.head(10, 0)
    a.at(0, sub)
    bu = Pose(sub); bu.root(0.9, 4, -6, 0); bu.leg("R", (10, 0, 4), -15, (40, 0, 0)); bu.leg("L", (-8, 0, -4), -25, (40, 0, 0))
    bu.torso(8, 0, 0); seed(bu, sub)
    bu.arm("R", (0.45, 2.1, -1.0), None, "chest", hand=(60, 0, 0)); bu.arm("L", (-0.45, 2.1, -1.0), None, "chest", hand=(60, 0, 0))
    bu.head(16, 0)
    a.at(0.24, bu, "Cubic", "Out").mark(0.0, "VFX_Geyser", "SFX_Geyser").mark(0.18, "HitStart").mark(0.34, "HitEnd")
    ap = Pose(bu); ap.root(1.4, 0, -6, 0); ap.leg("R", (30, 0, 4), -45, (20, 0, 0)); ap.leg("L", (20, 0, -4), -55, (20, 0, 0))
    ap.head(6, 0)
    a.at(0.42, ap, "Cubic", "In")
    la = mod(ras_base(), dy=-0.75, drx=-8, ut=(-26, 0, 0), R=((0.9, -0.5, -0.9), None, "chest", None, 0, (40, 0, 0)),
             L=((-0.9, -0.5, -0.9), None, "chest", None, 0, (40, 0, 0)), head=(4, 0), ref=ap)
    a.at(0.66, la, "Cubic", "Out").mark(0.66, "SFX_Land", "Footstep")
    a.at(1.05, B)
    out.append(a)
    return write_all(RASPUTIN, out)


# =============================================================================================== HOUDINI
HOUDINI = dict(
    folder="Houdini", name="Houdini", epithet="The Escape Artist", style="Escapes and tricks",
    weapon="none (bare hands, padlocks, smoke pellets).",
    style_anim="A stage performer who happens to be fighting: light on the balls of the feet, hands up in front with "
               "the fingers busy (rolling a coin), weight constantly shifting. Every ability has a magician's shape: "
               "a reveal, a flourish, a 'ta-da'. He telegraphs on purpose (misdirection) but the timings are honest. "
               "Light: amber spotlight glints, bronze padlocks, grey-amber smoke.",
    passive="No Lock Holds Me. Roots, nets, grabs and stuns on you are 40% shorter. Breaking free gives 1 s of speed.",
    abilities=["Straitjacket. Bind an enemy's arms for 2 s: they can move, but can't attack or use abilities.",
               "Vanishing Act. A puff of smoke: teleport 20 studs the way you were moving, leaving a padlock that "
               "explodes.",
               "Water Torture Cell. Trap a target in a glass tank of water for 2.5 s. They (or their allies) must break "
               "the glass."],
    counterplay="Hit him before the smoke clears; the padlock ticks before it blows. A heavy attack shatters the tank "
                "from inside.",
)


def hou_arms(P, k=0.0, c=0.0):
    P.arm("R", (0.6, 0.35 + 0.04 * c, -1.2), None, "chest", hand=(-30, 0, 10 + 25 * k))
    P.arm("L", (-0.6, 0.35 - 0.04 * c, -1.2), None, "chest", hand=(-30, 0, -10 + 15 * c))
    return P


def hou_base():
    P = stance(y=-0.18, ry=-8, r=(0.08, 0.3, 0.0), l=(-0.05, -0.35, 0), w=0.1, ut=(2, 6, 0), rpitch=0)
    hou_arms(P)
    return P.head(0, 0)


def houdini():
    C = "Houdini"
    B = hou_base()
    out = []

    def fn(P, s, c):
        P.torso(2, 6 + 3 * s, 2 * c)
        hou_arms(P, s, c)
        P.head(0, 0, 4 * c, upper_only=True)
    out.append(style_loop(C, "none", 2.0, fn, lag=0.08,
                          desc="Upper overlay: hands up in front, a coin rolling across the right knuckles, shoulders "
                               "shifting showman-style.",
                          vfx="Bronze coin glint on the right hand.", sfx="Faint coin flick.")
               )

    a = Anim(C, "Style_Flourish", 1.6, weapon="none", lag=0.05, kind="style",
             desc="Magician's bow: sweeps the right arm out wide, folds into a deep bow with the hand on his belly and "
                  "the left arm out, then rises into a two-armed 'ta-da'.",
             vfx="A puff of amber confetti-sparks at the 'ta-da'.", sfx="Imaginary applause sting (short).")
    a.at(0, B)
    sw = mod(B, ut=(4, -10, 0), R=((2.3, 0.7, -0.7), None, "chest", None, 0, (-30, 0, 0)), head=(4, 0))
    a.at(0.35, sw, "Cubic", "InOut")
    bow = mod(B, dy=-0.1, drx=-4, ut=(-30, 0, 0), R=((0.3, -0.3, -0.8), None, "chest", None, 0, (0, 0, 0)),
              L=((-2.2, 0.0, -0.4), None, "chest", None, 0, (-20, 0, 0)), head=(-30, 0), stab=0.25)
    a.at(0.8, bow, "Cubic", "InOut")
    td = mod(B, dy=0.06, ut=(8, 0, 0), R=((2.0, 1.9, -0.6), None, "chest", None, 0, (-40, 0, 0)),
             L=((-2.0, 1.9, -0.6), None, "chest", None, 0, (-40, 0, 0)), head=(10, 0), ref=bow)
    a.at(1.2, td, "Cubic", "Out").mark(1.2, "VFX_TaDa", "SFX_Sting")
    a.at(1.6, B)
    out.append(a)

    a = Anim(C, "No_Lock_Holds_Me", 0.75, weapon="none", lag=0.02, kind="passive", phases=(0.3, 0.3),
             desc="Break-free (plays when a root, net, grab or stun ends early, or when he breaks out). Two fast "
                  "shoulder wriggles, then the arms burst outward and he springs into a light ready step with 1 s of "
                  "speed.",
             tell="Visible escape and an amber speed-streak for 1 s: expect him to reposition immediately.",
             vfx="VFX_BreakFree: chain/rope/net pieces burst off; amber speed streaks on the feet for 1 s.",
             sfx="Rattle of locks, a snap, a quick 'hup'.")
    a.at(0, mod(B, ut=(-6, 0, 0), R=((0.2, 0.2, -0.8), None, "chest"), L=((-0.2, 0.2, -0.8), None, "chest"), head=(-6, 0)))
    for i, t in enumerate((0.1, 0.2)):
        a.at(t, mod(B, ut=(-6, 22 * (1 if i == 0 else -1), 6 * (1 if i else -1)), R=((0.2, 0.25, -0.8), None, "chest"),
                    L=((-0.2, 0.25, -0.8), None, "chest"), head=(-6, 0)), "Cubic", "InOut")
    bo = mod(B, dy=-0.1, ut=(8, 0, 0), R=((2.2, 0.6, -0.8), None, "chest", None, 0, (-40, 0, 0)),
             L=((-2.2, 0.6, -0.8), None, "chest", None, 0, (-40, 0, 0)), head=(6, 0))
    a.at(0.32, bo, "Cubic", "Out").mark(0.3, "Release", "VFX_BreakFree", "SFX_Snap")
    a.at(0.5, mod(B, dy=-0.25, drx=-6, ut=(-8, 6, 0), head=(0, 0)), "Cubic", "InOut").mark(0.5, "Footstep")
    a.at(0.75, B)
    out.append(a)

    a = Anim(C, "Straitjacket", 0.85, weapon="none", lag=0.03, phases=(0.36, 0.4),
             desc="Gathers a spectral straitjacket off his shoulder with both hands and flings it forward like a "
                  "matador's cape. The target's arms are bound for 2 s (they can still move).",
             tell="0.36 s two-handed wind to his right side, then a slow, wide canvas flying at the target: sidestep "
                  "it or put something between you.",
             vfx="Canvas jacket with bronze buckles flies and wraps; amber buckle glints on the bound target.",
             sfx="Cloth whip, buckles snapping shut.")
    a.at(0, B)
    w = mod(B, dy=-0.05, dry=-14, ut=(2, -30, 0), R=((1.9, 0.75, -0.45), None, "chest", None, 0, (20, 0, 0)),
            L=((0.6, 0.9, -0.2), None, "chest", None, 0, (20, 0, 0)), head=(-2, 0))
    a.at(0.32, w, "Cubic", "In")
    f = mod(B, dy=-0.25, drx=-4, dry=8, ut=(-10, 16, 0), R=((0.6, 0.6, -2.05), None, "root", None, 0, (-40, 0, 0)),
            L=((-0.6, 0.6, -2.05), None, "root", None, 0, (-40, 0, 0)), head=(-2, 0), ref=w)
    a.at(0.4, f, "Cubic", "Out").mark(0.36, "Release", "SFX_Whip")
    a.at(0.58, f)
    a.at(0.85, B)
    out.append(a)

    a = Anim(C, "Vanishing_Act", 0.55, weapon="none", lag=0.02, phases=(0.36, 0.36),
             desc="Flicks a smoke pellet down at his feet, swirls his coat up across his face and crouches into the "
                  "cloud; at Release he teleports 20 studs in the direction he was moving, leaving a ticking padlock. "
                  "Arrival plays Houdini_Vanishing_Act_Arrive.",
             tell="He is still standing inside the smoke from 0.18 s to 0.36 s: hit him before the smoke clears. The "
                  "padlock ticks for 1 s (VFX_PadlockTick) before it blows.",
             vfx="VFX_Smoke at 0.18 s (grey-amber); bronze padlock left behind at Release with a ticking amber "
                 "pulse.",
             sfx="Pellet pop, whoosh at Release, padlock ticking.")
    a.at(0, B)
    a.at(0.12, mod(B, ut=(-4, 4, 0), R=((1.4, -0.6, -0.5), None, "chest"), head=(-6, 0)), "Cubic", "In")
    cv = mod(B, dy=-0.55, drx=-8, ut=(-18, -10, 0), R=((-0.2, 1.35, -1.05), None, "chest", None, 0, (0, 0, 0)),
             L=((-1.2, -0.4, -0.9), None, "chest"), head=(-12, 0))
    a.at(0.26, cv, "Cubic", "Out").mark(0.18, "VFX_Smoke", "SFX_Pop").mark(0.36, "Release", "VFX_PadlockTick", "SFX_Whoosh")
    a.at(0.55, cv)
    out.append(a)

    a = Anim(C, "Vanishing_Act_Arrive", 0.7, weapon="none", lag=0.03, phases=(0.0, 0.45),
             desc="Arrival half of the Vanishing Act: he appears crouched inside a fresh puff of smoke, coat across his "
                  "face, and rises into an open-armed 'ta-da' before settling. Fully hittable throughout.",
             tell="A smoke puff marks the arrival point the instant he lands; he is vulnerable while it clears "
                  "(0.45 s).",
             vfx="VFX_SmokeArrive at 0.0 clearing by 0.45 s.", sfx="Soft pop.")
    cv2 = mod(B, dy=-0.55, drx=-8, ut=(-18, -10, 0), R=((-0.2, 1.35, -1.05), None, "chest", None, 0, (0, 0, 0)),
              L=((-1.2, -0.4, -0.9), None, "chest"), head=(-12, 0))
    a.at(0, cv2).mark(0.0, "VFX_SmokeArrive", "SFX_Pop")
    td = mod(B, dy=0.0, ut=(6, 0, 0), R=((2.0, 1.2, -0.7), None, "chest", None, 0, (-40, 0, 0)),
             L=((-2.0, 1.2, -0.7), None, "chest", None, 0, (-40, 0, 0)), head=(6, 0), ref=cv2)
    a.at(0.32, td, "Cubic", "Out")
    a.at(0.45, td)
    a.at(0.7, B)
    out.append(a)

    a = Anim(C, "Water_Torture_Cell", 1.05, weapon="none", lag=0.04, phases=(0.62, 0.66),
             desc="Outlines a box in the air: both hands start together low in front, part to the sides, rise up the "
                  "edges and clap together overhead: the glass tank of water slams down around the target (2.5 s).",
             tell="0.62 s of a big, readable box-drawing gesture with the tank's outline flickering on the target. "
                  "Inside, a heavy attack shatters the glass (or allies break it).",
             vfx="Tank outline flickers amber on the target during the gesture; glass and water at Release.",
             sfx="Glass ringing during the outline, a heavy watery slam at Release.")
    a.at(0, B)
    lo = mod(B, dy=-0.2, ut=(-6, 0, 0), R=((0.25, -0.5, -1.4), None, "chest", None, 0, (-30, 0, 0)),
             L=((-0.25, -0.5, -1.4), None, "chest", None, 0, (-30, 0, 0)), head=(-6, 0))
    a.at(0.15, lo, "Cubic", "InOut").mark(0.15, "VFX_TankOutline")
    sd = mod(B, dy=-0.2, ut=(-4, 0, 0), R=((1.9, -0.4, -1.1), None, "chest", None, 0, (-60, 0, 0)),
             L=((-1.9, -0.4, -1.1), None, "chest", None, 0, (-60, 0, 0)), head=(-2, 0))
    a.at(0.32, sd, "Cubic", "InOut")
    hi = mod(B, dy=0.02, ut=(6, 0, 0), R=((1.75, 1.8, -0.9), None, "chest", None, 0, (-60, 0, 0)),
             L=((-1.75, 1.8, -0.9), None, "chest", None, 0, (-60, 0, 0)), head=(8, 0), ref=sd)
    a.at(0.5, hi, "Cubic", "In")
    cl = mod(B, dy=-0.1, ut=(4, 0, 0), R=((0.15, 2.0, -1.0), None, "chest", None, 0, (-20, 0, 0)),
             L=((-0.15, 2.0, -1.0), None, "chest", None, 0, (-20, 0, 0)), head=(8, 0), ref=hi)
    a.at(0.62, cl, "Cubic", "Out").mark(0.62, "Release", "SFX_Slam")
    a.at(0.8, cl)
    a.at(1.05, B)
    out.append(a)
    return write_all(HOUDINI, out)


# =============================================================================================== LEONARDO
LEONARDO = dict(
    folder="Leonardo", name="Leonardo", epithet="The Universal Genius", style="Inventor, constructs",
    weapon="tome (his mirror-writing notebook, left hand); Giant Crossbow's build uses the hammer prop.",
    style_anim="An observer with a notebook: upright, a little turned away, notebook open in the left hand and an "
               "imaginary quill in the right, eyes flicking between the page and the target as he sketches. He is "
               "fragile outside his machines, so his body language is cautious (weight back, never leaning in). "
               "Inside a machine he becomes a busy operator: cranking, pulling levers, flapping. "
               "Light: amber blueprint lines, bronze fittings.",
    passive="Mirror Writing. Everything you build or summon has +30% health. You can see enemy traps and constructs "
            "through walls. (No animation: UI/VFX.)",
    abilities=["Ornithopter. Strap on flapping wings for 6 s of powered gliding that gains height.",
               "Armored Cart. Ride inside a round armored cart that fires cannons in every direction. Slow.",
               "Giant Crossbow. Build a huge crossbow that you or allies can fire: one massive bolt every 3 s for 10 s."],
    counterplay="His machines are slow and enormous; flank or destroy them. He's fragile outside the cart.",
)


def leo_n_arms(P, k=0.0):
    P.arm("L", (-0.55, 0.15, -1.05), None, "chest", hand=(-10, 0, 0))
    P.arm("R", (0.2 + 0.08 * k, 0.3 + 0.04 * k, -1.15), None, "chest", hand=(-25, 0, 0))
    return P


def leon_base():
    P = stance(y=-0.17, rx=2, ry=-14, r=(0.08, 0.35, 0), l=(-0.05, -0.25, 0), w=0.08, ut=(-4, 8, 0))
    leo_n_arms(P)
    return P.head(-8, 0)


def glide_pose(k):
    P = Pose(); P.root(0.3, -38, 0, 0)
    P.leg("R", (-18, 0, 6), -22, (35, 0, 0)); P.leg("L", (-14, 0, -6), -18, (35, 0, 0))
    P.torso(4, 0, 0)
    up = 60 + 55 * k
    P.arm_fk("R", (0, -10, up), 8, (0, 0, 0)); P.arm_fk("L", (0, 10, -up), 8, (0, 0, 0))
    P.head(-4, 0, stab=0.9)
    return P


def crank_pose(i):
    ang = math.pi / 2 * i
    P = stance(y=-1.25, rx=-4, ry=0, r=(0.2, 0.3, 0), l=(-0.2, -0.3, 0), w=0.2, ut=(-16, 0, 0))
    cx, cy, cz = 0.0, -0.2 + 0.35 * math.sin(ang), -1.45 + 0.3 * math.cos(ang)
    P.arm("R", (cx + 0.3, cy, cz), None, "chest", hand=(20, 0, 0))
    P.arm("L", (cx - 0.3, cy, cz), None, "chest", hand=(20, 0, 0))
    return P.head(14, 0)


def leonardo():
    C = "Leonardo"
    B = leon_base()
    out = []

    def fn(P, s, c):
        P.torso(-4, 8, 0)
        leo_n_arms(P, k=s)
        P.head(-16 if c > 0 else -2, 0, upper_only=True)
    out.append(style_loop(C, "tome", 2.4, fn, lag=0.1,
                          desc="Upper overlay: notebook open in the left hand, the right hand sketching in short strokes; "
                               "the head flicks between the page and the target.",
                          vfx="Faint amber blueprint lines drift off the page.", sfx="Quill scratching.")
               )

    a = Anim(C, "Style_Flourish", 1.5, weapon="tome", lag=0.05, kind="style",
             desc="Snaps the notebook up to show the opponent a page (a mirror-written sketch of them), adds three quick "
                  "strokes, then snaps it shut.",
             vfx="The page glows amber with a sketch of the opponent at VFX_Page.", sfx="Page snap, quick scratching, "
                                                                                     "book clap.")
    a.at(0, B)
    sh = mod(B, ut=(0, -4, 0), L=((-0.4, 0.9, -1.65), None, "chest", None, 0, (-70, 0, 0)), head=(-2, 0))
    a.at(0.35, sh, "Cubic", "Out").mark(0.35, "VFX_Page")
    for i, t in enumerate((0.6, 0.75, 0.9)):
        a.at(t, mod(sh, R=((-0.1 + 0.15 * (i % 2), 0.85 + 0.1 * i, -1.5), None, "chest", None, 0, (-20, 0, 0)), head=(-4, 0)),
             "Cubic", "InOut")
    a.at(1.15, mod(B, L=((-0.35, 0.2, -1.0), None, "chest"), head=(-4, 0))).mark(1.15, "SFX_Clap")
    a.at(1.5, B)
    out.append(a)

    a = Anim(C, "Ornithopter", 1.0, weapon="none", lag=0.04, phases=(0.55, 0.75),
             desc="The wooden-and-canvas wings unfold onto his back (arms thrown wide), he crouches and springs, and the "
                  "first downstroke carries him into Leonardo_Ornithopter_Glide (6 s of powered gliding that gains "
                  "height).",
             tell="The wings are huge and slow; he is fragile and airborne for 6 s: ranged attacks punish him.",
             vfx="VFX_Wings: wings assemble from bronze ribs and amber canvas at 0.1 s.",
             sfx="Ratchets and canvas snapping open; a deep flap on take-off.")
    a.at(0, B)
    sp = mod(B, ut=(4, 0, 0), R=((2.4, 0.8, -0.2), None, "chest", None, 0, (0, 0, 0)),
             L=((-2.4, 0.8, -0.2), None, "chest", None, 0, (0, 0, 0)), head=(4, 0))
    a.at(0.25, sp, "Cubic", "Out").mark(0.1, "VFX_Wings", "SFX_Unfold")
    cr = mod(sp, dy=-0.55, drx=-10, ut=(-16, 0, 0), head=(0, 0))
    cr.arm_fk("R", (0, -10, 110), 8, (0, 0, 0)); cr.arm_fk("L", (0, 10, -110), 8, (0, 0, 0))
    a.at(0.55, cr, "Cubic", "In")
    a.at(0.8, glide_pose(0), "Cubic", "Out").mark(0.6, "Release", "SFX_Flap")
    a.at(1.0, glide_pose(0.5))
    out.append(a)

    a = Anim(C, "Ornithopter_Glide", 0.8, loop=True, weapon="none", lag=0.05, kind="loop",
             desc="Powered glide loop: body pitched forward, legs trailing, arms working the wing struts in a slow, "
                  "heavy flap (up and down once per cycle). Physics handles lift.",
             vfx="Amber canvas wings; bronze ribs flex.", sfx="Canvas whump on each downstroke (at 0.4 s).")
    for i, k in enumerate((1, 0.5, 0, 0.5)):
        a.at(0.2 * i, glide_pose(k), "Cubic", "InOut")
    a.mark(0.4, "SFX_Flap")
    out.append(a)

    a = Anim(C, "Armored_Cart", 0.9, weapon="none", lag=0.04, phases=(0.5, 0.5),
             desc="The round armoured cart (his 'tank') assembles around him; he ducks down inside it and grabs the "
                  "drive crank. Chains into Leonardo_Armored_Cart_Crank.",
             tell="The cart is enormous and slow; flank it. He is safe inside it but fragile once out.",
             vfx="VFX_Cart: bronze plates fold up around him from 0.1 s; cannon ports open at Release.",
             sfx="Clanking plates, a heavy latch.")
    a.at(0, B)
    a.at(0.3, mod(B, dy=-0.4, drx=-6, ut=(-10, 0, 0), head=(4, 0)), "Cubic", "In").mark(0.1, "VFX_Cart")
    C0 = crank_pose(0)
    a.at(0.6, C0, "Cubic", "Out").mark(0.5, "Release", "SFX_Latch")
    a.at(0.9, C0)
    out.append(a)

    a = Anim(C, "Armored_Cart_Crank", 1.0, loop=True, weapon="none", lag=0.03, kind="loop",
             desc="Inside-the-cart loop: crouched on the drive seat, both hands turning the crank in a steady circle "
                  "(the cart fires cannons in every direction on its own timer).",
             vfx="Cart-side.", sfx="Gear clatter per turn.")
    for i in range(4):
        a.at(0.25 * i, crank_pose(i), "Linear")
    out.append(a)

    a = Anim(C, "Giant_Crossbow", 1.55, weapon="hammer", lag=0.04, phases=(1.1, 1.1),
             desc="Kneels and hammers three pins home as a giant crossbow assembles in front of him; on the third blow "
                  "it locks and is ready (he or allies fire it with Leonardo_Giant_Crossbow_Fire, one bolt per 3 s for "
                  "10 s).",
             tell="A long, noisy 1.1 s build: he is kneeling and busy, the best moment to punish him. The finished "
                  "crossbow is huge and can be destroyed.",
             vfx="Bronze frame and amber string assemble a piece per blow (VFX_Build1-3).",
             sfx="Three heavy hammer blows, a creak, a final click.")
    a.at(0, B)
    kn = stance(y=-0.95, rx=-6, ry=-6, r=(0.12, 0.85, 0.35), l=(-0.1, -0.45, 0), w=0.14, ut=(-14, 0, 0), rpitch=-40)
    seed(kn, B)
    up_ = mod(kn, R=((1.3, 1.5, -0.2), (0, 0.4, 1), "chest", (1, -0.2, 0.5)), L=((-0.7, -0.4, -1.4), None, "chest"), head=(-14, 0))
    dn = mod(kn, R=((0.6, -0.5, -1.4), (0, -1, -0.4), "chest", (1, -0.2, 0.5)), L=((-0.7, -0.4, -1.4), None, "chest"),
             head=(-20, 0), ref=up_)
    a.at(0.25, up_, "Cubic", "In")
    for i, t in enumerate((0.4, 0.75, 1.1)):
        a.at(t, dn, "Cubic", "Out").mark(t, f"VFX_Build{i + 1}", "SFX_Hammer")
        if i < 2:
            a.at(t + 0.2, up_, "Cubic", "In")
    a.mark(1.1, "Release")
    a.at(1.55, B)
    out.append(a)

    a = Anim(C, "Giant_Crossbow_Fire", 0.95, weapon="none", lag=0.03, phases=(0.32, 0.36),
             desc="Operator animation (Leonardo or any ally): grabs the crossbow's trigger lever with both hands and "
                  "hauls it back and down; the bolt fires at Release and the recoil rocks the operator back.",
             tell="The crossbow swings to aim (visible), a 0.32 s lever pull, then one massive, slow bolt every 3 s: "
                  "stay off its line or behind cover between shots.",
             vfx="String snap and a bronze shock ring at Release; bolt trail amber.",
             sfx="Lever ratchet, a huge 'thwack' of the string.",
             cam="Kick on Release for the operator.")
    st = stance(y=-0.3, ry=0, r=(0.12, 0.5, 0), l=(-0.1, -0.5, 0), w=0.14, ut=(-6, 0, 0))
    st.arm("R", (0.35, 0.3, -1.6), None, "chest", hand=(40, 0, 0)); st.arm("L", (-0.35, 0.3, -1.6), None, "chest", hand=(40, 0, 0))
    st.head(-2, 0)
    a.at(0, B)
    a.at(0.15, st, "Cubic", "Out")
    pl = mod(st, dy=-0.25, drx=6, ut=(10, 0, 0), R=((0.4, -0.5, -0.9), None, "chest", None, 0, (40, 0, 0)),
             L=((-0.4, -0.5, -0.9), None, "chest", None, 0, (40, 0, 0)), head=(-4, 0))
    a.at(0.34, pl, "Cubic", "Out").mark(0.32, "Release", "SFX_Thwack")
    a.at(0.5, mod(pl, dy=-0.05, drx=4, ut=(14, 0, 0), head=(2, 0)), "Cubic", "InOut")
    a.at(0.95, B)
    out.append(a)
    return write_all(LEONARDO, out)


ALL = [alexander, cleopatra, rasputin, houdini, leonardo]

if __name__ == "__main__":
    import const_historical_lib as L
    for f in ALL:
        f()
    L.report()
