"""Top-down layout sketch for the v3 painted world map (every region at its real world position).
The sketch is fed to the image model as the composition to paint over; labels are added afterwards."""
import sys, math, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/map")
import world_data as Wd
from PIL import Image, ImageDraw, ImageFilter

W, H = 1536, 1024
X0, X1, Y0, Y1 = -11000, 9800, -3900, 9970


def P(x, y):
    return ((x - X0) / (X1 - X0) * W, (Y1 - y) / (Y1 - Y0) * H)


def E(cx, cy, rx, ry):
    a, b = P(cx - rx, cy + ry), P(cx + rx, cy - ry)
    return [a[0], a[1], b[0], b[1]]


rnd = random.Random(4)
im = Image.new("RGB", (W, H), (110, 160, 95))
d = ImageDraw.Draw(im)
# sea: everything west of the coast, the bay and its channel
d.polygon([P(-13600, 12000), P(-7600, 12000), P(-7700, 4300), P(-8200, 700), P(-8100, -2900), P(-7600, -6400), P(-13600, -6400)], fill=(40, 130, 190))
d.ellipse(E(*Wd.BAY["centre"], *Wd.BAY["radii"]), fill=(60, 175, 200))
(a, b, w) = Wd.CHANNEL
d.line([P(*a), P(*b)], fill=(60, 175, 200), width=int(w / (X1 - X0) * W))
# regions
reg = Wd.R


def blob(key, col, shrink=0.9):
    x0, x1, y0, y1 = reg[key]["extent"]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.ellipse(E(cx, cy, (x1 - x0) / 2 * shrink, (y1 - y0) / 2 * shrink), fill=col)


blob("frostbound", (225, 235, 245))
blob("glasslands", (235, 190, 225))
blob("rootwild", (40, 120, 60))
blob("coast", (120, 210, 200))
# frostbound mountains
for _ in range(70):
    x, y = rnd.uniform(-7600, -2600), rnd.uniform(4600, 9400)
    px, py = P(x, y)
    s = rnd.uniform(10, 22)
    d.polygon([(px - s, py + s * 0.8), (px, py - s), (px + s, py + s * 0.8)], fill=(150, 165, 190), outline=(255, 255, 255))
# glasslands crystals
for _ in range(80):
    x, y = rnd.uniform(2600, 7400), rnd.uniform(4300, 8100)
    px, py = P(x, y)
    s = rnd.uniform(4, 10)
    d.polygon([(px, py - s * 2), (px + s * 0.6, py), (px, py + s * 0.4), (px - s * 0.6, py)], fill=rnd.choice([(120, 230, 255), (255, 140, 220), (255, 230, 120)]))
# rootwild trees + world tree
for _ in range(260):
    x, y = rnd.uniform(2300, 6300), rnd.uniform(-1500, 2900)
    px, py = P(x, y)
    s = rnd.uniform(5, 10)
    d.ellipse([px - s, py - s, px + s, py + s], fill=rnd.choice([(30, 100, 45), (50, 140, 60), (70, 160, 70)]))
tx, ty = P(*Wd.LANDMARKS["world_tree"]["pos"])
d.ellipse([tx - 30, ty - 30, tx + 30, ty + 30], fill=(90, 190, 90), outline=(255, 240, 150), width=3)
# old babel towers in the bay
for _ in range(60):
    x, y = rnd.uniform(-4800, -2400), rnd.uniform(300, 2200)
    px, py = P(x, y)
    d.rectangle([px - 4, py - rnd.uniform(6, 16), px + 4, py + 4], fill=(150, 150, 165), outline=(80, 80, 95))
# drowned coast houses
for _ in range(60):
    x, y = rnd.uniform(-7700, -5200), rnd.uniform(-2800, 500)
    px, py = P(x, y)
    d.rectangle([px - 4, py - 4, px + 4, py + 4], fill=rnd.choice([(255, 200, 200), (200, 255, 210), (220, 200, 255), (255, 240, 190)]))
lx, ly = P(*Wd.LANDMARKS["lighthouse"]["pos"])
d.polygon([(lx - 5, ly + 8), (lx, ly - 16), (lx + 5, ly + 8)], fill=(255, 255, 255), outline=(200, 60, 60))
# the wound + skyfall isles
wx, wy = P(*Wd.WOUND["centre"])
r1 = Wd.WOUND["rim_r"] / (X1 - X0) * W
d.ellipse([wx - r1 * 1.6, wy - r1 * 1.6, wx + r1 * 1.6, wy + r1 * 1.6], fill=(200, 180, 150))
d.ellipse([wx - r1, wy - r1, wx + r1, wy + r1], fill=(255, 245, 210), outline=(255, 210, 120), width=4)
d.ellipse([wx - r1 * 0.35, wy - r1 * 0.35, wx + r1 * 0.35, wy + r1 * 0.35], fill=(255, 255, 255))
for _ in range(9):
    a = rnd.uniform(0, 6.28)
    rr = r1 * rnd.uniform(0.5, 1.1)
    ix, iy = wx + math.cos(a) * rr, wy + math.sin(a) * rr
    d.ellipse([ix - 9, iy - 6, ix + 9, iy + 6], fill=(120, 200, 110), outline=(90, 70, 50))
# ash zone: grey, desaturated valley + ridge town
ash = Image.new("L", (W, H), 0)
ad = ImageDraw.Draw(ash)
ad.ellipse(E(0, -1300, 1500, 2400), fill=255)
ash = ash.filter(ImageFilter.GaussianBlur(40))
grey = Image.new("RGB", (W, H), (95, 92, 88))
im = Image.composite(grey, im, ash)
d = ImageDraw.Draw(im)
for _ in range(120):
    x, y = rnd.uniform(-800, 800), rnd.uniform(-3200, -600)
    px, py = P(x, y)
    d.rectangle([px - 3, py - 2, px + 3, py + 2], fill=rnd.choice([(130, 90, 70), (110, 110, 115), (150, 120, 80)]))
kx, ky = P(0, 0)
d.ellipse([kx - 16, ky - 12, kx + 16, ky + 12], fill=(140, 110, 80), outline=(255, 180, 70), width=2)
d.ellipse([kx - 4, ky - 4, kx + 4, ky + 4], fill=(255, 200, 90))
# underway stations and rifts
for name, st in Wd.STATIONS.items():
    pos = st["pos"] if isinstance(st, dict) else st
    sx, sy = P(*pos[:2])
    d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(255, 255, 255), outline=(40, 40, 40), width=2)
for (x, y) in Wd.RIFT_ICONS:
    px, py = P(x, y)
    d.polygon([(px, py - 14), (px + 5, py), (px, py + 14), (px - 5, py)], fill=(160, 60, 220), outline=(255, 255, 255))
im = im.filter(ImageFilter.GaussianBlur(1.2))
im.save(sys.argv[1] if len(sys.argv) > 1 else "map_sketch.png")
print("sketch saved")
