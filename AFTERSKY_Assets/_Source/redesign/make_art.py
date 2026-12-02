"""v3 concept art with the OpenAI image API (gpt-image-2): colorful region repaints (composition kept from the
existing renders), the painted 2D world map (from map_sketch.py) and the 8 race portraits.
    python3 _Source/redesign/make_art.py [only_name ...]
Writes Redesign_v3/Art/Regions/*.png, Redesign_v3/Art/Map/map_painted.png, Redesign_v3/Art/Races/*.png"""
import os, sys, json, base64, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

R = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
ART = R + "Redesign_v3/Art/"
LOC = R + "Location_Designs/"
SCR = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/img/"
MODEL = "gpt-image-2"
KEEP = (" Keep the same composition, camera angle, buildings, terrain shapes and objects as the input image. If three pale "
        "broken moon fragments float in the sky, keep them as cracked pale moon fragments. Detailed stylized 3D game render, "
        "bright, saturated and colorful like the key art of a hit Roblox action RPG, inviting and adventurous. No text, no "
        "logos, no UI, no people in the foreground.")
REGIONS = {
    "Old_Babel": ("03_Old_Babel/03_Old_Babel_A.png", "Golden-hour sunset: coral, magenta and amber sky with soft clouds, glowing turquoise water in the flooded streets, lush green vines and colorful hanging banners on the tilted skyscrapers, warm window lights, sparkling light."),
    "The_Rootwild": ("05_The_Rootwild/05_The_Rootwild_A.png", "Enchanted emerald forest: shafts of warm sunlight through the giant canopy, jade and lime leaves, glowing turquoise and pink bioluminescent flowers, golden fireflies, mossy highway, the World Tree glowing softly in the distance."),
    "The_Drowned_Coast": ("06_The_Drowned_Coast/06_The_Drowned_Coast_A.png", "Tropical lagoon at bright midday: crystal turquoise water, pastel-painted houses (mint, peach, lilac, lemon) half underwater, coral and lily pads, seabirds, a candy-striped lighthouse, puffy white clouds in a blue sky."),
    "The_Underway": ("04_The_Underway/04_The_Underway_A.png", "Magical neon metro: glowing cyan and magenta crystal veins in the tunnel walls, colorful murals, warm hanging lanterns, light reflecting on wet tiles, floating sparkles."),
    "The_Glasslands": ("07_The_Glasslands/07_The_Glasslands_A.png", "Prismatic crystal desert at dusk: rainbow light refracting through magenta, cyan and gold glass spires, glittering glass rain catching the light, a violet and peach sky, a glowing golden mirage city on the horizon."),
    "The_Frostbound_Reach": ("08_The_Frostbound_Reach/08_The_Frostbound_Reach_A.png", "Breathtaking aurora night: ribbons of green, violet and pink aurora, sparkling bright blue-white snow, deep sapphire sky full of light, warm orange lights at the crashed sky-ship."),
    "The_Wound": ("09_The_Wound/09_The_Wound_A.png", "Radiant star crater: white-gold and rose light pouring from the centre, rainbow-edged pillars of light, glowing crystal veins in the ground, floating islands with small waterfalls catching the light."),
    "The_Skyfall_Isles": ("10_The_Skyfall_Isles/10_The_Skyfall_Isles_A.png", "Floating sky islands in a pastel dawn: lush grass and flowers on the islands, waterfalls pouring into the sky, soft pink and lavender clouds, golden light beams, a rainbow."),
    "The_Endless_Descent": ("11_The_Endless_Descent/11_The_Endless_Descent_C.png", "An enchanted underground palace floor: sapphire blue and gold tiles, glowing runes, braziers with turquoise flames, polished marble reflections."),
    "Starfall_Rifts": ("12_Starfall_Rifts/12_Starfall_Rifts_B.png", "A cosmic rift tearing open a colorful street: deep purple, magenta and teal nebula light spilling out, swirling stars and glittering shards, vivid rim light on the buildings."),
}
MAP_PROMPT = ("Turn this rough layout sketch into a beautiful, high-quality hand-painted 2D fantasy world map for a video game, "
              "viewed straight from above. Keep every region exactly where it is, with the same shapes and sizes: a snowy mountain "
              "range top-left beside the ocean, a glowing white-gold crater with small floating islands at the top centre, a "
              "prismatic crystal glass desert top-right, a huge emerald forest with one giant world tree on the right, a sunken "
              "city of towers in a turquoise bay on the left joined to the ocean by a channel, a flooded pastel seaside town "
              "bottom-left with a lighthouse, a grey ash valley full of rusted trucks at the bottom centre with a small lantern-lit "
              "town on the ridge just above it, and the deep blue ocean along the whole west edge. Keep the small purple crystal "
              "rift markers and the small white station markers. Rich, vivid colors everywhere except the grey ash valley and its "
              "town, which stay grey and dusty. Painterly, detailed, crisp, modern fantasy game map. No text, no labels, no "
              "compass, no borders, no frame.")
STYLE = ("Stylized 3D fantasy action RPG character concept art, full body, standing, front three-quarter view, on a soft "
         "plain light grey studio background, bright colorful lighting, clean readable silhouette, detailed costume, "
         "post-apocalyptic fantasy adventurer outfit made from salvaged and enchanted gear. No text, no logo, no frame.")
RACES = {
    "Human": "A human adventurer: sturdy and determined young person, practical patched leather and canvas gear in warm browns and red, a small glowing lantern on the belt.",
    "Elf": "An elf: tall and graceful with long pointed ears and silver-blond hair, light armor of moss-green leaves and silver filigree, a slender bow.",
    "Dwarf": "A dwarf: short, broad and powerful with a braided copper beard, riveted iron and brass armor, forge goggles on the head and a big smithing hammer.",
    "Wildkin": "A wildkin beast-folk: fox ears and a bushy fox tail, agile stance, fur-trimmed scavenger gear in orange and teal, clawed gauntlets.",
    "Tideborn": "A tideborn merfolk: blue-green skin with shimmering scale patterns, fin-like ears, gill lines on the neck, coral and pearl ornaments, a trident.",
    "Sylph": "A sylph fae: small and light with translucent glowing butterfly wings, glowing freckles, a cloak of flower petals in pink and lilac.",
    "Ashen": "An ashen: pale ash-grey skin with glowing ember cracks, ember-orange eyes, a tattered dark hooded cloak with smoke wisps rising from it.",
    "Starborn": "A starborn: a celestial person whose skin is dusted with tiny constellation freckles, flowing starlight hair, a halo of tiny white-gold stars, robes of deep blue night sky.",
}


def call(kind, name, prompt, src=None, size="1536x1024", quality="high"):
    out = {"region": ART + "Regions/%s.png", "map": ART + "Map/%s.png", "race": ART + "Races/%s.png"}[kind] % name
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out):
        return name, "exists"
    with tempfile.TemporaryDirectory() as td:
        resp = td + "/r.json"
        if src:
            im = Image.open(src).convert("RGB")
            im.thumbnail((1536, 1536))
            im.save(td + "/in.png")
            cmd = ["curl", "-s", "https://api.openai.com/v1/images/edits", "-H", "Authorization: Bearer sk-placeholder",
                   "-F", "model=" + MODEL, "-F", "image=@" + td + "/in.png", "-F", "size=" + size, "-F", "quality=" + quality,
                   "-F", "prompt=" + prompt, "-o", resp, "-w", "%{http_code}"]
        else:
            body = td + "/b.json"
            json.dump(dict(model=MODEL, prompt=prompt, size=size, quality=quality), open(body, "w"))
            cmd = ["curl", "-s", "https://api.openai.com/v1/images/generations", "-H", "Authorization: Bearer sk-placeholder",
                   "-H", "Content-Type: application/json", "-d", "@" + body, "-o", resp, "-w", "%{http_code}"]
        for attempt in range(2):
            code = subprocess.run(cmd, capture_output=True, text=True).stdout
            d = json.load(open(resp)) if os.path.exists(resp) else {}
            if code == "200" and "data" in d:
                open(out, "wb").write(base64.b64decode(d["data"][0]["b64_json"]))
                return name, "ok"
        return name, "FAILED %s %s" % (code, str(d)[:200])


jobs = [("region", k, v[1] + KEEP, LOC + v[0]) for k, v in REGIONS.items()]
jobs.append(("map", "map_painted", MAP_PROMPT, SCR + "map_sketch.png"))
jobs += [("race", k, v + " " + STYLE, None) for k, v in RACES.items()]
only = sys.argv[1:]
if only:
    jobs = [j for j in jobs if j[1] in only]
json.dump([dict(kind=j[0], name=j[1], prompt=j[2], source=j[3]) for j in jobs], open(ART + "prompts.json", "w"), indent=1)
with ThreadPoolExecutor(3) as ex:
    futs = [ex.submit(call, kind, name, prompt, src, "1024x1536" if kind == "race" else "1536x1024", "medium" if kind == "race" else "high")
            for kind, name, prompt, src in jobs]
    for f in futs:
        print(*f.result(), flush=True)
