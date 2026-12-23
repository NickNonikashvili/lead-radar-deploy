"""Title and loading screen background (OpenAI image edits; references = the game's own concept art).
   python3 make_title_art.py OUT_DIR [model] [size]"""
import base64, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
A = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
OUT = sys.argv[1]; MODEL = sys.argv[2] if len(sys.argv) > 2 else "gpt-image-2.6-sunburst"; SIZE = sys.argv[3] if len(sys.argv) > 3 else "2560x1440"
COMMON = """
Three large pale cracked fragments of a broken moon hang in the upper right sky, like in the reference paintings. A handful of falling stars cross the sky, each with a long soft white-gold tail; there are NO fixed stars in the sky at all, only the falling ones.
Composition for a game main menu: the LEFT 38 percent of the picture is calm, darker and simple (deep indigo dusk sky fading into soft dark hills and mist, no bright spots, no detail, no characters), because menu text is placed there. Everything important sits in the centre and right. The lowest 15 percent is darker, soft foreground.
Cinematic wide establishing shot, enormous depth: detailed dark foreground, glowing middle distance, hazy far distance. Beautiful volumetric light, light mist in the valleys, drifting embers, rich but tasteful colour, crisp professional finish like the title screen of a big-budget fantasy adventure game. Stylized 3D game key art in the same painting style as the references. Family friendly. No text, no letters, no logo, no user interface, no frame, no watermark."""
SCENES = {
 "overlook": ("""Wide 16:9 background painting for the main menu of an original fantasy action RPG about stars that have fallen to the earth.
Scene: last light of dusk. On the right third, on the roof of an old rusted truck half buried in grey ash at the edge of a cliff, stands one small lone traveller seen from behind, long red scarf and torn cloak blowing to the left, holding up a warm glowing lantern (same hero design as the reference portrait). Below and beyond them the whole colourful world opens up: a flooded, overgrown city of leaning skyscrapers with warm windows and turquoise water, a giant glowing world tree in an emerald forest, and on the far horizon a tall column of white-gold light rising from a crater with small floating islands and waterfalls around it. Sky: a gradient from deep indigo at the top left through violet to magenta, rose and gold at the horizon on the right.""",
   ["Redesign_v3/Art/Regions/Old_Babel.png", "Redesign_v3/Art/Regions/The_Wound.png", "Redesign_v3/Art/Races/Human.png", "Location_Designs/01_Graveyard_of_Trucks/01_Graveyard_of_Trucks_A.png"]),
 "lantern": ("""Wide 16:9 background painting for the main menu of an original fantasy action RPG about stars that have fallen to the earth.
Scene: blue hour. On a ridge in the centre right stands a small town built from salvaged trucks, tin roofs and wooden towers, strung with hundreds of warm orange lanterns; one great lantern burns on its highest tower like a lighthouse. A winding path with a lone traveller in a red scarf, seen small from behind and carrying a lantern, leads from the dark foreground of rusted trucks and grey ash up to the town. Far behind the town, beyond layered misty valleys, a tall column of white-gold light rises from the horizon with small floating islands around it, and one large fallen star has just struck the hills and glows. Sky: deep sapphire and violet with a band of rose and amber at the horizon, soft dramatic clouds lit from below.""",
   ["Location_Designs/02_Kindle/02_Kindle_A.png", "Redesign_v3/Art/Regions/The_Wound.png", "Redesign_v3/Art/Races/Human.png", "Redesign_v3/Art/Regions/The_Frostbound_Reach.png"]),
}
def make(name):
    scene, refs = SCENES[name]
    cmd = ["curl", "-s", "--max-time", "580", "https://api.openai.com/v1/images/edits", "-H", "Authorization: Bearer proxy-injected",
           "--form-string", "model=" + MODEL, "--form-string", "prompt=" + scene + COMMON, "--form-string", "size=" + SIZE, "--form-string", "quality=high", "--form-string", "n=2"]
    for r in refs: cmd += ["-F", "image[]=@" + A + r]
    res = subprocess.run(cmd, capture_output=True, text=True).stdout
    try: d = json.loads(res)
    except Exception: return name, "no JSON: " + res[:300]
    if "data" not in d: return name, json.dumps(d)[:500]
    for i, x in enumerate(d["data"]): open(f"{OUT}/title_{name}_{i}.png", "wb").write(base64.b64decode(x["b64_json"]))
    return name, len(d["data"]), d.get("usage", {})
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(make, SCENES): print(r, flush=True)
