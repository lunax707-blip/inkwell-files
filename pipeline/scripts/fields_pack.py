# Wall art set packer (27 Dec 2026, copy of olive_pack.py, third cover on a room photo: argv[3]): 6 upscaled JPGs -> named 300 dpi JPGs, READ_ME, zip, two titled covers
# usage: python3 fields_pack.py <hi_dir with 1.jpg..6.jpg> <out_dir> [room wall photo]
import sys, os, zipfile, glob
from PIL import Image, ImageDraw, ImageFilter, ImageFont
hi, out = sys.argv[1], sys.argv[2]
F = "/home/claude/fonts/ttf"
NAME = "Vintage_Flower_Fields"
TITLE = "Vintage Flower Fields"
SUB = "SET OF 6 PRINTABLE COUNTRYSIDE OIL PAINTING PRINTS   3:4 RATIO   HIGH RESOLUTION JPG"
ITEMS = ["01_Lavender_Field", "02_Poppy_Meadow", "03_Sunflower_Hill", "04_Wildflower_Path", "05_Wheat_and_Cornflowers", "06_Orchard_in_Bloom"]
README = """Thank you for your purchase.

Vintage Flower Fields, a set of 6 art prints:
01 Lavender Field
02 Poppy Meadow
03 Sunflower Hill
04 Wildflower Path
05 Wheat and Cornflowers
06 Orchard in Bloom

These are high resolution 3:4 ratio JPG files (3072 x 4096 pixels). They print well at 6 x 8, 9 x 12 and 12 x 16 inches (15 x 20, 30 x 40 cm) with no cropping.
For A4, A3 or 8 x 10 frames, choose 'fill page' or 'fit to frame' when printing and a small edge will be trimmed.

Print at home on matte photo paper or thick card, or send the file to any print shop or online print service.
The colors are warm and sun faded on purpose. Colors can look slightly different on paper than on screen, and the golden yellows of Sunflower Hill and Wheat and Cornflowers can print stronger than they look, so try one small test print first.
The canvas weave and fine cracks are part of the aged oil painting look.

These are original digital artworks made with AI tools in the manner of 19th century open air landscape painting of the French countryside. They are not reproductions of museum paintings.

For personal use only. Please do not resell or share the files.
"""
WALL, NAVY, CORAL = (226, 218, 206), (43, 58, 103), (217, 88, 59)
def framed(p, w2):
    h2 = int(w2*4/3); b = max(8, w2//48); m = int(w2*0.082)
    fr = Image.new("RGB", (w2, h2), (35, 32, 30)); mat = Image.new("RGB", (w2-2*b, h2-2*b), (250, 248, 243)); fr.paste(mat, (b, b))
    art = Image.open(p).convert("RGB").resize((w2-2*b-2*m, h2-2*b-2*m), Image.LANCZOS); fr.paste(art, (b+m, b+m))
    return fr
def place(bg, fr, x, y):
    w2, h2 = fr.size
    sh = Image.new("RGBA", (w2+120, h2+120), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((60, 72, w2+60, h2+72), fill=(60, 45, 30, 115))
    sh = sh.filter(ImageFilter.GaussianBlur(20)); bg.paste(sh, (x-60, y-60), sh); bg.paste(fr, (x, y))
def spaced(d, xy, text, font, fill, sp):
    x, y = xy; tw = sum(d.textlength(c, font=font) for c in text) + sp*(len(text)-1); x -= tw/2
    for c in text:
        d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + sp
def header(bg, W, y, size):
    d = ImageDraw.Draw(bg)
    f1 = ImageFont.truetype(f"{F}/fraunces-latin-400-normal.ttf", size)
    d.text((W//2, y), TITLE, font=f1, fill=NAVY, anchor="mm")
    d.line((W//2-70, y+int(size*0.78), W//2+70, y+int(size*0.78)), fill=CORAL, width=5)
    f2 = ImageFont.truetype(f"{F}/instrument-sans-latin-500-normal.ttf", int(size*0.27))
    spaced(d, (W//2, y+int(size*1.02)), SUB, f2, NAVY, int(size*0.045))
os.makedirs(out, exist_ok=True); d0 = f"{out}/{NAME}"; os.makedirs(d0, exist_ok=True); paths = []
for i, title in enumerate(ITEMS, 1):
    im = Image.open(f"{hi}/{i}.jpg").convert("RGB"); assert im.size == (3072, 4096), im.size
    p = f"{d0}/{title}.jpg"; im.save(p, quality=95, dpi=(300, 300), subsampling=0); paths.append(p); print(title, im.size)
open(f"{d0}/READ_ME.txt", "w").write(README)
with zipfile.ZipFile(f"{out}/{NAME}.zip", "w", zipfile.ZIP_STORED) as z:
    for f in sorted(glob.glob(d0 + "/*")): z.write(f, os.path.basename(f))
# cover 1: all six framed, 2 rows of 3, with title
W, H = 2400, 2400; bg = Image.new("RGB", (W, H), WALL); header(bg, W, 190, 118)
fw = 560; fh = int(fw*4/3); gx = (W-3*fw)//4; top = 430; gy = (H-top-2*fh)//2
for i, p in enumerate(paths):
    place(bg, framed(p, fw), gx + (i % 3)*(fw+gx), top + (i//3)*(fh+gy))
bg.save(f"{out}/cover_1_set.jpg", quality=90)
# cover 2: three large frames
W, H = 2400, 1800; bg = Image.new("RGB", (W, H), WALL); header(bg, W, 170, 104)
fw = 690; fh = int(fw*4/3); gx = (W-3*fw)//4
for k, i in enumerate([0, 1, 4]):
    place(bg, framed(paths[i], fw), gx + k*(fw+gx), 400)
ImageDraw.Draw(bg).rectangle((0, H-70, W, H), fill=(205, 196, 183))
bg.save(f"{out}/cover_2_trio.jpg", quality=90)
# cover 3: three frames on a room wall photo (Magnific), no title
if len(sys.argv) > 3:
    bg = Image.open(sys.argv[3]).convert("RGB").resize((2048, 2048), Image.LANCZOS)
    fw = 400; gx = 50; x0 = 610
    for k, i in enumerate([3, 2, 5]):
        place(bg, framed(paths[i], fw), x0 + k*(fw+gx), 500)
    bg.save(f"{out}/cover_3_room.jpg", quality=90)
print(os.path.getsize(f"{out}/{NAME}.zip")/1e6, "MB")
