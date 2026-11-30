"""Gunslinger class skills (GDD 7, Gunslinger). Weapons: scrap musket, revolvers, blunderbuss, hand cannon.
Props: pistol / dual_pistol = revolvers; musket = scrap musket, and the stand-in for the hand cannon and harpoon gun
(FORMAT.md has no hand-cannon or blunderbuss prop)."""
from classes_common import *

C = ClassDef(
    "Gunslinger", "pistol (revolver tricks), dual_pistol (idle), musket (hand cannon, harpoon gun, Star Shell)",
    style_text="Loose, cocky and economical. The gunslinger leans back a little with the hips forward, revolvers "
    "hanging low and pointing at the floor ahead, the head tilted. Shots come from the hip or from a locked arm "
    "with almost no windup; the style is in the recoil and the flourish afterward (spins, a blown barrel, the "
    "holster). Heavy guns flip the attitude: a wide braced stance and a whole-body recoil.",
    rhythm="Draw-BANG-flourish. Revolver skills are light-band snaps with long, showy follow-through; cannon "
    "skills are heavy-band braces with big recoil recoveries.",
    silhouettes="Hip-fire with the off hand fanning the hammer; a revolver pointed straight up (Wanted); the "
    "braced hand cannon with the body thrown back (Cannon Shot, Star Shell); the coin arc above the head.",
    palette="Amber muzzle flash and grey powder smoke, sparks of ash on hits; Star Shell white-gold fragments.")

R_HIP = reach((1.25, -0.7, -0.55), hint="R+B", t="F+1.2D", u="F")
L_HIP = reach((-1.25, -0.7, -0.55), hint="L+B", t="F+1.2D", u="F")
LOOSE = P(root=(-0.2, 4, -8, 0), chest=(4, -6, 0), R=R_HIP, L=arm("D+.15L+.05B", "F", 20), feet="square")
CARRY = P(LOOSE, R=reach((1.0, -0.25, -0.8), hint="R+D", t="F+1.3U", u="B"), L=grip2(1.1, hint="L+D"))
HIPFIRE = reach((0.95, -0.35, -1.0), hint="R+D+B", t="F", u="U")
AIMED = arm("F+.03U+.02L", "U", 4, "F", "U")


def cannon(pt=(0.9, -0.45, -0.85), t="F+.08U"):
    return dict(R=reach(pt, hint="R+D+B", t=t, u="U"), L=grip2(1.5, hint="L+D"))


def idle():
    idle_loop(C, "Gunslinger_Stance_Idle", "dual_pistol", P(chest=(5, -6, 2), look=(-5, 0), R=R_HIP, L=L_HIP),
              dict(chest=(6, -4, 3), R=reach((1.27, -0.65, -0.58), hint="R+B", t="F+1.1D", u="F")), length=2.6,
              desc="Class style idle (upper body): leaning back a touch with the head tilted, both revolvers "
              "hanging low at the hips pointing at the floor ahead. Lazy breathing; the right gun taps the thigh.",
              sfx="spur jingle, a cylinder click now and then")


def fan_the_hammer():
    a = C.add(Anim("Gunslinger", "Gunslinger_Fan_The_Hammer", 1.0, "pistol", "light", mask="upper",
                   desc="Fan the Hammer (Quickdraw skill): the revolver snaps to the hip pointed at the target and "
                   "the off hand fans the hammer six times; each shot kicks the gun up a little. Six Releases.",
                   vfx="six amber muzzle flashes and a growing cloud of grey powder smoke", sfx="six rapid shots "
                   "with a ratcheting hammer", cam="tiny kick per shot", skill="Fan the Hammer"))
    base = P(chest=(4, -6, 0), R=R_HIP, L=arm("D+.15L+.05B", "F", 20))
    a.key(0.0, base, "out")
    up = reach((0.75, -0.05, -0.75), hint="L+D")
    down = reach((0.85, -0.3, -0.95), hint="L+D")
    a.key(0.12, P(chest=(-2, -10, 0), R=HIPFIRE, L=up), "out")
    t = 0.15
    for i in range(6):
        a.release(round(t, 3))
        a.key(t, P(chest=(-2, -10, 0), R=reach((0.95, -0.3, -1.0), hint="R+D+B", t="F+.18U", u="U"), L=down), "out")
        a.key(t + 0.04, P(chest=(-2, -10, 0), R=HIPFIRE, L=up), "in")
        t += 0.08
    a.vfx_(0.15, "MuzzleFlashes")
    a.key(1.0, base, "io")


def scrap_grenade():
    a = C.add(Anim("Gunslinger", "Gunslinger_Scrap_Grenade", 0.95, "pistol", "medium", mask="upper",
                   desc="Scrap Grenade (Demolition skill): the off hand plucks a grenade from the belt, the pin is "
                   "bitten out, and it is lobbed overhand in a high arc (a bouncing physics grenade). Upper body.",
                   vfx="scrap-can grenade in the left hand 0.08-0.3 s, sputtering fuse sparks", sfx="pin ping, "
                   "throw grunt", cam="none", skill="Scrap Grenade"))
    base = P(chest=(4, -6, 0), R=R_HIP, L=arm("D+.15L+.05B", "F", 20))
    a.key(0.0, base, "out")
    a.key(0.1, P(chest=(0, 10, 0), R=R_HIP, L=reach((-1.1, -0.6, 0.0), hint="L+B")), "io")
    a.key(0.18, P(chest=(4, 18, 0), look=(10, 5), R=R_HIP, L=reach((-0.2, 1.45, -0.6), hint="L+D")), "io")
    a.key(0.26, P(chest=(8, 22, 0), R=R_HIP, L=arm("U+.5B+.3L", "B", 60)), "in")
    a.key(0.34, P(chest=(-6, -12, 0), R=R_HIP, L=arm("F+.4U+.1L", "U", 15)), "out", lag=0.02).release(0.3)
    a.vfx_(0.08, "FuseSparks")
    a.key(0.95, base, "io")


def coin_toss():
    a = C.add(Anim("Gunslinger", "Gunslinger_Coin_Toss", 1.0, "pistol", "medium", mask="upper",
                   desc="Coin Toss (Trickshot skill): the left thumb flicks a coin up in front of the face, the "
                   "revolver tracks it up and shoots it; the bullet ricochets off the coin into the nearest enemy.",
                   vfx="spinning coin glint (VFX_CoinFlip), amber spark where it is hit and a ricochet line",
                   sfx="coin ting, shot, ricochet whine", cam="none", skill="Coin Toss"))
    base = P(chest=(4, -6, 0), R=R_HIP, L=arm("D+.15L+.05B", "F", 20))
    a.key(0.0, base, "out")
    a.key(0.1, P(chest=(2, 0, 0), R=R_HIP, L=reach((-0.3, 0.3, -1.0), hint="L+D")), "in")
    a.key(0.16, P(chest=(4, 0, 0), look=(0, 25), R=R_HIP, L=arm("F+.6U+.1L", "U", 30)), "out").vfx_(0.14, "CoinFlip")
    aim = P(chest=(10, -6, 0), look=(0, 30), R=arm("F+1.1U+.05L", "U", 4, "F+1.3U", "B"), L=arm("D+.2L", "F", 20))
    a.key(0.3, aim, "out").release(0.31).vfx_(0.31, "CoinRicochet")
    a.key(0.38, P(aim, R=arm("F+1.4U+.05L", "U", 20, "F+2U", "B")), "out")
    a.key(1.0, base, "io")


def twelve_paces():
    a = C.add(Anim("Gunslinger", "Gunslinger_Twelve_Paces", 1.2, "pistol", "medium", feet="square",
                   desc="Twelve Paces (Quickdraw skill): the gunslinger squares up side-on, the gun hand hovers over "
                   "the holster with the fingers twitching, then a lightning draw to a locked arm pointed at the "
                   "target marks the duel (5 s: bonus damage to them, half to everyone else).",
                   vfx="a thin amber duel line between the two; dust devil at the feet", sfx="wind whistle, a "
                   "single bell toll on Release", cam="brief letterbox bars", skill="Twelve Paces"))
    a.key(0.0, LOOSE, "out")
    hover = P(root=(-0.35, 0, -30, 0), chest=(0, -10, 0), look=(0, 0), feet="side",
              R=reach((1.35, -0.6, -0.1), hint="R+B", t="D+.5F", u="F"), L=arm("D+.3L+.1F", "F", 15))
    a.key(0.22, hover, "in")
    draw = P(hover, R=AIMED)
    a.key(0.3, draw, "out").release(0.3).vfx_(0.3, "DuelLine").sfx_(0.3, "Bell")
    a.hold(0.8, "io")
    a.key(1.2, P(LOOSE, feet="side"), "io")


def cannon_shot():
    a = C.add(Anim("Gunslinger", "Gunslinger_Cannon_Shot", 1.45, "musket", "heavy", feet="square",
                   desc="Cannon Shot (Demolition skill): the hand cannon comes up to the hip, the stance goes wide "
                   "and low and the body leans into it (the long brace is the tell); the shot smashes cover and "
                   "sends people flying, and the recoil throws the gunslinger back a step.",
                   vfx="huge amber muzzle blast, a smoke ring, and a visible cannonball trailing sparks",
                   sfx="fuse hiss, BOOM, debris", cam="strong shake + 2-frame hit-stop", skill="Cannon Shot"))
    a.key(0.0, CARRY, "out")
    brace = P(root=(-0.8, -10, -20, 0), chest=(-6, -10, 0), feet=((1.0, 0.35, -40, 0), (-1.0, -0.6, 10, 0)),
              **cannon((0.9, -0.4, -0.9), "F"))
    a.key(0.44, brace, "out").hold(0.48, "const")
    kick = P(brace, root=(-0.6, 10, -20, 0), chest=(10, -8, 0), look=(0, 5), **cannon((1.0, -0.1, -0.5), "F+.6U"))
    a.key(0.54, kick, "out").release(0.48).hit(0.48, 0.52).vfx_(0.48, "CannonBlast")
    a.key(0.9, P(brace, root=(-0.6, -2, -15, 0), chest=(0, -6, 0)), "io")
    a.key(1.45, P(CARRY, feet=((1.0, 0.35, -40, 0), (-1.0, -0.6, 10, 0))), "io")


def grapple_shot():
    a = C.add(Anim("Gunslinger", "Gunslinger_Grapple_Shot", 1.15, "musket", "medium", feet="square",
                   desc="Grapple Shot (Trickshot skill): the harpoon gun is snapped to the shoulder and fired "
                   "(Release), then the gunslinger yanks the line back with both arms (VFX_Pull) to pull the enemy "
                   "in, or is pulled to the wall (gameplay decides).", vfx="harpoon with a rattling chain; taut "
                   "chain line, sparks along it on the pull", sfx="thunk, chain zip, heave", cam="none",
                   skill="Grapple Shot"))
    a.key(0.0, CARRY, "out")
    aim = P(root=(-0.35, -2, -25, 0), chest=(-2, -10, 0), look=(0, 0), feet="side",
            **cannon((0.6, 0.75, -0.9), "F"))
    a.key(0.24, aim, "out").release(0.25).vfx_(0.25, "Harpoon")
    yank = P(root=(-0.6, 12, -35, 0), chest=(10, -15, 0), feet="side", **cannon((1.1, -0.1, 0.1), "F+.4U"))
    a.key(0.55, P(aim, root=(-0.4, -4, -25, 0)), "in")
    a.key(0.65, yank, "out").vfx_(0.6, "ChainPull")
    a.key(1.15, P(CARRY, feet="side"), "io")


def wanted():
    a = C.add(Anim("Gunslinger", "Gunslinger_Wanted", 1.3, "pistol", "medium", mask="upper",
                   desc="Wanted (Outlaw evolution skill): the revolver goes straight up and fires a flare (Release: "
                   "the strongest enemy nearby is marked for the whole server), then swings down to point at them.",
                   vfx="amber flare bursting into a WANTED-poster shape of ash over the target (no text)",
                   sfx="flare pop, distant bell", cam="none", skill="Wanted"))
    base = P(chest=(4, -6, 0), R=R_HIP, L=arm("D+.15L+.05B", "F", 20))
    a.key(0.0, base, "out")
    up = P(chest=(6, -4, 0), look=(0, 20), R=arm("U+.1R+.05F", "B", 10, "U", "B"), L=arm("D+.15L", "F", 20))
    a.key(0.28, up, "out").release(0.3).vfx_(0.3, "WantedFlare")
    a.key(0.4, P(up, R=arm("U+.1R+.15B", "B", 25, "U+.3B", "B")), "out")
    point = P(chest=(-2, -14, 0), look=(0, 0), R=AIMED, L=arm("D+.15L", "F", 20))
    a.key(0.72, point, "io").vfx_(0.72, "WantedMark")
    a.key(1.3, base, "io")


def artillery_call():
    a = C.add(Anim("Gunslinger", "Gunslinger_Artillery_Call", 1.4, "pistol", "heavy", feet="square",
                   desc="Artillery Call (Bombardier evolution skill): the off hand hurls a smoke canister onto the "
                   "target spot (Release: the spot is marked), then the revolver fires a signal shot into the air "
                   "(VFX_Signal) calling three cannon strikes onto it (gameplay times the strikes).",
                   vfx="red-amber marker smoke column on the spot; signal flare; three incoming shell whistles",
                   sfx="canister clank, signal pop, distant cannon thumps", cam="none", skill="Artillery Call"))
    a.key(0.0, LOOSE, "out")
    wind = P(root=(-0.35, 2, 25, 0), chest=(4, 20, 0), feet="square", R=R_HIP, L=arm("B+.6U+.3L", "U", 60))
    a.key(0.34, wind, "in")
    throw = P(root=(-0.5, -10, -15, 0), chest=(-6, -12, 0), feet="lfwd", R=R_HIP, L=arm("F+.3U+.05L", "U", 10))
    a.key(0.42, throw, "out", lag=0.02).release(0.38).vfx_(0.38, "MarkerSmoke")
    sig = P(throw, root=(-0.3, 4, -5, 0), chest=(6, -4, 0), look=(0, 20), R=arm("U+.1R", "B", 10, "U", "B"),
            L=arm("D+.2L", "F", 20))
    a.key(0.75, sig, "out").vfx_(0.75, "Signal")
    a.key(1.4, P(LOOSE, feet="lfwd"), "io")


def star_shell():
    a = C.add(Anim("Gunslinger", "Gunslinger_Star_Shell", 2.0, "musket", "ultimate", style="God Tier",
                   feet="square", desc="Star Shell (Starborn Art): the gunslinger kneels and shoulders the hand "
                   "cannon, holding absolutely still while starlight packs into the barrel (the long tell), then "
                   "fires a shell that bursts into a constellation of homing star fragments; the recoil rolls the "
                   "body back.", vfx="white-gold light spiralling into the muzzle; the shell blooms into a star "
                   "map of fragments that home in; ash sparks on every hit", sfx="rising whine, a crystalline BOOM, "
                   "twinkling impacts", cam="push-in during the hold, 3-frame hit-stop + shake on Release",
                   skill="Star Shell"))
    a.key(0.0, CARRY, "out")
    kneel = P(root=(-1.3, -6, -25, 0), chest=(-4, -12, 0), look=(0, 0), feet="kneel",
              **cannon((0.6, 0.75, -0.9), "F+.1U"))
    a.key(0.45, kneel, "io").key(0.8, P(kneel, root=(-1.32, -6, -25, 0)), "const")
    kick = P(kneel, root=(-1.15, 14, -25, 0), chest=(12, -10, 0), **cannon((0.8, 1.0, -0.4), "F+.9U"))
    a.key(0.88, kick, "out").release(0.84).hit(0.84, 0.9).vfx_(0.45, "StarCharge").vfx_(0.84, "StarShellBloom")
    a.key(1.4, P(kneel, root=(-1.2, -2, -25, 0)), "io")
    a.key(2.0, P(CARRY, feet="kneel"), "io")


def finisher():
    a = C.add(Anim("Gunslinger", "Gunslinger_Finisher_Last_Word", 1.9, "pistol", "medium", feet="square",
                   desc="Gunslinger signature finisher: a slow walk-up beat, the revolver lowered to the downed "
                   "target at arm's length, one shot, then a reverse spin of the revolver around the finger, a "
                   "blow across the barrel and the holster. No blood: the target bursts into ash.",
                   vfx="single amber muzzle flash, ash burst, a curl of smoke from the barrel on the blow",
                   sfx="hammer cock, shot, spin whirr, holster slap", cam="low angle over the target",
                   skill="Finisher"))
    a.key(0.0, LOOSE, "out")
    aim = P(root=(-0.4, -6, -10, 0), chest=(-8, -6, 0), look=(0, -25), feet="square",
            R=arm("F+.7D+.05L", "U", 6, "F+.8D", "U"), L=arm("D+.15L", "F", 20))
    a.key(0.25, aim, "io").hit(0.28, 0.34).release(0.28).vfx_(0.28, "AshBurst")
    a.key(0.36, P(aim, R=arm("F+.5D+.05L", "U", 20, "F+.2D", "U")), "out")
    spin1 = P(aim, root=(-0.3, 0, -5, 0), chest=(0, -4, 0), look=(0, 0), R=reach((1.2, 0.0, -0.9), hint="R+D", t="U+.2F", u="B"))
    spin2 = P(spin1, R=reach((1.2, 0.0, -0.9), hint="R+D", t="B+.3U", u="D"))
    spin3 = P(spin1, R=reach((1.2, 0.0, -0.9), hint="R+D", t="D+.2B", u="F"))
    a.key(0.7, spin1, "lin").key(0.8, spin2, "lin").key(0.9, spin3, "lin").key(1.0, spin1, "io")
    blow = P(spin1, look=(0, -5), R=reach((0.4, 1.2, -0.8), hint="R+D", t="U+.1L", u="B"))
    a.key(1.25, blow, "io").vfx_(1.25, "BarrelSmoke")
    a.key(1.9, LOOSE, "io")


def build():
    for f in (idle, fan_the_hammer, scrap_grenade, coin_toss, twelve_paces, cannon_shot, grapple_shot, wanted,
              artillery_call, star_shell, finisher):
        f()
    C.skip("Last Bullet (Quickdraw capstone)", "passive crit rule")
    C.skip("Chain Reaction (Demolition capstone)", "passive explosion rule")
    C.skip("Impossible Shot (Trickshot capstone)", "passive rule on ricochet shots; uses the normal shot")
    return C


if __name__ == "__main__":
    write_class(build())
