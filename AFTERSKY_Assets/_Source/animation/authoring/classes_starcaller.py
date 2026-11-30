"""Starcaller class skills (GDD 7, Starcaller). Weapons: staff, star lantern, tome."""
from classes_common import *

C = ClassDef(
    "Starcaller", "staff (most casts), lantern (Star Map, Dual Channel), tome (Levitate)",
    style_text="Upright, open and a little weightless (Fable feel). The starcaller holds the staff vertical at the "
    "right side like a lamp post and keeps the free palm turned up as if carrying a star. Casts are big, "
    "storybook arcs of the arms with the chest lifting toward the sky; the feet stay quiet and the body rises "
    "onto the toes at the peak of a cast. Recoveries drift rather than settle.",
    rhythm="Gather - lift - bloom. Gathers are visible (arms drawing light in), releases are an opening of the "
    "whole body, and every cast ends in a floating held frame.",
    silhouettes="Staff vertical with a palm-up star hand; arms flung wide (Nova Burst, Second Sky); staff raised to "
    "the sky (Meteor Swarm); hands cupped around a point (Black Star); lantern held high (Star Map).",
    palette="Starlight: pale silver-blue gathers bursting to white-gold, with drifting ash motes. No blood.")

STAFF_UP = reach((1.25, -0.35, -0.65), hint="R+D", t="U+.08F")
STAR_HAND = arm("F+.6D+.2L", "U", 85, "F+.2U", "U")
STAND = P(root=(-0.15, 2, 0, 0), chest=(3, 4, 0), R=STAFF_UP, L=STAR_HAND, feet="square")


def idle():
    idle_loop(C, "Starcaller_Stance_Idle", "staff", P(chest=(3, 5, 0), R=STAFF_UP, L=STAR_HAND),
              dict(chest=(5, 4, 0), look=(0, 6), L=arm("F+.5D+.2L", "U", 92, "F+.2U", "U")), length=3.2,
              desc="Class style idle (upper body): staff held vertical at the right side like a lamp post, the left "
              "palm turned up at chest height carrying a small floating star. Slow, lifting breaths; the gaze "
              "drifts upward.", vfx="a tiny star orbits the open palm", sfx="faint chime on the inhale")


def starbolt():
    a = C.add(Anim("Starcaller", "Starcaller_Starbolt", 1.0, "staff", "medium", mask="upper", style="Fable",
                   desc="Starbolt (Nova skill): the free hand gathers at the chest, then flicks forward three times; "
                   "each flick releases a homing star missile (three Releases). Upper body so it can be cast on the "
                   "move.", vfx="three white-gold star missiles with silver-blue trails curving to the target",
                   sfx="three bright pings", cam="none", skill="Starbolt"))
    base = P(chest=(3, 5, 0), R=STAFF_UP, L=STAR_HAND)
    a.key(0.0, base, "out")
    a.key(0.2, P(chest=(0, 18, 0), R=STAFF_UP, L=reach((-0.2, 0.4, -0.6), hint="L+D", t="U")), "in")
    flick = lambda y: P(chest=(-2, -8 + y, 0), R=STAFF_UP, L=arm(f"F+.1U+.{3 + y // 6}R", "U", 10, "U"))
    back = P(chest=(0, 8, 0), R=STAFF_UP, L=reach((-0.3, 0.4, -0.7), hint="L+D", t="U"))
    for i, t in enumerate((0.24, 0.36, 0.48)):
        a.key(t, flick(i * 6), "out").release(t - 0.01)
        if i < 2:
            a.key(t + 0.06, back, "in")
    a.vfx_(0.23, "StarMissiles")
    a.key(1.0, base, "io")


def gravity_well():
    a = C.add(Anim("Starcaller", "Starcaller_Gravity_Well", 1.1, "staff", "medium", style="Fable", feet="square",
                   desc="Gravity Well (Gravity skill): the staff is lifted with both hands and its butt is driven into "
                   "the floor; a zone that drags enemies to its centre opens at the target point on Release.",
                   vfx="a slowly turning disc of dark silver-blue starlight with ash spiralling into its centre",
                   sfx="deep thrum, a low sucking wind loop", cam="none", skill="Gravity Well"))
    a.key(0.0, STAND, "out")
    lift = P(root=(0.0, 4, 0, 0), chest=(6, 0, 0), look=(0, 10), feet="square", R=reach((0.6, 0.6, -0.9), hint="R+D",
             t="U+.05F"), L=grip2(-1.2, hint="L+D"))
    a.key(0.24, lift, "in")
    drive = P(root=(-0.6, -8, 0, 0), chest=(-6, 0, 0), feet="square", R=reach((0.5, 0.25, -1.0), hint="R+D",
              t=ground("staff", "F", -3.05, back=True)), L=grip2(-0.6, hint="L+D"))
    a.key(0.32, drive, "out", lag=0.02).release(0.32).vfx_(0.32, "GravityDisc")
    a.hold(0.6, "io")
    a.key(1.1, STAND, "io")


def star_map():
    a = C.add(Anim("Starcaller", "Starcaller_Star_Map", 1.4, "lantern", "light", mask="upper", style="Fable",
                   desc="Star Map (Constellar skill): the star lantern is lifted high and the head turns slowly "
                   "across the field: for 5 s every enemy's channeled constellation and cooldowns are visible.",
                   vfx="the lantern projects a faint silver-blue star chart across the screen; enemies get "
                   "constellation glyphs", sfx="music-box chime", cam="slight fisheye pulse", skill="Star Map"))
    base = P(chest=(3, 0, 0), R=arm("D+.1R+.1F", "F", 20), L=arm("D+.2F+.1L", "U", 60))
    a.key(0.0, base, "out")
    high = P(chest=(8, 0, 0), look=(25, 15), R=arm("D+.1R+.1F", "F", 20), L=arm("U+.4F+.3L", "B", 25))
    a.key(0.18, high, "out").release(0.18).vfx_(0.18, "StarChart")
    a.key(0.7, P(high, look=(-25, 15)), "io").key(1.0, P(high, look=(0, 10)), "io")
    a.key(1.4, base, "io")


def nova_burst():
    a = C.add(Anim("Starcaller", "Starcaller_Nova_Burst", 1.25, "staff", "heavy", style="Fable", feet="square",
                   desc="Nova Burst (Nova skill): the starcaller curls in around the staff while every Nova stack is "
                   "drawn into the chest (the tell), then explodes open (arms wide, chest up, rising onto the toes) "
                   "in a burst around them that spends the stacks.",
                   vfx="star motes rush in, then a white-gold nova ring with silver-blue edges and ash blown outward",
                   sfx="inhale-whoosh, crystalline boom", cam="FOV +5 punch", skill="Nova Burst"))
    a.key(0.0, STAND, "out")
    curl = P(root=(-0.7, -12, 0, 0), chest=(-14, 0, 0), look=(0, -15), feet="square",
             R=reach((0.6, -0.1, -0.8), hint="R+D", t="U+.2F"), L=reach((-0.2, 0.2, -0.7), hint="L+D"))
    a.key(0.38, curl, "in")
    burst = P(root=(0.15, 8, 0, 0), chest=(14, 0, 0), look=(0, 20), feet=((0.55, -0.1, -5, 0.2), (-0.55, 0.1, 5, 0.2)),
              R=arm("R+.5U", "U", 20, "U+.3R"), L=arm("L+.5U", "U", 20))
    a.key(0.48, burst, "out", lag=0.02).release(0.42).hit(0.42, 0.52).vfx_(0.42, "NovaRing").vfx_(0.05, "MotesIn")
    a.key(0.85, P(burst, root=(0.1, 6, 0, 0)), "io")
    a.key(1.25, STAND, "io")


def levitate():
    a = C.add(Anim("Starcaller", "Starcaller_Levitate", 1.2, "tome", "medium", mask="upper", style="Fable",
                   desc="Levitate (Gravity skill): the tome is held open in the left hand, the right palm sweeps "
                   "under the target and rises slowly, lifting enemies helplessly into the air for 3 s (players can "
                   "struggle free).", vfx="silver-blue rings under the targets, ash falling off them as they rise",
                   sfx="rising hum, pages fluttering", cam="none", skill="Levitate"))
    book = reach((-0.5, 0.1, -0.9), hint="L+D", t="U+.3B")
    base = P(chest=(2, 0, 0), R=arm("D+.1R+.1F", "F", 25), L=book)
    a.key(0.0, base, "out")
    low = P(chest=(-6, -8, 0), R=arm("F+.6D+.1R", "U", 15, "D"), L=book)
    a.key(0.26, low, "in")
    lift = P(chest=(8, -8, 0), look=(0, 15), R=arm("F+.6U+.1R", "U", 15, "U"), L=book)
    a.key(0.42, lift, "out").release(0.32).vfx_(0.32, "LiftRings")
    a.hold(0.8, "io")
    a.key(1.2, base, "io")


def dual_channel():
    a = C.add(Anim("Starcaller", "Starcaller_Dual_Channel", 1.3, "lantern", "medium", mask="upper", style="Fable",
                   desc="Dual Channel (Constellar skill): the arms open out to both sides (the lantern in one hand, "
                   "a star in the other), each side lighting with a different constellation, then cross in front of "
                   "the chest: for 8 s two bonded constellations are channelled at once.",
                   vfx="two constellation outlines in different grade colours rise behind each shoulder and lock",
                   sfx="two chords resolving into one", cam="none", skill="Dual Channel"))
    base = P(chest=(3, 0, 0), R=arm("D+.1R+.1F", "F", 20), L=arm("D+.2F+.1L", "U", 60))
    a.key(0.0, base, "out")
    wide = P(chest=(10, 0, 0), look=(0, 12), R=arm("R+.3U", "U", 30, "U"), L=arm("L+.3U", "U", 30))
    a.key(0.24, wide, "in")
    cross = P(chest=(0, 0, 0), R=reach((-0.3, 0.6, -0.8), hint="R+D", t="U"), L=reach((0.3, 0.7, -0.8), hint="L+D"))
    a.key(0.34, cross, "out").release(0.32).vfx_(0.32, "TwinConstellations")
    a.hold(0.8, "io")
    a.key(1.3, base, "io")


def collapse():
    a = C.add(Anim("Starcaller", "Starcaller_Collapse", 1.6, "staff", "heavy", style="Fable", feet="square",
                   desc="Collapse (Nova capstone, Nova Burst at max stacks): the arms reach out wide and then haul "
                   "inward (Release: the implosion pulls everyone in), the starcaller folds around the staff and "
                   "holds, then bursts open in the explosion.",
                   vfx="space bends inward toward the starcaller (silver-blue lensing), then a white-gold nova",
                   sfx="reverse-boom suck, silence, explosion", cam="FOV -6 on the pull, +8 on the burst",
                   skill="Collapse"))
    a.key(0.0, STAND, "out")
    reach_out = P(root=(-0.2, 4, 0, 0), chest=(8, 0, 0), feet="square", R=arm("R+.2F", "U", 10, "U"),
                  L=arm("L+.2F", "U", 10))
    a.key(0.3, reach_out, "in")
    haul = P(root=(-0.75, -14, 0, 0), chest=(-16, 0, 0), look=(0, -15), feet="square",
             R=reach((0.5, 0.0, -0.8), hint="R+D", t="U+.2F"), L=reach((-0.3, 0.2, -0.7), hint="L+D"))
    a.key(0.44, haul, "out").release(0.42).vfx_(0.42, "Implosion")
    a.hold(0.75, "in")
    burst = P(root=(0.15, 8, 0, 0), chest=(14, 0, 0), look=(0, 20), feet=((0.55, -0.1, -5, 0.2), (-0.55, 0.1, 5, 0.2)),
              R=arm("R+.5U", "U", 20, "U+.3R"), L=arm("L+.5U", "U", 20))
    a.key(0.85, burst, "out", lag=0.02).hit(0.8, 0.9).vfx_(0.8, "CollapseNova")
    a.key(1.6, STAND, "io")


def meteor_swarm():
    a = C.add(Anim("Starcaller", "Starcaller_Meteor_Swarm", 1.6, "staff", "heavy", style="Fable", feet="square",
                   desc="Meteor Swarm (Astromancer evolution skill): the staff is raised two-handed to the sky and "
                   "held while the sky opens (the tell), then swept down to point at the target area; the swarm "
                   "falls on Release.", vfx="the sky above the area cracks with silver-blue light; a swarm of "
                   "white-gold meteors with ash tails; craters smoke", sfx="choir rising, sweep whoosh, rolling "
                   "impacts", cam="tilt up during the raise, shake on impacts", skill="Meteor Swarm"))
    a.key(0.0, STAND, "out")
    up = P(root=(0.0, 6, 0, 0), chest=(12, 0, 0), look=(0, 30), feet="square", R=reach((0.6, 1.9, -0.4), hint="R+F",
           t="U+.1F"), L=grip2(-1.0, hint="L+F"))
    a.key(0.4, up, "io").hold(0.5, "in")
    point = P(root=(-0.4, -8, 0, 0), chest=(-6, 0, 0), look=(0, -5), feet="lfwd",
              R=reach((0.6, 0.4, -1.1), hint="R+D", t="F+.35D"), L=arm("D+.3L+.1B", "F", 20))
    a.key(0.6, point, "out", lag=0.02).release(0.52).vfx_(0.52, "MeteorSwarm")
    a.hold(1.05, "io")
    a.key(1.6, P(STAND, feet="lfwd"), "io")


def black_star():
    a = C.add(Anim("Starcaller", "Starcaller_Black_Star", 1.45, "staff", "heavy", style="Fable", feet="square",
                   desc="Black Star (Voidcaller evolution skill): the free hand cups around the staff head and "
                   "slowly crushes a point of light into darkness (the tell), then the staff is thrust forward and "
                   "a tiny black hole is fired on Release.", vfx="light bends into a pin-point; a black sphere with "
                   "a thin white edge drifts out, dragging ash and debris", sfx="crackling compression, a deep "
                   "subsonic thud", cam="slight lens warp", skill="Black Star"))
    a.key(0.0, STAND, "out")
    hold = P(root=(-0.6, -4, 5, 0), chest=(-4, 20, 0), look=(0, 5), feet="lfwd",
             R=reach((0.6, 0.0, -1.0), hint="R+D", t="F+.9U"), L=reach((0.15, 0.95, -1.4), hint="L+D"))
    a.key(0.3, hold, "io").key(0.45, P(hold, L=reach((0.15, 0.9, -1.35), hint="L+D")), "in")
    thrust = P(root=(-0.8, -12, -15, 0), chest=(-8, -10, 0), feet="llunge", R=reach((0.6, 0.3, -1.4), hint="R+D",
               t="F+.3U"), L=arm("D+.3L+.2B", "F", 20))
    a.key(0.56, thrust, "out", lag=0.02).release(0.5).vfx_(0.5, "BlackStar")
    a.hold(0.95, "io")
    a.key(1.45, P(STAND, root=(-0.45, 0, 0, 0), feet="llunge"), "io")


def second_sky():
    a = C.add(Anim("Starcaller", "Starcaller_Second_Sky", 2.4, "staff", "ultimate", style="God Tier", feet="square",
                   desc="Second Sky (Starborn Art): the starcaller rises onto the toes, staff lifted and head thrown "
                   "back, arms opening slowly as every bonded constellation lights behind them (long, immense hold), "
                   "then a sudden release: for 10 s all bonded constellations are channelled at once.",
                   vfx="a second night sky unrolls over the area; every bonded constellation draws itself in its "
                   "grade colour; white-gold flash on Release", sfx="choir and orchestral swell, a held breath, a "
                   "bright chord", cam="slow crane up and back; 3-frame white flash", skill="Second Sky"))
    a.key(0.0, STAND, "out")
    rise = P(root=(0.15, 8, 0, 0), chest=(10, 0, 0), look=(0, 25), feet=((0.5, -0.05, -5, 0.2), (-0.5, 0.05, 5, 0.2)),
             R=reach((0.9, 1.6, -0.5), hint="R+D", t="U+.1F"), L=arm("L+.2U+.1F", "U", 20))
    a.key(0.5, rise, "io").key(0.9, P(rise, chest=(14, 0, 0), look=(0, 35)), "const")
    open_ = P(rise, chest=(16, 0, 0), look=(0, 40), R=reach((1.0, 1.9, -0.2), hint="R+D", t="U"),
              L=arm("L+.7U", "U", 10))
    a.key(1.0, P(rise, chest=(14, 0, 0), look=(0, 35)), "in")
    a.key(1.08, open_, "out").release(1.0).vfx_(0.3, "ConstellationsDraw").vfx_(1.0, "SecondSky")
    a.hold(1.8, "io")
    a.key(2.4, STAND, "io")


def build():
    for f in (idle, starbolt, gravity_well, star_map, nova_burst, levitate, dual_channel, collapse, meteor_swarm,
              black_star, second_sky):
        f()
    C.skip("Orbit (Gravity capstone)", "passive orbiting debris (VFX only)")
    C.skip("Constellation Lines (Constellar capstone)", "passive damage link")
    C.skip("Finisher", "the Starcaller has no execution in the GDD")
    return C


if __name__ == "__main__":
    write_class(build())
