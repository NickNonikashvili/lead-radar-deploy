"""Ranger class skills (GDD 7, Ranger). Weapons: bow, crossbow, thrown spears."""
from classes_common import *

C = ClassDef(
    "Ranger", "bow for draws and commands (the bow stays in the left hand), crossbow for the quick Hunter's Mark "
    "bolt; thrown spears use the core spear moveset",
    style_text="Quiet, side-on and patient. The ranger stands bladed to the target with the bow low in the left "
    "hand and the right hand near the string. A draw is a single smooth pull with the back, ending with the string "
    "hand anchored under the jaw and the head perfectly still; the release lets the string hand fly back past the "
    "ear. Commands to the beast are crisp, small gestures.",
    rhythm="Draw - hold - loose. Telegraph length IS the draw length: snap shots are light, full draws heavy, "
    "deadeye shots ultimate. Follow-through holds are long so the release reads.",
    silhouettes="Bladed archer with the bow arm locked at the target; the bow tilted to the sky (Arrow Rain, Meteor "
    "Shot); kneeling trap-setter; falconer's raised forearm (Hawk Dive).",
    palette="Amber string-glow and ash trails on arrows; Meteor Shot white-gold; beast spirits silver-grey ash.")

BOW_LOW = arm("D+.25F+.15L", "F", 35, "R+.3F", "U+1.1F")
BOW_KNEEL = arm("F+.6D+.25L", "U", 50, "D+.2F", "L+.4U")
STRING_REST = arm("D+.1R+.15F", "F", 35)
READY = P(root=(-0.3, -2, -20, 0), chest=(-2, -10, 0), R=STRING_REST, L=BOW_LOW, feet="side")


def bow_arm(pitch=0.0):
    """Left arm locked toward the target at `pitch` degrees up; bow vertical and square to the arrow."""
    p = math.radians(pitch)
    a = np.array([0, math.sin(p), -math.cos(p)])
    u = np.cross(np.array([1.0, 0, 0]), a)
    return arm(a + np.array([-0.04, 0, 0]), "U", 6, "R", u)


def drawn(pitch=0.0, draw=1.0, drop=-0.35, **kw):
    """Full archery pose: body bladed ~50 deg, bow arm at `pitch`, string hand anchored (draw=1) under the jaw."""
    p = math.radians(pitch)
    anchor = np.array([0.25, 0.95 + drop + 0.5 * math.sin(p), -0.45])
    bowhand = np.array([-0.15, 0.55 + drop + 1.7 * math.sin(p), -1.95 * math.cos(p) - 0.6])
    hand = bowhand + (anchor - bowhand) * (0.35 + 0.65 * draw)
    return P(root=(drop, 0, -30, 0), chest=(pitch * 0.35, -20, 0), look=(0, pitch * 0.8), feet="side",
             L=bow_arm(pitch), R=reach(tuple(hand), hint="R+B+.3U", frame="world"), **kw)


def idle():
    idle_loop(C, "Ranger_Stance_Idle", "bow", P(chest=(-2, -12, 0), R=STRING_REST, L=BOW_LOW),
              dict(chest=(0, -11, 0), R=arm("D+.12R+.2F", "F", 45)), length=2.8,
              desc="Class style idle (upper body): bladed slightly side-on, bow held low and angled in the left "
              "hand, the right hand loose by the hip near the quiver. Calm, slow breathing; the head scans a little.",
              sfx="bowstring creak, soft breathing")


def piercing_arrow():
    a = C.add(Anim("Ranger", "Ranger_Piercing_Arrow", 1.1, "bow", "heavy", feet="side",
                   desc="Piercing Arrow (Deadeye skill): a full, deliberate draw to the jaw anchor, a short hold, and "
                   "the loose; the arrow passes through 3 enemies and thin walls. The string hand flies back past "
                   "the ear on Release.", vfx="arrow trails a thin amber line; wood and glass it passes through "
                   "burst into ash", sfx="long creak, heavy thrum, whistling arrow", cam="slight zoom (FOV -5) "
                   "during the hold", skill="Piercing Arrow"))
    a.key(0.0, READY, "out")
    a.key(0.18, drawn(0.0, 0.3), "io")
    a.key(0.42, drawn(0.0, 1.0), "out").hold(0.5, "const")
    loose = P(drawn(0.0, 1.0), R=reach((0.9, 0.75, 0.3), hint="R+B", frame="world"))
    a.key(0.54, loose, "out").release(0.5).vfx_(0.5, "AmberTrail").sfx_(0.5, "Thrum")
    a.hold(0.75, "io")
    a.key(1.1, READY, "io")


def snare():
    a = C.add(Anim("Ranger", "Ranger_Snare", 1.1, "bow", "medium", feet="side",
                   desc="Snare (Trapper skill): drop to a kneel, the right hand sets a jaw-trap on the floor in front "
                   "and arms it with a twist (Release), then rise. Longer root per rank.",
                   vfx="scrap-iron trap appears under the hand; a puff of ash as it arms; invisible to enemies with "
                   "Tripwire", sfx="metal click-clack", cam="none", skill="Snare"))
    a.key(0.0, READY, "out")
    kneel = P(root=(-1.35, -20, -10, 0), chest=(-18, -6, 0), look=(0, -30), feet="kneel", L=BOW_KNEEL,
              R=reach((0.35, -2.7, -1.6), hint="R+B+U", frame="world"))
    a.key(0.24, kneel, "in")
    a.key(0.3, P(kneel, R=reach((0.3, -2.75, -1.6), hint="R+B+U", t="L", frame="world")), "out").release(0.3)
    a.vfx_(0.3, "TrapArm").sfx_(0.3, "Click")
    a.hold(0.6, "io")
    a.key(1.1, READY, "io")


def sic_em():
    a = C.add(Anim("Ranger", "Ranger_Sic_Em", 0.75, "bow", "light", mask="upper",
                   desc="Sic 'Em (Beastbond skill): two fingers to the lips for a sharp whistle, then the right arm "
                   "snaps out to point at the target; the companion pounces on Release. Upper body so it works on "
                   "the move.", vfx="faint silver-grey ash streak from the beast toward the target", sfx="sharp "
                   "whistle, beast snarl", cam="none", skill="Sic 'Em"))
    base = P(chest=(-2, -12, 0), R=STRING_REST, L=BOW_LOW)
    a.key(0.0, base, "out")
    a.key(0.08, P(chest=(0, -6, 0), R=reach((0.15, 1.35, -0.75), hint="R+D"), L=BOW_LOW), "io")
    a.key(0.17, P(chest=(-4, -20, 0), R=arm("F+.1U+.05R", "U", 5, "F"), L=BOW_LOW), "out").release(0.16)
    a.sfx_(0.08, "Whistle")
    a.hold(0.45, "io")
    a.key(0.75, base, "io")


def hunters_mark():
    a = C.add(Anim("Ranger", "Ranger_Hunters_Mark", 0.8, "crossbow", "light", mask="upper",
                   desc="Hunter's Mark (Deadeye skill): the crossbow snaps up to the shoulder and fires a marking "
                   "bolt; the target stays visible through walls (longer per rank). Upper body so it fires on the "
                   "move.", vfx="the bolt leaves a lingering amber thread; the target gets an amber outline",
                   sfx="crossbow clack + thunk", cam="none", skill="Hunter's Mark"))
    low = P(chest=(-2, -6, 0), R=reach((1.0, -0.4, -0.8), hint="R+D", t="F+.5D", u="U"), L=grip2(1.0, hint="L+D"))
    a.key(0.0, low, "out")
    aim = P(chest=(0, -14, 0), look=(0, 0), R=reach((0.8, 0.95, -0.9), hint="R+D+B", t="F", u="U"),
            L=grip2(1.0, hint="L+D"))
    a.key(0.15, aim, "out").release(0.16).vfx_(0.16, "MarkThread")
    a.key(0.24, P(aim, chest=(4, -12, 0), R=reach((0.8, 1.1, -0.75), hint="R+D+B", t="F+.25U", u="U")), "out")
    a.key(0.8, low, "io")


def bola():
    a = C.add(Anim("Ranger", "Ranger_Bola", 1.0, "bow", "medium", mask="upper",
                   desc="Bola (Trapper skill): the right hand whirls the bola once overhead and slings it forward; "
                   "the target's legs are tangled (slowed, cannot jump). The bow stays in the left hand.",
                   vfx="scrap-chain bola spawned in the right hand 0.05-0.3 s, spinning with an ash trail",
                   sfx="whirring chain, slap and wrap", cam="none", skill="Bola"))
    base = P(chest=(-2, -12, 0), R=STRING_REST, L=BOW_LOW)
    a.key(0.0, base, "out")
    a.key(0.12, P(chest=(4, 10, 0), R=arm("U+.4R+.3B", "B", 30), L=BOW_LOW), "lin")
    a.key(0.22, P(chest=(4, 0, 0), R=arm("U+.3L+.2F", "B", 30), L=BOW_LOW), "lin")
    a.key(0.3, P(chest=(0, 10, 0), R=arm("U+.5R+.5B", "B", 40), L=BOW_LOW), "in")
    a.key(0.38, P(chest=(-8, -18, 0), R=arm("F+.1U", "U", 10), L=BOW_LOW), "out", lag=0.02).release(0.34)
    a.vfx_(0.05, "BolaSpin")
    a.key(1.0, base, "io")


def hawk_dive():
    a = C.add(Anim("Ranger", "Ranger_Hawk_Dive", 1.2, "bow", "medium", feet="side",
                   desc="Hawk Dive (Beastbond skill): the right forearm is raised as a perch, then flung upward to "
                   "launch the hawk (Release: it climbs, scouts the area and dives); the ranger then points at the "
                   "strike spot (VFX_HawkStrike marks when the dive is commanded).",
                   vfx="silver-grey spirit hawk lifts off in a burst of ash feathers; scouting ring on the minimap",
                   sfx="hawk cry, wingbeats", cam="tilt up briefly with the hawk", skill="Hawk Dive"))
    a.key(0.0, READY, "out")
    perch = P(READY, chest=(2, -6, 0), R=arm("F+.4R", "U", 100))
    a.key(0.2, perch, "in")
    fling = P(READY, chest=(10, -6, 0), look=(0, 35), R=arm("U+.2F+.2R", "B", 15))
    a.key(0.3, fling, "out", lag=0.02).release(0.3).vfx_(0.3, "HawkLaunch")
    point = P(READY, chest=(-4, -18, 0), look=(0, -5), R=arm("F+.3D", "U", 5))
    a.key(0.75, point, "out").vfx_(0.75, "HawkStrike")
    a.key(1.2, READY, "io")


def one_shot():
    a = C.add(Anim("Ranger", "Ranger_One_Shot", 1.7, "bow", "ultimate", feet="side",
                   desc="One Shot (Deadeye capstone), the Ranger's signature deadeye shot: a slow full draw, then "
                   "complete stillness with the breath held while the 2 s stillness check completes; a fully drawn "
                   "headshot deals triple damage. Plays when the player holds a full draw while standing still.",
                   vfx="the world desaturates around a thin amber line from the arrowhead to the target's head",
                   sfx="heartbeat slows, all ambient drops out, a single thrum", cam="FOV -10 creep during the hold",
                   skill="One Shot"))
    a.key(0.0, READY, "out")
    a.key(0.3, drawn(0.0, 0.4), "io")
    a.key(0.62, drawn(0.0, 1.0, drop=-0.4), "out").key(0.9, drawn(0.0, 1.0, drop=-0.42), "const")
    loose = P(drawn(0.0, 1.0, drop=-0.42), R=reach((0.9, 0.7, 0.3), hint="R+B", frame="world"))
    a.key(0.94, loose, "out").release(0.9).vfx_(0.62, "DeadeyeLine").sfx_(0.9, "Thrum")
    a.hold(1.25, "io")
    a.key(1.7, READY, "io")


def arrow_rain():
    a = C.add(Anim("Ranger", "Ranger_Arrow_Rain", 1.2, "bow", "heavy", feet="side",
                   desc="Arrow Rain (Stormarrow evolution skill): the bow is raised 50 degrees and drawn hard; one "
                   "arrow is loosed into the sky and splits into hundreds that fall over the target area.",
                   vfx="the arrow bursts into a fan of amber streaks high up; the area is peppered with ash hits",
                   sfx="thrum, a rising hiss of hundreds of arrows, rain of thuds", cam="tilt up with the shot",
                   skill="Arrow Rain"))
    a.key(0.0, READY, "out")
    a.key(0.2, drawn(25.0, 0.3), "io")
    a.key(0.4, drawn(50.0, 1.0), "out")
    loose = P(drawn(50.0, 1.0), R=reach((0.8, 0.6, 0.4), hint="R+B", frame="world"))
    a.key(0.46, loose, "out").release(0.42).vfx_(0.42, "ArrowSplit")
    a.hold(0.75, "io")
    a.key(1.2, READY, "io")


def stampede():
    a = C.add(Anim("Ranger", "Ranger_Stampede", 1.4, "bow", "heavy", feet="side",
                   desc="Stampede (Beastlord evolution skill): the ranger drops to one knee and slaps the right palm "
                   "on the ground (the herd is called), then rises sweeping the arm forward as the spirit beasts "
                   "charge through enemies on Release.", vfx="silver-grey ash beasts burst out of the ground behind "
                   "the ranger and stampede forward", sfx="palm slap, rumbling hooves, howls", cam="slight shake while "
                   "the herd passes", skill="Stampede"))
    a.key(0.0, READY, "out")
    kneel = P(root=(-1.35, -18, -10, 0), chest=(-16, -6, 0), look=(0, -20), feet="kneel", L=BOW_KNEEL,
              R=reach((0.6, -2.9, -1.2), hint="R+B+U", frame="world"))
    a.key(0.3, kneel, "out").vfx_(0.3, "PalmCall").sfx_(0.3, "Slap")
    sweep = P(root=(-0.4, -4, -20, 0), chest=(0, -15, 0), feet="kneel", L=BOW_KNEEL, R=arm("F+.2U+.2R", "U", 10))
    a.key(0.55, sweep, "out").release(0.5).vfx_(0.5, "SpiritHerd")
    a.hold(0.9, "io")
    a.key(1.4, READY, "io")


def meteor_shot():
    a = C.add(Anim("Ranger", "Ranger_Meteor_Shot", 2.0, "bow", "ultimate", style="God Tier", feet="side",
                   desc="Meteor Shot (Starborn Art): the bow is raised to straight up and drawn slowly as starlight "
                   "gathers on the arrowhead, held, then loosed into the sky; a few seconds later it returns as a "
                   "meteor on the marked spot (gameplay timer).", vfx="white-gold star gathers on the arrowhead; the "
                   "arrow becomes a rising star; later a meteor with an ash crater", sfx="choir swell, a bright "
                   "thrum, distant rising whistle", cam="tilt up with the shot", skill="Meteor Shot"))
    a.key(0.0, READY, "out")
    a.key(0.35, drawn(45.0, 0.3), "io")
    a.key(0.75, drawn(72.0, 1.0), "out").key(0.95, drawn(72.0, 1.0, drop=-0.38), "const")
    loose = P(drawn(72.0, 1.0, drop=-0.38), R=reach((0.7, 0.4, 0.35), hint="R+B", frame="world"))
    a.key(0.99, loose, "out").release(0.95).vfx_(0.4, "StarGather").vfx_(0.95, "RisingStar")
    a.hold(1.5, "io")
    a.key(2.0, READY, "io")


def build():
    for f in (idle, piercing_arrow, snare, sic_em, hunters_mark, bola, hawk_dive, one_shot, arrow_rain, stampede,
              meteor_shot):
        f()
    C.skip("Killing Field (Trapper capstone)", "passive trap chain-detonation")
    C.skip("Alpha Bond (Beastbond capstone)", "passive; the beast takes the hit (beast animation, Creatures team)")
    C.skip("Finisher", "the Ranger has no execution in the GDD; One Shot is its signature shot")
    return C


if __name__ == "__main__":
    write_class(build())
