"""AFTERSKY entrance scene: the single source of truth for the speech.
make_entrance.py turns this into the Luau data module, the subtitles, the VO recording sheet, the screenplay
and the storyboard. Edit lines HERE, then re-run:  python3 _Source/scenes/entrance/make_entrance.py

Speaker: the VOICE (Wren, though the player can't know that). No name, no speaker label, no pronouns.
Soft, tired, kind; funny in a tired way. It plays after the loading screen's heartbeat and truck horn,
and hands over to the GDD tutorial in the cab ("I know. The last thing you remember is the light...").

Rules kept (GDD sections 3, 4 and 13): it talks about the world, never about secrets. It never says this is
Earth, never names Wren, the Engine or the Firmament, never hints where a star fell or how a mission triggers,
never mentions level gates, and never shows the hidden observatory (Location 13).
It also doesn't steal the tutorial's lines (Look up / You'd have loved it / Follow the only light /
I can't tell you where they fell / Please don't forget me).

Two speakers:
  NARRATOR  an old wizard: deep, slow, warm, a little gravel; a storyteller. Narrates the world, the rules and the regions.
  VOICE     Wren (beats with speaker="voice": the first three lines and the last three). Soft, tired, kind. The GDD's
            reveal ("the tutorial voice was W.") needs these lines to be the same voice as the cab tutorial.
  EntranceConfig.Settings.Narration = "NarratorOnly" gives every line to the narrator instead.

Line fields: id, text, short (in the short cut too), dir (direction for the voice actor), after (extra silence, s),
grade (lights a star on the grade card).
Beat fields: key, image (plate file or None), pan ((scale, x, y) start -> end; x/y shift the image centre as a
fraction of the screen), card (region name, band, pvp) or special.
"""

SRC = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
LOC = SRC + "Location_Designs/"

BEATS = [
    dict(key="dark", title="In the dark", image=None, speaker="voice", lines=[
        dict(id="ENT01", text="Hey. ...Hey.", short=True, dir="Barely above a whisper. Close to the mic. Like waking someone you love.", after=0.8),
        dict(id="ENT02", text="You're okay. You're not there anymore.", short=True, dir="Gentle. Certain."),
        dict(id="ENT03", text="Don't open your eyes yet. Let me show you where you are.", short=True, dir="A small breath first."),
    ]),
    dict(key="sky", title="The empty sky", image=SRC + "UI/LoadingScreen/Loading_KeyArt.png",
         pan=((1.22, 0.0, -0.10), (1.10, 0.0, 0.05)), lines=[
        dict(id="ENT04", text="This is the sky now. Black, all the way up.", short=True, dir="Quiet. Looking at it with them."),
        dict(id="ENT05", text="It used to be full. Every light up there was a story someone refused to forget.", short=True,
             dir="Warm, a little wistful."),
        dict(id="ENT06", text="Legends. Bedtime stories. Gods.", dir="Listing treasures. A tiny pause before 'Gods', almost amused."),
        dict(id="ENT07", text="And one by one... they fell.", short=True, dir="Let it land. Don't push.", after=1.4),
    ]),
    dict(key="hidden", title="Where they went", image=LOC + "12_Starfall_Rifts/12_Starfall_Rifts_C.png",
         pan=((1.06, 0.02, 0.0), (1.16, -0.03, 0.01)), lines=[
        dict(id="ENT08", text="A fallen star isn't gone. It's hiding somewhere in the ruins, waiting for someone to remember it.",
             short=True, dir="Hopeful, for the first time."),
        dict(id="ENT09", text="Find one. Earn it. And it'll bond with you. Its legend becomes your power...", short=True),
        dict(id="ENT10", text="...and its light goes back up into the sky, where it belongs.", short=True, dir="This is the part you care about."),
    ]),
    dict(key="grades", title="Four kinds of light", image=None, special="grades", lines=[
        dict(id="ENT11", text="You'll know them by their light.", short=True),
        dict(id="ENT12", text="Amber, for the people history couldn't let go of.", short=True, grade="Historical"),
        dict(id="ENT13", text="Silver-blue, for the stories told at bedtime.", short=True, grade="Fable"),
        dict(id="ENT14", text="White-gold, too bright to look at, for the gods.", short=True, grade="GodTier"),
        dict(id="ENT15", text="And one with no light at all. Only one of you can carry it at a time.", short=True, grade="Void",
             dir="Slower."),
        dict(id="ENT16", text="Nobody knows whose story that one is.", dir="Something unsaid here. Don't play it. Just say it.", after=1.0),
    ]),
    dict(key="count", title="The Lantern's Count", image=LOC + "02_Kindle/02_Kindle_C.png",
         pan=((1.14, 0.0, 0.04), (1.05, 0.0, 0.0)), lines=[
        dict(id="ENT17", text="When a star comes home, everyone nearby hears it. A soft chime. One new light overhead. No name. Just light."),
        dict(id="ENT18", text="In town, the Lantern counts every star anyone has ever remembered. It's the closest thing we have to good news.", dir="Tired warmth. The faintest smile on the last part."),
    ]),
    dict(key="forgotten", title="The Forgotten", image=SRC + "Story/EntranceScene/Frames/Entrance_Forgotten.png",
         pan=((1.05, 0.0, 0.0), (1.16, 0.02, 0.02)), lines=[
        dict(id="ENT19", text="The things out here are made of what the world forgot. Paper. Ink. Ash.", short=True, dir="Calm. Not scary. Sad."),
        dict(id="ENT20", text="When they break, they leave star dust behind. Keep it."),
        dict(id="ENT21", text="Spend it in town. Take what they drop to the forge."),
    ]),
    dict(key="growth", title="Getting stronger", image=LOC + "02_Kindle/02_Kindle_A.png",
         pan=((1.04, -0.01, 0.0), (1.12, 0.03, 0.0)), lines=[
        dict(id="ENT22", text="You'll get stronger here, and there's no top. No last level. Climb as long as you can stand it.",
             dir="Half a joke. Half a warning."),
        dict(id="ENT23", text="When you're ready, the Hall of Classes will ask who you want to be. You get to choose, this time.",
             dir="'This time' is heavier than it sounds.", after=0.8),
    ]),
    dict(key="world", title="The world after", image=LOC + "00_World_Map/00_World_Map_Terrain.png",
         pan=((1.02, 0.0, 0.0), (1.12, 0.0, 0.03)), lines=[
        dict(id="ENT24", text="This is what's left of the world.", short=True, after=0.8),
    ]),
    dict(key="graveyard", title="The Graveyard of Trucks", image=LOC + "01_Graveyard_of_Trucks/01_Graveyard_of_Trucks_A.png",
         pan=((1.06, 0.0, 0.0), (1.15, 0.0, -0.02)), card=("THE GRAVEYARD OF TRUCKS", "LV 1-15", "SAFE"), lines=[
        dict(id="ENT25", text="You're here. The Graveyard of Trucks.", short=True),
        dict(id="ENT26", text="Yes. Trucks. ...I know.", short=True, dir="Dry. The faintest smile.", after=0.5),
        dict(id="ENT27", text="Everyone wakes up here. No one can hurt you here."),
    ]),
    dict(key="kindle", title="Kindle", image=LOC + "02_Kindle/02_Kindle_B.png",
         pan=((1.04, 0.0, 0.0), (1.13, 0.0, 0.0)), card=("KINDLE", "THE ONLY TOWN", "HAVEN"), lines=[
        dict(id="ENT28", text="Over the ridge, Kindle. The only town, built around a light that never went out.", short=True),
        dict(id="ENT29", text="The Lamplighters will write your name in their Ledger, so you're never forgotten."),
        dict(id="ENT30", text="There's a forge, a shop, an arena made of ash... and somehow, always noodles.",
             dir="Genuinely fond."),
    ]),
    dict(key="oldbabel", title="Old Babel", image=LOC + "03_Old_Babel/03_Old_Babel_A.png",
         pan=((1.12, 0.03, 0.0), (1.04, -0.01, 0.0)), card=("OLD BABEL", "LV 15-80", "PVP"), lines=[
        dict(id="ENT31", text="West, Old Babel. A city sunk into the bay, its towers leaning on each other like tired giants."),
        dict(id="ENT32", text="Past the ridge, other Strays can hurt you. Some will want what you want.", short=True,
             dir="Not a threat. Advice from someone who's seen it."),
    ]),
    dict(key="rootwild", title="The Rootwild", image=LOC + "05_The_Rootwild/05_The_Rootwild_A.png",
         pan=((1.04, 0.0, 0.03), (1.13, 0.0, -0.02)), card=("THE ROOTWILD", "LV 40-150", "PVP"), lines=[
        dict(id="ENT33", text="East, the Rootwild. A forest that swallowed a city, with a highway up in its branches."),
    ]),
    dict(key="coast", title="The Drowned Coast", image=LOC + "06_The_Drowned_Coast/06_The_Drowned_Coast_C.png",
         pan=((1.05, -0.02, 0.0), (1.13, 0.02, 0.0)), card=("THE DROWNED COAST", "LV 60-200", "PVP"), lines=[
        dict(id="ENT34", text="Far west, the Drowned Coast. A lighthouse that still turns every night. It just doesn't shine."),
    ]),
    dict(key="underway", title="The Underway", image=LOC + "04_The_Underway/04_The_Underway_A.png",
         pan=((1.04, 0.0, 0.0), (1.16, 0.0, 0.0)), card=("THE UNDERWAY", "LV 100-300", "PVP"), lines=[
        dict(id="ENT35", text="Under all of it, the Underway. The old trains, in the dark. Learn the lines, and they'll take you anywhere."),
    ]),
    dict(key="glass", title="The Glasslands", image=LOC + "07_The_Glasslands/07_The_Glasslands_A.png",
         pan=((1.12, 0.0, 0.02), (1.04, 0.0, 0.0)), card=("THE GLASSLANDS", "LV 150-400", "PVP"), lines=[
        dict(id="ENT36", text="North-east, the Glasslands. So many stars fell there, the desert turned to glass."),
    ]),
    dict(key="frost", title="The Frostbound Reach", image=LOC + "08_The_Frostbound_Reach/08_The_Frostbound_Reach_C.png",
         pan=((1.04, -0.02, 0.0), (1.13, 0.02, 0.01)), card=("THE FROSTBOUND REACH", "LV 250-600", "PVP"), lines=[
        dict(id="ENT37", text="North-west, the Frostbound Reach. A broken sky-ship on the ice, and an old observatory on the highest peak."),
        dict(id="ENT38", text="Everyone climbs up there eventually.", dir="Private amusement. Don't explain it."),
    ]),
    dict(key="wound", title="The Wound", image=LOC + "09_The_Wound/09_The_Wound_A.png",
         pan=((1.04, 0.0, 0.0), (1.15, 0.0, 0.02)), card=("THE WOUND", "LV 500-1,200", "DEADZONE"), lines=[
        dict(id="ENT39", text="And north. Always north. The Wound, where the first star fell. It's still glowing.", short=True,
             dir="Lower. Respect, and a little fear."),
        dict(id="ENT40", text="Things gather there thick as ash. The rewards are richer. There are no rules."),
    ]),
    dict(key="isles", title="The Skyfall Isles", image=LOC + "10_The_Skyfall_Isles/10_The_Skyfall_Isles_A.png",
         pan=((1.04, 0.0, 0.03), (1.13, 0.0, -0.03)), card=("THE SKYFALL ISLES", "LV 900-2,000", "DEADZONE"), lines=[
        dict(id="ENT41", text="Above it, the Skyfall Isles. Ground held up by what's left of the stars."),
    ]),
    dict(key="descent", title="The Endless Descent", image=LOC + "11_The_Endless_Descent/11_The_Endless_Descent_A.png",
         pan=((1.04, 0.0, 0.0), (1.20, 0.0, 0.0)), card=("THE ENDLESS DESCENT", "LV 1,500+", "DEADZONE"), lines=[
        dict(id="ENT42", text="Below it, the Endless Descent. I've never seen the bottom. I don't think there is one."),
    ]),
    dict(key="rifts", title="Starfall Rifts", image=LOC + "12_Starfall_Rifts/12_Starfall_Rifts_B.png",
         pan=((1.13, 0.0, 0.0), (1.04, 0.0, 0.0)), card=("STARFALL RIFTS", "ANY LEVEL", "PVP"), lines=[
        dict(id="ENT43", text="And sometimes the air itself tears open. Whatever's inside will be exactly as strong as you are.",
             after=0.8),
    ]),
    dict(key="strays", title="Strays, and the singing", image=LOC + "05_The_Rootwild/05_The_Rootwild_B.png",
         pan=((1.05, 0.0, 0.0), (1.14, 0.02, -0.01)), lines=[
        dict(id="ENT44", text="You're not alone. Others woke up in cabs like yours. Some will help you. Some will hunt you."),
        dict(id="ENT45", text="Some forgot who they were, and kept fighting anyway. Don't let that be you.", dir="Quiet. This one hurts."),
        dict(id="ENT46", text="At night, if you hear singing, and the stars start to dim... walk the other way.",
             dir="Almost a whisper on the last four words.", after=0.8),
    ]),
    dict(key="rules", title="No one will show you", image=LOC + "06_The_Drowned_Coast/06_The_Drowned_Coast_A.png",
         pan=((1.04, 0.0, 0.0), (1.12, 0.0, 0.0)), lines=[
        dict(id="ENT47", text="Nobody here will hold your hand. No arrows. No X on the map.", short=True),
        dict(id="ENT48", text="If you find something, it'll be because you looked. So look at everything.", short=True),
        dict(id="ENT49", text="Especially the things that look like nothing.", short=True, dir="Quieter. This one matters most.", after=1.2),
    ]),
    dict(key="cab", title="Your truck", speaker="voice", image=SRC + "Story/EntranceScene/Frames/Entrance_Cab.png",
         pan=((1.04, 0.04, 0.0), (1.22, 0.10, 0.03)), lines=[
        dict(id="ENT50", text="That one's yours. Out of all of them.", short=True, dir="Tender. As if you'd been waiting a long time to say it."),
        dict(id="ENT51", text="...Okay.", short=True, after=0.6),
        dict(id="ENT52", text="Open your eyes.", short=True, dir="Barely there.", after=1.2),
    ]),
]

GRADES = [
    ("Historical", "HISTORICAL", (255, 179, 71)),
    ("Fable", "FABLE", (156, 199, 255)),
    ("GodTier", "GOD TIER", (255, 241, 193)),
    ("Void", "???", (0, 0, 0)),
]
PVP_COLORS = {"SAFE": (126, 190, 140), "HAVEN": (126, 190, 140), "PVP": (255, 179, 71), "DEADZONE": (224, 92, 80)}


def words(text):
    return len([w for w in text.replace("...", " ").split() if w.strip(".,")])


def line_seconds(line):
    """Estimated spoken length for subtitles before VO exists: slow, tired delivery (~2.5 words/s) plus pauses."""
    t = line["text"]
    s = 0.45 + words(t) / 2.5 + 0.55 * t.count("...") + 0.22 * max(0, t.count(". ") + t.count("? ") + t.count(", "))
    return round(s, 2)
