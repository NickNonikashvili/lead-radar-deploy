"""python3 lineup_sheet.py <renders dir> -> ../1_UPDATE_RULES/scale_charts/*.png : before/after sheets with labels."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]; OUT = HERE + "/../1_UPDATE_RULES/scale_charts"; os.makedirs(OUT, exist_ok=True)
T = {r["name"]: r for r in json.load(open(HERE + "/../1_UPDATE_RULES/REAL_SCALE_TABLE.json"))["rows"] if r["kind"] not in ("worn", "sky")}
FB = next(p for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] if os.path.exists(p)); FR = FB.replace("-Bold", "")
f1, f2, f3 = ImageFont.truetype(FB, 40), ImageFont.truetype(FB, 19), ImageFont.truetype(FR, 18)
TITLES = {"beasts": "Beasts", "missions": "Mission beasts", "people": "Human-shaped enemies", "items": "Map items"}
def wrap(d, s, font, w):
    out, cur = [], ""
    for t in s.split():
        if d.textlength((cur + " " + t).strip(), font) > w and cur: out.append(cur); cur = t
        else: cur = (cur + " " + t).strip()
    return out + [cur]
for n, title in TITLES.items():
    im = [Image.open(f"{D}/{n}_{m}.png").convert("RGB") for m in ("before", "after")]; J = [json.load(open(f"{D}/{n}_{m}.json")) for m in ("before", "after")]
    W, LAB = im[0].width, 136
    sheet = Image.new("RGB", (W, 74 + sum(i.height for i in im) + 2 * LAB + 20), (16, 18, 26)); d = ImageDraw.Draw(sheet)
    d.text((30, 14), title, font=f1, fill=(255, 230, 168)); d.text((60 + d.textlength(title, f1), 30), "The figure on the left is a 1.85 m person. Lines are 1 metre (3 studs) apart. Both rows use the same scale.", font=f3, fill=(200, 196, 186))
    y = 74
    for i, j, m in zip(im, J, ("NOW", "REAL SIZE")):
        sheet.paste(i, (0, y)); px = W / j["span"]; off = (j["span"] - j["W"]) / 2
        d.rounded_rectangle((26, y + 16, 46 + d.textlength(m, f2), y + 48), 10, fill=(243, 196, 110)); d.text((36, y + 21), m, font=f2, fill=(30, 20, 5))
        y += i.height; last = [-1e9, -1e9]
        for nme, x, w, h in j["marks"]:
            r = T[nme]; cx = (off + x + w / 2) * px; name = "Person" if nme == "Hollowed_Husk_A" else nme.replace("Drowned_Coast_", "").replace("Underway_", "").replace("_", " ")
            real = (r["now_studs"] * (r["factor"] if m != "NOW" else 1)) / 3
            lines = [(t, f2, (246, 242, 234)) for t in wrap(d, name, f2, 170)] + [(f"{real:.2f} m {r['measured']}" if nme != "Hollowed_Husk_A" else "1.85 m", f3, (243, 196, 110) if r["factor"] != 1 and m != "NOW" else (185, 180, 170))]
            wid = max(d.textlength(t, f) for t, f, _ in lines); lane = 0 if cx - wid / 2 > last[0] + 10 else 1
            last[lane] = cx + wid / 2; yy = y + 6 + lane * 56
            for t, f, c in lines: d.text((cx - d.textlength(t, f) / 2, yy), t, font=f, fill=c); yy += 21
        y += LAB
    sheet.save(f"{OUT}/{n}.png")
