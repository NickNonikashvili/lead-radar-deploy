"""AFTERSKY entrance scene, v2: the 2-minute trailer cut. The single source of truth for the speech.
make_narration.py voices it, make_entrance.py builds the in-game data, subtitles, sheet and package, and
make_trailer.py builds the preview video. Edit lines HERE, then re-run those.

Speaker: one NARRATOR, an old wizard storyteller. Deep, gravelly, slow and grave, with a little dry humour.
(The original soft "Voice" opening was removed at the designer's request.)

Rules kept (GDD sections 4 and 13): it talks about the world, never about secrets. It never says this is Earth,
never names Wren, the Engine or the Firmament, never hints where a star fell or how a mission triggers, never
mentions level gates, and never shows the hidden observatory (Location 13).

Line fields: id, text, short (in the 1-minute cut too), dir (direction for the voice), after (extra silence, s),
grade (lights a star on the grade card). Beat fields: key, image, pan ((scale, x, y) start -> end), card, special.
"""

SRC = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
LOC = SRC + "Location_Designs/"

BEATS = [
    dict(key="fall", title="Once, the sky was full", image=SRC + "UI/LoadingScreen/Loading_KeyArt.png",
         pan=((1.30, 0.0, 0.14), (1.10, 0.0, 0.02)), lines=[
        dict(id="ENT01", text="Once, the sky was full.", short=True, dir="Slow. Grave. Let it hang.", after=0.4),
        dict(id="ENT02", text="Every star was a story. Heroes. Fables. And gods.", short=True, dir="Each word a treasure."),
        dict(id="ENT03", text="And then... the stars began to fall.", short=True, dir="Darker. The music drops out under it.", after=0.6),
    ]),
    dict(key="woke", title="You woke", image=LOC + "01_Graveyard_of_Trucks/01_Graveyard_of_Trucks_A.png",
         pan=((1.04, 0.0, 0.0), (1.16, 0.0, -0.02)), card=("THE GRAVEYARD OF TRUCKS", "LV 1-15", "SAFE"), lines=[
        dict(id="ENT04", text="You died, Stray... and woke at the end of the world.", short=True, dir="Direct. To the player."),
        dict(id="ENT05", text="In a valley of rusted trucks. Yes. Trucks, indeed.", dir="A dry, private smile on 'indeed'."),
    ]),
    dict(key="hidden", title="Where they went", image=LOC + "12_Starfall_Rifts/12_Starfall_Rifts_C.png",
         pan=((1.05, 0.0, 0.0), (1.18, 0.0, 0.0)), lines=[
        dict(id="ENT06", text="Every fallen star hides somewhere in these ruins, waiting to be remembered.", short=True),
        dict(id="ENT07", text="Find one. Earn it. And its legend becomes your power.", short=True, dir="Rising. A promise."),
    ]),
    dict(key="grades", title="Four kinds of light", image=None, special="grades", lines=[
        dict(id="ENT08", text="Amber, for the heroes of history.", grade="Historical"),
        dict(id="ENT09", text="Silver, for the fables.", grade="Fable"),
        dict(id="ENT10", text="White-gold, for the gods.", grade="GodTier"),
        dict(id="ENT11", text="And one star with no light at all... that only one soul may ever hold.", grade="Void",
             dir="Quieter. A secret he won't tell.", after=0.3),
    ]),
    dict(key="kindle", title="Kindle", image=LOC + "02_Kindle/02_Kindle_C.png",
         pan=((1.14, 0.0, 0.04), (1.04, 0.0, 0.0)), card=("KINDLE", "THE LAST TOWN", "HAVEN"), lines=[
        dict(id="ENT12", text="In Kindle, the last town, an undying lantern counts every star remembered."),
    ]),
    dict(key="forgotten", title="The Forgotten", image=SRC + "Story/EntranceScene/Frames/Entrance_Forgotten.png",
         pan=((1.04, 0.0, 0.0), (1.22, 0.02, 0.02)), lines=[
        dict(id="ENT13", text="Beyond it, the Forgotten hunt. Paper, ink and ash.", short=True, dir="Low and dangerous."),
        dict(id="ENT14", text="Break them. Take their star dust. Forge your weapons from their remains.", dir="Hard, rhythmic."),
        dict(id="ENT15", text="And grow stronger... without end.", short=True),
    ]),
    dict(key="oldbabel", title="Old Babel", image=LOC + "03_Old_Babel/03_Old_Babel_A.png",
         pan=((1.16, 0.03, 0.0), (1.04, -0.01, 0.0)), card=("OLD BABEL", "LV 15-80", "PVP"), lines=[
        dict(id="ENT16", text="Run the sunken towers of Old Babel.", short=True, dir="The montage starts. Faster now."),
    ]),
    dict(key="rootwild", title="The Rootwild", image=LOC + "05_The_Rootwild/05_The_Rootwild_A.png",
         pan=((1.04, 0.0, 0.03), (1.16, 0.0, -0.02)), card=("THE ROOTWILD", "LV 40-150", "PVP"), lines=[
        dict(id="ENT17", text="Climb the forest that swallowed a city."),
    ]),
    dict(key="coast", title="The Drowned Coast", image=LOC + "06_The_Drowned_Coast/06_The_Drowned_Coast_B.png",
         pan=((1.05, -0.02, 0.0), (1.16, 0.02, 0.0)), card=("THE DROWNED COAST", "LV 60-200", "PVP"), lines=[
        dict(id="ENT18", text="Wade the Drowned Coast."),
    ]),
    dict(key="underway", title="The Underway", image=LOC + "04_The_Underway/04_The_Underway_A.png",
         pan=((1.04, 0.0, 0.0), (1.20, 0.0, 0.0)), card=("THE UNDERWAY", "LV 100-300", "PVP"), lines=[
        dict(id="ENT19", text="Ride the dark rails of the Underway."),
    ]),
    dict(key="glass", title="The Glasslands", image=LOC + "07_The_Glasslands/07_The_Glasslands_A.png",
         pan=((1.16, 0.0, 0.02), (1.04, 0.0, 0.0)), card=("THE GLASSLANDS", "LV 150-400", "PVP"), lines=[
        dict(id="ENT20", text="Cross the Glasslands, where the desert burned to mirror..."),
    ]),
    dict(key="frost", title="The Frostbound Reach", image=LOC + "08_The_Frostbound_Reach/08_The_Frostbound_Reach_A.png",
         pan=((1.04, -0.02, 0.0), (1.16, 0.02, 0.01)), card=("THE FROSTBOUND REACH", "LV 250-600", "PVP"), lines=[
        dict(id="ENT21", text="...and the frozen peaks of the Frostbound Reach."),
    ]),
    dict(key="wound", title="The Wound", image=LOC + "09_The_Wound/09_The_Wound_A.png",
         pan=((1.04, 0.0, 0.0), (1.20, 0.0, 0.02)), card=("THE WOUND", "LV 500-1,200", "DEADZONE"), lines=[
        dict(id="ENT22", text="And always, to the north... the Wound, where the first star fell.", short=True, dir="Awe. Slower."),
        dict(id="ENT23", text="There are no rules there.", short=True, dir="Flat. A warning.", after=0.2),
    ]),
    dict(key="isles", title="The Skyfall Isles", image=LOC + "10_The_Skyfall_Isles/10_The_Skyfall_Isles_A.png",
         pan=((1.04, 0.0, 0.03), (1.16, 0.0, -0.03)), card=("THE SKYFALL ISLES", "LV 900-2,000", "DEADZONE"), lines=[
        dict(id="ENT24", text="Above it, islands float on broken starlight."),
    ]),
    dict(key="descent", title="The Endless Descent", image=LOC + "11_The_Endless_Descent/11_The_Endless_Descent_A.png",
         pan=((1.04, 0.0, 0.0), (1.26, 0.0, 0.0)), card=("THE ENDLESS DESCENT", "LV 1,500+", "DEADZONE"), lines=[
        dict(id="ENT25", text="Below it, a tower that descends... forever."),
    ]),
    dict(key="rifts", title="Starfall Rifts", image=LOC + "12_Starfall_Rifts/12_Starfall_Rifts_B.png",
         pan=((1.16, 0.0, 0.0), (1.04, 0.0, 0.0)), card=("STARFALL RIFTS", "ANY LEVEL", "PVP"), lines=[
        dict(id="ENT26", text="And even the air itself can tear open."),
    ]),
    dict(key="strays", title="Others like you", image=LOC + "02_Kindle/02_Kindle_B.png",
         pan=((1.05, 0.0, 0.0), (1.15, 0.02, -0.01)), lines=[
        dict(id="ENT27", text="Others woke as you did. Some will stand beside you. Some will hunt you.", short=True),
    ]),
    dict(key="rules", title="No one will show you", image=LOC + "06_The_Drowned_Coast/06_The_Drowned_Coast_A.png",
         pan=((1.04, 0.0, 0.0), (1.14, 0.0, 0.0)), lines=[
        dict(id="ENT28", text="No one will show you the way. Only what you are wise enough to see.", short=True,
             dir="Wise. Almost kind.", after=0.4),
    ]),
    dict(key="title", title="Remember them", image=SRC + "Story/EntranceScene/Frames/Entrance_Cab.png",
         pan=((1.04, 0.04, 0.0), (1.24, 0.10, 0.03)), special="title", lines=[
        dict(id="ENT29", text="The stars fell.", short=True, dir="The music swells. Big.", after=0.2),
        dict(id="ENT30", text="You woke up.", short=True, after=0.2),
        dict(id="ENT31", text="Remember them.", short=True, dir="The last word lands on the title.", after=1.0),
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
    """Estimated spoken length before the voice exists (slow, grave delivery ~2.3 words/s, plus pauses)."""
    t = line["text"]
    s = 0.4 + words(t) / 2.3 + 0.5 * t.count("...") + 0.2 * max(0, t.count(". ") + t.count(", "))
    return round(s, 2)
