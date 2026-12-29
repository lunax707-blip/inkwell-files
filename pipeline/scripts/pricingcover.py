# Listing covers for The Pricing and Proposal Planner. Cover 1: Magnific desk flat lay (props on the left) + page renders + title panel.
# Cover 2: coded "What is inside" grid. Usage: python3 pricingcover.py bg.png pages_dir out_dir  (pages: pdftoppm -r 110, p-01.png ...)
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
bg, pg, out = sys.argv[1:4]
F = "/home/claude/fonts/ttf/"
NAVY, CORAL, TEAL, MUST, SAGE, CREAM, INK = (43, 58, 103), (217, 88, 59), (31, 111, 120), (232, 163, 61), (157, 181, 160), (244, 233, 216), (32, 41, 74)
W, H = 2688, 1520
def f(name, sz): return ImageFont.truetype(F + name, sz)
def card(n, w, rot=0):
    im = Image.open(f"{pg}/p-{n:02d}.png").convert("RGB")
    im = im.resize((w, int(w * im.height / im.width)), Image.LANCZOS).convert("RGBA")
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    return im
def place(cv, c, x, y, blur=24, dy=24, op=0.38):
    sh = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    a = c.split()[3].point(lambda v: int(v * op))
    sh.paste((70, 48, 26, 255), (x + 8, y + dy), a)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    cv = Image.alpha_composite(cv.convert("RGBA"), sh)
    cv.alpha_composite(c, (x, y)); return cv.convert("RGB")
def pill(d, x, y, lab, fill, fl):
    w = d.textlength(lab, font=fl)
    d.rounded_rectangle((x, y, x + w + 56, y + 62), radius=31, fill=fill); d.text((x + 28, y + 31), lab, font=fl, fill=(255, 255, 255), anchor="lm")
    return w + 56

# cover 1 --------------------------------------------------------------------
cv = Image.open(bg).convert("RGB").resize((W, H), Image.LANCZOS)
cv = place(cv, card(50, 500, 6), 700, 110)
cv = place(cv, card(21, 520, -4), 1120, 70)
cv = place(cv, card(6, 500, 4), 740, 770)
cv = place(cv, card(1, 560, -2), 1040, 640)
px, py, pw, ph = 1700, 170, 880, 1180
panel = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
ImageDraw.Draw(panel).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=36, fill=(250, 244, 234, 255))
cv = place(cv, panel, px, py, blur=30, dy=26, op=0.30)
d = ImageDraw.Draw(cv)
x, y = px + 76, py + 96
fl = f("instrument-sans-latin-600-normal.ttf", 34)
pill(d, x, y, "FOR FREELANCERS", CORAL, fl)
ft = f("fraunces-latin-400-normal.ttf", 96)
assert d.textlength("and Proposal", font=ft) < 728, d.textlength("and Proposal", font=ft)
d.text((x - 6, y + 100), "The Pricing", font=ft, fill=NAVY)
d.text((x - 6, y + 212), "and Proposal", font=ft, fill=NAVY)
d.text((x - 6, y + 324), "Planner", font=f("fraunces-latin-300-italic.ttf", 96), fill=CORAL)
fs = f("fraunces-latin-300-italic.ttf", 52)
d.text((x, y + 500), "Set your rates,", font=fs, fill=TEAL)
d.text((x, y + 566), "scope and quote,", font=fs, fill=TEAL)
d.text((x, y + 632), "propose and follow up", font=fs, fill=TEAL)
d.line((x, y + 740, px + pw - 76, y + 740), fill=NAVY, width=3)
fb = f("instrument-sans-latin-500-normal.ttf", 33)
d.text((x, y + 772), "52 page printable PDF", font=fb, fill=NAVY)
d.text((x, y + 824), "US Letter and A4", font=fb, fill=NAVY)
d.text((x, y + 876), "Undated, Monday and Sunday start", font=fb, fill=NAVY)
d.text((x, py + ph - 96), "INKWELL AND CO", font=f("instrument-sans-latin-600-normal.ttf", 26), fill=INK)
cv.save(f"{out}/pricing-proposal-planner_cover1.jpg", quality=92)

# cover 2: what is inside, 12 pages -------------------------------------------
cv = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(cv)
ft = f("fraunces-latin-400-normal.ttf", 96)
d.text((120, 96), "What is inside", font=ft, fill=CREAM)
tw = d.textlength("What is inside", font=ft)
d.text((120 + tw + 40, 134), "52 pages to price, propose and follow up", font=f("fraunces-latin-300-italic.ttf", 54), fill=MUST)
picks = [(6, "My floor rate"), (11, "One service, three sizes"), (14, "My price list"), (19, "Scope on a page"), (20, "Hours, three guesses"), (21, "Price the project"),
         (25, "Stages and dates"), (29, "Before I send"), (32, "Follow up plan"), (36, "Trade, do not drop"), (44, "Quarterly price review"), (50, "Percent at a glance")]
cols = 6; gx = 44; cw = (W - 240 - gx * (cols - 1)) // cols; ch = int(cw * 11 / 8.5)
fl = f("instrument-sans-latin-500-normal.ttf", 28)
for i, (n, lab) in enumerate(picks):
    x = 120 + (i % cols) * (cw + gx); y = 290 + (i // cols) * (ch + 96)
    cv = place(cv, card(n, cw), x, y, blur=14, dy=12, op=0.5)
    d = ImageDraw.Draw(cv); d.text((x + cw / 2, y + ch + 34), lab, font=fl, fill=CREAM, anchor="mm")
cv.save(f"{out}/pricing-proposal-planner_cover2.jpg", quality=92)
print("ok")
