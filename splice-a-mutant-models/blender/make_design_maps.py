"""
Top-down layout maps for the design docs (Pillow only, no Blender needed):

    ../design/images/World_Map.png           the three islands, travel pads, zones, areas
    ../design/images/Lab_Island_Layout.png   Splice Lab plaza + the 8 player labs
    ../design/images/Sim_Island_Layout.png   Mutant Simulator zones, gates, kiosks, decor bands
    ../design/images/Wilds_Island_Layout.png Feral Wilds areas, boss arenas, signs

    python make_design_maps.py [--table]     (--table prints the placement table as Markdown)

All positions are Roblox studs (x, z) with y up; north on the maps = -Z (towards the Mutant Simulator).
The numbers mirror Config.lua v0.2 plus the layout changes proposed in design/specs/World_Layout.md.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "design", "images"))
TITAN = os.path.join(HERE, "fonts", "TitanOne-Regular.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

# ---------------------------------------------------------------- layout (Roblox x, z)
LAB_C, LAB_R = (0.0, 0.0), 150.0           # proposed: radius 95 -> 150 so 8 full labs fit
SIM_C, SIM_R = (0.0, -330.0), 130.0
WILDS_C, WILDS_R = (360.0, -170.0), 150.0
PLAZA_R = 44.0
LAB_RING = 100.0                           # distance from island centre to each lab's origin
LAB_ANGLES = [(i + 0.5) / 8 * 360.0 for i in range(8)]   # same as World.lua: (i - 0.5) / 8 * 2pi, i = 1..8
# Plot_Lab footprint in its own frame (x across, d = distance towards the plaza from the lab origin)
LAB_HALF_W = 26.35
LAB_FRONT, LAB_BACK = 40.6, -32.35          # porch front / back wall (studs from the lab origin)
LAB_WALL_FRONT = 32.6
LAB_DIVIDER = 10.0                          # divider is 10 studs towards the plaza from the origin
LAB_PADS = ((-13.6, 20.5), (13.6, 20.5))    # (across, towards plaza)
LAB_PAD_R = 8.6
LAB_BOX_R = LAB_RING - (LAB_FRONT + LAB_BACK) / 2   # 95.9: footprint (bounding box) centre of each lab


def unit(a_deg):
    a = math.radians(a_deg)
    return math.cos(a), math.sin(a)


def wilds_axis():
    dx, dz = LAB_C[0] - WILDS_C[0], LAB_C[1] - WILDS_C[1]
    L = math.hypot(dx, dz)
    d = (dx / L, dz / L)
    perp = (-d[1], d[0])
    return d, perp


def wpt(along, side=0.0):
    d, p = wilds_axis()
    return (WILDS_C[0] + d[0] * along + p[0] * side, WILDS_C[1] + d[1] * along + p[1] * side)


def plaza_pt(a_deg, r=30.0):
    u = unit(a_deg)
    return (LAB_C[0] + u[0] * r, LAB_C[1] + u[1] * r)


WILDS_DIR = math.degrees(math.atan2(wilds_axis()[0][1] * -1, wilds_axis()[0][0] * -1))  # Lab -> Wilds

# name, model, (x, z), note
PLACEMENTS = [
    # Splice Lab plaza (all face the plaza centre)
    ("Lab", "Spawn", "Plaza_SpawnPad", (0.0, 12.0), "players spawn here, facing -Z"),
    ("Lab", "Fountain", "Plaza_Fountain", (0.0, 0.0), "centre piece"),
    ("Lab", "Travel pad to Mutant Simulator", "World_TravelPad", plaza_pt(-90), "towards the Sim island"),
    ("Lab", "Travel pad to Feral Wilds", "World_TravelPad", plaza_pt(WILDS_DIR), "towards the Wilds; sign shows Lv. 5+"),
    ("Lab", "Specimen Shop", "Shop_Stall", plaza_pt(20), "opens the Shop panel (Specimens tab)"),
    ("Lab", "Mutant Dealer", "Shop_DealerStall", plaza_pt(90), "opens the Shop panel (Dealer tab); 4 stock pedestals"),
    ("Lab", "Mutant Wheel", "Lab_SpinWheel", plaza_pt(160), "opens the Spin panel"),
    ("Lab", "Quest board", "World_QuestBoard", plaza_pt(215), "Lab quests (splice3)"),
    ("Lab", "Codes terminal", "Plaza_CodesTerminal", plaza_pt(125), "opens the Codes panel"),
    ("Lab", "Leaderboard", "Plaza_Leaderboard", plaza_pt(55), "optional: top coins / level on this server"),
] + [
    ("Lab", "Player lab %d" % (i + 1), "Plot_Lab",
     (LAB_C[0] + unit(a)[0] * LAB_BOX_R, LAB_C[1] + unit(a)[1] * LAB_BOX_R),
     "angle %.1f deg, entrance faces the plaza" % a) for i, a in enumerate(LAB_ANGLES)
] + [
    # Mutant Simulator
    ("Sim", "Arrival point", "-", (0.0, -220.0), "World.arrival('Sim')"),
    ("Sim", "Travel pad to Splice Lab", "World_TravelPad", (-14.0, -214.0), "as in World.lua"),
    ("Sim", "Travel pad to Feral Wilds", "World_TravelPad", (14.0, -214.0), "as in World.lua"),
    ("Sim", "Quest board", "World_QuestBoard", (30.0, -220.0), "faces (0, -228), as in World.lua"),
    ("Sim", "Island sign", "World_IslandSign", (-26.0, -224.0), "faces the arrival point"),
    ("Sim", "Goo Marsh gate arch", "Sim_ZoneGate", (0.0, -300.0), "faces +Z (the Crystal Field side)"),
    ("Sim", "Goo Marsh unlock kiosk", "Sim_UnlockKiosk", (16.0, -295.0), "moved out of the gate opening"),
    ("Sim", "Treasure Vault gate arch", "Sim_ZoneGate", (0.0, -385.0), "faces +Z (the Goo Marsh side)"),
    ("Sim", "Treasure Vault unlock kiosk", "Sim_UnlockKiosk", (16.0, -380.0), "moved out of the gate opening"),
    # Feral Wilds
    ("Wilds", "Arrival point", "-", wpt(118), "World.arrival('Wilds')"),
    ("Wilds", "Travel pad to Splice Lab", "World_TravelPad", wpt(132, 10), "as in World.lua"),
    ("Wilds", "Travel pad to Mutant Simulator", "World_TravelPad", wpt(132, -10), "as in World.lua"),
    ("Wilds", "Quest board", "World_QuestBoard", wpt(122, 22), "as in World.lua"),
    ("Wilds", "Island sign", "World_IslandSign", wpt(126, -28), "faces the arrival point"),
    ("Wilds", "Shore sign (Lv. 1-10)", "Wilds_AreaSign", wpt(100, -18), "faces the arrival point"),
    ("Wilds", "Jungle sign (Lv. 10-25)", "Wilds_AreaSign", wpt(42, 10), "on the Shore / Jungle border"),
    ("Wilds", "Crater sign (Lv. 25-40)", "Wilds_AreaSign", wpt(-42, 10), "on the Jungle / Crater border"),
    ("Wilds", "Big Goo arena", "Wilds_BossAltar_BigGoo", wpt(85), "Shore anchor: the boss spawns at its centre"),
    ("Wilds", "Abomination arena", "Wilds_BossAltar_Abomination", wpt(-85), "Crater anchor: the boss spawns at its centre"),
]

ZONES = [("Crystal", "Crystal Field", "free", -228, -300, (150, 215, 255)),
         ("Goo", "Goo Marsh", "2,500 coins", -300, -385, (150, 230, 110)),
         ("Vault", "Treasure Vault", "60,000 coins", -385, -455, (255, 215, 110))]
AREAS = [("Shore", "Lv. 1-10", 85, (235, 220, 160)), ("Jungle", "Lv. 10-25", 0, (90, 170, 80)),
         ("Crater", "Lv. 25-40", -85, (95, 70, 60))]

# ---------------------------------------------------------------- drawing
SEA, SAND, GRASS = (126, 205, 228), (240, 224, 172), (128, 200, 100)
INK, WHITE = (40, 34, 70), (255, 255, 255)


class Canvas:
    def __init__(self, x0, z0, x1, z1, ppu, title):
        self.x0, self.z0, self.ppu = x0, z0, ppu
        self.W, self.H = int((x1 - x0) * ppu), int((z1 - z0) * ppu) + 70
        self.im = Image.new("RGB", (self.W, self.H), SEA)
        self.d = ImageDraw.Draw(self.im, "RGBA")
        self.f = lambda s, bold=False: ImageFont.truetype(TITAN if bold else INTER, int(s))
        self.d.rectangle([0, 0, self.W, 62], fill=(34, 40, 74))
        self.d.text((22, 31), title, font=self.f(32, True), fill=(255, 236, 120), anchor="lm")

    def p(self, x, z):
        return ((x - self.x0) * self.ppu, (z - self.z0) * self.ppu + 70)

    def circle(self, c, r, fill, outline=None, w=2):
        x, y = self.p(*c)
        R = r * self.ppu
        self.d.ellipse([x - R, y - R, x + R, y + R], fill=fill, outline=outline, width=w)

    def poly(self, pts, fill, outline=None, w=2):
        self.d.polygon([self.p(*q) for q in pts], fill=fill, outline=outline, width=w)

    def line(self, a, b, fill, w=3):
        self.d.line([self.p(*a), self.p(*b)], fill=fill, width=w)

    def label(self, c, text, size=16, fill=WHITE, bold=False, stroke=INK, anchor="mm", dy=0):
        x, y = self.p(*c)
        self.d.text((x, y + dy), text, font=self.f(size, bold), fill=fill, anchor=anchor,
                    stroke_width=max(2, int(size / 7)), stroke_fill=stroke)

    def island(self, c, r):
        self.circle(c, r, SAND)
        self.circle(c, r - 10, GRASS)

    def compass(self):
        x, y = self.W - 70, 120
        self.d.polygon([(x, y - 34), (x - 14, y + 6), (x + 14, y + 6)], fill=(255, 90, 90), outline=INK)
        self.d.text((x, y + 24), "N = -Z", font=self.f(15), fill=WHITE, anchor="mm", stroke_width=2, stroke_fill=INK)

    def scalebar(self, studs=50):
        x, y = 30, self.H - 30
        L = studs * self.ppu
        self.d.rectangle([x, y - 6, x + L, y], fill=WHITE, outline=INK)
        self.d.text((x + L / 2, y - 18), "%d studs" % studs, font=self.f(14), fill=WHITE, anchor="mm",
                    stroke_width=2, stroke_fill=INK)

    def save(self, name):
        os.makedirs(OUT, exist_ok=True)
        self.im.save(os.path.join(OUT, name), optimize=True)
        print("wrote", name, self.im.size)


def lab_footprint(cv, origin, a_deg, detail=True, n=None):
    """Plot_Lab seen from above. `a_deg` = direction from the plaza centre to the lab (outward)."""
    u = unit(a_deg)              # outward
    t = (-u[1], u[0])            # across
    def P(across, towards):      # towards = distance towards the plaza from the lab origin
        return (origin[0] + t[0] * across - u[0] * towards, origin[1] + t[1] * across - u[1] * towards)
    W = LAB_HALF_W
    cv.poly([P(-W, LAB_WALL_FRONT), P(W, LAB_WALL_FRONT), P(W, LAB_BACK), P(-W, LAB_BACK)], (78, 214, 214), INK)
    cv.poly([P(-6.2, LAB_FRONT), P(6.2, LAB_FRONT), P(6.2, LAB_WALL_FRONT), P(-6.2, LAB_WALL_FRONT)], (78, 214, 214), INK)
    cv.poly([P(-24, 31), P(24, 31), P(24, LAB_DIVIDER), P(-24, LAB_DIVIDER)], (226, 244, 250))
    cv.poly([P(-24, LAB_DIVIDER), P(24, LAB_DIVIDER), P(24, -30), P(-24, -30)], (140, 220, 110))
    if detail:
        cv.poly([P(-4.5, 31), P(4.5, 31), P(4.5, LAB_DIVIDER), P(-4.5, LAB_DIVIDER)], (60, 190, 196))
        for k, (ax, tw) in enumerate(LAB_PADS):
            cv.circle(P(ax, tw), LAB_PAD_R, (255, 255, 255), (60, 190, 196), 3)
        cv.line(P(-24, LAB_DIVIDER), P(-4, LAB_DIVIDER), (40, 140, 160), 4)
        cv.line(P(4, LAB_DIVIDER), P(24, LAB_DIVIDER), (40, 140, 160), 4)
        cv.circle(P(0, 5), 2.8, (255, 240, 150), INK, 1)
    if n is not None:
        cv.label(P(0, -12), "Lab %d" % n, 18 if detail else 13, bold=True)
    return P


def plaza(cv, big=True):
    cv.circle(LAB_C, PLAZA_R, (232, 238, 246), (60, 190, 196), 4)
    for name, label_, model, pos, note in PLACEMENTS:
        if name != "Lab" or model == "Plot_Lab":
            continue
        col = {"World_TravelPad": (120, 230, 190), "Plaza_SpawnPad": (255, 236, 120)}.get(model, (255, 160, 200))
        r = 4.5 if model in ("World_TravelPad", "Plaza_SpawnPad", "Plaza_Fountain") else 3.4
        cv.circle(pos, r, col, INK, 2)
        if big:
            below = pos[1] > 5.0
            cv.label(pos, label_.replace("Travel pad to ", "To "), 15,
                     dy=(r * cv.ppu + 12) if below else -(r * cv.ppu + 12))


def draw_lab_island(cv, detail=True):
    cv.island(LAB_C, LAB_R)
    for a in range(0, 360, 45):            # alleys between labs
        u = unit(a)
        cv.line((u[0] * PLAZA_R, u[1] * PLAZA_R), (u[0] * (LAB_R - 12), u[1] * (LAB_R - 12)), (214, 196, 150),
                int(7 * cv.ppu))
    for i, a in enumerate(LAB_ANGLES):
        u = unit(a)
        lab_footprint(cv, (u[0] * LAB_RING, u[1] * LAB_RING), a, detail, i + 1)
    plaza(cv, detail)


def draw_sim(cv, detail=True):
    cv.island(SIM_C, SIM_R)
    usable = SIM_R - 14
    for zid, name, price, z0, z1, col in ZONES:
        left = []
        for k in range(41):
            z = z0 + (z1 - z0) * k / 40
            dz = z - SIM_C[1]
            h = max(0.0, math.sqrt(max(0, usable * usable - dz * dz)) - 4)
            left.append((SIM_C[0] - h, z))
        pts = left + [(2 * SIM_C[0] - x, z) for x, z in reversed(left)]
        cv.poly(pts, col + (255,), INK, 2)
        cv.label((SIM_C[0], (z0 + z1) / 2), name, 26 if detail else 15, bold=True)
        cv.label((SIM_C[0], (z0 + z1) / 2), price, 17 if detail else 12, dy=24 if detail else 15)
        if detail and z0 != -228:
            dz = z0 - SIM_C[1]
            h = math.sqrt(max(0, (SIM_R - 10) ** 2 - dz * dz))
            cv.line((SIM_C[0] - h, z0), (SIM_C[0] - 12, z0), (90, 60, 140), 6)
            cv.line((SIM_C[0] + 12, z0), (SIM_C[0] + h, z0), (90, 60, 140), 6)
            cv.label((SIM_C[0] - h * 0.6, z0), "Sim_ZoneFence", 13, dy=-14)
    for name, label_, model, pos, note in PLACEMENTS:
        if name != "Sim" or model == "-":
            continue
        col = {"World_TravelPad": (120, 230, 190), "Sim_ZoneGate": (180, 120, 255)}.get(model, (255, 160, 200))
        r = 4.5 if model == "World_TravelPad" else (6 if model == "Sim_ZoneGate" else 2.6)
        cv.circle(pos, r, col, INK, 2)
        if detail:
            cv.label(pos, label_.replace("Travel pad to ", "To "), 13, dy=-(r * cv.ppu + 10))


def draw_wilds(cv, detail=True):
    cv.island(WILDS_C, WILDS_R)
    for key, lv, along, col in AREAS:
        cv.circle(wpt(along), 45, col + (235,), INK, 2)
    for key, lv, along, col in AREAS:     # names after the arenas so they stay on top
        c = wpt(along)
        off = 26 * cv.ppu
        cv.label(c, key, 26 if detail else 15, bold=True, dy=-off - (14 if detail else 6))
        cv.label(c, lv, 16 if detail else 11, dy=-off + (12 if detail else 8))
    for name, label_, model, pos, note in PLACEMENTS:
        if name != "Wilds" or model == "-":
            continue
        col = {"World_TravelPad": (120, 230, 190), "Wilds_BossAltar_BigGoo": (120, 235, 90),
               "Wilds_BossAltar_Abomination": (190, 90, 255)}.get(model, (255, 160, 200))
        r = {"World_TravelPad": 4.5, "Wilds_BossAltar_BigGoo": 14, "Wilds_BossAltar_Abomination": 16}.get(model, 2.6)
        cv.circle(pos, r, col + (200,), INK, 2)
        if detail:
            cv.label(pos, label_.replace("Travel pad to ", "To "), 13, dy=(r * cv.ppu + 12) if "arena" in label_
                     else -(r * cv.ppu + 10))


def world_map():
    cv = Canvas(-180, -500, 540, 180, 1.9, "Splice a Mutant - world map (v0.2)")
    for c, r in ((LAB_C, LAB_R), (SIM_C, SIM_R), (WILDS_C, WILDS_R)):
        cv.island(c, r)
    draw_lab_island(cv, False)
    draw_sim(cv, False)
    draw_wilds(cv, False)
    cv.label((LAB_C[0], LAB_C[1] + LAB_R + 14), "SPLICE LAB (spawn)", 24, (255, 236, 120), True)
    cv.label((SIM_C[0], SIM_C[1] - SIM_R - 12), "MUTANT SIMULATOR", 24, (255, 236, 120), True)
    cv.label((WILDS_C[0], WILDS_C[1] + WILDS_R + 14), "FERAL WILDS (Lv. 5+)", 24, (255, 236, 120), True)
    cv.compass()
    cv.scalebar(100)
    cv.save("World_Map.png")


def lab_map():
    cv = Canvas(-165, -165, 165, 165, 4.2, "Splice Lab island - plaza + 8 player labs")
    draw_lab_island(cv, True)
    cv.compass()
    cv.scalebar(20)
    cv.save("Lab_Island_Layout.png")


def sim_map():
    cv = Canvas(-140, -470, 140, -190, 4.0, "Mutant Simulator - zones, gates and kiosks")
    draw_sim(cv, True)
    cv.compass()
    cv.scalebar(20)
    cv.save("Sim_Island_Layout.png")


def wilds_map():
    cv = Canvas(195, -330, 525, -10, 3.6, "Feral Wilds - areas, bosses and signs")
    draw_wilds(cv, True)
    cv.compass()
    cv.scalebar(20)
    cv.save("Wilds_Island_Layout.png")


def table():
    print("| Island | What | Model | x | z | Notes |\n|---|---|---|---|---|---|")
    for isl, what, model_, (x, z), note in PLACEMENTS:
        print("| %s | %s | `%s` | %.1f | %.1f | %s |" % (isl, what, model_, x, z, note))


# ---------------------------------------------------------------- Lua placement module
LUA_OUT = os.path.normpath(os.path.join(HERE, "..", "roblox", "v02", "WorldProps.lua"))
SIM_ARRIVAL = (0.0, -220.0)
# words printed on boards: label -> (text, part suffix)
BOARD_TEXT = {
    "Travel pad to Mutant Simulator": ("Mutant Simulator", "_Sign"),
    "Travel pad to Feral Wilds": ("Feral Wilds  Lv. 5+", "_Sign"),
    "Travel pad to Splice Lab": ("Splice Lab", "_Sign"),
    "Island sign": (None, "_Sign"),
    "Shore sign (Lv. 1-10)": ("Shore  Lv. 1-10", "_Sign"),
    "Jungle sign (Lv. 10-25)": ("Jungle  Lv. 10-25", "_Sign"),
    "Crater sign (Lv. 25-40)": ("Crater  Lv. 25-40", "_Sign"),
    "Goo Marsh gate arch": ("Goo Marsh", "_Sign"),
    "Treasure Vault gate arch": ("Treasure Vault", "_Sign"),
}
ISLAND_TITLE = {"Sim": "Mutant Simulator", "Wilds": "Feral Wilds"}


def face_point(isl, what, model_, pos):
    """The point each prop's front turns towards (see World_Layout.md)."""
    x, z = pos
    if isl == "Lab":
        if model_ in ("Plaza_Fountain", "Plaza_SpawnPad"):
            return (x, z - 100.0)            # north, towards the Mutant Simulator
        return LAB_C                         # everything else (labs too) faces the plaza centre
    if isl == "Sim":
        if model_ in ("Sim_ZoneGate", "Sim_UnlockKiosk"):
            return (x, z + 100.0)            # +Z: the side the player comes from
        if model_ == "World_QuestBoard":
            return (0.0, -228.0)
        return SIM_ARRIVAL
    return wpt(118)                          # Wilds: everything faces the arrival point


def lua_ident(isl, what):
    words = "".join(ch if ch.isalnum() else " " for ch in what.replace("Lv.", "")).split()
    return isl + "_" + "".join(w[:1].upper() + w[1:] for w in words if not w.isdigit())


def write_lua():
    rows, labs, seen = [], [], set()
    for isl, what, model_, pos, note in PLACEMENTS:
        if model_ == "-":
            continue
        fx, fz = face_point(isl, what, model_, pos)
        if model_ == "Plot_Lab":
            labs.append("\t{ index = %d, x = %.2f, z = %.2f, faceX = %.1f, faceZ = %.1f },"
                        % (len(labs) + 1, pos[0], pos[1], fx, fz))
            continue
        ident = lua_ident(isl, what)
        assert ident not in seen, ident
        seen.add(ident)
        text, suffix = BOARD_TEXT.get(what, (None, None))
        if what == "Island sign":
            text = ISLAND_TITLE[isl]
        extra = ""
        if text:
            extra = ', text = "%s", board = "%s"' % (text, model_ + suffix)
        rows.append('\t{ id = "%s", model = "%s", x = %.2f, z = %.2f, faceX = %.2f, faceZ = %.2f%s },'
                    % (ident, model_, pos[0], pos[1], fx, fz, extra))
    src = LUA_TEMPLATE.replace("%PLACEMENTS%", "\n".join(rows)).replace("%LABS%", "\n".join(labs))
    os.makedirs(os.path.dirname(LUA_OUT), exist_ok=True)
    with open(LUA_OUT, "w") as f:
        f.write(src)
    print("wrote", LUA_OUT)


LUA_TEMPLATE = r"""--[[
	Splice a Mutant - WorldProps  (generated by blender/make_design_maps.py)

	Stands the v0.2 world props where design/specs/World_Layout.md puts them, turned the
	right way, with the words on their boards. ModuleScript, server side.

		local WorldProps = require(ReplicatedStorage.MutantShared.WorldProps)
		local placed = WorldProps.placeAll(ReplicatedStorage.MutantAssets.Props, workspace.MutantWorld)
		-- placed["Lab_MutantWheel"] is the spin wheel model: hook its ProximityPrompt etc.

	Player labs (Plot_Lab) are not placed by placeAll: World.buildLab places one per lab
	slot with WorldProps.place(lab, L.x, L.z, L.faceX, L.faceZ) for L in WorldProps.LABS.

	Positions are Roblox studs (x, z): footprint centres on the island top (y = GROUND_Y).
	"face" is the point the model's front turns towards.
]]

local WorldProps = {}

WorldProps.GROUND_Y = 4   -- Config.ISLAND_TOP: the grass top of every island

-- Facing check (Integration_Spec.md, "Facing check"): with the default export the models
-- come in facing +Z, and the side a SurfaceGui must use is NormalId.Back. If your import
-- shows World_IslandSign's board on the -Z side instead, set FRONT_IS_PLUS_Z = false.
WorldProps.FRONT_IS_PLUS_Z = true

WorldProps.PLACEMENTS = {
%PLACEMENTS%
}

WorldProps.LABS = {
%LABS%
}

-- The face of a part that looks out of the model's front (for SurfaceGuis).
function WorldProps.frontFace()
	if WorldProps.FRONT_IS_PLUS_Z then
		return Enum.NormalId.Back
	end
	return Enum.NormalId.Front
end

-- Stand a model with the bottom of its bounding box on the ground at (x, z), front towards (faceX, faceZ).
-- Expects the model as imported (not rotated); any rotation it has is removed first.
function WorldProps.place(model, x, z, faceX, faceZ, groundY)
	model:PivotTo(CFrame.new(model:GetPivot().Position))
	local box, size = model:GetBoundingBox()
	local bottom = box.Position - Vector3.new(0, size.Y * 0.5, 0)
	local fromBottom = model:GetPivot().Position - bottom
	local yaw = math.atan2(faceX - x, faceZ - z)   -- turns +Z towards the face point
	if not WorldProps.FRONT_IS_PLUS_Z then
		yaw = yaw + math.pi
	end
	local base = CFrame.new(x, groundY or WorldProps.GROUND_Y, z) * CFrame.Angles(0, yaw, 0)
	model:PivotTo(base * CFrame.new(fromBottom))
	return model
end

-- Big rounded words on a flat board part (sign boards, kiosk screens).
function WorldProps.label(part, text, color)
	local gui = Instance.new("SurfaceGui")
	gui.Name = "Label"
	gui.Face = WorldProps.frontFace()
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 50
	gui.LightInfluence = 0
	gui.MaxDistance = 200
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(0.92, 0.84)
	t.Position = UDim2.fromScale(0.04, 0.08)
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.TextColor3 = color or Color3.fromRGB(48, 40, 88)   -- logo ink, on the cream boards
	t.Text = text
	t.Parent = gui
	gui.Parent = part
	return t
end

-- Clone, place and label every prop in PLACEMENTS. Missing props are skipped with a warning.
function WorldProps.placeAll(props, parent)
	local placed = {}
	for _, p in ipairs(WorldProps.PLACEMENTS) do
		local source = props:FindFirstChild(p.model)
		if source then
			local m = source:Clone()
			m.Name = p.id
			for _, d in ipairs(m:GetDescendants()) do
				if d:IsA("BasePart") then
					d.Anchored = true
				end
			end
			WorldProps.place(m, p.x, p.z, p.faceX, p.faceZ)
			if p.text then
				local board = m:FindFirstChild(p.board, true)
				if board then
					WorldProps.label(board, p.text)
				end
			end
			m.Parent = parent
			placed[p.id] = m
		else
			warn("[WorldProps] missing prop " .. p.model .. " (for " .. p.id .. ")")
		end
	end
	return placed
end

return WorldProps
"""


if __name__ == "__main__":
    if "--table" in sys.argv:
        table()
    else:
        world_map()
        lab_map()
        sim_map()
        wilds_map()
        write_lua()
