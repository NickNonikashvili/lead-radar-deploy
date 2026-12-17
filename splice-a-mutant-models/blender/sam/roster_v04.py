"""
v0.4 roster expansion: the design data in one place (no Blender needed).

LIVE_BODIES  the 32 bodies as the live game has them (GAME_STATE.md, game version 0.9.0)
NEW_BODIES   the 32 new bodies (v0.4)
NEW_TRAITS   the 16 new traits (v0.4); NEW_SLOTS are the 4 trait slots they add
MUTATIONS    the 12 new mutations (v0.4): looks with an income bonus, like the event marks

Read by models_mutants.py (order, tiers, descriptions), the sheet and doc scripts, and the body,
trait and mutation builders. Numbers follow the live economy: income and price are interpolated
on a log scale between the live bodies on either side of the new body's power.
"""

TIERS = ["Common", "Uncommon", "Rare", "Epic", "Legendary", "Mythic", "Chromatic", "Divine", "Celestial",
         "Cosmic", "Eternal", "Glitched"]           # tier 12 is SHOWN as ?@$73.gndkx! (never "Glitched")
TIER_FROM = [0, 3, 12, 45, 150, 500, 2500, 4500, 12000, 30000, 75000, 200000]
TIER_COLOR = ["#9EA3B8", "#5CC23A", "#4FA8FF", "#A27BFF", "#FFB020", "#FF4F7B", "#78FFEB", "#FFD54A", "#8FE3FF",
              "#FF4FD8", "#FF2E4D", "#00F0FF"]
TIER_COLOR2 = ["#6E7488", "#3A8F22", "#2C74D6", "#6F45E0", "#E07A00", "#C21F4E", "#FF7AC8", "#FFF6D6", "#B9A2FF",
               "#1B1446", "#FFB020", "#FF00D4"]
TIER12_NAME = "?@$73.gndkx!"


def tier_of(power):
    t = 0
    for i, f in enumerate(TIER_FROM):
        if power >= f:
            t = i
    return TIERS[t]


def tier_shown(tier):
    return TIER12_NAME if tier == "Glitched" else tier


# (name, power, base income, price or None, how to get it, colour)
LIVE_BODIES = [
    ("Blob", 1, 1, 80, "Shop, always in stock", "#3A9C66"),
    ("Beetle", 1.5, 1.5, 180, "Shop", "#404F80"),
    ("Rat", 2, 2, 320, "Shop", "#6F6B7D"),
    ("Slug", 2.5, 3, 600, "Shop, also everyone's first pet", "#4D4088"),
    ("Scorpion", 4, 6, 1900, "Shop", "#B26D40"),
    ("Crab", 6, 12, 6400, "Shop", "#B03F3F"),
    ("Spider", 10, 27, 19000, "Shop", "#3C3A4B"),
    ("Frog", 15, 60, 60000, "Shop", "#386FCD"),
    ("Mantis", 22, 110, 150000, "Shop", "#569D3D"),
    ("Shark", 30, 180, 300000, "Shop", "#4F6987"),
    ("Bat", 40, 300, 600000, "Shop", "#605482"),
    ("Wolf", 60, 700, 1.75e6, "Shop", "#444B59"),
    ("Angel", 90, 1100, 2.4e6, "Shop, only in the Celestial Clash event", "#C8C4AA"),
    ("Demon", 90, 1100, 2.4e6, "Shop, only in the Celestial Clash event", "#963C46"),
    ("Worm", 100, 1500, 5e6, "Shop", "#D6AA6E"),
    ("Axolotl", 140, 2500, 7.2e6, "VIP Lab owners only", "#CE4F80"),
    ("Yeti", 180, 7500, 37e6, "Shop, 28% of restocks", "#A0CDF0"),
    ("Kraken", 240, 38000, 260e6, "Shop, 22%", "#6E488E"),
    ("Griffin", 320, 190000, 1.7e9, "Shop, 18%", "#B0864E"),
    ("Hydra", 370, 420000, None, "Body mutation only", "#3E8167"),
    ("Kitsune", 420, 950000, 10.5e9, "Shop, 14%", "#BEC8E6"),
    ("Dragon", 550, 4.8e6, 67e9, "Shop, 10%", "#3C50AF"),
    ("Unicorn", 700, 13e6, 240e9, "Shop, 6%", "#3F52B0"),
    ("Phoenix", 900, 30e6, 600e9, "Shop, 4%", "#D05239"),
    ("Reaper", 2600, 45e6, None, "Body mutation only", "#464A5A"),
    ("Golem", 3400, 60e6, None, "Body mutation only", "#3C3A46"),
    ("Moonmoth", 14000, 100e6, None, "Body mutation only", "#786EBE"),
    ("Starwhale", 20000, 130e6, None, "Body mutation only", "#3C4B8C"),
    ("Leviathan", 35000, 200e6, None, "Body mutation only", "#463C6E"),
    ("Sentinel", 50000, 260e6, None, "Body mutation only", "#505468"),
    ("Ouroboros", 90000, 400e6, None, "Body mutation only", "#EBB43C"),
    ("Glitch", 250000, 750e6, None, "Mutation from Ouroboros, or 1 in 250,000 on any splice", "#14161C"),
]


def B(name, power, income, price, how, family, color, dark, light, accent, concept):
    return dict(name=name, power=power, income=income, price=price, how=how, family=family,
                color=color, dark=dark, light=light, accent=accent, concept=concept, tier=tier_of(power))


# family = the walk family in blender/anim/walks.py FAMILY. color/dark/light/accent = palette swatch names
# from sam/core.py PALETTE (the palette is full: the new bodies reuse its colours, no swatch is added).
NEW_BODIES = [
    # ---------------------------------------------------------------- Common (power 0 to 3)
    B("Ant", 1.2, 1.2, 120, "Shop", "insect6", "Crimson", "CrimsonDark", "CrimsonLight", "NeonOrange",
      "A soldier ant. Three armoured parts (a big wedge head, a narrow thorax, a round gaster), huge serrated "
      "mandibles, elbowed antennae, six thin hooked legs. A glowing orange acid sac shows through the gaster tip."),
    B("Gecko", 1.8, 1.75, 260, "Shop", "sprawl", "Moss", "MossDark", "MossLight", "NeonYellow",
      "A sprawling gecko with a wide flat head, big lidless slit eyes, a ridge of small spikes down the back, "
      "sticky round toe pads and a thick curled tail. Glowing yellow spots along the flanks."),
    B("Mole", 2.8, 3.5, 800, "Shop", "biped", "Graphite", "GraphiteDark", "BasaltLight", "NeonCyan",
      "A stocky star-nosed mole standing upright. Oversized shovel hands with long bone claws, a pink star "
      "of feelers around the nose, tiny glowing eyes under a bony skull plate, short legs."),
    # ---------------------------------------------------------------- Uncommon (3 to 12)
    B("Hornet", 5, 9, 3600, "Shop", "float", "Hazard", "Obsidian", "Yellow", "NeonYellow",
      "A giant hornet hovering off the ground. Black and yellow striped abdomen with a long stinger, an "
      "armoured thorax, big compound eyes, mandibles, four smoky glass wings, legs dangling."),
    B("Piranha", 8, 20, 12000, "Shop", "swim", "Shark", "SharkDark", "CrimsonLight", "NeonRed",
      "A deep-bodied piranha swimming in the air. A huge underbite full of triangular teeth, a red belly, "
      "spiky fins and a forked tail, a glowing red eye."),
    B("Porcupine", 11, 32, 25000, "Shop", "quad", "Brown", "DirtDark", "Tan", "NeonPink",
      "A low round porcupine whose back is a mass of long bone quills with dark tips, a few of them glowing "
      "pink. Long snout, small fierce eyes, clawed feet."),
    # ---------------------------------------------------------------- Rare (12 to 45)
    B("Owl", 18, 80, 95000, "Shop", "bird", "Talon", "TalonDark", "TalonLight", "NeonOrange",
      "A horned owl. Huge glowing orange eyes in a pale facial disc, sharp ear tufts, layered feathers, wings "
      "folded like a cloak, a hooked beak and heavy talons."),
    B("Cobra", 26, 140, 220000, "Shop", "rear", "Hydra", "HydraDark", "Bone", "NeonGold",
      "A rearing cobra. A wide hood with glowing eye markings on the back, coils resting on the ground, long "
      "fangs, banded belly scales."),
    B("Raptor", 35, 240, 450000, "Shop", "biped", "Verdigris", "GraphiteDark", "VerdigrisLight", "NeonMint",
      "A lean raptor in a hunting crouch. A long toothy snout, a crest of quill feathers, dark stripes, "
      "a big sickle claw on each foot, a long stiff tail."),
    # ---------------------------------------------------------------- Epic (45 to 150)
    B("Jellyfish", 50, 480, 1.1e6, "Shop", "float", "Abyss", "AbyssDark", "AbyssLight", "NeonPink",
      "A floating jellyfish. A see-through glass bell with a glowing core inside, slit eyes on the rim, "
      "frilly oral arms and long trailing tentacles with neon tips."),
    B("Panther", 75, 900, 2.2e6, "Shop", "quad", "Widow", "WidowDark", "WidowLight", "NeonPurple",
      "A sleek black panther prowling low. Glowing violet rosettes, sabre fangs, ear tufts, a long tail."),
    B("Mammoth", 120, 2000, 6e6, "Shop", "quad", "Dune", "DuneDark", "DuneLight", "NeonCyan",
      "A shaggy mammoth. A domed head, long curling bone tusks, a trunk, thick fur tufts, small ice crystals "
      "growing on the back."),
    # ---------------------------------------------------------------- Legendary (150 to 500)
    B("Basilisk", 200, 14000, 75e6, "Shop, 25% of restocks", "sprawl", "Plum", "PlumDark", "PlumLight", "NeonGreen",
      "A six-legged lizard king. A bony gold crown crest, a spiky frill, armoured scales, a heavy tail and a "
      "glowing green stare."),
    B("Minotaur", 280, 90000, 700e6, "Shop, 20%", "biped", "Rust", "TimberDark", "Tan", "NeonRed",
      "A hulking bull-headed brute on hooves. Huge curved horns, a brass nose ring, a shaggy chest, a stone "
      "belt carved with glowing maze runes."),
    B("Manticore", 460, 1.6e6, None, "Body mutation only", "quad", "Sandstone", "SandstoneDark",
      "SandstoneLight", "NeonGreen",
      "A lion with bat wings and a big dark mane. A segmented scorpion tail arches over its back to a "
      "glowing green stinger."),
    # ---------------------------------------------------------------- Mythic (500 to 2,500)
    B("Cerberus", 1100, 32e6, 700e9, "Shop, 3%", "quad", "Obsidian", "Black", "ObsidianLight", "NeonOrange",
      "A three-headed hound. Spiked collars, lava glowing in the three open mouths and in cracks on the body."),
    B("Thunderbird", 1500, 36e6, 800e9, "Shop, 2%", "bird", "Royal", "RoyalDark", "RoyalLight", "NeonYellow",
      "A huge storm eagle. Lightning-bolt patterns on the wing feathers, a crest of jagged feathers, glowing "
      "yellow eyes, sparks around the wingtips."),
    B("Wyvern", 2000, 40e6, None, "Body mutation only", "flapwalk", "Frond", "FrondDark", "Moss", "NeonMint",
      "A two-legged dragon whose wings are its arms. A long neck, a horned crest, a barbed tail, a glowing "
      "mint throat."),
    # ---------------------------------------------------------------- Chromatic (2,500 to 4,500)
    B("Prismstag", 2800, 48e6, None, "Body mutation only; also in Chromatic eggs", "quad", "Spirit",
      "SpiritDark", "Steed", "NeonCyan",
      "A white stag with huge branching crystal antlers that split into rainbow colours, prism hooves and a "
      "glowing rune on the forehead."),
    B("Shardback", 3100, 55e6, None, "Body mutation only; also in Chromatic eggs", "march", "Basalt",
      "BasaltDark", "BasaltLight", "NeonPink",
      "An armoured beast like an ankylosaur. Its back is a field of rainbow crystal spikes and its tail ends "
      "in a crystal club."),
    B("Glasswing", 4000, 65e6, None, "Body mutation only; also in Chromatic eggs", "insect4", "Obsidian",
      "Black", "ObsidianLight", "NeonWhite",
      "A giant butterfly whose wings are stained glass in rainbow panes with dark lead lines. A slim dark "
      "body and curled antennae."),
    # ---------------------------------------------------------------- Divine (4,500 to 12,000): the tier had no body
    B("Qilin", 5500, 70e6, None, "Body mutation only", "quad", "Aurum", "AurumDark", "Seraph", "NeonGold",
      "A regal hooved beast with golden dragon scales, a flowing white flame mane, two jade antlers and "
      "little clouds around its hooves."),
    B("Haloray", 7500, 80e6, None, "Body mutation only", "swim", "Seraph", "SeraphDark", "AurumLight", "NeonGold",
      "A giant manta ray gliding with a gold halo above it, gold patterns along its wings and a long tail "
      "with a gold tip."),
    B("Sunscarab", 10000, 90e6, None, "Body mutation only", "insect6", "Aurum", "AurumDark", "AurumLight",
      "NeonGold",
      "A giant golden scarab with blue wing cases edged in gold, holding a glowing sun disc up on its horn."),
    # ---------------------------------------------------------------- Celestial (12,000 to 30,000)
    B("Orbweaver", 13000, 95e6, None, "Body mutation only", "arach8", "Starwhale", "StarwhaleDark",
      "StarwhaleLight", "NeonCyan",
      "A spider whose body is a night sky with constellations. Thin silver needle legs and a ring of "
      "glowing web behind it."),
    B("Skyserpent", 17000, 120e6, None, "Body mutation only", "swim", "Lunar", "LunarDark", "Sky", "NeonCyan",
      "A long cloud-white serpent dragon floating in S-curves. Long whiskers, cloud puffs along the spine, "
      "two small clawed arms."),
    B("Moonbear", 26000, 160e6, None, "Body mutation only", "ape", "Night", "NightDark", "Lunar", "NeonWhite",
      "A big bear with a glowing crescent moon on its chest, starry fur tips and heavy claws."),
    # ---------------------------------------------------------------- Cosmic (30,000 to 75,000)
    B("Singularity", 42000, 240e6, None, "Body mutation only", "float", "Nebula", "NebulaDark", "NebulaLight",
      "NeonPurple",
      "A floating creature built around a black-hole core: a glowing accretion ring, three clawed arms and "
      "a mask-like face with one eye."),
    B("Quasar", 62000, 300e6, None, "Body mutation only", "quad", "Navy", "NavyDark", "StarwhaleLight",
      "NeonCyan",
      "A cosmic lynx of deep blue space with a spiral galaxy on its side and two beams of light shooting from "
      "its head."),
    # ---------------------------------------------------------------- Eternal (75,000 to 200,000)
    B("Chronowyrm", 120000, 480e6, None, "Body mutation only", "quad", "Brass", "BrassDark", "Titan", "NeonGold",
      "A clockwork dragon of time: gear plates, a clock face on its chest, an hourglass at the tip of its "
      "tail, steam vents."),
    B("Worldroot", 160000, 600e6, None, "Body mutation only", "march", "Timber", "TimberDark", "Moss", "NeonGreen",
      "An ancient walking tree giant. A mountain-like back with small trees and glowing mushrooms, roots for "
      "legs, a glowing heart in the trunk."),
    # ---------------------------------------------------------------- tier 12 (from 200,000), shown as ?@$73.gndkx!
    B("Null", 210000, 700e6, None, "Body mutation from an Eternal body, or 1 in 400,000 on any splice", "float",
      "Glitch", "Black", "GlitchGrey", "NeonCyan",
      "A floating cube-shaped head with one huge eye, stepped pixel tendrils, and voxels drifting off it. "
      "Cyan and magenta, like the tier."),
]
NEW_NAMES = [b["name"] for b in NEW_BODIES]

# every body, weakest first (power; the live game's numbers)
ALL_BODIES = sorted([dict(name=n, power=p, income=i, price=pr, how=h, hex=c, tier=tier_of(p), new=False)
                     for n, p, i, pr, h, c in LIVE_BODIES] +
                    [dict(b, new=True) for b in NEW_BODIES], key=lambda d: (d["power"], d["name"]))
BODY_ORDER_V04 = [d["name"] for d in ALL_BODIES]
BODY_TIER_V04 = {d["name"]: d["tier"] for d in ALL_BODIES}


# ---------------------------------------------------------------- traits
# (id, shown name, rarity, slot, bonus %, pet perk, look)
NEW_SLOTS = ["face", "jaw", "neck", "shoulders"]
NEW_TRAITS = [
    ("Antennae", "Antennae", "common", "horns", 12, "luck",
     "two long segmented feelers from the forehead, bent at the elbow, with glowing bulb tips"),
    ("Tusks", "Tusks", "common", "jaw", 16, "punch",
     "a pair of curved bone tusks jutting up from the lower jaw, with dark rings"),
    ("Bolts", "Neck Bolts", "common", "neck", 20, "health",
     "two steel bolts in the sides of the head with sparking tips, and a stitched scar across the top"),
    ("Goggles", "Goggles", "uncommon", "face", 31, "XP",
     "brass lab goggles with glowing green lenses on a strap around the head"),
    ("Shell", "Shell", "uncommon", "spine", 33, "health",
     "a spiral snail shell on the back, ridged, with a glowing rim"),
    ("TeslaCoil", "Tesla Coil", "uncommon", "back_left", 37, "punch",
     "a copper coil on a little tower on the back, with a glowing ball and electric arcs"),
    ("GooTank", "Goo Tank", "uncommon", "back_right", 42, "Biomass",
     "a glass tank of glowing green goo strapped on the back, with tubes running into the body"),
    ("MothWings", "Moth Wings", "rare", "wings", 46, "double jump",
     "two pairs of broad furry moth wings with big glowing eye spots"),
    ("Antlers", "Antlers", "rare", "horns", 52, "luck",
     "big branching antlers with glowing tips"),
    ("Scythes", "Scythes", "rare", "shoulders", 56, "punch",
     "two curved bone scythe blades rising from the shoulders"),
    ("Visor", "Cyber Visor", "rare", "face", 58, "XP",
     "a sleek dark visor across the eyes with a glowing neon strip"),
    ("Armor", "Armor", "epic", "waist", 78, "health",
     "riveted steel armour plates belted around the body, with a glowing badge"),
    ("Storm", "Storm Cloud", "epic", "halo", 82, "punch",
     "a small dark thundercloud floating over the head, with lightning bolts dropping from it"),
    ("Jetpack", "Jetpack", "epic", "wings", 88, "double jump",
     "twin rocket thrusters strapped on the back, with neon flames"),
    ("BlackHole", "Black Hole", "legendary", "orbit", 115, "Biomass",
     "a tiny black hole circling the head, with a glowing accretion ring"),
    ("RuneRing", "Rune Ring", "legendary", "waist", 125, "luck",
     "two glowing rune rings floating around the body at different tilts"),
]
NEW_TRAIT_IDS = [t[0] for t in NEW_TRAITS]

# suggested secret combos with the new traits (two traits on one mutant: extra bonus + a special name)
NEW_COMBOS = [
    ("Mad Scientist", "Goggles", "GooTank", 25),
    ("Frankenmutant", "Bolts", "TeslaCoil", 25),
    ("Forest King", "Antlers", "Mane", 30),
    ("Night Flyer", "MothWings", "Glow", 30),
    ("Grim Harvest", "Scythes", "Horns", 35),
    ("Cyborg", "Visor", "Armor", 40),
    ("Thunder God", "Storm", "TeslaCoil", 45),
    ("Rocketeer", "Jetpack", "Goggles", 45),
    ("Event Horizon", "BlackHole", "Void", 60),
    ("Archmage", "RuneRing", "Crown", 60),
]

# ---------------------------------------------------------------- mutations
# (id, shown name, income multiplier, how a mutant gets it, look)
MUTATIONS = [
    ("Frozen", "Frozen", 1.5,
     "Snowfall weather (new): every minute, 2% for each mutant in the garden",
     "an icy crust on the top of the body, icicles hanging underneath, frost on the tips"),
    ("Overgrown", "Overgrown", 1.4,
     "Resting next to plant decor (Flower Patch, Glow Fern, Goo Lily, Giant Mushroom, Mutant Tree): 1% every 10 minutes",
     "moss patches, creeping vines and a few small glowing flowers"),
    ("Fossilized", "Fossilized", 1.7,
     "Sandstorm weather (new): every minute, 2% for each mutant in the garden",
     "stone crust plates with spiral fossil prints and cracks"),
    ("Shocked", "Shocked", 1.8,
     "Thunderstorm weather (new): lightning strikes one random mutant in each garden every 90 seconds",
     "yellow lightning arcs crawling over the body, with spark points"),
    ("Moonlit", "Moonlit", 2.0,
     "Goo Moon nights: every minute, 0.2% for each mutant in the garden",
     "silver crescent marks on the body and small moon motes floating around it"),
    ("Molten", "Molten", 2.2,
     "Meteor showers: a garden mutant within 12 studs of an impact",
     "glowing lava cracks, patches of cooled black rock and ember drips"),
    ("Crystallized", "Crystallized", 2.5,
     "Pets smashing Big Crystals or Frost Geodes: 1 in 300 per break",
     "clusters of pink and blue crystals growing out of the back and shoulders"),
    ("Ghostly", "Ghostly", 3.0,
     "Haunted Hour lab event (new, every 2 hours for 3 minutes): 1 in 50 for each garden mutant",
     "pale glowing wisps curling around the body and a faint ghost flame on the back"),
    ("Cursed", "Cursed", 4.0,
     "Beating The Abomination: 3% for each pet that fought",
     "dark chains wrapped around the body, glowing purple runes and wisps of purple smoke"),
    ("Radiant", "Radiant", 5.0,
     "Solar Eclipse weather (new, very rare, 2 minutes): every minute, 1% for each garden mutant",
     "a golden sun corona behind the head and gold veins glowing on the body"),
    ("Galactic", "Galactic", 6.0,
     "Pets smashing Star Shards or Void Geodes in the Cosmic Rift: 1 in 1,000 per break; 1% of mutants bought at the Void stand",
     "star speckles and nebula patches across the body, with tiny stars circling it"),
    ("Corrupted", "Corrupted", 10.0,
     "When anyone in the server breaks reality (a tier 12 birth): 2% for each garden mutant in that server",
     "cyan and magenta voxel cubes drifting off the body and dead-pixel squares on it"),
]
MUTATION_IDS = [m[0] for m in MUTATIONS]
# the four live event marks count as mutations too (they already exist in the game, with no look on the model)
EVENT_MARKS = [("Irradiated", 1.5, "Radiation Surge"), ("Drenched", 1.3, "Mutagen Rain"),
               ("Blooming", 1.4, "Biomass Bloom"), ("Starlit", 2.0, "Celestial Clash")]

# new weathers: at the start of each in-game day (20 minutes) one weather is rolled for the server
WEATHERS = [
    # (id, chance per day, minutes, what it does)
    ("Snowfall", 0.20, 3, "snow drifts over the island; garden mutants can freeze (Frozen)"),
    ("Sandstorm", 0.18, 3, "a sand haze rolls in; garden mutants can fossilize (Fossilized)"),
    ("Thunderstorm", 0.20, 3, "dark clouds and rain; lightning strikes garden mutants (Shocked)"),
    ("SolarEclipse", 0.02, 2, "the sun goes dark with a gold ring; garden mutants can turn Radiant"),
]
WEATHER_NONE = 0.40   # clear day
# new lab event, next to Radiation Surge, Mutagen Rain, Biomass Bloom and Celestial Clash
HAUNTED_HOUR = dict(every_minutes=120, minutes=3,
                    what="the lab lights dim green, ghost wisps drift through the gardens; mutants can turn Ghostly")

