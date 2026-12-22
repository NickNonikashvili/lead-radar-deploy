"""Overview sheets: python3 r15_overview.py OUT_DIR [per_sheet] [name,...] -> rows of 8 frames per animation."""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r15_anims as AN  # noqa: E402
import r15_draw as D  # noqa: E402


def main():
    out = sys.argv[1]
    per = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
    os.makedirs(out, exist_ok=True)
    anims = [a for a in AN.all_anims() if not only or a.name in only]
    T, N = 220, 8
    cam = D.Cam(scale=27, w=T, h=T, cy=T * 0.68)
    cam_side = D.Cam(eye=(-9.0, 3.6, -1.0), look=(0, 2.6, -0.6), scale=27, w=T, h=T, cy=T * 0.68)
    for si in range(0, len(anims), per):
        group = anims[si:si + per]
        sheet = Image.new("RGB", (T * (N + 1) + 150, T * len(group)), (255, 255, 255))
        d = ImageDraw.Draw(sheet)
        for r, a in enumerate(group):
            marks = {round(m[1], 3): m[0] for m in a.markers}
            times = [a.length * i / (N - 1) for i in range(N)]
            for mt in marks:          # snap the nearest sample to each marker
                j = min(range(N), key=lambda i: abs(times[i] - mt))
                times[j] = mt
            wpn = {"Sword": "sword", "Pistol": "pistol"}.get(a.uses)
            for i, t in enumerate(times):
                lab = "%.2f %s" % (t, marks.get(round(t, 3), ""))
                im = D.draw(a.pose_at(t), cam, wpn, label=lab)
                sheet.paste(im, (150 + i * T, r * T))
            key = max(a.markers, key=lambda m: m[0] in ("Hit", "Release"))[1] if a.markers else a.length / 2
            sheet.paste(D.draw(a.pose_at(key), cam_side, wpn, label="side"), (150 + N * T, r * T))
            d.text((4, r * T + 8), a.name.replace("P_", ""), fill=(0, 0, 0), font=D.font(13))
            d.text((4, r * T + 28), "%.2fs %s" % (a.length, "loop" if a.loop else ""), fill=(60, 60, 60), font=D.font(12))
            d.text((4, r * T + 46), "upper" if a.upper else "full", fill=(60, 60, 60), font=D.font(12))
        sheet.save(os.path.join(out, "overview_%02d.png" % (si // per)))
        print("overview", si // per, flush=True)


if __name__ == "__main__":
    main()
