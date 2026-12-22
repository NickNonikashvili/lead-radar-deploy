"""Quick pose sheets for checking: python3 r15_check.py OUT_DIR [name,name...]  (one PNG per animation)."""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r15_anims as AN  # noqa: E402
import r15_draw as D  # noqa: E402


def weapon_of(a):
    return {"Sword": "sword", "Pistol": "pistol"}.get(a.uses)


def main():
    out = sys.argv[1]
    only = sys.argv[2].split(",") if len(sys.argv) > 2 else None
    os.makedirs(out, exist_ok=True)
    cams = [D.Cam(), D.Cam(eye=(-9.0, 3.6, -1.0), look=(0, 2.6, -0.6))]
    for a in AN.all_anims():
        if only and a.name not in only:
            continue
        times = sorted(set([round(k[0], 4) for k in a.keys] + [round(m[1], 4) for m in a.markers]))
        tiles = []
        prev = None
        for t in times:
            p = a.pose_at(t)
            lab = "%.2f" % t + "".join(" " + m[0] for m in a.markers if abs(m[1] - t) < 1e-3)
            row = [D.draw(p, c, weapon_of(a), label=lab if i == 0 else None) for i, c in enumerate(cams)]
            tiles.append(row)
        W, H = 360, 360
        sheet = Image.new("RGB", (W * len(tiles), H * 2 + 24), (255, 255, 255))
        for i, row in enumerate(tiles):
            for j, im in enumerate(row):
                sheet.paste(im, (i * W, 24 + j * H))
        from PIL import ImageDraw
        ImageDraw.Draw(sheet).text((6, 4), a.name + "  " + a.desc[:120], fill=(0, 0, 0), font=D.font(15))
        sheet.save(os.path.join(out, a.name + ".png"))
        print("sheet", a.name, len(times), flush=True)


if __name__ == "__main__":
    main()
