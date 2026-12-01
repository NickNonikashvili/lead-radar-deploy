"""Export the world heightfield as Roblox Terrain Editor import tiles (heightmap + colormap).

    python3 _Source/scenes/map/export_roblox_terrain.py

Reads the map build cache (height.npy, masks.npz written by gen_terrain.py) and writes
World_Build/Terrain/:
  heightmap_tile_rC.png   16-bit grayscale, 1024x1024, 6 studs/pixel, black = -400, white = +1700
  heightmap8_tile_rC.png  8-bit fallback (8.2 studs per grey level)
  colormap_tile_rC.png    Roblox default terrain-material colours (one material per pixel)
  material_index_full.png full-world material map (index colours) + preview
  terrain_tiles.json      every tile's Roblox Position (centre) and Size (studs) for the import dialog
Coordinates: Roblox X = map x (east), Roblox Z = -map y (north is -Z), Roblox Y = elevation.
Image top = north (-Z).
"""
import os, json, math
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/mapbuild"
OUT = os.path.join(HERE, "..", "..", "..", "World_Build", "Terrain")
OUT = os.path.abspath(OUT)
os.makedirs(OUT, exist_ok=True)

import sys
sys.path.insert(0, HERE)
import world_data as W

STEP = 6.0
X0, X1, Y0, Y1 = W.DOMAIN
H = np.load(os.path.join(CACHE, "height.npy"))          # rows south->north, cols west->east
M = np.load(os.path.join(CACHE, "masks.npz"))

# playable crop
CX0, CX1, CY0, CY1 = -9600.0, 8400.0, -3800.0, 10400.0
c0, c1 = int((CX0 - X0) / STEP), int((CX1 - X0) / STEP)
r0, r1 = int((CY0 - Y0) / STEP), int((CY1 - Y0) / STEP)
h = H[r0:r1, c0:c1].astype(np.float32)
HMIN, HMAX = -400.0, 1700.0
h = np.clip(h, HMIN, HMAX)
ny, nx = h.shape
xs = CX0 + (np.arange(nx) + 0.5) * STEP
ys = CY0 + (np.arange(ny) + 0.5) * STEP
XX, YY = np.meshgrid(xs, ys)


def mask(name):
    a = M[name].astype(np.float32)                        # 30-stud grid over full DOMAIN, rows south->north
    mstep = float(M["step"])
    mr0, mr1 = int((CY0 - Y0) / mstep), int(math.ceil((CY1 - Y0) / mstep))
    mc0, mc1 = int((CX0 - X0) / mstep), int(math.ceil((CX1 - X0) / mstep))
    sub = a[mr0:mr1, mc0:mc1]
    im = Image.fromarray(sub, mode="F").resize((nx, ny), Image.BILINEAR)
    return np.asarray(im)


forest, glass, coastal, babel = mask("forest"), mask("glass"), mask("coastal"), mask("babel")
frost, graveyard, snow = mask("frost"), mask("graveyard"), mask("snow")
gy, gx = np.gradient(h, STEP)
slope = np.degrees(np.arctan(np.hypot(gx, gy)))           # degrees

# Roblox default terrain material colours (Terrain Editor colormap import)
MATS = {
    "Ground": (102, 92, 59), "Rock": (102, 108, 111), "Snow": (195, 199, 218), "Glacier": (101, 176, 234),
    "Salt": (198, 189, 181), "Mud": (58, 46, 36), "Sand": (143, 126, 95), "LeafyGrass": (115, 132, 74),
    "Grass": (106, 127, 63), "Basalt": (30, 30, 37), "CrackedLava": (232, 156, 74), "Slate": (63, 127, 107),
    "Asphalt": (115, 123, 107), "Pavement": (148, 148, 140), "Ice": (129, 194, 224), "Limestone": (206, 173, 148),
}
names = list(MATS)
idx = np.full(h.shape, names.index("Ground"), dtype=np.uint8)


def put(cond, name):
    idx[cond] = names.index(name)


put(forest > 0.3, "Grass")
put((forest > 0.55) & (slope < 25), "LeafyGrass")
put((graveyard > 0.4), "Ground")
put((graveyard > 0.4) & (slope < 6), "Asphalt")
put(((coastal > 0.4) | (babel > 0.4)) & (h < 3), "Mud")
put(((coastal > 0.4)) & (h >= 0) & (h < 3) & (slope < 6), "Sand")
put(h < -8, "Mud")
put(glass > 0.25, "Salt")
put(glass > 0.5, "Glacier")
put((frost > 0.4), "Rock")
put((frost > 0.4) & (slope < 32), "Snow")
put(snow > 0.5, "Snow")
put((frost > 0.4) & (slope < 6) & (h > 400) & (h < 650), "Ice")
put(slope > 42, "Rock")
r = np.hypot(XX - W.WOUND["centre"][0], YY - W.WOUND["centre"][1])
put((r < 1700) & (r >= 1150), "Slate")
put((r < 1150), "Basalt")
put((r < W.WOUND["floor_r"]), "CrackedLava")
put(np.hypot(XX, YY) < 420, "Ground")                     # Kindle ridge top (paved with parts)

# full-world outputs
img_top = lambda a: np.flipud(a)                          # image top = north
full_h16 = ((h - HMIN) / (HMAX - HMIN) * 65535 + 0.5).astype(np.uint16)
Image.fromarray(img_top(full_h16)).save(os.path.join(OUT, "heightmap_full_16bit.png"))
pal = np.array([MATS[n] for n in names], dtype=np.uint8)
Image.fromarray(img_top(pal[idx])).save(os.path.join(OUT, "colormap_full.png"))
prev = Image.fromarray(img_top(pal[idx])).resize((nx // 4, ny // 4), Image.NEAREST)
prev.save(os.path.join(OUT, "colormap_preview.png"))
hp = Image.fromarray(img_top(((h - HMIN) / (HMAX - HMIN) * 255).astype(np.uint8))).resize((nx // 4, ny // 4))
hp.save(os.path.join(OUT, "heightmap_preview.png"))

# tiles: 1024 px = 6144 studs
T = 1024
tiles = []
nrow, ncol = math.ceil(ny / T), math.ceil(nx / T)
for tr in range(nrow):            # tr counts from the SOUTH edge
    for tc in range(ncol):
        a0, a1 = tr * T, min((tr + 1) * T, ny)
        b0, b1 = tc * T, min((tc + 1) * T, nx)
        hh = h[a0:a1, b0:b1]
        ii = idx[a0:a1, b0:b1]
        name = f"r{nrow - 1 - tr}c{tc}"                    # r0 = northern row (image convention)
        h16 = ((hh - HMIN) / (HMAX - HMIN) * 65535 + 0.5).astype(np.uint16)
        h8 = ((hh - HMIN) / (HMAX - HMIN) * 255 + 0.5).astype(np.uint8)
        Image.fromarray(img_top(h16)).save(os.path.join(OUT, f"heightmap_tile_{name}.png"))
        Image.fromarray(img_top(h8)).save(os.path.join(OUT, f"heightmap8_tile_{name}.png"))
        Image.fromarray(img_top(pal[ii])).save(os.path.join(OUT, f"colormap_tile_{name}.png"))
        mx0, mx1 = CX0 + b0 * STEP, CX0 + b1 * STEP
        my0, my1 = CY0 + a0 * STEP, CY0 + a1 * STEP
        tiles.append(dict(tile=name, pixels=[int(b1 - b0), int(a1 - a0)],
                          map_x=[mx0, mx1], map_y=[my0, my1],
                          roblox_position=[(mx0 + mx1) / 2, (HMIN + HMAX) / 2, -(my0 + my1) / 2],
                          roblox_size=[mx1 - mx0, HMAX - HMIN, my1 - my0]))
info = dict(note="Roblox X = map x, Roblox Z = -map y (north = -Z), Y = elevation. Image top = north. "
                 "16-bit: black = -400, white = +1700 studs. Water: fill Air->Water below Y=0 after import.",
            studs_per_pixel=STEP, height_min=HMIN, height_max=HMAX, crop_map=[CX0, CX1, CY0, CY1],
            materials={n: list(MATS[n]) for n in names}, tiles=tiles)
json.dump(info, open(os.path.join(OUT, "terrain_tiles.json"), "w"), indent=1)
counts = {n: round(float((idx == i).mean() * 100), 1) for i, n in enumerate(names) if (idx == i).any()}
print(f"{len(tiles)} tiles ({nrow}x{ncol}) -> {OUT}")
print("material coverage %:", counts)
