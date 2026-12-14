"""Before / after picture: today's main island (the owner's screenshot) next to the new design render.

    python world2/make_compare.py BEFORE.jpg AFTER.png OUT.png
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITAN = os.path.join(HERE, "fonts", "TitanOne-Regular.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def main():
    before, after, out = sys.argv[1:4]
    W = 1200
    a = Image.open(before).convert("RGB")
    b = Image.open(after).convert("RGB")
    H = int(W * 9 / 16)
    a = a.resize((W, int(a.height * W / a.width))).crop((0, 0, W, H)) if a.width / a.height > 16 / 9 - 0.05 else \
        a.resize((W, H))
    b = b.resize((W, H))
    pad, head, foot = 24, 110, 70
    img = Image.new("RGB", (W * 2 + pad * 3, H + head + foot), (20, 23, 30))
    d = ImageDraw.Draw(img)
    d.text((pad, 22), "Main island: today and the new design", font=font(TITAN, 48), fill=(240, 244, 248))
    for i, (im, lab, sub) in enumerate(((a, "TODAY", "one busy street, rails round every lab, the Sky Climb over the street"),
                                        (b, "NEW DESIGN", "one centre and four avenues, three buildings round a square, open lawns"))):
        x = pad + i * (W + pad)
        img.paste(im, (x, head))
        d.rounded_rectangle((x + 14, head + 14, x + 14 + (240 if i else 150), head + 64), 10,
                            fill=(20, 23, 30) if i == 0 else (46, 125, 120))
        d.text((x + 28, head + 20), lab, font=font(TITAN, 32), fill=(255, 255, 255))
        d.text((x, head + H + 16), sub, font=font(INTER, 26), fill=(200, 208, 216))
    img.save(out)
    print(out, img.size)


if __name__ == "__main__":
    main()
