# Listing covers for the Freelance Rate Calculator and Quote Builder.
# Usage: python3 ratecover.py bg.png tabs_dir out_cover1.jpg out_cover2.jpg
# cover 1: Magnific flat lay (props on the left and top) + real tab renders in the middle + title on a cream panel on the right.
# cover 2: "What is inside" grid of six tabs. Tabs are rendered with PREVIEW=1, soffice to pdf, pdftoppm -r 230, cropped to content.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
bg, tabs, out1, out2 = sys.argv[1:5]
F = "/home/claude/fonts/ttf/"
NAVY, CORAL, TEAL, CREAM, SOFT = (43, 58, 103), (217, 88, 59), (31, 111, 120), (244, 233, 216), (106, 111, 130)
W, H = 2688, 1520
def f(name, s): return ImageFont.truetype(F + name, s)
def shadow(cv, mask, x, y, dy=26, blur=26, k=0.42):
    sh = Image.new("RGBA", cv.size, (0, 0, 0, 0)); sh.paste((40, 30, 20, 255), (x + 10, y + dy), mask.point(lambda v: int(v * k)))
    return Image.alpha_composite(cv.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(blur)))
def card(path, w, bar=True, rot=0, pad=26, crop=None):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop((0, 0, int(im.width * crop[0]), int(im.height * crop[1])))
    im = im.resize((w - 2 * pad, int((w - 2 * pad) * im.height / im.width)), Image.LANCZOS)
    top = 46 if bar else pad
    c = Image.new("RGBA", (w, im.height + top + pad), (255, 255, 255, 255)); d = ImageDraw.Draw(c)
    if bar:
        d.rectangle((0, 0, w, 34), fill=(236, 232, 224))
        for i, col in enumerate((CORAL, (232, 163, 61), (157, 181, 160))): d.ellipse((18 + i * 26, 10, 32 + i * 26, 24), fill=col)
    c.paste(im, (pad, top))
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width - 1, c.height - 1), radius=18, fill=255); c.putalpha(m)
    if rot: c = c.rotate(rot, expand=True, resample=Image.BICUBIC)
    return c
# ---- cover 1
cv = Image.open(bg).convert("RGB").resize((W, H), Image.LANCZOS)
def place(c, x, y):
    global cv
    cv = shadow(cv, c.split()[3], x, y); cv.alpha_composite(c, (x, y)); cv = cv.convert("RGB")
place(card(f"{tabs}/calc.png", 1130, crop=(1, 0.93)), 730, 400)
place(card(f"{tabs}/dash.png", 800, crop=(1, 0.86)), 1050, 800)
place(card(f"{tabs}/quote.png", 400, bar=False, rot=4, crop=(1, 0.5)), 650, 1010)
px0, py0, px1, py1 = 1900, 330, 2630, 1190
panel = Image.new("L", (px1 - px0, py1 - py0), 0); ImageDraw.Draw(panel).rounded_rectangle((0, 0, px1 - px0 - 1, py1 - py0 - 1), radius=28, fill=255)
cv = shadow(cv, panel, px0, py0, dy=20, blur=24, k=0.30).convert("RGB"); cv.paste((250, 245, 236), (px0, py0), panel)
d = ImageDraw.Draw(cv)
x, y = px0 + 56, py0 + 70
lab = "FOR FREELANCERS"; fl = f("instrument-sans-latin-600-normal.ttf", 32)
w = d.textlength(lab, font=fl)
d.rounded_rectangle((x, y, x + w + 52, y + 58), radius=29, fill=CORAL); d.text((x + 26, y + 29), lab, font=fl, fill=(255, 255, 255), anchor="lm")
ft = f("fraunces-latin-400-normal.ttf", 92)
for i, line in enumerate(("Rate", "Calculator", "and Quote", "Builder")): d.text((x - 4, y + 92 + i * 100), line, font=ft, fill=NAVY)
fs = f("fraunces-latin-300-italic.ttf", 44)
d.text((x, y + 520), "The least you can charge,", font=fs, fill=TEAL); d.text((x, y + 574), "worked out from the pay", font=fs, fill=TEAL); d.text((x, y + 628), "you want to take home", font=fs, fill=TEAL)
fb = f("instrument-sans-latin-500-normal.ttf", 29)
d.text((x, y + 722), "Google Sheets and Excel   |   8 tabs", font=fb, fill=NAVY)
cv.save(out1, quality=92); cv.resize((1280, 724), Image.LANCZOS).save(out1.replace(".jpg", "_small.jpg"), quality=88)
# ---- cover 2
cv = Image.new("RGB", (W, H), (246, 240, 229))
def tile(path, x, y, w, h, label, note, crop=1.0):
    global cv
    im = Image.open(path).convert("RGB"); im = im.crop((0, 0, int(im.width * crop), im.height))
    sc = w / im.width; im = im.resize((w, int(im.height * sc)), Image.LANCZOS)
    b = Image.new("RGB", (w, h), (255, 255, 255)); b.paste(im.crop((0, 0, w, min(h, im.height))), (0, 0)); im = b
    c = Image.new("RGBA", (w + 28, h + 28), (255, 255, 255, 255)); c.paste(im, (14, 14))
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width - 1, c.height - 1), radius=16, fill=255); c.putalpha(m)
    cv = shadow(cv, m, x - 4, y, dy=18, blur=20, k=0.30); cv.alpha_composite(c, (x, y)); cv = cv.convert("RGB")
    dd = ImageDraw.Draw(cv)
    dd.text((x + 6, y + h + 58), label, font=f("fraunces-latin-400-normal.ttf", 44), fill=NAVY)
    dd.text((x + 6, y + h + 118), note, font=f("instrument-sans-latin-400-normal.ttf", 29), fill=SOFT)
d = ImageDraw.Draw(cv)
d.text((120, 96), "FREELANCE RATE CALCULATOR AND QUOTE BUILDER", font=f("instrument-sans-latin-600-normal.ttf", 30), fill=CORAL)
d.text((116, 140), "What is inside", font=f("fraunces-latin-400-normal.ttf", 92), fill=NAVY)
d.text((W - 120, 196), "One .xlsx file filled in as a sample, plus a blank copy", font=f("fraunces-latin-300-italic.ttf", 44), fill=TEAL, anchor="rs")
tw, th, gx = 780, 470, 54
x0 = (W - 3 * tw - 2 * gx - 28) // 2
tile(f"{tabs}/calc.png", x0, 300, tw, th, "Rate Calculator", "Pay you want in, minimum hourly and day rate out")
tile(f"{tabs}/dash.png", x0 + tw + gx, 300, tw, th, "Dashboard", "Rate card, where the money goes, health check")
tile(f"{tabs}/quote.png", x0 + 2 * (tw + gx), 300, tw, th, "Quote Builder", "Price a project and see what it pays per hour")
y2 = 300 + th + 190
tile(f"{tabs}/scen.png", x0, y2, tw, 330, "Scenarios", "Four day week? More pay? See the rate it needs")
tile(f"{tabs}/raise.png", x0 + tw + gx, y2, tw, 330, "Raise Planner", "Who pays below your minimum, and what a raise adds")
tile(f"{tabs}/costs.png", x0 + 2 * (tw + gx), y2, tw, 330, "Costs, Settings, Start Here", "Every business cost turned into a yearly number")
cv.save(out2, quality=92); cv.resize((1280, 724), Image.LANCZOS).save(out2.replace(".jpg", "_small.jpg"), quality=88)
print("ok")
