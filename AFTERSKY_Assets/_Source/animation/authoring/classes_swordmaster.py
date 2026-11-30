"""Swordmaster class skills (GDD 7, Swordmaster). Weapons: katana, longsword, sword. All skills use the katana prop
(the longsword/sword share the same two-hand rig)."""
from classes_common import *

C = ClassDef(
    "Swordmaster", "katana for every skill (longsword and sword reuse the same two-hand timing)",
    style_text="Stillness, then a line. The swordmaster stands narrow and upright with the katana in the middle "
    "guard, weight on the back foot so the front foot can slide. Draw cuts start from the sheathed position at the "
    "left hip and finish fully extended to the right with the blade level. Very little wasted motion: every move ends "
    "in a held 'zanshin' frame before the guard returns.",
    rhythm="Hold - snap - hold. Short windups for the draws (the threat is the stillness), long clean follow-through "
    "holds, and fast even beats for Flurry and Petal Storm.",
    silhouettes="Low iai crouch with both hands at the left hip; horizontal draw line at full extension; jodan "
    "(blade straight up overhead) for Heaven's Edge; the X of Cross Storm; spinning blade disc of Whirlpool Guard.",
    palette="Ink-black slash lines with amber ash at the edges; Severing Star adds a thin white-gold seam of starlight.")

TW = grip2(-0.55, hint="D+L")                                  # left hand under the right on the handle
CHUDAN = P(root=(-0.3, -2, 8, 0), chest=(0, 6, 0), R=reach((0.25, -0.3, -1.2), hint="D+R", t="F+.55U"), L=TW,
           feet="fwd")
SHEATHED = P(root=(-0.65, -8, 25, 0), chest=(-6, 20, 0), look=(0, -4),
             R=reach((0.25, -0.35, -1.0), hint="D+R", t="B+.25D+.3L"), L=reach((-0.4, -0.55, -0.75), hint="D+L"),
             feet="fwd")


def unsheathe(root=(-0.75, -8, 5, 0)):
    """The instant the blade clears the scabbard: hand forward of the belly, blade pointing forward-left."""
    return P(root=root, chest=(-4, 0, 0), feet="lunge", look=(0, 0),
             R=reach((0.4, -0.05, -1.3), hint="D+R", t="F+.6L+.05U"), L=reach((-0.4, -0.55, -0.75), hint="D+L"))


def cut(pt, t, two=True, hint="D+R", **kw):
    """A katana pose: right grip at torso-frame pt, blade along t; left hand on the handle unless two=False."""
    return dict(R=reach(pt, hint=hint, t=t), L=TW if two else arm("D+.3L+.15F", "R+.3F", 35), **kw)


def idle():
    idle_loop(C, "Swordmaster_Stance_Idle", "katana",
              P(chest=(0, 6, 0), R=reach((0.25, -0.3, -1.2), hint="D+R", t="F+.55U"), L=TW),
              dict(chest=(2, 5, 0), R=reach((0.27, -0.22, -1.22), hint="D+R", t="F+.62U")),
              desc="Class style idle (upper body): chudan-no-kamae, both hands on the hilt in front of the navel, "
              "the tip at the opponent's throat. Breathing is slow and almost invisible; the tip barely moves.",
              sfx="silence; a faint blade hum")


def quickdraw():
    a = C.add(Anim("Swordmaster", "Swordmaster_Quickdraw", 0.8, "katana", "light", feet="fwd",
                   desc="Quickdraw (Iaido skill): from the sheathed crouch the blade leaves the left hip in one "
                   "horizontal line and finishes at full extension to the right; the 12-stud line damages on Release.",
                   vfx="thin ink slash line 12 studs long along the cut, ash sparks at its far end",
                   sfx="sharp scabbard hiss + air crack", cam="1-frame hit-stop if it connects", skill="Quickdraw"))
    a.key(0.0, SHEATHED, "out")
    a.key(0.14, P(SHEATHED, root=(-0.8, -10, 30, 0), chest=(-8, 24, 0)), "in")
    a.key(0.18, unsheathe(), "lin")
    draw = P(root=(-0.8, -6, -28, 0), chest=(-4, -22, 0), feet="lunge", look=(0, 0),
             **cut((1.6, 0.25, -0.9), "R+.2F", two=False))
    a.key(0.24, draw, "out", lag=0.02).hit(0.17, 0.27).release(0.18).vfx_(0.18, "InkLine")
    a.key(0.5, P(draw, root=(-0.75, -4, -32, 0)), "io")
    a.key(0.8, P(CHUDAN, feet="lunge"), "io")


def riposte_stance():
    a = C.add(Anim("Swordmaster", "Swordmaster_Riposte_Stance", 0.75, "katana", "defense", feet="fwd",
                   desc="Riposte (Flowing Water skill), the 0.6 s counter-stance: the blade drops to waki-gamae (low "
                   "behind the right hip, point back) and the body turns side-on, inviting the hit. A strike "
                   "inside ParryStart-ParryEnd triggers Swordmaster_Riposte_Counter.",
                   vfx="a ring of still water ripples outward from the feet on ParryStart", sfx="a single drip",
                   cam="none", skill="Riposte"))
    a.key(0.0, CHUDAN, "out")
    waki = P(root=(-0.55, -2, -30, 0), chest=(0, -15, 0), look=(25, 0), **cut((1.2, -0.65, 0.1), "B+.3D+.2R"))
    a.key(0.06, waki, "out").parry(0.05, 0.65).vfx_(0.05, "StillWater")
    a.key(0.4, P(waki, root=(-0.6, -3, -31, 0)), "io").key(0.66, waki, "io")
    a.key(0.75, P(waki, root=(-0.5, -2, -26, 0)), "io")


def riposte_counter():
    a = C.add(Anim("Swordmaster", "Swordmaster_Riposte_Counter", 0.65, "katana", "reaction", feet="fwd",
                   desc="Riposte auto-counter: from waki-gamae, a rising diagonal cut (kesa-giri reversed) through "
                   "the attacker as the body unwinds, then the guard returns. Plays automatically on a caught hit.",
                   vfx="water-splash arc that turns to ink at the blade, ash burst on the target",
                   sfx="splash + clean slice", cam="2-frame hit-stop on contact", skill="Riposte"))
    waki = P(root=(-0.55, -2, -30, 0), chest=(0, -15, 0), look=(25, 0), **cut((1.2, -0.65, 0.1), "B+.3D+.2R"))
    a.key(0.0, waki, "in")
    up = P(root=(-0.35, 4, 30, 0), chest=(6, 22, 0), feet="lunge", **cut((-0.1, 1.2, -1.0), "U+.5L+.3F"))
    a.key(0.12, up, "out", lag=0.02).hit(0.04, 0.14).vfx_(0.05, "CounterSplash")
    a.key(0.32, P(up, root=(-0.3, 2, 26, 0)), "io")
    a.key(0.65, P(CHUDAN, feet="lunge"), "io")


def flurry_():
    a = C.add(Anim("Swordmaster", "Swordmaster_Flurry", 1.4, "katana", "light", feet="fwd",
                   desc="Flurry (Thousand Cuts skill): eight rapid slashes alternating diagonals and horizontals at an "
                   "even beat, small steps forward, the torso snapping side to side. Each slash has its own hit "
                   "window.", vfx="eight overlapping ink slash arcs that linger 0.3 s, ash sparks on every hit",
                   sfx="eight quick swishes rising in pitch", cam="slight push-in during the flurry",
                   skill="Flurry"))
    a.key(0.0, CHUDAN, "out")
    hr = P(root=(-0.45, -4, 25, 0), chest=(0, 20, 0), feet="fwd", **cut((0.9, 1.2, -0.6), "U+.5B+.3R"))
    hl = P(root=(-0.45, -4, -22, 0), chest=(0, -18, 0), feet="fwd", **cut((-0.1, 1.1, -0.8), "U+.5B+.3L"))
    lr = P(root=(-0.55, -8, -25, 0), chest=(-6, -20, 0), feet="lunge", **cut((0.1, -0.5, -1.1), "L+.5D+.4F"))
    ll = P(root=(-0.55, -8, 25, 0), chest=(-6, 20, 0), feet="lunge", **cut((1.2, -0.5, -0.9), "R+.5D+.4F"))
    mr = P(root=(-0.5, -6, -28, 0), chest=(-2, -22, 0), feet="lunge", **cut((0.3, 0.2, -1.2), "L+.15F"))
    ml = P(root=(-0.5, -6, 28, 0), chest=(-2, 22, 0), feet="lunge", **cut((1.3, 0.2, -0.9), "R+.15F"))
    a.key(0.1, hr, "in")
    seq = [hr, lr, hl, ll, ml, mr, ml, hr, P(lr, root=(-0.7, -12, -30, 0))]
    flurry(a, 0.1, 0.12, seq, hit_frac=(0.35, 0.85), ease=("in", "in"))
    a.vfx_(0.14, "InkArcs")
    a.key(1.4, P(CHUDAN, feet="lunge"), "io")


def moonlit_arc():
    a = C.add(Anim("Swordmaster", "Swordmaster_Moonlit_Arc", 0.95, "katana", "medium", feet="fwd",
                   desc="Moonlit Arc (Iaido skill): the blade is wound back over the left shoulder, then a wide "
                   "rising horizontal arc from left to right throws a crescent slash wave forward on Release.",
                   vfx="pale crescent wave of ink edged with amber ash, travels forward", sfx="long rising swish, "
                   "wave whistle", cam="none", skill="Moonlit Arc"))
    a.key(0.0, CHUDAN, "out")
    wind = P(root=(-0.5, -2, 40, 0), chest=(0, 30, 0), **cut((-0.2, 0.8, -0.3), "B+.4L+.2U"))
    a.key(0.26, wind, "in")
    arc = P(root=(-0.6, -4, -35, 0), chest=(4, -28, 0), feet="lunge", **cut((1.5, 0.9, -0.7), "R+.3U+.2F",
                                                                               two=False))
    a.key(0.38, arc, "out", lag=0.03).hit(0.29, 0.4).release(0.32).vfx_(0.32, "CrescentWave")
    a.key(0.62, P(arc, root=(-0.55, -3, -38, 0)), "io")
    a.key(0.95, P(CHUDAN, feet="lunge"), "io")


def whirlpool_guard():
    a = C.add(Anim("Swordmaster", "Swordmaster_Whirlpool_Guard", 1.3, "katana", "defense", feet="square",
                   desc="Whirlpool Guard (Flowing Water skill): the blade held flat at chest height and the body "
                   "turns two full circles on the spot, making a spinning disc that deflects projectiles back. "
                   "Longer per rank: the game can loop the middle (0.1-1.1 s).",
                   vfx="a disc of swirling ink-water around the swordmaster; deflected shots flash amber",
                   sfx="rushing water loop, metallic pings on deflects", cam="none", skill="Whirlpool Guard"))
    a.key(0.0, CHUDAN, "out")
    disc = P(root=(-0.45, -2, 0, 0), chest=(0, 0, 0), feet="square", **cut((0.9, 0.3, -1.0), "R+.35F", two=False))
    spin(a, 0.1, 1.1, disc, turns=-2, step=90)
    a.parry(0.1, 1.1).vfx_(0.1, "InkWhirl")
    a.key(1.3, P(CHUDAN, feet="square"), "io")


def cross_storm():
    a = C.add(Anim("Swordmaster", "Swordmaster_Cross_Storm", 1.25, "katana", "heavy", feet="fwd",
                   desc="Cross Storm (Thousand Cuts skill): jodan raise, then two crossing diagonal cuts (right-high "
                   "to left-low, left-high to right-low) that draw an X; the cutting zone is left on Release after "
                   "the second cut.", vfx="the X hangs in the air as ink strokes and then becomes a whirling "
                   "zone of slashes", sfx="two heavy swishes, then a grinding wind loop",
                   cam="small shake on each cut", skill="Cross Storm"))
    a.key(0.0, CHUDAN, "out")
    jodan = P(root=(-0.25, 4, 18, 0), chest=(6, 14, 0), feet="fwd", **cut((0.7, 1.7, -0.3), "U+.6B+.2R"))
    a.key(0.15, P(jodan, root=(-0.28, 0, 12, 0), **cut((0.5, 0.8, -1.0), "U+.2F")), "io")
    a.key(0.36, jodan, "in")
    c1 = P(root=(-0.65, -10, -22, 0), chest=(-8, -18, 0), feet="lunge", **cut((-0.1, -0.5, -1.1), "L+.6D+.4F"))
    a.key(0.48, c1, "out", lag=0.02).hit(0.4, 0.5)
    hl = P(root=(-0.5, 0, -25, 0), chest=(4, -20, 0), feet="lunge", **cut((-0.1, 1.3, -0.6), "U+.5B+.4L"))
    a.key(0.68, hl, "in")
    c2 = P(root=(-0.7, -12, 26, 0), chest=(-8, 20, 0), feet="lunge", **cut((1.2, -0.5, -0.9), ground("katana", "R+.8F", -2.85)))
    a.key(0.8, c2, "out", lag=0.02).hit(0.72, 0.82).release(0.8).vfx_(0.8, "XZone")
    a.hold(0.98, "io")
    a.key(1.25, P(CHUDAN, feet="lunge"), "io")
    a.embed = 0.3


def single_stroke():
    a = C.add(Anim("Swordmaster", "Swordmaster_Single_Stroke", 1.45, "katana", "ultimate", feet="fwd",
                   desc="Single Stroke (Iaido capstone): the fully charged draw. Deeper sheathed crouch held while "
                   "the charge builds (the long tell), then the draw happens between two frames and the swordmaster "
                   "is already past the target in a low finish. Triple damage on a target not facing you or "
                   "mid-attack.", vfx="amber light leaks from the scabbard mouth during the hold; on Release the "
                   "screen-wide ink line appears a frame late", sfx="rising whine, silence, one crack",
                   cam="slow push-in during the hold, 3-frame hit-stop, short white flash", skill="Single Stroke"))
    deep = P(SHEATHED, root=(-1.0, -14, 32, 0), chest=(-10, 24, 0), feet="lunge")
    a.key(0.0, SHEATHED, "out").key(0.3, deep, "io").key(0.62, P(deep, root=(-1.05, -15, 33, 0)), "in")
    a.key(0.65, unsheathe((-1.05, -12, 0, 0)), "lin")
    fin = P(root=(-1.05, -14, -34, 0), chest=(-8, -26, 0), feet="lunge", look=(0, 0),
            **cut((1.6, 0.1, -0.8), "R+.2F", two=False))
    a.key(0.68, fin, "out").hit(0.65, 0.72).release(0.65).vfx_(0.3, "ScabbardGlow").vfx_(0.68, "InkLineDelayed")
    a.hold(1.05, "io")
    a.key(1.45, P(CHUDAN, feet="lunge"), "io")
    a.embed = 0.5


def heavens_edge():
    a = C.add(Anim("Swordmaster", "Swordmaster_Heavens_Edge", 1.5, "katana", "heavy", feet="fwd",
                   desc="Heaven's Edge (Sword Saint evolution skill): a slow jodan raise to straight overhead, a "
                   "breath, then one vertical cut that cleaves every projectile and summon along a 40-stud line.",
                   vfx="a vertical seam of white-gold light runs 40 studs along the ground; cut projectiles split "
                   "into ash", sfx="temple-bell ring on the raise, a single clean cut, wind rushing in",
                   cam="tilt down with the cut, 2-frame hit-stop", skill="Heaven's Edge"))
    a.key(0.0, CHUDAN, "out")
    jodan = P(root=(-0.2, 4, 0, 0), chest=(6, 0, 0), feet="fwd", **cut((0.5, 1.8, -0.4), "U+.25B"))
    a.key(0.42, jodan, "io").hold(0.52, "in")
    down = P(root=(-0.85, -14, 0, 0), chest=(-10, 0, 0), feet="lunge", **cut((0.3, -0.45, -1.2), ground("katana", "F", -2.95)))
    a.key(0.62, down, "out", lag=0.02).hit(0.55, 0.66).release(0.58).vfx_(0.58, "HeavenSeam")
    a.hold(1.05, "io")
    a.key(1.5, P(CHUDAN, feet="lunge"), "io")


def petal_storm():
    a = C.add(Anim("Swordmaster", "Swordmaster_Petal_Storm", 1.35, "katana", "medium", feet="fwd",
                   desc="Petal Storm (Blade Dancer evolution skill): a dancing double spin with the blade extended "
                   "one-handed, cutting on each half-turn while gameplay carries the swordmaster through enemies; "
                   "afterimage blades are left behind on Release.", vfx="ash-pale petals and afterimage katanas "
                   "left hanging in the spin path", sfx="layered swishes, chime per afterimage",
                   cam="none", skill="Petal Storm"))
    a.key(0.0, CHUDAN, "out")
    wind = P(root=(-0.5, -4, 45, 0), chest=(0, 25, 0), feet="fwd", **cut((-0.2, 0.5, -0.5), "L+.3B", two=False))
    a.key(0.24, wind, "in")
    disc = P(root=(-0.55, -6, 0, 0), chest=(-2, 0, 0), feet="square", **cut((1.4, 0.4, -0.7), "R+.4F+.1U",
                                                                            two=False))
    spin(a, 0.3, 1.05, disc, start_yaw=45, turns=-2, step=90)
    for i in range(4):
        a.hit(0.3 + i * 0.1875, 0.3 + i * 0.1875 + 0.12)
    a.release(0.3).vfx_(0.3, "AfterimageBlades")
    a.key(1.35, P(CHUDAN, feet="square"), "io")


def severing_star():
    a = C.add(Anim("Swordmaster", "Swordmaster_Severing_Star", 2.4, "katana", "ultimate", style="God Tier",
                   feet="fwd", desc="Severing Star (Starborn Art): the swordmaster sinks into the sheathed crouch "
                   "and holds, utterly still; a horizontal half-draw splits the air (Release: enemies on the line are "
                   "pulled to the centre), a held beat, then the full cut lands on everything gathered.",
                   vfx="a hairline of white-gold starlight opens across the screen on Release and drags enemies in; "
                   "the final cut fills it with ink and stars", sfx="vacuum pull, total silence for 6 frames, "
                   "then a shattering cut", cam="wide shot during the pull, snap zoom + 4-frame hit-stop on the cut",
                   skill="Severing Star"))
    deep = P(SHEATHED, root=(-1.0, -14, 32, 0), chest=(-10, 24, 0), feet="lunge")
    a.key(0.0, CHUDAN, "out").key(0.35, deep, "io").key(0.8, P(deep, root=(-1.05, -15, 33, 0)), "in")
    half = P(root=(-0.95, -10, 0, 0), chest=(-6, 0, 0), feet="lunge", look=(0, 0),
             **cut((0.9, 0.0, -1.2), "R+.6F", two=False))
    a.key(0.84, unsheathe((-1.0, -12, 8, 0)), "lin")
    a.key(0.9, half, "out").release(0.88).vfx_(0.88, "StarSeam")
    a.hold(1.4, "const")
    fin = P(root=(-1.1, -14, -38, 0), chest=(-8, -28, 0), feet="lunge", **cut((1.6, 0.0, -0.7), "R+.1D+.25F",
                                                                             two=False))
    a.key(1.45, P(half, root=(-1.0, -11, 2, 0)), "in")
    a.key(1.55, fin, "out").hit(1.48, 1.6).vfx_(1.55, "SeveringCut")
    a.hold(2.0, "io")
    a.key(2.4, P(CHUDAN, feet="lunge"), "io")
    a.embed = 0.3


def finisher():
    a = C.add(Anim("Swordmaster", "Swordmaster_Finisher_Iai", 2.1, "katana", "heavy", feet="fwd",
                   desc="Swordmaster signature finisher: a draw-cut through the target, a held zanshin facing away, "
                   "chiburi (the flick that cleans the blade) and noto (slow return to the scabbard). The second "
                   "hit lands as the blade clicks home: the cut 'arrives' late and the target bursts into ash and "
                   "ink. No blood.", vfx="ink flicked off the blade in a neat arc on the chiburi; ash-and-ink burst "
                   "on the target at the click", sfx="draw crack, long silence, tsuba click, soft ash rush",
                   cam="hold on the swordmaster's back, the target dissolves behind", skill="Finisher"))
    a.key(0.0, SHEATHED, "out").key(0.32, P(SHEATHED, root=(-0.85, -12, 30, 0)), "in")
    a.key(0.37, unsheathe((-0.9, -10, 0, 0)), "lin")
    draw = P(root=(-0.9, -8, -32, 0), chest=(-6, -24, 0), feet="lunge", **cut((1.6, 0.2, -0.8), "R+.2F", two=False))
    a.key(0.42, draw, "out", lag=0.02).hit(0.36, 0.45)
    a.hold(0.85, "io")
    flick = P(draw, root=(-0.6, -4, -20, 0), chest=(0, -14, 0), **cut((1.4, -0.3, -0.9), ground("katana", "F+.5R", -2.4), two=False))
    a.key(1.0, flick, "out").vfx_(1.0, "InkChiburi")
    a.key(1.3, unsheathe((-0.6, -4, 6, 0)), "io")
    a.key(1.65, P(SHEATHED, root=(-0.5, -4, 18, 0), feet="lunge"), "io")
    a.hit(1.7, 1.78).vfx_(1.7, "LateCutBurst").sfx_(1.7, "TsubaClick")
    a.key(2.1, P(CHUDAN, feet="lunge"), "io")


def build():
    for f in (idle, quickdraw, riposte_stance, riposte_counter, flurry_, moonlit_arc, whirlpool_guard, cross_storm,
              single_stroke, heavens_edge, petal_storm, severing_star, finisher):
        f()
    C.skip("Mirror Blade (Flowing Water capstone)", "passive rule on perfect parries; uses the core parry animation")
    C.skip("Endless Steel (Thousand Cuts capstone)", "passive cooldown reset; no action of its own")
    return C


if __name__ == "__main__":
    write_class(build())
