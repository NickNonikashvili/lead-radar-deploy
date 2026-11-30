"""Fable constellations, Chronicle Pages VII-XII: The Snow Queen, The Headless Horseman, The Pied Piper,
Rip Van Winkle, The Kitsune, The Little Match Girl.  Run through const_fable_build.py."""
from const_fable_lib import *

STANCE = dict(mask="upper", priority="Action2", loop=True, kind="Stance")


# ================================================================================================ THE SNOW QUEEN
def snow_queen():
    c = Constellation(
        "The Snow Queen", "The Mirror Shard", "Ice control, ricochets",
        "Regal and cold. Upright spine, chin high, elbows soft, wrists leading every gesture like a dancer. She "
        "never hurries: slow, gliding ease-in-out curves, and her casts are elegant flicks and sweeps rather than "
        "throws. Frost-white silver-blue with mirror glints.",
        [("Passive", "Splinter: hits apply Splinter; at 3 stacks the target's screen frosts and their feet lose grip for 2 s. (No action.)"),
         ("Ability 1", "Mirror Shards: a fan of shards that ricochet off walls and floors."),
         ("Ability 2", "Frozen Lake: freeze a wide area to zero friction; thrown enemies slam into walls."),
         ("Ability 3", "Ice Palace: raise destructible ice walls."),
         ("Ability 4", "Forget-Me: a hit that puts the target's last-used ability back on full cooldown.")],
        "Fire melts her walls and lake. Forget-Me is a slow projectile; bait it before using your big ability.",
        weapon_note="`none` (bare-handed sorcery).",
        counter_notes="Forget_Me has a 0.45 s blown-kiss wind-up and launches a slow, glinting shard: easy to read "
                      "and sidestep. Frozen_Lake kneels for 0.55 s before the ice spreads.")
    QB = P(T(4, 0, 0), H(8, 0, -4), rA(40, 10, 80, hand=(-20, 0, 0)), lA(10, 15, 25), stand(y=0.0, w=0.08))
    QU = upper(QB)

    a = c.new("Style", "Style_Stance", 3.6, **STANCE,
              desc="Regal overlay: upright with the chin high, one hand raised at the waist palm-up turning slowly, "
                   "the other hanging gracefully.", vfx="Snowflakes form and melt above the raised palm.", sfx="Faint chimes.")
    seq(a, (0, QU), (1.8, P(T(5, 4, 0), H(9, -4, 4), rA(45, 12, 85, hand=(-30, 0, 15)), lA(12, 18, 28))))

    a = c.new("Style", "Style_Flourish", 1.9, phases=(0.6, 1.3),
              desc="Twirls a hand overhead in a slow spiral, brings the palm to her lips and blows frost across it "
                   "with a cold half-smile.", vfx="A spiral of frost and a puff of glittering mirror dust.", sfx="Icy breath.")
    seq(a, (0, QB), (0.6, P(T(6, 0, 0), H(15, 0, 0), rD(0.3, 1, 0.1, 40, 0, (-30, 0, 0)), lA(10, 25, 30), stand(y=0.15, w=0.08))),
        (1.0, P(T(0, 0, 0), H(0, 0, -6), rD(-0.2, 0.1, 1, 110, 30, (-30, 0, 0)), lA(10, 20, 25), stand(y=0.05, w=0.08)), "Out"),
        (1.3, P(T(-3, 0, 0), H(-2, 0, -6), rD(-0.1, 0.1, 1, 95, 30, (-40, 0, 0)), lA(10, 20, 25), stand(y=0.0, w=0.08))), (1.9, QB))
    a.m(1.0, "VFX_FrostBreath", "SFX_IcyBreath")

    a = c.new("Ability 1", "Mirror_Shards", 0.85, mask="upper", phases=(0.28, 0.45),
              desc="Upper-body: the casting hand draws back to the opposite shoulder, then sweeps out in a backhand "
                   "fan; the torso turns with it.",
              tell="0.28 s backhand draw; the fan leaves from her hand's arc, so the shards' spread matches the sweep.",
              vfx="Fan of mirror shards with silver-blue edges, bright glints on every ricochet.", sfx="Glass chime fan.")
    seq(a, (0, QU), (0.28, P(T(0, 30, 0), H(8, -20, 0), rD(-0.6, 0.2, 0.7, 100, 30), lA(10, 20, 30)), "In"),
        (0.36, P(T(-4, -25, 0), H(6, 10, 0), rD(1, 0.1, 0.6, 10, 0, (-20, 0, 0)), lA(10, 25, 30)), "Out"),
        (0.45, P(T(-4, -32, 0), H(6, 12, 0), rD(1, 0.0, 0.1, 15), lA(10, 25, 30))), (0.85, QU))
    a.m(0.36, "Release", "VFX_MirrorFan", "SFX_GlassChime")

    a = c.new("Ability 2", "Frozen_Lake", 1.4, phases=(0.55, 0.65),
              desc="Raises both arms, then dips into a deep, graceful curtsy-kneel and lays both palms flat on the "
                   "ground; rises as the ice spreads.",
              tell="0.55 s rise-and-kneel before the freeze. Fire melts it.",
              vfx="Ice spreads from her palms in a mirror-glass disc with frost-fern edges.", sfx="Cracking hush.")
    kneel = P(legs(y=-1.0, rf=0.9, lf=-1.0, ll=0.1), T(-30, 0, 0), H(-15, 0, 0), bD(0.4, -1, 0.5, 5, 0, (-60, 0, 0)))
    seq(a, (0, QB), (0.3, P(T(8, 0, 0), H(15, 0, 0), bD(0.6, 0.8, 0.3, 20), stand(y=0.15, w=0.1))),
        (0.55, kneel, "Out"), (0.9, add(kneel, P(H(10, 0, 0)))), (1.4, QB))
    a.m(0.6, "Release", "VFX_FrozenLake", "SFX_Freeze")

    a = c.new("Ability 3", "Ice_Palace", 1.3, phases=(0.45, 0.55),
              desc="Gathers low with palms down and crossed, then lifts both arms up and outward like raising a curtain; "
                   "she rises onto her toes as the walls grow.",
              vfx="Ice walls grow from the ground with mirror faces; silver-blue light inside them.", sfx="Deep grinding ice.")
    seq(a, (0, QB), (0.45, P(T(-12, 0, 0), H(-5, 0, 0), bD(-0.3, -0.8, 0.5, 30, 20, (-40, 0, 0)), stand(y=-0.4, w=0.12)), "In"),
        (0.6, P(T(8, 0, 0), H(20, 0, 0), bD(0.7, 0.9, 0.2, 15, 0, (30, 0, 0)), stand(y=0.25, w=0.12)), "Out"),
        (0.9, P(T(6, 0, 0), H(15, 0, 0), bD(0.75, 0.85, 0.2, 20, 0, (30, 0, 0)), stand(y=0.2, w=0.12))), (1.3, QB))
    a.m(0.55, "Release", "VFX_IceWalls", "SFX_IceGrind")

    a = c.new("Ability 4", "Forget_Me", 1.1, mask="upper", phases=(0.45, 0.55),
              desc="Upper-body: two fingers to her lips, then opens the hand toward the target and blows a kiss "
                   "that becomes a slow mirror shard.",
              tell="0.45 s blown-kiss wind-up; the shard is slow and glints. Bait it, then use your big ability.",
              vfx="A single heart-shaped mirror shard drifting forward with a frost trail.", sfx="Whispered 'forget'.")
    seq(a, (0, QU), (0.45, P(T(2, 0, 0), H(5, 0, -4), mouth("R"), lA(10, 20, 25)), "In"),
        (0.55, P(T(-6, 0, 0), H(2, 0, 0), rD(0.2, 0.1, 1, 25, 0, (-30, 0, 0)), lA(10, 20, 25)), "Out"),
        (0.8, P(T(-4, 0, 0), H(4, 0, -4), rD(0.3, 0.0, 0.9, 35, 0, (-20, 0, 0)), lA(10, 20, 25))), (1.1, QU))
    a.m(0.55, "Release", "VFX_ForgetShard", "SFX_Whisper")
    return c


# ================================================================================================ THE HEADLESS HORSEMAN
def headless_horseman():
    c = Constellation(
        "The Headless Horseman", "The Rider Without a Name", "Mounted terror",
        "A ghost on parade: stiff, upright rider posture even on foot, sabre held low, the free arm cradling a "
        "jack-o'-lantern at the hip. The head twitches in small wrong tilts (it isn't really there). Mounted "
        "moves are big, sweeping cavalry arcs.",
        [("Passive", "Headless: no head hitbox, no headshot bonus against you, lock-on slides off. (No action; the "
                     "head is hidden by a smoke-collar VFX, the Head joint still animates for tilts.)"),
         ("Ability 1", "Nightmare Steed: summon a spectral horse and fight from the saddle."),
         ("Ability 2", "Jack-o'-Lantern: hurl a flaming pumpkin head that bursts into fire."),
         ("Ability 3", "Ride Through: a charge that passes through enemies and terrifies them (next action delayed)."),
         ("Ability 4", "The Bridge: raise a spectral bridge across any gap; allies cross fast, enemies are slowed.")],
        "Kill the horse first; on foot he's ordinary. The pumpkin has a long arc; watch for its shadow.",
        weapon="sword", weapon_note="`sword` (a cavalry sabre). The pumpkin is a left-hand accessory.",
        model_notes="The Nightmare Steed is a creature model (creatures team); the rider welds to its saddle and "
                    "plays Nightmare_Steed_Ride / _Slash. Jack_O_Lantern and Ride_Through are upper-mask so they "
                    "work mounted or on foot.",
        counter_notes="Jack_O_Lantern winds back for 0.42 s and throws a high lob: its shadow tracks the landing "
                      "spot for the whole flight.")
    HB = P(T(2, 0, 0), H(0, 0, 6), rA(15, 12, 20), lD(0.2, -0.6, 0.6, 85, 40), stand(y=-0.05, w=0.12))
    HU = upper(HB)
    SEAT = lambda y=0.0, tx=-5: P(legs(y=y, rfree=(75, 30, -95, 15), lfree=(75, 30, -95, 15)), T(tx, 0, 0))

    a = c.new("Style", "Style_Stance", 3.0, **STANCE,
              desc="Stiff ghost-rider overlay: upright, sabre low, pumpkin cradled at the hip; the head gives two "
                   "small wrong twitches per loop.", vfx="Smoke-collar where the head should be.", sfx="Distant hooves.")
    seq(a, (0, HU), (1.0, P(HU, H(0, 0, 6)), "Constant"), (1.1, P(HU, H(4, 15, -10)), "InOut"),
        (2.0, P(HU, H(0, 0, 6)), "Constant"), (2.1, P(HU, H(-6, -10, 14)), "InOut"))

    a = c.new("Style", "Style_Flourish", 1.8, phases=(0.5, 1.2),
              desc="Raises the sabre high and the pumpkin higher, head tilted back in a silent laugh, then sweeps "
                   "both down in a mocking salute.", vfx="The pumpkin's grin flares silver-blue.", sfx="Hollow laugh.")
    seq(a, (0, HB), (0.5, P(T(8, 0, 0), H(20, 0, -15), rA(160, 25, 20), lD(0.4, 1, 0.2, 30), stand(y=0.1, w=0.15)), "Out"),
        (0.9, P(T(6, 0, 0), H(25, 0, 15), rA(165, 25, 15), lD(0.45, 1, 0.2, 25), stand(y=0.1, w=0.15))),
        (1.2, P(T(-15, 0, 0), H(-15, 0, 0), rA(40, 40, 10, hand=(-50, 0, 0)), lD(0.2, -0.6, 0.6, 85, 40), stand(y=-0.2, w=0.15)), "Out"),
        (1.8, HB))
    a.m(0.5, "SFX_Laugh")

    a = c.new("Ability 1", "Nightmare_Steed", 1.3, phases=(0.5, 0.9),
              desc="Raises the sabre to call the horse, then springs up and swings into the saddle (ends in the seat).",
              tell="The horse materialises at Release: a big target. Kill it first.",
              vfx="Spectral horse made of ink smoke with silver-blue fire eyes rises from the ground.",
              sfx="Neigh; hooves striking stone.")
    seq(a, (0, HB), (0.5, P(T(6, 0, 0), H(15, 0, 0), rA(170, 15, 10), lD(0.2, -0.6, 0.6, 85, 40), stand(y=0.05, w=0.15)), "In"),
        (0.7, P(T(-15, 0, 0), H(0, 0, 0), rA(60, 30, 40), lA(30, 25, 30), air(y=1.4, r=(90, 35, -90, 10), l=(20, 10, -40, 10)))),
        (0.9, P(SEAT(), H(5, 0, 0), rA(40, 25, 50), lA(40, 15, 70)), "Out"),
        (1.3, P(SEAT(), H(0, 0, 6), rA(30, 20, 40), lA(40, 15, 70))))
    a.m(0.5, "Release", "VFX_Steed", "SFX_Neigh").m(0.9, "VFX_Mount")

    a = c.new("Ability 1", "Nightmare_Steed_Ride", 0.8, loop=True,
              desc="Saddle loop (gallop): legs astride, torso rocking to the stride, sabre held up and back, reins in "
                   "the free hand.", vfx="Ink-smoke hoofprints.", sfx="Gallop loop.")
    ride = lambda y, tx, ry: P(SEAT(y, tx), H(-tx * 0.5, 0, 6), rA(60, 25, 70, tw=-20), lA(45, 10, 80, hand=(ry, 0, 0)))
    seq(a, (0, ride(0.0, -8, 0)), (0.4, ride(0.25, 2, 20)))

    a = c.new("Ability 1", "Nightmare_Steed_Slash", 0.95, phases=(0.32, 0.5),
              desc="Mounted attack: leans out over the right side and brings the sabre down in a long cavalry cut.",
              tell="0.32 s lean and raised sabre on his right side; stay on the horse's left.",
              vfx="Silver-blue crescent trail.", sfx="Whoosh; ghost shriek.")
    seq(a, (0, ride(0.0, -8, 0)), (0.32, P(SEAT(0.1, 0), T(0, -20, -15), H(0, 20, 6), rA(160, 50, 30), lA(45, 10, 80)), "In"),
        (0.42, P(SEAT(-0.05, -15), T(-15, 15, -25), H(-10, 0, 0), rA(50, 70, 5, hand=(-40, 0, 0)), lA(45, 10, 80)), "Out"),
        (0.5, P(SEAT(-0.05, -18), T(-18, 25, -25), H(-10, -5, 0), rA(20, 60, 5, hand=(-40, 0, 0)), lA(45, 10, 80))),
        (0.95, ride(0.0, -8, 0)))
    a.m(0.36, "HitStart").m(0.5, "HitEnd")

    a = c.new("Ability 2", "Jack_O_Lantern", 1.1, mask="upper", phases=(0.42, 0.5),
              desc="Upper-body (mounted or on foot): swings the pumpkin back low behind the hip, then hurls it in a "
                   "high overhand lob.",
              tell="0.42 s wind-back; the pumpkin flies on a high arc and its shadow grows on the landing spot.",
              vfx="Flaming pumpkin with a silver-blue grin; bursts into fire and paper embers.", sfx="Cackle; whoosh; burst.")
    seq(a, (0, HU), (0.42, P(T(10, 25, 0), H(0, -10, 6), rA(15, 15, 20), lD(0.4, -0.3, -0.8, 30)), "In"),
        (0.5, P(T(-8, -15, 0), H(5, 5, 0), rA(10, 20, 20), lD(0.2, 0.9, 0.5, 10)), "Out"),
        (0.7, P(T(-12, -20, 0), H(5, 5, 0), rA(10, 20, 20), lD(0.1, 0.4, 0.9, 20))), (1.1, HU))
    a.m(0.5, "Release", "VFX_Pumpkin")

    a = c.new("Ability 3", "Ride_Through", 1.2, mask="upper", phases=(0.3, 0.95),
              desc="Upper-body charge (mounted or on foot): hunches low over the sabre held forward like a lance, "
                   "head down, and holds it through the pass.",
              tell="The low lance pose and screaming smoke; it passes through, so dodge sideways, not back.",
              vfx="He and the horse go ghost-transparent; enemies passed through get a terror ink-spatter icon.",
              sfx="Scream on the wind.")
    lance = P(T(-30, 0, 0), H(15, 0, 6), rD(0.15, -0.1, 1, 5, 0, (-80, 0, 0)), lD(0.2, -0.3, 0.8, 60))
    seq(a, (0, HU), (0.3, lance, "Out"), (0.95, add(lance, P(T(-4, 0, 0)))), (1.2, HU))
    a.m(0.3, "Release", "HitStart").m(0.95, "HitEnd")

    a = c.new("Ability 4", "The_Bridge", 1.1, phases=(0.45, 0.55),
              desc="Levels the sabre across the gap, then sweeps it up and over as the bridge unrolls.",
              vfx="A bridge of ink-wood planks unrolls like a scroll, edged with silver-blue lanterns.", sfx="Creaking planks.")
    seq(a, (0, HB), (0.45, P(T(-5, 0, 0), H(0, 0, 6), rA(90, 20, 0, hand=(-80, 0, 0)), lD(0.2, -0.6, 0.6, 85, 40), legs(y=-0.2, w=0.15, rf=0.4)), "In"),
        (0.6, P(T(8, 0, 0), H(15, 0, 6), rA(150, 25, 10, hand=(-60, 0, 0)), lD(0.2, -0.6, 0.6, 85, 40), legs(y=-0.1, w=0.15, rf=0.4)), "Out"),
        (1.1, HB))
    a.m(0.55, "Release", "VFX_Bridge")
    return c


# ================================================================================================ THE PIED PIPER
def pied_piper():
    c = Constellation(
        "The Pied Piper", "The Debt Unpaid", "Summoner, music, crowd control",
        "A jaunty, sinister showman. Everything moves on a 120 BPM beat (0.5 s): head bobs, shoulder sways, and "
        "every cast's Release lands on a beat from the cast start, so the Tune passive's 'on the beat' window is "
        "readable in his body. Playing pose: pipe at the lips, elbows up and out, swaying.",
        [("Passive", "Tune: abilities follow a hidden rhythm; casting on the beat makes them 30% stronger. (No separate "
                     "action: the stance bobs on the beat and the weapon pulses.)"),
         ("Ability 1", "Rat Swarm: a stream of rats that deals damage over time and blocks vision."),
         ("Ability 2", "Lure: play a tune; enemies within 15 studs are pulled toward you for 3 s. Moving away resists."),
         ("Ability 3", "Dance: enemies hit are forced to dance for 1 s. Long cooldown."),
         ("Ability 4", "Through the Mountain: open a temporary tunnel through any wall or terrain up to 20 studs thick.")],
        "Fire scatters rats. Fight him with loud weapons: musket shots and explosions throw off his rhythm.",
        weapon_note="`none`: the pipe is a hand accessory held at the lips (no standard prop fits).",
        model_notes="Rats are a swarm creature (creatures team).",
        counter_notes="Dance has a 0.45 s rising-trill wind-up (pipe tipped up, up on the toes). Lure is a 3 s "
                      "upper-body loop of slow swaying: he can walk backwards but not attack while it plays.")
    PB = P(T(-2, 0, 0), H(0, 0, 0), rA(20, 10, 60, hand=(-20, 0, 0)), lA(5, 10, 20), stand(y=-0.05, w=0.12))
    PU = upper(PB)
    PLAY = lambda tx=0, ty=0, tz=0, hx=10, hz=0: P(T(tx, ty, tz), H(hx, 0, hz), rD(-0.5, -0.15, 0.6, 80, 45, (-20, 0, 0)),
                                                   lD(-0.25, -0.2, 0.7, 85, 45, (-20, 0, 0)))

    a = c.new("Style", "Style_Stance", 2.0, **STANCE,
              desc="Showman overlay on the 0.5 s beat: twirls the pipe between the fingers, head bobbing on every "
                   "beat and shoulders swaying every two.", vfx="The pipe pulses silver-blue on each beat (Tune).",
              sfx="Faint hummed tune.")
    bob = lambda t, hx, tz, hr: (t, P(T(-2, 0, tz), H(hx, 0, -tz), rA(20, 10, 60, hand=(-20, hr, 0)), lA(5, 10, 20)))
    seq(a, bob(0, 0, 3, 0), bob(0.25, -8, 3, 40), bob(0.5, 0, 0, 80), bob(0.75, -8, -3, 120), bob(1.0, 0, -3, 80),
        bob(1.25, -8, -3, 40), bob(1.5, 0, 0, 0), bob(1.75, -8, 3, -20))
    a.m(0, "VFX_BeatPulse").m(0.5, "VFX_BeatPulse").m(1.0, "VFX_BeatPulse").m(1.5, "VFX_BeatPulse")

    a = c.new("Style", "Style_Flourish", 2.0, phases=(0.5, 1.5),
              desc="A mocking courtly bow: sweeps the pipe out wide, bends low with one foot drawn back, holds, and "
                   "rises with a pipe twirl, all on the beat.", vfx="Paper rats bow with him.", sfx="Three-note trill.")
    seq(a, (0, PB), (0.5, P(T(-5, 0, 0), H(5, 0, 0), rD(1, 0.2, 0.3, 10, 0, (-20, 0, 0)), lA(10, 20, 30), stand(y=0.05, w=0.12))),
        (1.0, P(T(-45, 0, 0), H(-10, 0, 0), rD(1, -0.3, -0.2, 10), chest("L"), legs(y=-0.4, w=0.15, lf=-0.7)), "InOut"),
        (1.5, P(T(-40, 0, 0), H(-5, 0, 0), rD(1, -0.35, -0.25, 10), chest("L"), legs(y=-0.42, w=0.15, lf=-0.7)), "InOut"),
        (2.0, PB))
    a.m(1.5, "SFX_Trill")

    a = c.new("Ability 1", "Rat_Swarm", 1.5, mask="upper", phases=(0.5, 1.3),
              desc="Upper-body: lifts the pipe and plays a fast trill, leaning in and sweeping the torso side to side "
                   "to aim the stream; Release on the first beat.",
              tell="The trill and the sweeping lean show where the stream goes. Fire scatters it.",
              vfx="A stream of ink-and-paper rats pours from the pipe's bell direction; swarming silhouettes block vision.",
              sfx="Shrill trill; squeaking flood.")
    seq(a, (0, PU), (0.5, PLAY(-5, 0, 0, 10), "In"), (0.75, PLAY(-15, 20, 3, 5)), (1.0, PLAY(-15, -20, -3, 5)),
        (1.3, PLAY(-10, 0, 0, 8)), (1.5, PU))
    a.m(0.5, "Release", "VFX_RatStream", "SFX_Trill")

    lure = lambda tz, ty: P(T(4, ty, tz), H(15, 0, -tz), rD(-0.5, -0.1, 0.6, 80, 45, (-20, 0, 0)),
                            lD(-0.25, -0.15, 0.7, 85, 45, (-20, 0, 0)))
    a = c.new("Ability 2", "Lure", 3.2, mask="upper", phases=(0.5, 3.0),
              desc="Upper-body, 3 s: plays a slow sweet tune leaning back slightly, swaying on every beat; the "
                   "upper-body mask lets him walk backwards while it plays.",
              tell="Swaying pipe pose for the full 3 s; walk away from him to resist the pull.",
              vfx="Silver-blue musical notes drift outward and hook onto enemies within 15 studs.", sfx="Sweet, eerie melody.")
    seq(a, (0, PU), (0.5, lure(0, 0)), (1.0, lure(6, 8)), (1.5, lure(-6, -8)), (2.0, lure(6, 8)), (2.5, lure(-6, -8)),
        (3.0, lure(0, 0)), (3.2, PU))
    a.m(0.5, "Release", "VFX_LureNotes")

    a = c.new("Ability 3", "Dance", 1.3, phases=(0.45, 0.6),
              desc="Tips the pipe up and rises on the toes for a rising trill, then hits a sharp high note with a "
                   "kick-step jig.",
              tell="0.45 s rising trill with the pipe tipped up. Long cooldown: once it's spent, close in.",
              vfx="A ring of silver-blue notes snaps outward; dancers get paper-cutout jig feet.", sfx="Rising trill, sharp note.")
    seq(a, (0, PB), (0.45, P(PLAY(10, 0, 0, 25), stand(y=0.2, w=0.1)), "In"),
        (0.55, P(PLAY(-8, 0, 0, 5), legs(y=0.0, w=0.12, rfree=(50, 5, -60, -20))), "Out"),
        (0.8, P(PLAY(-4, 10, 4, 5), legs(y=-0.1, w=0.12, lfree=(45, 5, -60, -20)))),
        (1.0, P(PLAY(-4, -10, -4, 5), stand(y=-0.05, w=0.12))), (1.3, PB))
    a.m(0.55, "Release", "HitStart", "SFX_HighNote").m(0.6, "HitEnd")

    a = c.new("Ability 4", "Through_The_Mountain", 1.4, phases=(0.6, 0.7),
              desc="Plays a low phrase at the wall, then presses the free palm against it and leans in as the rock "
                   "opens.", vfx="The wall peels back like a pop-up book page into a silver-lit tunnel.", sfx="Low "
              "phrase; rumbling stone.")
    seq(a, (0, PB), (0.5, P(PLAY(-5, 0, 0, 5), stand(y=-0.05, w=0.12))),
        (0.6, P(T(-10, 0, 0), H(0, 0, 0), rA(20, 15, 60, hand=(-20, 0, 0)), lD(0.0, 0.2, 1, 15, 0, (-70, 0, 0)), legs(y=-0.3, w=0.15, rf=-0.4, lf=0.5)), "Out"),
        (1.0, P(T(-14, 0, 0), H(0, 0, 0), rA(20, 15, 60, hand=(-20, 0, 0)), lD(0.0, 0.2, 1, 25, 0, (-70, 0, 0)), legs(y=-0.35, w=0.15, rf=-0.4, lf=0.5))),
        (1.4, PB))
    a.m(0.7, "Release", "VFX_Tunnel", "SFX_Rumble")
    return c


# ================================================================================================ RIP VAN WINKLE
def rip_van_winkle():
    c = Constellation(
        "Rip Van Winkle", "The Long Sleeper", "Time manipulation",
        "Drowsy and loose. Slumped shoulders, a head that keeps nodding off and jerking awake, a hand forever "
        "stroking a long beard. When he does move it's with a surprising old-timer's flourish (a bowler's lunge, "
        "a snap of the fingers). Time powers ripple like old film.",
        [("Passive", "Twenty Years: standing still for 30 s fully heals; first attack after moving deals 40% more."),
         ("Ability 1", "Ninepins: bowl a thundering ball that knocks enemies down like pins, with real chain physics."),
         ("Ability 2", "The Flagon: drink and fall asleep for 2 s, invulnerable; wake with all cooldowns halved."),
         ("Ability 3", "Long Beard: an aging aura; enemies within 10 studs move 20% slower."),
         ("Ability 4", "Changed World: swap places with a target and spin their camera.")],
        "Pressure him constantly so he never gets 30 s of stillness. Interrupt The Flagon's wake-up with a grab.",
        weapon_note="`none` (the flagon and the ninepin ball are hand accessories).",
        counter_notes="The_Flagon: i-frames exactly 0.6-2.6 s (the GDD's 2 s), then a 0.6 s yawn-and-stretch with no "
                      "i-frames: the grab window. Passive_Doze makes the 30 s stillness obvious from range.")
    RB = P(T(-8, 0, 0), H(-6, 0, 0), bA(5, 8, 15), stand(y=-0.1, w=0.1))
    RU = upper(RB)
    BEARD = lambda el: aim("L", -0.3, -0.5, 0.7, el, 50, (0, 0, 0))

    a = c.new("Style", "Style_Stance", 3.6, **STANCE,
              desc="Drowsy overlay: slumped, stroking his beard; the head slowly nods off and jerks back up once per loop.",
              sfx="Mumble and a snort on the jerk.")
    seq(a, (0, P(T(-8, 0, 0), H(-6, 0, 0), BEARD(110), rA(5, 8, 15))), (1.2, P(T(-9, 0, 0), H(-8, 0, 0), BEARD(85), rA(5, 8, 15))),
        (2.6, P(T(-14, 0, 0), H(-35, 0, 8), BEARD(80), rA(3, 8, 12)), "Out"),
        (2.8, P(T(-6, 0, 0), H(2, 0, 0), BEARD(110), rA(5, 8, 15))))
    a.m(2.8, "SFX_Snort")

    a = c.new("Style", "Style_Flourish", 2.2, phases=(0.6, 1.4),
              desc="A huge yawn and full-body stretch (arms overhead, back arched, up on the toes), then scratches his "
                   "beard and blinks at the world.", vfx="Dust and cobwebs puff off his shoulders.", sfx="Yawn.")
    seq(a, (0, RB), (0.6, P(T(15, 0, 0), H(30, 0, 0), bD(0.3, 1, 0.1, 20), stand(y=0.2, w=0.1)), "InOut"),
        (1.1, P(T(18, 0, -5), H(25, 0, 8), bD(0.4, 1, 0.0, 15), stand(y=0.25, w=0.1))),
        (1.6, P(T(-4, 0, 0), H(-5, 15, 0), BEARD(100), rA(5, 8, 15), stand(y=-0.1, w=0.1)), "Out"), (2.2, RB))
    a.m(0.6, "SFX_Yawn", "VFX_DustPuff")

    DOZE = lambda hx, tx, y: P(T(tx, 0, 0), H(hx, 0, 5), BEARD(70), rA(3, 8, 10), stand(y=y, w=0.1))
    a = c.new("Passive", "Passive_Doze", 3.0, loop=True,
              desc="Plays while standing still: asleep on his feet, chin on chest, a slow deep breath per loop, a "
                   "faint sway. Code starts it after 3 s of stillness so the 30 s heal is visible from range.",
              tell="Snoring and floating 'Z' pages: everyone can see he's banking the Twenty Years heal.",
              vfx="Paper 'Z's float up; a slow silver clock-hand turns at his feet as the heal charges.", sfx="Snoring.")
    seq(a, (0, DOZE(-40, -12, -0.15)), (1.5, DOZE(-35, -9, -0.08)))

    a = c.new("Ability 1", "Ninepins", 1.4, phases=(0.5, 0.6),
              desc="A bowler's delivery: steps into a deep lunge as the ball arm swings back high, then swings it "
                   "through low and releases along the ground, the arm following through up past the face.",
              tell="0.5 s backswing; the ball rolls along the ground in a straight line with a thunder roll.",
              vfx="A storm-grey ninepin ball crackling with silver-blue thunder; ghostly pins scatter.", sfx="Thunder roll.")
    seq(a, (0, RB), (0.5, P(T(-25, -15, 0), H(10, 10, 0), rA(-70, 15, 10), lA(30, 40, 20), legs(y=-0.6, w=0.15, lf=0.9, rf=-0.6)), "In"),
        (0.6, P(T(-35, 0, 0), H(15, 0, 0), rA(15, 5, 5), lA(10, 50, 20), legs(y=-0.75, w=0.15, lf=1.0, rf=-0.7)), "Out"),
        (0.85, P(T(-20, 5, 0), H(10, 0, 0), rA(130, 10, 20), lA(10, 45, 20), legs(y=-0.6, w=0.15, lf=1.0, rf=-0.7))),
        (1.4, RB))
    a.m(0.6, "Release", "VFX_Ninepin", "SFX_Thunder")

    sleep = P(legs(y=-1.4, w=0.3, rf=0.8, lf=0.8), T(-30, 0, -10), H(-30, 0, 15), bA(10, 15, 40))
    a = c.new("Ability 2", "The_Flagon", 3.2, phases=(0.6, 2.6),
              desc="Tips the flagon back and drains it (0.0-0.5), slumps down into a sitting doze (0.6), sleeps "
                   "invulnerable for exactly 2 s, then wakes with a slow yawn and stretch (2.6-3.2).",
              tell="I-frames 0.6-2.6 s only. The 0.6 s wake-up stretch is NOT protected: grab him then.",
              vfx="Ghostly ninepin players appear around him while he sleeps; at Release (wake) a clock face spins "
                  "backwards over his head (cooldowns halved).", sfx="Gulp, snore, yawn.")
    seq(a, (0, RB), (0.4, P(T(10, 0, 0), H(35, 0, 0), mouth("R"), lA(10, 15, 20), stand(y=0.0, w=0.1))),
        (0.6, add(sleep, P(T(10, 0, 0), legs(y=-1.2, w=0.3, rf=0.8, lf=0.8))), "Out"), (1.6, sleep),
        (2.6, add(sleep, P(H(-5, 0, 0))), "InOut"),
        (2.9, P(T(15, 0, 0), H(25, 0, 0), bD(0.3, 1, 0.1, 25), stand(y=0.0, w=0.12))), (3.2, RB))
    a.m(0.1, "SFX_Gulp").m(0.6, "IFrameStart").m(2.6, "IFrameEnd").m(2.9, "Release", "VFX_ClockRewind", "SFX_Yawn")

    a = c.new("Ability 3", "Long_Beard", 1.0, mask="upper", phases=(0.4, 0.5),
              desc="Upper-body: one long, slow stroke down the beard and a sly look over it.",
              vfx="The beard glows silver and the 10-stud aura ages the ground: dry leaves and sepia paper curl up.",
              sfx="Ticking clock slowing down.")
    seq(a, (0, RU), (0.4, P(T(-6, 0, 0), H(-5, 0, 0), BEARD(125), rA(5, 8, 15))),
        (0.6, P(T(-6, 0, 0), H(5, 10, 0), BEARD(70), rA(5, 8, 15)), "Out"), (1.0, RU))
    a.m(0.5, "Release", "VFX_AgingAura")

    a = c.new("Ability 4", "Changed_World", 1.0, phases=(0.35, 0.4),
              desc="Raises a finger, snaps (the swap happens on the snap), then a dizzy little re-orienting step on "
                   "arrival as he finds his feet.", tell="Raised finger 0.35 s before the snap.",
              vfx="Both players flicker like old film frames and trade places; the target's camera spin is code-side.",
              sfx="Finger snap; film-reel rattle.")
    seq(a, (0, RB), (0.35, P(T(-4, 0, 0), H(0, 0, 0), rD(0.3, 0.6, 0.6, 80, 0, (-20, 0, 0)), lA(5, 8, 15), stand(y=0.0, w=0.1)), "In"),
        (0.4, P(T(-6, 0, 0), H(-5, 0, 0), rD(0.4, 0.5, 0.6, 70, 0, (20, 0, 0)), lA(5, 8, 15), stand(y=-0.05, w=0.1)), "Out"),
        (0.65, P(T(-10, 20, 6), H(-10, -15, -10), rA(20, 30, 30), lA(20, 35, 30), legs(y=-0.25, w=0.25, rf=0.3))),
        (1.0, RB))
    a.m(0.4, "Release", "SFX_Snap", "VFX_FilmFlicker")
    return c


# ================================================================================================ THE KITSUNE
def kitsune():
    c = Constellation(
        "The Kitsune", "Nine Tails", "Illusionist",
        "Sly and graceful: a fox's head tilts, soft wrists, one hand often in the fox sign (fingers pinched into a "
        "muzzle, two raised as ears). Movements flow in S-curves with a sleeve-flick finish. Foxfire is blue, so her "
        "silver-blue leans further into blue.",
        [("Passive", "Nine Tails: hits grow tails, up to nine; at nine the next ability is empowered; a heavy hit "
                     "costs three. (No action: tails are VFX on the rig.)"),
         ("Ability 1", "Foxfire: three homing blue flames."),
         ("Ability 2", "Borrowed Face: for 10 s, take the exact appearance and name tag of a player you hit in the last 10 s. Attacking breaks it."),
         ("Ability 3", "Torii Gates: place up to 3 gates; walking through one takes you out of another."),
         ("Ability 4", "Fox's Wedding: rain under sunlight in an area; enemies inside see several fake copies of you.")],
        "Fakes cast no shadow at noon. Borrowed Face copies the look, not the weapon; check what's in their hands.",
        weapon_note="`none` (fox-sign hands; the class weapon stays as it is, which is the Borrowed Face counter).",
        model_notes="Borrowed Face swaps her character appearance and name tag for the victim's (model swap at "
                    "VFX_Transform), but she keeps her own weapon and her own animations. Fox's Wedding fakes are "
                    "copies of the player rig that loop this Style_Stance and cast no shadow.",
        counter_notes="Borrowed_Face does not touch the weapon. Fakes run the stance loop in lockstep and never attack.")
    KB = P(T(-3, 0, 0), H(5, 0, 10), rA(50, 5, 110, tw=30, hand=(20, 0, 0)), lA(-20, 15, 40), stand(y=-0.05, w=0.08))
    KU = upper(KB)

    a = c.new("Style", "Style_Stance", 2.8, **STANCE,
              desc="Sly overlay: fox-sign hand raised near the chin 'nodding', the other arm tucked behind, head tilting "
                   "side to side.", vfx="Tails sway (VFX); a blue foxfire mote circles her.", sfx="Soft giggle.")
    seq(a, (0, KU), (0.7, P(T(-3, 5, 0), H(5, 8, -8), rA(50, 5, 100, tw=30, hand=(40, 0, 0)), lA(-20, 15, 40))),
        (1.4, P(T(-2, 0, 0), H(5, 0, -10), rA(50, 5, 110, tw=30, hand=(20, 0, 0)), lA(-20, 15, 40))),
        (2.1, P(T(-3, -5, 0), H(5, -8, 8), rA(50, 5, 100, tw=30, hand=(40, 0, 0)), lA(-20, 15, 40))))

    a = c.new("Style", "Style_Flourish", 2.0, phases=(0.5, 1.4),
              desc="Hides a laugh behind her sleeve, spins once (root keyed every 120 degrees), and peeks over her "
                   "shoulder with the fox sign.", vfx="Nine tails fan out during the spin.", sfx="Fox giggle; bell.")
    spin = lambda ry: P(T(0, 0, 0), H(10, 0, 0), bD(0.8, 0.2, 0.3, 30), legs(y=0.35, ry=ry, rfree=(10, 3, -25, -30), lfree=(25, 3, -45, -30)))
    seq(a, (0, KB), (0.5, P(T(-8, 0, 0), H(-5, 0, 10), mouth("L"), rA(10, 15, 20), stand(y=-0.05, w=0.08))),
        (0.75, spin(-120), "Linear"), (0.95, spin(-240), "Linear"), (1.15, spin(-360), "Out"),
        (1.4, P(T(0, 25, 0), H(5, 40, 0), rA(50, 5, 110, tw=30, hand=(20, 0, 0)), lA(-20, 15, 40), legs(y=-0.05, ry=-360, w=0.08))),
        (2.0, P(KB, legs(y=-0.05, ry=-360, w=0.08))))
    a.m(0.5, "SFX_Giggle").m(0.75, "VFX_TailFan")

    a = c.new("Ability 1", "Foxfire", 0.9, mask="upper", phases=(0.3, 0.55),
              desc="Upper-body: raises the fox sign to her face, then flicks it outward three times in a quick "
                   "rhythm, one flame per flick.",
              tell="Fox sign at the face for 0.3 s; three blue flames launch 0.1 s apart and home slowly.",
              vfx="Three blue foxfire wisps with silver cores.", sfx="Three soft 'fwoomp's.")
    flick = lambda hx: P(T(-5, 0, 0), H(2, 0, 0), rD(0.4, 0.1, 0.9, 40, 0, (hx, 0, 0)), lA(-20, 15, 40))
    seq(a, (0, KU), (0.3, P(T(2, 0, 0), H(5, 0, 6), rD(-0.3, 0.1, 0.8, 120, 30, (20, 0, 0)), lA(-20, 15, 40)), "In"),
        (0.35, flick(-30), "Out"), (0.4, flick(20)), (0.45, flick(-30)), (0.5, flick(20)), (0.55, flick(-30)), (0.9, KU))
    a.m(0.35, "Release", "VFX_Foxfire_1").m(0.45, "VFX_Foxfire_2").m(0.55, "VFX_Foxfire_3")

    a = c.new("Ability 2", "Borrowed_Face", 1.0, mask="upper", phases=(0.4, 0.5),
              desc="Upper-body: draws her sleeve down over her face like a curtain; when it passes, the face is "
                   "someone else's.", tell="Copies the look, not the weapon: check their hands.",
              vfx="A paper fox mask slides across her face and peels away as the model swap lands at VFX_Transform.",
              sfx="Paper rustle; a bell.")
    seq(a, (0, KU), (0.35, P(T(0, 0, 0), H(5, 0, 0), rD(-0.6, 0.6, 0.8, 90, 20), lA(-20, 15, 40)), "In"),
        (0.5, P(T(-5, 0, 0), H(-5, 0, 0), rD(-0.3, -0.3, 0.8, 80, 40), lA(-20, 15, 40)), "Out"), (1.0, KU))
    a.m(0.5, "Release", "VFX_Transform")

    a = c.new("Ability 3", "Torii_Gates", 1.0, phases=(0.4, 0.5),
              desc="A light step forward and two sharp claps with the hands raised (a shrine clap); the gate rises.",
              vfx="Silver-blue torii gate unfolds from paper; a ripple joins it to her other gates.", sfx="Two claps; bell.")
    clap = lambda el: P(T(-5, 0, 0), H(-5, 0, 0), bD(-0.3, 0.1, 1, el, 30), legs(y=-0.1, w=0.08, rf=0.3))
    seq(a, (0, KB), (0.25, clap(40), "In"), (0.32, clap(80), "Out"), (0.4, clap(40), "In"), (0.47, clap(80), "Out"),
        (0.7, clap(75)), (1.0, KB))
    a.m(0.32, "SFX_Clap").m(0.47, "SFX_Clap").m(0.5, "Release", "VFX_Torii")

    a = c.new("Ability 4", "Foxs_Wedding", 1.5, phases=(0.6, 0.7),
              desc="Holds an invisible parasol up with one hand and turns her open palm to the sky with the other, "
                   "then a slow quarter turn on her toes as the sun shower falls.",
              tell="Parasol-and-palm pose for 0.6 s; the fakes appear at Release. At noon the fakes have no shadow.",
              vfx="Rain falling through sunlight in silver-blue streaks; paper-lantern wedding procession shapes.",
              sfx="Rain on paper; wedding bells, faint.")
    seq(a, (0, KB), (0.6, P(T(5, 0, 0), H(20, 0, 0), rD(0.1, 0.9, 0.3, 60, 20), lD(0.6, 0.5, 0.4, 20, 0, (-40, 0, 0)), stand(y=0.15, w=0.08)), "Out"),
        (1.0, P(T(5, 0, 0), H(15, 0, 8), rD(0.1, 0.9, 0.3, 60, 20), lD(0.7, 0.4, 0.3, 25, 0, (-40, 0, 0)), legs(y=0.15, ry=-25, w=0.08))),
        (1.5, KB))
    a.m(0.7, "Release", "VFX_SunShower")
    return c


# ================================================================================================ THE LITTLE MATCH GIRL
def little_match_girl():
    c = Constellation(
        "The Little Match Girl", "The Light at the End", "Fire, visions, burst",
        "Small and cold: hunched, arms hugging her body, a constant fine shiver (short low-amplitude keys). Her "
        "powers are quick, delicate wrist flicks until the very end, when The Last Match lifts her into a huge, "
        "slow, floating pillar of light. Warm fire inside silver-blue cold.",
        [("Passive", "Cold Hands: 20% less damage from cold and ice; the lower her health, the hotter her fire (up to "
                     "+30%). (No action.)"),
         ("Ability 1", "Strike a Match: a quick flick of flame. Fast poke that ignites."),
         ("Ability 2", "Vision of the Stove: a warm area; allies heal, enemies see heat-haze hallucinations."),
         ("Ability 3", "Vision of the Feast: throw a vision at an enemy; they see a fake ability coming."),
         ("Ability 4", "The Last Match: burn every match; a pillar of light lifts you, immune for 3 s, then explodes outward. Very long cooldown.")],
        "She is strongest when low, so burst her from high health. The Last Match always lands where it started; leave the area.",
        weapon_note="`none` (matches and the matchbox are hand accessories).",
        counter_notes="The_Last_Match: 0.6 s wind-up, then 3 s of floating immunity directly over the spot she "
                      "started on (the anim never travels), and the blast at 3.6 s centres there: walk out.")
    MB = P(T(-12, 0, 0), H(-5, 0, 0), bD(-0.3, -0.5, 0.6, 110, 50), stand(y=-0.15, w=0.05))
    MU = upper(MB)

    a = c.new("Style", "Style_Stance", 2.0, **STANCE,
              desc="Cold overlay: hugging herself and rubbing her hands near her mouth, shoulders hunched, a fine "
                   "shiver (alternating tiny keys) and a breath on her hands each loop.",
              vfx="Frosty breath puffs; a tiny ember glow between the hands.", sfx="Shivering breath.")
    sh = lambda t, tz, el: (t, P(T(-12, 0, tz), H(-5, 0, -tz), rD(-0.3, -0.4, 0.6, el, 50), lD(-0.3, -0.4, 0.6, el + 5, 50)), "Linear")
    seq(a, sh(0, 1.5, 120), sh(0.25, -1.5, 115), sh(0.5, 1.5, 120), sh(0.75, -1.5, 115),
        (1.0, P(T(-8, 0, 0), H(-12, 0, 0), mouth("R"), mouth("L")), "InOut"), (1.5, P(T(-10, 0, 0), H(-10, 0, 0), mouth("R"), mouth("L"))),
        sh(1.75, -1.5, 115))
    a.m(1.0, "VFX_BreathOnHands")

    a = c.new("Style", "Style_Flourish", 2.2, phases=(0.4, 1.6),
              desc="Strikes a single match, cups the tiny flame and gazes into it with a small smile (a vision "
                   "flickers), then gently blows it out.", vfx="Vision of a grandmother's silhouette in silver-blue "
              "light above the flame.", sfx="Match scratch; soft blow.")
    cup = P(T(-10, 0, 0), H(-20, 0, 0), bD(-0.3, -0.3, 0.9, 100, 50))
    seq(a, (0, MB), (0.4, P(T(-8, 0, 0), H(-15, 0, 0), rD(0.2, -0.3, 0.9, 80, 20, (-30, 0, 0)), lD(-0.2, -0.3, 0.9, 80, 40), stand(y=-0.1, w=0.05)), "In"),
        (0.5, P(T(-8, 0, 0), H(-15, 0, 0), rD(0.5, -0.2, 0.9, 60, 0, (20, 0, 0)), lD(-0.2, -0.3, 0.9, 80, 40), stand(y=-0.1, w=0.05)), "Out"),
        (0.9, P(cup, stand(y=-0.15, w=0.05))), (1.5, P(add(cup, P(H(5, 0, 8))), stand(y=-0.15, w=0.05))),
        (1.7, P(T(-14, 0, 0), H(-22, 0, 0), bD(-0.3, -0.2, 0.9, 110, 50), stand(y=-0.15, w=0.05))), (2.2, MB))
    a.m(0.5, "SFX_MatchStrike", "VFX_TinyFlame").m(1.7, "SFX_Blow")

    a = c.new("Ability 1", "Strike_A_Match", 0.55, mask="upper", phases=(0.15, 0.25),
              desc="Upper-body light poke: the match hand strikes across the matchbox held in the other hand and "
                   "flicks forward in one motion.",
              tell="0.15 s strike: a light. The flame flies straight and fast.",
              vfx="A flicked match-flame with a silver-blue core; ignites on hit (embers, no burns shown).",
              sfx="Scratch-flick.")
    seq(a, (0, MU), (0.15, P(T(-8, 10, 0), H(-5, 0, 0), rD(-0.3, -0.2, 0.9, 90, 40, (-20, 0, 0)), lD(-0.1, -0.3, 0.9, 80, 30)), "In"),
        (0.2, P(T(-14, -10, 0), H(0, 5, 0), rD(0.2, 0.05, 1, 10, 0, (30, 0, 0)), lD(-0.1, -0.4, 0.8, 70, 30)), "Out"),
        (0.55, MU))
    a.m(0.2, "Release", "SFX_Strike", "VFX_MatchFlick")

    a = c.new("Ability 2", "Vision_Of_The_Stove", 1.3, phases=(0.55, 0.65),
              desc="Kneels and holds both palms out toward an invisible stove, face softening as the warmth comes.",
              vfx="A silver-blue outline of an iron stove with warm orange light inside; heat-haze ripples at the "
                  "zone edge.", sfx="Crackling stove; a sigh.")
    kneel = P(legs(y=-1.0, rf=0.9, lf=-1.0, ll=0.1), T(-10, 0, 0), H(-5, 0, 0), bD(0.15, -0.1, 1, 30, 0, (-50, 0, 0)))
    seq(a, (0, MB), (0.55, kneel, "Out"), (0.9, add(kneel, P(H(8, 0, 6)))), (1.3, MB))
    a.m(0.6, "Release", "VFX_Stove")

    a = c.new("Ability 3", "Vision_Of_The_Feast", 0.95, mask="upper", phases=(0.35, 0.45),
              desc="Upper-body: presents an invisible platter with both hands, then tosses it at the target.",
              tell="The platter toss reads clearly; the 'ability' the target then sees is fake and draws in a "
                   "slightly paper-flat style.",
              vfx="A roast-goose vision on a silver platter flies forward and unfolds into a fake ability warning.",
              sfx="Plate clink; whoosh.")
    seq(a, (0, MU), (0.35, P(T(5, 0, 0), H(5, 0, 0), bD(0.2, -0.3, 0.9, 80, 0, (-30, 0, 0))), "In"),
        (0.45, P(T(-12, 0, 0), H(0, 0, 0), bD(0.2, 0.2, 1, 15, 0, (-10, 0, 0))), "Out"), (0.95, MU))
    a.m(0.45, "Release", "VFX_FeastVision")

    float_pose = lambda y, hx: P(legs(y=y, rfree=(5, 5, -15, -40), lfree=(0, 5, -10, -40)), T(10, 0, 0), H(hx, 0, 0),
                                 bD(1, 0.6, 0.2, 15, 0, (-20, 0, 0)))
    a = c.new("Ability 4", "The_Last_Match", 4.4, phases=(0.6, 3.8),
              desc="Raises the whole bundle of matches overhead and strikes them all (0.6 s), is lifted 1.8 studs on "
                   "a pillar of light and floats arms-wide, head back, immune for 3 s, then the light explodes outward "
                   "at 3.6 s and she drops back onto the same spot.",
              tell="0.6 s wind-up, then a 3 s floating countdown in a pillar over a fixed point; the blast is "
                   "centred on where she started. Leave the area.",
              vfx="Pillar of silver-blue and warm gold light; matches orbit her; at HitStart a ring explosion of "
                  "light and paper embers.", sfx="Hundred matches striking; rising choir; boom.",
              cam="Owner: slow pull-out during the float. Shake for everyone in the blast at 3.6 s.")
    seq(a, (0, MB), (0.6, P(T(10, 0, 0), H(30, 0, 0), bD(0.2, 1, 0.3, 40), stand(y=0.1, w=0.08)), "Out"),
        (1.2, float_pose(1.5, 35)), (2.4, float_pose(1.8, 40)), (3.5, float_pose(1.8, 38), "In"),
        (3.6, P(legs(y=1.6, rfree=(10, 5, -20, -40), lfree=(5, 5, -15, -40)), T(15, 0, 0), H(25, 0, 0), bD(1, 0.2, 0.1, 5, 0, (-40, 0, 0))), "In"),
        (3.95, P(T(-25, 0, 0), H(-15, 0, 0), bD(0.3, -0.5, 0.5, 60), legs(y=-0.8, w=0.15)), "Out"), (4.4, MB))
    a.m(0.0, "SFX_Strike").m(0.6, "IFrameStart", "Release", "VFX_Pillar").m(3.6, "IFrameEnd", "HitStart", "VFX_LightBurst").m(3.8, "HitEnd")
    return c


def build():
    return [snow_queen(), headless_horseman(), pied_piper(), rip_van_winkle(), kitsune(), little_match_girl()]
