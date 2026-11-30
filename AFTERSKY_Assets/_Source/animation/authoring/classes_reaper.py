"""Reaper class skills (GDD 7, Reaper, hidden class). Weapon: scythe.
Scythe prop: the shaft runs along the hand's -Z; the blade hangs from the shaft tip along the hand's -Y, so the blade
points along -u. Poses set u = minus the direction the blade should face."""
from classes_common import *

C = ClassDef(
    "Reaper", "scythe for every skill (the soul lantern is a spectral VFX in the left hand, not a prop)",
    style_text="Patient and slightly wrong. The reaper stands tall but hunched at the neck, head lowered, with the "
    "scythe upright at the right side and the blade hanging forward over its own head. It never hurries: windups "
    "are slow and smooth, sweeps are long horizontal arcs driven by a full turn of the body, and the uncanny moves "
    "(Soul Swap, Eclipse Scythe) use stutter holds (Constant easing) where the reaper simply stops moving.",
    rhythm="Glide - stop - sweep. Long smooth windups, wide continuous arcs, then dead stillness.",
    silhouettes="Upright scythe with the blade curling over the head; the full-turn horizontal reap; kneeling with "
    "a palm on the ground (Grave Hands); arm outstretched dragging a tether (Soul Snare); the blade hooked behind "
    "a target's neck (Execution).",
    palette="Cold grey ash, pale soul-wisps and spirit fire in desaturated cyan-white; no blood, souls are ash "
    "and light.")

UPRIGHT = reach((1.2, -0.35, -0.6), hint="R+D", t="U+.08F", u="B")       # blade forward over the head
HANG = arm("D+.2F+.1L", "F", 30)
STAND = P(root=(-0.2, -2, 0, 0), chest=(-6, 0, 0), look=(0, -12), R=UPRIGHT, L=HANG, feet="square")


def sweep_pose(**kw):
    """Scythe held out level to the right in both hands, blade pointing forward (heading-relative)."""
    base = dict(root=(-0.55, -6, 0, 0), chest=(-4, 0, 0), feet="square",
                R=reach((1.3, -0.1, -0.9), hint="R+D", t="R+.25F", u="B"), L=grip2(-1.0, hint="L+D"))
    base.update(kw)
    return P(None, **base)


def idle():
    idle_loop(C, "Reaper_Stance_Idle", "scythe", P(chest=(-6, 0, 0), look=(0, -14), R=UPRIGHT, L=HANG),
              dict(chest=(-5, 2, 0), look=(4, -12)), length=3.6,
              desc="Class style idle (upper body): tall but hunched at the neck, head lowered, scythe upright at "
              "the right side with the blade curling forward over the head; the left hand hangs with the fingers "
              "slightly curled. Very slow breathing; the head turns a few degrees as if listening.",
              vfx="grey ash drifts down from the blade", sfx="none; a distant bell every few loops")


def reap():
    a = C.add(Anim("Reaper", "Reaper_Reap", 1.5, "scythe", "heavy", feet="square",
                   desc="Reap (Harvest skill): the scythe is drawn back past the right hip with the body wound "
                   "clockwise (the tell), then a full 360-degree counter-clockwise turn sweeps the blade around at "
                   "waist height, the blade facing inward so it drags enemies toward the reaper.",
                   vfx="a full ring of pale spirit-fire and ash left by the blade; enemies pulled along it",
                   sfx="long rising scrape, a deep whoom", cam="none", skill="Reap"))
    a.key(0.0, STAND, "out")
    wind = sweep_pose(root=(-0.6, -6, -70, 0), chest=(-4, -20, 0), heading=True)
    a.key(0.38, wind, "in")
    spin(a, 0.42, 0.9, sweep_pose(), start_yaw=-70, turns=1.0, step=90, ease="lin", lag=0.0)
    a.hit(0.42, 0.9).vfx_(0.42, "SpiritRing")
    a.key(1.5, STAND, "io")


def grave_hands():
    a = C.add(Anim("Reaper", "Reaper_Grave_Hands", 1.2, "scythe", "medium", feet="square",
                   desc="Grave Hands (Grave skill): the reaper sinks to one knee and presses the left palm flat to "
                   "the floor; grey hands burst from the ground at the target and root enemies.",
                   vfx="ash-grey hands claw up out of cracked ground with cold light between the fingers",
                   sfx="palm thud, stone cracking, whispering", cam="none", skill="Grave Hands"))
    a.key(0.0, STAND, "out")
    kneel = P(root=(-1.35, -16, 0, 0), chest=(-14, 0, 0), look=(0, -20), feet="kneel",
              R=reach((1.2, 0.1, -0.5), hint="R+D", t="U+.1F", u="B"),
              L=reach((-0.8, -2.9, -1.4), hint="L+B+U", frame="world"))
    a.key(0.3, kneel, "out").release(0.3).vfx_(0.3, "GraveHands")
    a.hold(0.75, "io")
    a.key(1.2, STAND, "io")


def soul_snare():
    a = C.add(Anim("Reaper", "Reaper_Soul_Snare", 1.3, "scythe", "medium", mask="upper",
                   desc="Soul Snare (Soul Lantern skill): the left hand thrusts out and a tether of soul-light lashes "
                   "to the target (Release), then the hand clenches and pulls back to the chest, draining for as "
                   "long as the tether holds. Upper body so the reaper can walk while draining.",
                   vfx="a pale cyan-white tether, wisps flowing back along it into the reaper's hand",
                   sfx="whip crack, a low draining hum", cam="none", skill="Soul Snare"))
    base = P(chest=(-6, 0, 0), look=(0, -12), R=UPRIGHT, L=HANG)
    a.key(0.0, base, "out")
    a.key(0.2, P(chest=(-4, 15, 0), R=UPRIGHT, L=reach((-0.6, 0.6, -0.4), hint="L+D")), "in")
    a.key(0.3, P(chest=(-8, -15, 0), look=(0, 0), R=UPRIGHT, L=arm("F+.1U+.05R", "U", 5)), "out").release(0.28)
    a.vfx_(0.28, "SoulTether")
    pull = P(chest=(2, 10, 0), look=(0, 0), R=UPRIGHT, L=reach((-0.6, 0.4, -0.8), hint="L+D"))
    a.key(0.6, pull, "io").hold(1.0, "io")
    a.key(1.3, base, "io")


def soul_burst():
    a = C.add(Anim("Reaper", "Reaper_Soul_Burst", 1.4, "scythe", "heavy", feet="square",
                   desc="Soul Burst (Harvest skill): the scythe rises overhead and every stored Soul spirals up into "
                   "the blade (the tell), then the shaft butt is slammed into the floor and all Souls explode as "
                   "spirit fire around the reaper.", vfx="soul wisps orbiting and climbing the shaft, then a ring of "
                   "cold white spirit fire and ash", sfx="rising whispers, a bell-like boom", cam="shake on Release",
                   skill="Soul Burst"))
    a.key(0.0, STAND, "out")
    up = P(root=(-0.05, 4, 0, 0), chest=(6, 0, 0), look=(0, 25), feet="square",
           R=reach((0.6, 1.5, -0.6), hint="R+D", t="U+.1F", u="B"), L=grip2(-1.0, hint="L+D"))
    a.key(0.42, up, "in")
    slam = P(root=(-0.75, -10, 0, 0), chest=(-8, 0, 0), look=(0, -10), feet="square",
             R=reach((0.6, 0.3, -1.0), hint="R+D", t=ground("scythe", "F", -3.05, back=True), u="B"),
             L=grip2(-0.7, hint="L+D"))
    a.key(0.5, slam, "out", lag=0.02).release(0.48).hit(0.48, 0.58).vfx_(0.05, "SoulsSpiral").vfx_(0.48, "SpiritFire")
    a.hold(0.85, "io")
    a.key(1.4, STAND, "io")


def tombstone():
    a = C.add(Anim("Reaper", "Reaper_Tombstone", 1.15, "scythe", "medium", feet="square",
                   desc="Tombstone (Grave skill): the left fist rises and is brought down like a gavel; a tombstone "
                   "erupts from the floor in front, knocking enemies back, and stays as a wall.",
                   vfx="a cracked grey headstone (blank face) bursts up in a spray of earth and ash",
                   sfx="fist thump, grinding stone, a single bell", cam="small shake", skill="Tombstone"))
    a.key(0.0, STAND, "out")
    raise_ = P(root=(-0.2, 2, 10, 0), chest=(2, 6, 0), feet="square", R=UPRIGHT, L=arm("U+.3F+.2L", "B", 70))
    a.key(0.24, raise_, "in")
    down = P(root=(-0.7, -14, -5, 0), chest=(-12, -4, 0), look=(0, -15), feet="square", R=UPRIGHT,
             L=arm("F+.7D", "U", 15))
    a.key(0.34, down, "out", lag=0.02).release(0.32).hit(0.32, 0.42).vfx_(0.32, "Tombstone")
    a.hold(0.6, "io")
    a.key(1.15, STAND, "io")


def soul_swap():
    a = C.add(Anim("Reaper", "Reaper_Soul_Swap", 1.6, "scythe", "heavy", feet="square",
                   desc="Soul Swap (Soul Lantern skill, long cooldown): the scythe is levelled at the target and the "
                   "reaper freezes in stutter holds (Constant easing: wrong, dead-still frames), then drags the "
                   "scythe back to the chest; health percentages swap on Release (at most 30% moves in PvP).",
                   vfx="two soul-flames (one from each) cross along the scythe; the screen hitches on each stutter",
                   sfx="clock tick on each held frame, a reversed heartbeat", cam="1-frame hitches on the holds",
                   skill="Soul Swap"))
    a.key(0.0, STAND, "out")
    level = P(root=(-0.35, -6, -15, 0), chest=(-4, -10, 0), look=(0, 0), feet="lfwd",
              R=reach((0.8, 0.2, -1.1), hint="R+D", t="F+.15U", u="U"), L=grip2(-1.1, hint="L+D"))
    a.key(0.2, level, "const").key(0.3, P(level, chest=(-2, -6, 0)), "const").key(0.4, P(level, chest=(-6, -12, 0)), "in")
    drag = P(level, root=(-0.45, 2, 10, 0), chest=(4, 8, 0), R=reach((0.9, 0.3, -0.5), hint="R+D", t="U+.3F", u="B"),
             L=grip2(-1.0, hint="L+D"))
    a.key(0.5, drag, "out").release(0.5).vfx_(0.2, "SoulCross").vfx_(0.5, "SwapFlash")
    a.hold(1.05, "io")
    a.key(1.6, P(STAND, feet="lfwd"), "io")


def ferryman():
    a = C.add(Anim("Reaper", "Reaper_Ferryman", 1.8, "scythe", "heavy", feet="square",
                   desc="Ferryman (Soul Lantern capstone): the reaper kneels by the fallen ally, the left hand reaches "
                   "down and closes as if taking a hand, then rises and lifts; the ally is brought back at 30% health "
                   "on Release.", vfx="a pale boat-lantern light at the ally; their ash drifts back into a body",
                   sfx="oar creak, deep exhale", cam="none", skill="Ferryman"))
    a.key(0.0, STAND, "out")
    kneel = P(root=(-1.35, -14, 0, 0), chest=(-16, 0, 0), look=(0, -25), feet="kneel",
              R=reach((1.2, 0.1, -0.5), hint="R+D", t="U+.1F", u="B"), L=reach((-0.6, -2.4, -1.6), hint="L+B+U",
              frame="world"))
    a.key(0.4, kneel, "io")
    a.key(0.46, P(kneel, L=reach((-0.6, -2.3, -1.5), hint="L+B+U", frame="world")), "in").release(0.46)
    lift = P(root=(-0.3, 2, 0, 0), chest=(4, 0, 0), look=(0, 0), feet="kneel", R=UPRIGHT,
             L=arm("F+.4U", "U", 30))
    a.key(1.0, lift, "io").vfx_(0.46, "FerryLight")
    a.key(1.8, P(STAND, feet="kneel"), "io")


def final_hour():
    a = C.add(Anim("Reaper", "Reaper_Final_Hour", 1.3, "scythe", "medium", feet="square",
                   desc="Final Hour (Deathbringer evolution skill): the scythe is raised straight up like a clock hand "
                   "at twelve, then swept down through a slow arc to six; for 6 s every sweep kills monsters below "
                   "20% health.", vfx="a ghostly clock face of ash behind the reaper; its hand follows the blade",
                   sfx="a single deep clock chime", cam="none", skill="Final Hour"))
    a.key(0.0, STAND, "out")
    twelve = P(root=(-0.1, 4, 0, 0), chest=(6, 0, 0), look=(0, 15), feet="square",
               R=reach((0.4, 1.6, -0.7), hint="R+D", t="U", u="B"), L=grip2(-1.0, hint="L+D"))
    a.key(0.28, twelve, "out").release(0.28).vfx_(0.28, "ClockFace")
    six = P(root=(-0.45, -6, 0, 0), chest=(-6, 0, 0), look=(0, -15), feet="square",
            R=reach((0.5, 0.3, -1.1), hint="R+D", t=ground("scythe", "F", -0.3), u="U"), L=grip2(-1.0, hint="L+D"))
    a.key(0.8, six, "io")
    a.key(1.3, STAND, "io")


def lantern_of_the_lost():
    a = C.add(Anim("Reaper", "Reaper_Lantern_Of_The_Lost", 1.3, "scythe", "medium", mask="upper",
                   desc="Lantern of the Lost (Soulwarden evolution skill): the left hand lifts high as a spectral soul "
                   "lantern forms in it; allies nearby cannot drop below 1 health for 3 s.",
                   vfx="a spectral lantern (VFX, not a prop) of cold white light in the left hand; soft rings of "
                   "light on allies", sfx="lantern creak, a choir breath", cam="none", skill="Lantern of the Lost"))
    base = P(chest=(-6, 0, 0), look=(0, -12), R=UPRIGHT, L=HANG)
    a.key(0.0, base, "out")
    a.key(0.2, P(chest=(-2, 0, 0), R=UPRIGHT, L=arm("F+.3D+.1L", "U", 80)), "in")
    high = P(chest=(6, 0, 0), look=(0, 15), R=UPRIGHT, L=arm("U+.25F+.2L", "B", 25, "U"))
    a.key(0.32, high, "out").release(0.3).vfx_(0.3, "SoulLantern")
    a.hold(0.9, "io")
    a.key(1.3, base, "io")


def eclipse_scythe():
    a = C.add(Anim("Reaper", "Reaper_Eclipse_Scythe", 2.4, "scythe", "ultimate", style="God Tier", feet="square",
                   desc="Eclipse Scythe (Starborn Art): the scythe is raised high behind the shoulder and the reaper "
                   "goes completely still while a giant spectral scythe assembles above (long, immense hold), then "
                   "one full-body turn sweeps the giant blade across the whole area.",
                   vfx="an enormous scythe of black light with a thin white edge sweeps the area; ash wake",
                   sfx="silence, a deep bell, a world-sized whoosh", cam="pull wide during the hold, 4-frame hit-stop",
                   skill="Eclipse Scythe"))
    a.key(0.0, STAND, "out")
    high = P(root=(-0.25, 4, -60, 0), chest=(6, -20, 0), look=(0, 15), feet="square", heading=True,
             R=reach((1.1, 1.3, 0.2), hint="R+D", t="R+.6U+.3B", u="B"), L=grip2(-1.0, hint="L+D"))
    a.key(0.45, high, "io").key(0.85, P(high, chest=(7, -21, 0)), "const")
    spin(a, 0.9, 1.4, sweep_pose(), start_yaw=-60, turns=1.0, step=90, ease="lin")
    a.release(0.9).hit(0.9, 1.4).vfx_(0.45, "GiantScythe").vfx_(0.9, "EclipseSweep")
    a.hold(1.8, "io")
    a.key(2.4, STAND, "io")


def execution():
    a = C.add(Anim("Reaper", "Reaper_Execution_Harvest", 1.9, "scythe", "heavy", feet="square",
                   desc="Reaper signature finisher (and the visual of Grim Harvest kills): the scythe is lifted and "
                   "the blade hooked behind the target's neck, a held beat, then the reaper turns away and pulls the "
                   "blade through; the target's soul is drawn out as light and the body falls as ash. No blood.",
                   vfx="a soul-wisp pulled along the blade into the reaper; the target crumbles into ash",
                   sfx="blade hiss, a soft gasp of wind, ash pour", cam="side angle, 3-frame hit-stop on the pull",
                   skill="Finisher / Grim Harvest"))
    a.key(0.0, STAND, "out")
    hook = P(root=(-0.3, -2, 20, 0), chest=(-2, 14, 0), look=(0, 0), feet="lfwd",
             R=reach((0.9, 0.9, -0.6), hint="R+D", t="F+.5U+.2L", u="U"), L=grip2(-1.0, hint="L+D"))
    a.key(0.42, hook, "in").hold(0.55, "in")
    pull = P(root=(-0.55, -6, -50, 0), chest=(-6, -25, 0), look=(30, -5), feet="lfwd",
             R=reach((1.2, 0.2, -0.1), hint="R+D", t="R+.6B+.2U", u="F"), L=grip2(-1.0, hint="L+D"))
    a.key(0.7, pull, "out", lag=0.02).hit(0.6, 0.72).vfx_(0.62, "SoulDrawn")
    a.hold(1.2, "io")
    a.key(1.9, P(STAND, feet="lfwd"), "io")


def build():
    for f in (idle, reap, grave_hands, soul_snare, soul_burst, tombstone, soul_swap, ferryman, final_hour,
              lantern_of_the_lost, eclipse_scythe, execution):
        f()
    C.skip("Grim Harvest (Harvest capstone)", "passive kill threshold on sweeps; its kill visual is "
           "Reaper_Execution_Harvest")
    C.skip("Danse Macabre (Grave capstone)", "passive; shades explode (VFX only)")
    return C


if __name__ == "__main__":
    write_class(build())
