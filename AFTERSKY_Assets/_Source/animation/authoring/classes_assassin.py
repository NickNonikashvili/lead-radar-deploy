"""Assassin class skills (GDD 7, Assassin). Weapons: daggers, twin daggers, throwing knives."""
from classes_common import *

C = ClassDef(
    "Assassin", "dual_dagger (twin daggers, also used for the throwing-knife fan), dagger (single-blade casts that "
    "keep the off hand free for vials and marks)",
    style_text="Low, coiled and quiet. The assassin's chest is pitched forward with the head level and both "
    "daggers held reverse-grip close to the body, blades lying along the forearms. Movements are short and sharp "
    "with no wind-up of the shoulders; power comes from the legs uncoiling. Every skill finishes in a crouch that "
    "is ready to vanish again.",
    rhythm="Still - flick - gone. The fastest class: light-band tells on utility casts, the shortest recoveries, "
    "and stillness held between actions instead of idle sway.",
    silhouettes="Reverse-grip crouch; cross-armed knife fan before the throw; the long lunge of Viper Fang; the "
    "grab-and-stab from behind (Deathblow).",
    palette="Ink-black smoke and grey ash; venom skills add a sickly green-bronze tint (never red).")

RDAG = reach((0.85, -0.05, -1.0), hint="R+D+B", t="D+.4B+.1L")      # reverse grip, blade along the forearm
LDAG = reach((-0.55, 0.3, -0.9), hint="L+D+B", t="D+.4B+.1R")
CROUCH = P(root=(-0.7, -14, 12, 0), chest=(-12, 8, 0), R=RDAG, L=LDAG, feet="fwd")


def idle():
    idle_loop(C, "Assassin_Stance_Idle", "dual_dagger", P(chest=(-14, 10, 0), R=RDAG, L=LDAG),
              dict(chest=(-12, 9, 0), R=reach((0.88, 0.0, -1.02), hint="R+D+B", t="D+.45B+.1L")), length=3.0,
              desc="Class style idle (upper body): chest pitched forward, head level, both daggers reverse-grip "
              "close to the body (right low and forward, left high at the chest). Barely breathes; the stillness "
              "is the style.", sfx="none")


def vanish():
    a = C.add(Anim("Assassin", "Assassin_Vanish", 0.7, "dual_dagger", "light", feet="fwd",
                   desc="Vanish (Shadow skill): a quick dip and an arm sweep across the face like a cloak swirl; the "
                   "assassin turns invisible on Release (2 s, +0.3 s per rank). The first attack out of it always "
                   "crits.", vfx="ink smoke puff that curls inward and swallows the silhouette; faint ash outline "
                   "for allies", sfx="soft cloth snap, smoke hiss", cam="none", skill="Vanish"))
    a.key(0.0, CROUCH, "out")
    dip = P(root=(-0.95, -16, 30, 0), chest=(-12, 20, 0), look=(-10, -10),
            R=reach((-0.2, 1.2, -0.9), hint="R+D", t="L+.3D"), L=LDAG)
    a.key(0.14, dip, "out").release(0.15).vfx_(0.15, "InkSmoke")
    a.key(0.4, P(CROUCH, root=(-0.9, -16, 12, 0)), "io")
    a.key(0.7, CROUCH, "io")


def poison_cloud():
    a = C.add(Anim("Assassin", "Assassin_Poison_Cloud", 0.9, "dagger", "medium", feet="fwd",
                   desc="Poison Cloud (Venom skill): the left hand snaps a vial off the belt and spikes it into the "
                   "floor a few studs ahead; the cloud blinds and poisons. Wider per rank.",
                   vfx="glass shatter + a rolling green-grey cloud of ash; vial prop spawned in the left hand 0.1-0.28 s",
                   sfx="glass pop, hissing cloud", cam="none", skill="Poison Cloud"))
    a.key(0.0, P(CROUCH, L=LDAG), "out")
    grab = P(CROUCH, root=(-0.7, -10, 25, 0), chest=(-6, 18, 0), L=reach((-1.0, -0.6, 0.0), hint="L+B"))
    a.key(0.14, grab, "io")
    up = P(CROUCH, root=(-0.6, -4, 30, 0), chest=(2, 24, 0), L=reach((-1.0, 1.4, 0.4), hint="L+D"))
    a.key(0.22, up, "in")
    spike = P(CROUCH, root=(-0.9, -20, -18, 0), chest=(-14, -14, 0), feet="llunge",
              L=arm("F+.6D+.1R", "U", 10))
    a.key(0.3, spike, "out", lag=0.02).release(0.28).vfx_(0.28, "PoisonCloud")
    a.key(0.9, P(CROUCH, feet="llunge"), "io")


def mark_for_death():
    a = C.add(Anim("Assassin", "Assassin_Mark_For_Death", 0.6, "dagger", "light", mask="upper",
                   desc="Mark for Death (Execution skill): the dagger flips to a forward grip and flicks at the target "
                   "as if drawing a mark in the air; the next 3 hits on it deal bonus damage.",
                   vfx="a small ink sigil (a crossed-out eye) appears over the target on Release", sfx="blade flick "
                   "+ whispered tick", cam="none", skill="Mark for Death"))
    base = P(chest=(-14, 10, 0), R=RDAG, L=LDAG)
    a.key(0.0, base, "out")
    a.key(0.1, P(chest=(-8, 18, 0), R=reach((0.6, 0.9, -0.6), hint="R+D", t="U+.3F"), L=LDAG), "in")
    a.key(0.16, P(chest=(-10, -10, 0), R=arm("F+.05U", "U", 10, "F"), L=LDAG), "out").release(0.15)
    a.vfx_(0.15, "DeathSigil")
    a.key(0.6, base, "io")


def shadow_swap_mark():
    a = C.add(Anim("Assassin", "Assassin_Shadow_Swap_Mark", 0.55, "dagger", "light", mask="upper",
                   desc="Shadow Swap (Shadow skill), first cast: the free hand flicks a shadow mark onto the floor "
                   "ahead (underhand toss). Recast plays Assassin_Shadow_Swap.",
                   vfx="a drop of ink spreads into a flat shadow pool on the floor", sfx="wet drip",
                   cam="none", skill="Shadow Swap"))
    base = P(chest=(-14, 10, 0), R=RDAG, L=LDAG)
    a.key(0.0, base, "out")
    a.key(0.1, P(chest=(-10, 20, 0), R=RDAG, L=reach((-1.1, -0.7, 0.3), hint="L+B")), "in")
    a.key(0.17, P(chest=(-16, -8, 0), R=RDAG, L=arm("F+.5D", "U", 5)), "out").release(0.15).vfx_(0.15, "ShadowPool")
    a.key(0.55, base, "io")


def shadow_swap():
    a = C.add(Anim("Assassin", "Assassin_Shadow_Swap", 0.6, "dual_dagger", "defense", feet="fwd",
                   desc="Shadow Swap recast: the instant swap (Release at once, brief i-frames covering the "
                   "teleport), arriving in a low three-point crouch with the off hand touching the floor, then "
                   "rising into the stance.", vfx="ink pools at both spots, the assassin rises out of one as the "
                   "other collapses", sfx="reverse whoosh", cam="snap cut is fine; no shake", skill="Shadow Swap"))
    land = P(root=(-1.25, -22, 10, 0), chest=(-16, 6, 0), look=(0, 10), feet="kneel",
            R=reach((0.9, 0.3, -0.9), hint="R+D+B", t="B+.3D+.2L"),
             L=reach((-1.0, -2.5, -1.2), hint="L+B", t="B+.3U", frame="world"))
    a.key(0.0, land, "out").release(0.02).iframe(0.0, 0.14).vfx_(0.0, "ShadowArrive")
    a.hold(0.22, "io")
    a.key(0.6, P(CROUCH, feet="kneel"), "io")


def viper_fang():
    a = C.add(Anim("Assassin", "Assassin_Viper_Fang", 0.95, "dual_dagger", "medium", feet="fwd",
                   desc="Viper Fang (Venom skill): coil low with both blades drawn back, then a long lunge that "
                   "drives both daggers into the target; every poison stack on it detonates for burst damage on "
                   "Release.", vfx="green-bronze venom flash and ash spray from the target on Release",
                   sfx="hiss, double stab, toxic pop", cam="1-frame hit-stop", skill="Viper Fang"))
    a.key(0.0, CROUCH, "out")
    coil = P(root=(-1.0, -10, 20, 0), chest=(-8, 10, 0), feet="fwd",
             R=reach((1.2, -0.1, 0.1), hint="R+D", t="F+.2U"), L=reach((-1.1, 0.1, 0.1), hint="L+D", t="F+.2U"))
    a.key(0.24, coil, "in")
    stab = P(root=(-0.95, -22, -5, 0), chest=(-12, -4, 0), feet="lunge",
             R=arm("F+.15D+.1L", "U", 10, "F"), L=arm("F+.1D+.15R", "U", 10, "F"))
    a.key(0.34, stab, "out", lag=0.02).hit(0.28, 0.38).release(0.34).vfx_(0.34, "VenomBurst")
    a.hold(0.5, "io")
    a.key(0.95, P(CROUCH, feet="lunge"), "io")


def thousand_needles():
    a = C.add(Anim("Assassin", "Assassin_Thousand_Needles", 0.85, "dual_dagger", "medium", mask="upper",
                   desc="Thousand Needles (Execution skill): arms cross at the chest with knives fanned between the "
                   "fingers, then both arms fling outward and forward, releasing a fan of knives (more per rank). "
                   "Upper body so it can be thrown on the move.",
                   vfx="fan of steel knives with thin ink trails; ash sparks where they land",
                   sfx="rapid metallic shing-shing", cam="none", skill="Thousand Needles"))
    base = P(chest=(-14, 10, 0), R=RDAG, L=LDAG)
    a.key(0.0, base, "out")
    cross = P(chest=(-18, 0, 0), R=reach((-0.6, 0.6, -0.8), hint="R+D", t="L+.5U"),
              L=reach((0.6, 0.5, -0.8), hint="L+D", t="R+.5U"))
    a.key(0.26, cross, "in")
    fling = P(chest=(-4, 0, 0), R=arm("F+.8R+.1U", "U", 15, "F+.6R"), L=arm("F+.8L+.1U", "U", 15, "F+.6L"))
    a.key(0.34, fling, "out", lag=0.02).release(0.3).hit(0.3, 0.42).vfx_(0.3, "KnifeFan")
    a.key(0.85, base, "io")


def deathblow():
    a = C.add(Anim("Assassin", "Assassin_Deathblow", 1.35, "dual_dagger", "heavy", feet="fwd",
                   desc="Deathblow (Execution capstone) and the Assassin signature finisher: from behind, the left "
                   "hand clamps the target's shoulder, the right dagger rises reverse-grip and drives down at the "
                   "base of the neck. Kills monsters below 15%; deals 25% max health to players. No blood: the "
                   "target bursts into ash and ink.", vfx="ink burst and grey ash plume from the target on the hit",
                   sfx="cloth grab, single wet-less thunk, ash rush", cam="over-the-shoulder, 3-frame hit-stop",
                   skill="Deathblow"))
    a.key(0.0, CROUCH, "out")
    grab = P(root=(-0.4, -6, 0, 0), chest=(-4, 0, 0), feet="fwd", L=arm("F+.2D+.15R", "U", 20),
             R=reach((0.9, 1.5, -0.3), hint="R+B", t="D+.3F"))
    a.key(0.24, grab, "out").key(0.36, P(grab, root=(-0.35, -2, 0, 0), chest=(2, 0, 0)), "in")
    stab = P(root=(-0.85, -18, 0, 0), chest=(-14, 0, 0), feet="lunge", L=arm("F+.4D+.1R", "U", 25),
             R=reach((0.3, -0.1, -1.4), hint="R+B", t="D+.5F"))
    a.key(0.45, stab, "out", lag=0.02).hit(0.38, 0.48).vfx_(0.45, "AshInkBurst")
    a.hold(0.85, "io")
    a.key(1.35, P(CROUCH, feet="lunge"), "io")


def phantasm():
    a = C.add(Anim("Assassin", "Assassin_Phantasm", 1.7, "dual_dagger", "defense", feet="fwd",
                   desc="Phantasm (Phantom evolution skill): the assassin straightens and goes slack, arms drifting "
                   "out, lifted a hair off the floor; intangible for 1.5 s (passes through attacks and walls), then "
                   "snaps back into the crouch.", vfx="body turns to translucent ink smoke with an ash-white edge",
                   sfx="breath drawn in and held, muffled world", cam="slight desaturate during the i-frames",
                   skill="Phantasm"))
    a.key(0.0, CROUCH, "out")
    ghost = P(root=(0.25, 4, 0, 0), chest=(6, 0, 0), look=(0, 5), feet=((0.45, -0.1, -5, 0.4), (-0.45, 0.2, 8, 0.35)),
              R=arm("D+.5R+.3F", "F", 25, "D+.3B"), L=arm("D+.5L+.3F", "F", 25, "D+.3B"))
    a.key(0.1, ghost, "out").iframe(0.08, 1.58).release(0.08).vfx_(0.08, "InkGhost")
    a.key(0.85, P(ghost, root=(0.35, 6, 0, 0)), "io").key(1.5, ghost, "io")
    a.key(1.7, CROUCH, "io")


def crescent_execution():
    a = C.add(Anim("Assassin", "Assassin_Crescent_Execution", 1.35, "dual_dagger", "heavy", feet="fwd",
                   desc="Crescent Execution (Nightblade evolution skill): a deep coil, then gameplay dashes the "
                   "assassin along a crescent through up to 3 marked enemies; one slash per target, alternating "
                   "hands, finishing in a low crouch facing away.",
                   vfx="a crescent of ink left hanging along the dash path; marked targets burst into ash in order",
                   sfx="three razor slashes, a final scrape", cam="follow the arc, 1-frame hit-stop per hit",
                   skill="Crescent Execution"))
    a.key(0.0, CROUCH, "out")
    coil = P(root=(-1.1, -16, 35, 0), chest=(-10, 20, 0), feet="fwd",
             R=reach((-0.3, 0.2, -0.6), hint="R+D", t="L+.3B"), L=reach((-0.9, -0.2, 0.2), hint="L+D", t="B+.3L"))
    a.key(0.38, coil, "in")
    s1 = P(root=(-0.9, -18, -25, 0), chest=(-10, -18, 0), feet="lunge",
           R=arm("R+.4F", "U", 10, "R+.5F"), L=LDAG)
    s2 = P(root=(-0.9, -18, 20, 0), chest=(-10, 15, 0), feet="lunge",
           R=RDAG, L=arm("L+.4F", "U", 10, "L+.5F"))
    flurry(a, 0.38, 0.16, [coil, s1, s2, P(s1, root=(-1.0, -20, -35, 0))], hit_frac=(0.4, 0.9), ease=("in",),
           lag=0.02)
    a.vfx_(0.42, "InkCrescent")
    a.hold(0.95, "io")
    a.key(1.35, P(CROUCH, feet="lunge"), "io")


def eclipse_walk():
    a = C.add(Anim("Assassin", "Assassin_Eclipse_Walk", 1.7, "dual_dagger", "ultimate", style="God Tier", feet="fwd",
                   desc="Eclipse Walk (Starborn Art): the assassin sinks, both hands pull the hood down over the eyes "
                   "and hold (the long tell), then rises slowly with arms opening as the dark falls on Release: for "
                   "5 s nearby enemies see only darkness and the assassin's thin outline.",
                   vfx="a black sun eclipses behind the assassin; darkness spills outward with a thin white edge",
                   sfx="all sound drains out, a low heartbeat", cam="vignette closes in during the hold",
                   skill="Eclipse Walk"))
    a.key(0.0, CROUCH, "out")
    hood = P(root=(-1.0, -12, 0, 0), chest=(-10, 0, 0), look=(0, -15), feet="fwd",
             R=reach((0.45, 1.75, -0.4), hint="R+D", t="B+.5D"), L=reach((-0.45, 1.75, -0.4), hint="L+D", t="B+.5D"))
    a.key(0.4, hood, "io").key(0.7, P(hood, root=(-1.05, -13, 0, 0)), "in")
    rise = P(root=(-0.3, 0, 0, 0), chest=(4, 0, 0), look=(0, 0), feet="fwd",
             R=arm("R+.4D+.2F", "F", 25, "D+.4B"), L=arm("L+.4D+.2F", "F", 25, "D+.4B"))
    a.key(0.82, rise, "out").release(0.75).vfx_(0.75, "EclipseDark")
    a.hold(1.3, "io")
    a.key(1.7, CROUCH, "io")


def build():
    for f in (idle, vanish, poison_cloud, mark_for_death, shadow_swap_mark, shadow_swap, viper_fang, thousand_needles,
              deathblow, phantasm, crescent_execution, eclipse_walk):
        f()
    C.skip("Nightfall (Shadow capstone)", "passive Vanish reset")
    C.skip("Plague Carrier (Venom capstone)", "passive poison spread")
    return C


if __name__ == "__main__":
    write_class(build())
