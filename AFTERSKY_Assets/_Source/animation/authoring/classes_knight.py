"""Knight class skills (GDD 7, Knight). Weapons: sword and shield, greatsword, spear."""
from classes_common import *

C = ClassDef(
    "Knight", "sword_shield (Shield Bash, Challenge, Bastion, Vow, Judgment Light, Aegis, Execution), greatsword "
    "(Earthsplitter, Dread Aura), spear (Lance Charge, Banner pole)",
    style_text="Plate-Born weight: everything starts from the ground up. Wide, low base, shield leads the silhouette "
    "and the sword rides back at the hip. Moves are short and shoved rather than swung, with the whole body behind "
    "the shield; the knight never leaves the floor. Recovery returns to the same squared guard every time.",
    rhythm="Slow-slow-SHOVE. Long readable braces (heavy band), one compact burst, a planted settle with no bounce.",
    silhouettes="Shield-forward wedge; overhead two-hand greatsword (Earthsplitter); couched lance in a forward lean; "
    "banner pole planted vertical; kneeling knight under a raised shield (Aegis).",
    palette="Amber/bronze ash sparks off steel; Paladin and Aegis add white-gold starlight.")

# ---- shared poses ---------------------------------------------------------------------------------------------
SWORD_AT_HIP = reach((1.2, -0.35, -1.0), hint="D+R", t="U+.7F")
# NOTE this rig's shield lies in the plane of the left arm, so it faces forward only while the upper arm and
# forearm stay in the frontal plane (bodies turn right to bring the shield shoulder forward instead).
SHIELD_GUARD = arm("D+.4L", "R+.1U", 108)
SHIELD_HIGH = arm("D+.15L", "R", 145)
SHIELD_PUSH = arm("D+.55L", "R", 112)
GUARD = P(root=(-0.3, -4, -12, 0), chest=(-4, -8, 0), R=SWORD_AT_HIP, L=SHIELD_GUARD, feet="lfwd")


def idle():
    a = C.add(Anim("Knight", "Knight_Stance_Idle", 2.4, "sword_shield", "idle", mask="upper", loop=True,
                   priority="Idle", desc="Class style idle (upper body). Shield squared in front of the belly, "
                   "sword low at the right hip with the point up and forward, chest turned so the shield shoulder "
                   "leads. Slow plate-armour breathing: shoulders rise, the sword point drifts.",
                   vfx="none (ambient ash motes settle on the shield rim)", sfx="faint plate creak on the inhale",
                   cam="none", skill="Class stance"))
    base = P(chest=(-3, -14, 0), R=SWORD_AT_HIP, L=SHIELD_GUARD)
    a.key(0.0, base)
    a.key(1.2, P(base, chest=(1, -12, 1), R=reach((1.25, -0.25, -1.05), hint="D+R", t="U+.6F"),
                 L=arm("D+.45L", "R+.1U", 104)))
    a.key(2.4, base)


def shield_bash():
    a = C.add(Anim("Knight", "Knight_Shield_Bash", 0.85, "sword_shield", "medium", feet="lfwd",
                   desc="Shield Bash (Bulwark skill): coil the shield back across the chest, step through on the "
                   "left foot and drive the shield face forward from the hips. 0.6 s stun on hit.",
                   vfx="bronze shock ring on the shield face at impact; ash puff off the target", sfx="dull iron "
                   "boom + grunt; boot stamp on the step", cam="small 3-frame shake on hit, no zoom",
                   skill="Shield Bash"))
    a.key(0.0, GUARD, "out")
    coil = P(root=(-0.45, -2, 28, 0), chest=(0, 18, 0), R=reach((1.3, -0.1, 0.2), hint="D+R+B", t="U+.3F"),
             L=arm("D+.1R", "R+.6U", 125), feet="lfwd")
    a.key(0.24, coil, "in")
    drive = P(root=(-0.6, -14, -38, 0), chest=(-8, -16, 0), R=reach((1.4, -0.45, 0.4), hint="D+R", t="U+.2B"),
              L=SHIELD_PUSH, feet="llunge")
    a.key(0.36, drive, "out", lag=0.03)
    a.hit(0.29, 0.42).vfx_(0.36, "ShieldShock")
    a.key(0.52, P(drive, root=(-0.55, -10, -26, 0), chest=(-4, -12, 0)), "io")
    a.key(0.85, P(GUARD, feet="llunge", root=(-0.35, -4, -12, 0)), "io")


def lance_charge():
    a = C.add(Anim("Knight", "Knight_Lance_Charge", 1.4, "spear", "heavy", feet="fwd",
                   desc="Lance Charge (Vanguard skill): the spear is couched under the right arm, the knight sinks "
                   "and leans (the brace is the tell), then runs in place while gameplay drives the 25-stud charge; "
                   "the last stride punches the spear out at full extension. Ragdolls on hit.",
                   vfx="amber speed streaks off the spear tip during the charge; ash burst + bronze ring on contact",
                   sfx="armour rattle on every stride, rising wind; heavy thunk on contact",
                   cam="FOV +8 during the charge, 4-frame shake on contact", skill="Lance Charge"))
    couch = dict(R=reach((1.0, -0.2, -0.6), hint="D+R+B", t="F+.04U"), L=grip2(1.4, hint="D+L"))
    a.key(0.0, P(root=(-0.3, -4, 0, 0), chest=(0, 0, 0), R=reach((1.1, -0.5, -0.6), hint="D+R", t="F+.6U"),
                 L=grip2(1.2), feet="fwd"), "out")
    a.key(0.38, P(root=(-0.75, -16, 10, 0), chest=(-6, 6, 0), feet="lunge", **couch), "in")
    run1 = P(root=(-0.55, -24, 0, 0), chest=(-6, 0, 0), feet=((0.55, -0.8, -5, 0), (-0.55, 0.7, 10, 0)), **couch)
    run2 = P(run1, root=(-0.45, -24, 0, 0), feet=((0.55, 0.7, -5, 0), (-0.55, -0.8, 10, 0)))
    a.key(0.55, run1, "io").key(0.72, run2, "io").key(0.89, run1, "in")
    a.key(1.0, P(run1, root=(-0.7, -20, -12, 0), chest=(-10, -10, 0), feet="lunge",
                 R=reach((0.9, 0.1, -1.6), hint="R+D", t="F"), L=grip2(1.0)), "out", lag=0.03)
    a.hit(0.42, 1.04).vfx_(0.42, "ChargeStreaks").vfx_(1.0, "LanceImpact")
    a.key(1.4, P(root=(-0.3, -4, 0, 0), chest=(0, 0, 0), R=reach((1.1, -0.5, -0.6), hint="D+R", t="F+.6U"),
                 L=grip2(1.2), feet="lunge"), "io")


def challenge():
    a = C.add(Anim("Knight", "Knight_Challenge", 1.25, "sword_shield", "medium", mask="upper",
                   desc="Challenge (Oath skill): the sword flat rings twice on the shield rim, then the knight "
                   "levels the sword at the target. Upper body so it can be used on the move. Release on the first "
                   "ring = the taunt pulse.",
                   vfx="amber ring pulse from the shield on each clang (Release), then a thin bronze tether line "
                   "toward the target", sfx="two shield clangs, a short shout", cam="none", skill="Challenge"))
    a.key(0.0, P(chest=(-3, -14, 0), R=SWORD_AT_HIP, L=SHIELD_GUARD), "out")
    up = P(chest=(4, 10, 0), R=reach((1.2, 1.6, 0.2), hint="R+D", t="U+.4L"), L=arm("D+.2F", "R+.5U", 100))
    a.key(0.16, up, "in")
    clang = P(chest=(-4, -14, 0), R=reach((-0.2, 0.0, -1.3), hint="R+D", t="L+.3U+.3F"), L=SHIELD_GUARD)
    a.key(0.25, clang, "out", lag=0.02)
    a.key(0.4, up, "in").key(0.5, clang, "out", lag=0.02)
    a.release(0.25).sfx_(0.25, "Clang").vfx_(0.5, "TauntPulse").sfx_(0.5, "Clang")
    point = P(chest=(-2, -24, 0), R=arm("F+.05U+.1R", "U", 8, "F+.04U"), L=arm("D+.1L", "R+.4U", 95))
    a.key(0.72, point, "out", lag=0.03).vfx_(0.72, "ChallengeTether")
    a.key(0.95, P(point, chest=(0, -22, 0)), "io")
    a.key(1.25, P(chest=(-3, -14, 0), R=SWORD_AT_HIP, L=SHIELD_GUARD), "io")


def bastion():
    a = C.add(Anim("Knight", "Knight_Bastion", 0.7, "sword_shield", "defense", feet="lfwd",
                   desc="Bastion (Bulwark skill), entry: snap the shield up to face height and drop into a wide "
                   "braced stance; the tower shield materialises around the real shield on Release. Chain into "
                   "Knight_Bastion_Hold for the 4 s duration (+0.5 s per rank). Frontal immunity is gameplay; no "
                   "i-frames.", vfx="bronze tower-shield plate unfolds from the shield rim on Release; ash scuffs "
                   "under both boots", sfx="iron slam + boots grinding", cam="slight push-in 0.2 s", skill="Bastion"))
    a.key(0.0, GUARD, "out")
    brace = P(root=(-0.85, -8, -18, 0), chest=(-8, -10, 0), R=reach((1.2, -0.2, -0.5), hint="D+R", t="U+.5F"),
              L=SHIELD_HIGH, feet=((0.95, 0.75, -30, 0), (-0.85, -0.95, 5, 0)))
    a.key(0.14, brace, "out").release(0.14).vfx_(0.14, "TowerShield")
    a.key(0.3, P(brace, root=(-0.95, -10, -18, 0)), "io")
    a.key(0.7, P(brace, root=(-0.9, -9, -18, 0)), "io")


def bastion_hold():
    a = C.add(Anim("Knight", "Knight_Bastion_Hold", 1.6, "sword_shield", "idle", loop=True, priority="Action",
                   desc="Bastion hold loop: braced under the tower shield; tiny shoves of the shoulder into the "
                   "shield as if leaning on a door. Exit by blending back to locomotion.",
                   vfx="tower-shield plate shimmers; incoming hits spark bronze on its face", sfx="low iron hum",
                   cam="none", skill="Bastion"))
    brace = P(root=(-0.9, -9, -18, 0), chest=(-8, -10, 0), R=reach((1.2, -0.2, -0.5), hint="D+R", t="U+.5F"),
              L=SHIELD_HIGH, feet=((0.95, 0.75, -30, 0), (-0.85, -0.95, 5, 0)))
    a.key(0.0, brace).key(0.8, P(brace, root=(-0.95, -12, -20, 0), chest=(-10, -12, 0))).key(1.6, brace)


def earthsplitter():
    a = C.add(Anim("Knight", "Knight_Earthsplitter", 1.45, "greatsword", "heavy", feet="fwd",
                   desc="Earthsplitter (Vanguard skill): greatsword hauled up two-handed over the right shoulder "
                   "with a long, readable rise, then an overhead slam that buries the tip in the floor and sends "
                   "a shockwave line forward. Toppling. Longer line per rank.",
                   vfx="ground crack line racing forward on Release, amber embers + ash plume along it",
                   sfx="rising steel scrape, then a deep stone crack", cam="6-frame shake + 2-frame hit-stop on "
                   "impact", skill="Earthsplitter"))
    a.key(0.0, P(root=(-0.3, -4, 0, 0), R=reach((0.45, -0.6, -0.9), hint="D+R", t="F+.9U"), L=grip2(-0.75)),
          "out")
    a.key(0.2, P(root=(-0.25, 2, 15, 0), chest=(6, 10, 0), R=reach((0.9, 1.0, -0.5), hint="R+D", t="U+.4B"),
                 L=grip2(-0.75)), "io")
    a.key(0.46, P(root=(-0.1, 6, 18, 0), chest=(12, 8, 0), R=reach((0.6, 2.2, 0.2), hint="R+F", t="B+.5U"),
                  L=grip2(-0.75, hint="L+F")), "in")
    slam = P(root=(-0.95, -22, -6, 0), chest=(-16, -4, 0), R=reach((0.4, -0.3, -1.4), hint="R+D", t="F+.16D"),
             L=grip2(-0.75), feet="lunge")
    a.key(0.62, slam, "out", lag=0.03).hit(0.54, 0.68).release(0.62).vfx_(0.62, "ShockwaveLine")
    a.hold(0.8, "io")
    a.key(1.05, P(slam, root=(-0.6, -10, -4, 0), chest=(-6, -2, 0), R=reach((0.45, -0.2, -1.1), hint="R+D", t="F+.15U")), "io")
    a.key(1.45, P(root=(-0.35, -4, 0, 0), R=reach((0.45, -0.6, -0.9), hint="D+R", t="F+.9U"), L=grip2(-0.75),
                  feet="lunge"), "io")


def banner():
    a = C.add(Anim("Knight", "Knight_Banner_Of_The_Last_Light", 1.5, "spear", "heavy", feet="fwd",
                   desc="Banner of the Last Light (Oath skill): the spear doubles as the banner pole. Swing it "
                   "upright with both hands, lift, and drive the butt into the ground; the banner unfurls and the "
                   "heal zone starts on Release. The knight steps back from it with a short bow.",
                   vfx="banner cloth and amber lantern-glow unfurl from the pole top on Release; warm heal ring "
                   "spreads along the floor", sfx="pole thud, cloth snap, low choir note",
                   cam="none", skill="Banner of the Last Light"))
    start = P(root=(-0.3, -4, 0, 0), R=reach((1.1, -0.5, -0.6), hint="D+R", t="F+.6U"), L=grip2(1.2))
    a.key(0.0, start, "out")
    lift = P(root=(0.0, 4, 0, 0), chest=(6, 0, 0), R=reach((0.4, 0.9, -1.0), hint="R+D", t="U+.03F"),
             L=grip2(-1.0, hint="L+D"), feet="square")
    a.key(0.38, lift, "in")
    plant = P(root=(-0.7, -12, 0, 0), chest=(-12, 0, 0), R=reach((0.35, 0.75, -1.2), hint="R+D", t="U+.02F"),
              L=grip2(0.9, hint="L+D"), feet="square")
    a.key(0.5, plant, "out", lag=0.03).release(0.5).vfx_(0.5, "BannerUnfurl")
    a.hold(0.8, "io")
    a.key(1.1, P(root=(-0.25, -14, 0, 0), chest=(-12, 0, 0), look=(0, -20), R=reach((0.35, 0.75, -1.0), hint="R+D",
                 t="U+.02F"), L=arm("D+.1L", "R+.3U", 40), feet="fwd"), "io")
    a.key(1.5, P(start, feet="fwd"), "io")


def unbreakable_wall():
    a = C.add(Anim("Knight", "Knight_Unbreakable_Wall", 0.6, "sword_shield", "reaction", mask="upper",
                   priority="Action2", desc="Unbreakable Wall (Bulwark capstone) proc overlay: the hit that would "
                   "break posture rocks the shield back, then the knight shoves it forward and the posture damage "
                   "is reflected. Plays over block/locomotion.",
                   vfx="shield face flashes amber, then a bronze shock ring pushes outward (Release = reflect)",
                   sfx="deep gong + iron scrape", cam="2-frame hit-stop on the proc", skill="Unbreakable Wall"))
    g = P(chest=(-3, -14, 0), R=SWORD_AT_HIP, L=SHIELD_GUARD)
    a.key(0.0, g, "out")
    rock = P(chest=(8, 4, 0), R=reach((1.3, -0.2, -0.6), hint="D+R", t="U+.5F"), L=arm("D+.15L", "R", 135))
    a.key(0.07, rock, "const").key(0.12, rock, "in")
    a.key(0.24, P(chest=(-8, -26, 0), R=SWORD_AT_HIP, L=SHIELD_PUSH), "out", lag=0.02)
    a.release(0.12).vfx_(0.07, "ShieldFlash").vfx_(0.12, "PostureReflect")
    a.key(0.6, g, "io")


def guardians_vow():
    a = C.add(Anim("Knight", "Knight_Guardians_Vow", 1.0, "sword_shield", "medium", mask="upper",
                   desc="Guardian's Vow (Oath capstone): a knight's salute, sword hilt to the chin and blade "
                   "vertical, then the sword sweeps out to point at the linked ally (Release = link).",
                   vfx="thin amber oath-thread from the sword tip to the ally, staying as a faint chain while linked",
                   sfx="soft bell tone", cam="none", skill="Guardian's Vow"))
    g = P(chest=(-3, -14, 0), R=SWORD_AT_HIP, L=SHIELD_GUARD)
    a.key(0.0, g, "out")
    salute = P(chest=(2, 0, 0), look=(0, 5), R=reach((0.3, 1.1, -0.9), hint="R+D", t="U"), L=SHIELD_GUARD)
    a.key(0.2, salute, "in")
    a.key(0.3, P(chest=(-2, 18, 0), R=arm("F+.6L+.1U", "U", 10, "F+.6L+.1U"), L=SHIELD_GUARD), "out", lag=0.02)
    a.release(0.3).vfx_(0.3, "OathThread")
    a.hold(0.55, "io")
    a.key(1.0, g, "io")


def judgment_light():
    a = C.add(Anim("Knight", "Knight_Judgment_Light", 1.6, "sword_shield", "heavy", feet="fwd",
                   desc="Judgment Light (Paladin evolution skill): sword raised straight to the sky with the shield "
                   "braced, then the knight drops to one knee and drives the sword point into the ground; the "
                   "pillar of light falls on the target area on Release (heals allies, burns enemies).",
                   vfx="white-gold pillar from the sky on the target spot, amber sparks running from the sword "
                   "into the floor", sfx="rising choir, sword ring, deep bell on Release",
                   cam="slight tilt up during the raise, 3-frame shake on Release", skill="Judgment Light"))
    a.key(0.0, GUARD, "out")
    raise_ = P(root=(-0.1, 4, 0, 0), chest=(8, 0, 0), look=(0, 25), R=arm("U+.15R", "B", 5, "U"),
               L=SHIELD_GUARD, feet="square")
    a.key(0.42, raise_, "in")
    kneel = P(root=(-1.35, -6, 0, 0), chest=(-8, 0, 0), look=(0, -15),
              R=reach((0.45, 0.55, -1.1), hint="R+D", t=ground("sword", "F+.1R", -3.2)), L=SHIELD_GUARD, feet="kneel")
    a.key(0.56, kneel, "out", lag=0.03).release(0.56).hit(0.56, 0.7).vfx_(0.56, "JudgmentPillar")
    a.hold(1.0, "io")
    a.key(1.6, P(GUARD, feet="kneel"), "io")
    a.embed = 0.45


def dread_aura():
    a = C.add(Anim("Knight", "Knight_Dread_Aura", 1.5, "greatsword", "heavy", feet="square",
                   desc="Dread Aura (Dread Knight evolution skill): the greatsword is swung point-down into the "
                   "floor in front, both hands stack on the pommel, the head bows and then lifts slowly to stare; "
                   "the aura spreads on Release (enemies near deal less and are slowed).",
                   vfx="ash-black smoke rolls out along the floor from the blade, dim amber ember eyes in it",
                   sfx="blade scrape into stone, low drone", cam="none", skill="Dread Aura"))
    a.key(0.0, P(root=(-0.3, -4, 0, 0), R=reach((0.45, -0.6, -0.9), hint="D+R", t="F+.9U"), L=grip2(-0.75),
                 feet="fwd"), "out")
    a.key(0.22, P(root=(-0.2, 2, 0, 0), chest=(6, 0, 0), R=reach((0.4, 0.9, -1.1), hint="R+D", t="F+.5D"),
                  L=grip2(0.0, hint="L+D")), "in")
    plant = P(root=(-0.45, -6, 0, 0), chest=(-6, 0, 0), look=(0, -30), R=reach((0.25, 0.05, -1.15), hint="R+D",
              t=ground("greatsword", "F", -3.1)), L=grip2(0.05, hint="L+D"))
    a.key(0.4, plant, "out").release(0.4).vfx_(0.4, "DreadSmoke")
    a.key(0.95, P(plant, root=(-0.35, -2, 0, 0), chest=(2, 0, 0), look=(0, 0)), "io")
    a.key(1.5, P(plant, root=(-0.35, -2, 0, 0), chest=(2, 0, 0), look=(0, 0)), "io")
    a.embed = 0.45


def aegis_of_stars():
    a = C.add(Anim("Knight", "Knight_Aegis_Of_Stars", 2.3, "sword_shield", "ultimate", style="God Tier",
                   feet="lfwd", desc="Aegis of Stars (Starborn Art): the knight kneels and lifts the shield to the "
                   "sky, holds it there (immense, still), then hauls it down and slams the rim into the floor; on "
                   "Release every ally within 20 studs shares the knight's damage reduction for 6 s.",
                   vfx="white-gold star-plates assemble above the raised shield during the hold, then drop into a "
                   "20-stud dome of starlight on Release; amber ash ring blown out along the floor",
                   sfx="rising choir and shield hum, silence for 2 frames, then a cathedral-bell slam",
                   cam="slow push-in during the hold, 3-frame hit-stop + strong shake on Release",
                   skill="Aegis of Stars"))
    a.key(0.0, GUARD, "out")
    lift = P(root=(-1.2, 2, -10, 0), chest=(10, -6, 0), look=(0, 35), R=reach((1.2, -0.1, -0.6), hint="D+R",
             t="U+.5F"), L=arm("U+.2L+.15F", "R+.2B", 40), feet="kneel")
    a.key(0.45, lift, "out")
    a.key(0.8, P(lift, root=(-1.15, 4, -10, 0), chest=(12, -6, 0)), "const")
    slam = P(root=(-1.45, -14, -14, 0), chest=(-14, -10, 0), look=(0, -10), R=reach((1.2, -0.2, -0.6), hint="D+R",
             t="U+.5F"), L=arm("D+.5L", "R+.2U", 100), feet="kneel")
    a.key(0.9, P(lift, root=(-1.15, 4, -10, 0), chest=(12, -6, 0)), "in")
    a.key(1.02, slam, "out", lag=0.02).release(1.02).hit(1.02, 1.12).vfx_(0.45, "StarPlates").vfx_(1.02, "AegisDome")
    a.hold(1.5, "io")
    a.key(2.3, P(GUARD, feet="kneel"), "io")
    a.embed = 0.3


def execution():
    a = C.add(Anim("Knight", "Knight_Execution", 1.9, "sword_shield", "heavy", feet="lfwd",
                   desc="Knight signature finisher (on an Exposed or downed target): a downward shield slam pins "
                   "the target, then the sword is flipped point-down and driven in beside the shield. No blood: "
                   "the finishing hit bursts into ash and ink.",
                   vfx="bronze ring on the shield pin, then a column of ash and ink sparks on the plunge",
                   sfx="shield crash, steel ring, quiet exhale", cam="3/4 low angle, hit-stop 3 frames on the plunge",
                   skill="Finisher"))
    a.key(0.0, GUARD, "out")
    rise = P(root=(-0.25, 4, 15, 0), chest=(8, 12, 0), R=SWORD_AT_HIP, L=arm("U+.3L+.2F", "R+.3F", 70))
    a.key(0.36, rise, "in")
    pin = P(root=(-1.1, -22, -10, 0), chest=(-20, -10, 0), R=reach((1.2, -0.1, -0.5), hint="D+R", t="U+.5F"),
            L=arm("F+.9D", "R+.4F", 60), feet="llunge")
    a.key(0.48, pin, "out", lag=0.02).hit(0.42, 0.52).vfx_(0.48, "ShieldPin")
    a.key(0.72, P(pin, root=(-0.9, -14, 0, 0), chest=(-8, 2, 0), R=reach((1.0, 0.7, -0.9), hint="R+D", t="F+.3U")), "io")
    flip = P(pin, root=(-0.8, -10, 4, 0), chest=(-4, 6, 0), R=reach((0.9, 1.4, -0.6), hint="R+B", t="D+.9F"))
    a.key(0.95, flip, "in")
    plunge = P(pin, root=(-1.25, -24, -4, 0), chest=(-22, -4, 0), R=reach((0.6, -0.4, -1.3), hint="R+B", t=ground("sword", "F", -2.5)))
    a.key(1.1, plunge, "out", lag=0.02).hit(1.03, 1.14).vfx_(1.1, "AshInkColumn")
    a.hold(1.4, "io")
    a.key(1.9, P(GUARD, feet="llunge"), "io")
    a.embed = 0.5


def build():
    for f in (idle, shield_bash, lance_charge, challenge, bastion, bastion_hold, earthsplitter, banner,
              unbreakable_wall, guardians_vow, judgment_light, dread_aura, aegis_of_stars, execution):
        f()
    C.skip("Juggernaut (Vanguard capstone)", "passive rule (no stagger while charging/slamming, CDR on charge hits); "
           "reuses Lance Charge / Earthsplitter")
    return C


if __name__ == "__main__":
    write_class(build())
