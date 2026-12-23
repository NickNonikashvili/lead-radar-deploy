"""blender -b --python render_lineup.py -- <set> <before|after> : side-on line-up at true relative size (orthographic)."""
import bpy, sys, json, os, math
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.abspath(HERE + "/../..")
name, mode = sys.argv[sys.argv.index("--") + 1:][:2]
SETS = {
 "beasts": ["Hollowed_Husk_A", "Rust_Rat", "Tunnel_Rat_Swarm", "Glass_Crow", "Echo_Bat", "Lantern_Moth", "Aurora_Fox", "Thorn_Wolf", "Barkback_Boar", "Rimehorn_Ram", "Crane_Stalker"],
 "missions": ["Hollowed_Husk_A", "The_Big_Bad_Wolf", "Ashborn_Alpha", "Great_Grey_Wolf", "The_Kitsune", "The_Hare", "Golden_Goose", "Riddle_Owl", "The_Frog", "Momotaro_Dog", "White_Pigeon"],
 "people": ["Hollowed_Husk_A", "Wren", "Lighthouse_Echo", "Tide_Wraith", "Signal_Wraith", "Stationmaster", "Unwritten_Knight", "Storm_Harpy", "Kashchei_the_Deathless", "Forgotten_King", "Bull_Headed_Forgotten"],
 "check": ["The_Big_Bad_Wolf", "Ashborn_Alpha", "Great_Grey_Wolf", "Sun_Swallowing_Wolf", "Three_Headed_Hound", "The_Kitsune", "Giants_Stallion", "The_Headless_Horseman", "The_Devourer"],
 "items": ["Hollowed_Husk_A", "Barrel_Drum", "Crate_Wooden", "Underway_Turnstile", "Underway_Ticket_Machine", "Drowned_Coast_Picket_Fence_Section", "Shanty_Wall_Door", "Ballroom_Clock", "Grandmothers_Bed", "Shipping_Container_20ft", "Truck_Cab_Waking"],
}
FRONT = {"Glass_Crow", "Echo_Bat", "Lantern_Moth", "Storm_Harpy"} | set(SETS["people"]) | set(SETS["items"]) - {"Truck_Cab_Waking", "Shipping_Container_20ft", "Grandmothers_Bed"}
T = {r["name"]: r for r in json.load(open(HERE + "/../1_UPDATE_RULES/REAL_SCALE_TABLE.json"))["rows"] if r["kind"] not in ("worn", "sky")}
M = {a["name"]: a for a in json.load(open(A + "/manifest.json"))["assets"] if not a["category"].startswith("Constell")}
bpy.ops.wm.read_factory_settings(use_empty=True)
x, marks, top = 0.0, [], 0
for n in SETS[name]:
    old = set(bpy.data.objects)
    p = f'{os.environ.get("FIXDIR", "")}/{n}.fbx'
    bpy.ops.import_scene.fbx(filepath=p if os.path.exists(p) else f'{A}/{M[n]["folder"]}/{n}.fbx')
    new = [o for o in bpy.data.objects if o not in old]
    bpy.context.view_layer.update()
    root = bpy.data.objects.new("R_" + n, None); bpy.context.scene.collection.objects.link(root)
    for o in new:
        if o.parent is None: o.parent = root
    f = T[n]["factor"] if mode == "after" else 1
    root.scale = (f,) * 3
    if n not in FRONT: root.rotation_euler = (0, 0, math.radians(90 if name != "x" else 0))
    bpy.context.view_layer.update()
    lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
    for o in new:
        if o.type == "MESH":
            for b in o.bound_box:
                v = o.matrix_world @ Vector(b)
                for k in range(3): lo[k] = min(lo[k], v[k]); hi[k] = max(hi[k], v[k])
    root.location = (x - lo.x, -(lo.y + hi.y) / 2, -lo.z)
    marks.append([n, x, hi.x - lo.x, hi.z - lo.z]); x += hi.x - lo.x + 2.2; top = max(top, hi.z - lo.z)
W = x - 2.2
sc = bpy.context.scene
cam = bpy.data.objects.new("C", bpy.data.cameras.new("C")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; span = float(os.environ.get("SPAN", W + 4)); cam.data.ortho_scale = span
cam.location = (W / 2, -80, 0); cam.rotation_euler = (math.radians(90), 0, 0); cam.data.clip_end = 400
H = float(os.environ.get("HT", top + 2.5)); RX = 2400
sc.render.resolution_x = RX; sc.render.resolution_y = int(RX * H / span); cam.location.z = H / 2 - 0.9
def plane(sz, loc, rot, col):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); p = bpy.context.object; p.scale = (*sz, 1)
    m = bpy.data.materials.new("m"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = 1; p.data.materials.append(m)
plane((400, 60), (W / 2, 0, 0), (0, 0, 0), (.16, .17, .2)); plane((400, 200), (W / 2, 29, 50), (math.radians(90), 0, 0), (.1, .115, .15))
for i in range(1, int(H / 3) + 1): plane((400, .05), (W / 2, 28.9, i * 3), (math.radians(90), 0, 0), (.3, .32, .36))
s = bpy.data.lights.new("s", "SUN"); s.energy = 4; s.angle = .2; so = bpy.data.objects.new("s", s); so.rotation_euler = (math.radians(48), 0, math.radians(28)); sc.collection.objects.link(so)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.55, .62, .75, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .9
sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 3; sc.render.threads_mode = "FIXED"; sc.render.threads = 2
out = os.environ["OUT"] + f"/{name}_{mode}"
sc.render.filepath = out + ".png"; bpy.ops.render.render(write_still=True)
json.dump({"marks": marks, "span": span, "W": W, "H": H, "base": 0.9 - 0}, open(out + ".json", "w"))
