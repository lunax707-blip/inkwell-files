# Listing covers for Division Worksheets, Divide by 1 to 10 (generated from timescover.py by text replacement): (1) Magnific flat lay + real page renders, (2) "What is inside" grid of 12 pages.
# Usage: python3 divisioncover.py bg.png pages_dir out_dir   (pages rendered with pdftoppm -r 110 as p-01.png ...)
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
bg, pg, out = sys.argv[1:4]
F = "/home/claude/fonts/ttf/"
NAVY, CORAL, TEAL, MUST, CREAM, INK = (43, 58, 103), (217, 88, 59), (31, 111, 120), (232, 163, 61), (247, 239, 226), (32, 41, 74)
W, H = 2688, 1520
def f(name, sz): return ImageFont.truetype(F + name, sz)
def card(n, w, rot=0):
    im = Image.open(f"{pg}/p-{n:02d}.png").convert("RGB")
    im = im.resize((w, int(w * im.height / im.width)), Image.LANCZOS).convert("RGBA")
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    return im
def place(cv, c, x, y, blur=22, dy=20, op=0.36):
    sh = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    a = c.split()[3].point(lambda v: int(v * op))
    sh.paste((60, 45, 30, 255), (x + 8, y + dy), a)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    cv = Image.alpha_composite(cv.convert("RGBA"), sh); cv.alpha_composite(c, (x, y)); return cv.convert("RGB")
def pill(d, x, y, lab, fill, fl):
    w = d.textlength(lab, font=fl)
    d.rounded_rectangle((x, y, x + w + 56, y + 62), radius=31, fill=fill); d.text((x + 28, y + 31), lab, font=fl, fill=(255, 255, 255), anchor="lm")
    return w + 56

# cover 1 ---------------------------------------------------------------
cv = Image.open(bg).convert("RGB").resize((W, H), Image.LANCZOS)
cv = place(cv, card(17, 480, 5), 1020, 60)
cv = place(cv, card(26, 480, -4), 1500, 50)
cv = place(cv, card(4, 470, 4), 1060, 770)
cv = place(cv, card(7, 560, -2), 1420, 540)
d = ImageDraw.Draw(cv); x, y = 130, 250
fl = f("instrument-sans-latin-600-normal.ttf", 34)
pw = pill(d, x, y, "AGES 7 TO 9", CORAL, fl); pill(d, x + pw + 18, y, "GRADE 3", TEAL, fl)
d.text((x - 6, y + 96), "Division", font=f("fraunces-latin-400-normal.ttf", 132), fill=NAVY)
d.text((x - 6, y + 256), "Divide by 1 to 10", font=f("fraunces-latin-300-italic.ttf", 98), fill=CORAL)
fs = f("fraunces-latin-300-italic.ttf", 54)
d.text((x, y + 478), "Share it, group it, know it.", font=fs, fill=TEAL)
fb = f("instrument-sans-latin-500-normal.ttf", 33)
d.text((x, y + 600), "77 page printable PDF   |   US Letter and A4", font=fb, fill=NAVY)
d.text((x, y + 650), "Sharing, equal groups, arrays, fact families,", font=fb, fill=NAVY)
d.text((x, y + 700), "every number, remainders and answer key", font=fb, fill=NAVY)
d.text((x, H - 110), "INKWELL AND CO", font=f("instrument-sans-latin-600-normal.ttf", 26), fill=INK)
cv.save(f"{out}/division_cover1.jpg", quality=92)

# cover 2: what is inside -------------------------------------------------
cv = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(cv)
ft = f("fraunces-latin-400-normal.ttf", 96)
d.text((120, 96), "What is inside", font=ft, fill=CREAM); tw = d.textlength("What is inside", font=ft)
d.text((120 + tw + 40, 134), "77 pages, from sharing to remainders", font=f("fraunces-latin-300-italic.ttf", 54), fill=MUST)
picks = [(4, "Sharing equally"), (7, "Equal groups"), (11, "Number line jumps"), (13, "Arrays"), (17, "Fact families"), (19, "Fact triangles"),
         (21, "A page for every number"), (26, "Division wheels"), (34, "Color by answer"), (52, "Number paths"), (54, "Remainders"), (62, "Story problems")]
cols = 6; gx = 44; cw = (W - 240 - gx * (cols - 1)) // cols; ch = int(cw * 11 / 8.5)
fl = f("instrument-sans-latin-500-normal.ttf", 28)
for i, (n, lab) in enumerate(picks):
    x = 120 + (i % cols) * (cw + gx); y = 290 + (i // cols) * (ch + 96)
    cv = place(cv, card(n, cw), x, y, blur=14, dy=12, op=0.5)
    d = ImageDraw.Draw(cv); d.text((x + cw / 2, y + ch + 34), lab, font=fl, fill=CREAM, anchor="mm")
cv.save(f"{out}/division_cover2.jpg", quality=92)
for n in (1, 2):
    Image.open(f"{out}/division_cover{n}.jpg").resize((1344, 760), Image.LANCZOS).save(f"{out}/small{n}.jpg", quality=85)
print("ok")
