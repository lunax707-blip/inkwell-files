# Remove coloured flecks the classic upscale adds: compare with the image from before the upscale,
# and where the upscaled one departs strongly in colour over a small area, put back the earlier image (Lanczos enlarged).
# usage: python3 defleck.py <gen_dir with 1.png..6.png> <raw_dir with 1.jpg..6.jpg> <out_dir> [trim fraction]
import sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
gen, raw, out = sys.argv[1:4]; trim = float(sys.argv[4]) if len(sys.argv) > 4 else 0.028
os.makedirs(out, exist_ok=True)
def prep(im):
    w, h = im.size; cx, cy = int(w*trim), int(h*trim)
    return im.crop((cx, cy, w-cx, h-cy)).resize((3072, 4096), Image.LANCZOS)
for i in range(1, 7):
    up = prep(Image.open(f"{raw}/{i}.jpg").convert("RGB")); og = prep(Image.open(f"{gen}/{i}.png").convert("RGB"))
    a = np.asarray(up.filter(ImageFilter.GaussianBlur(3))).astype(np.float32); b = np.asarray(og.filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
    d = a - b
    # chroma shift (blue against red and green) and plain brightness jump
    chroma = d[..., 2] - (d[..., 0] + d[..., 1])/2; luma = np.abs(d.mean(axis=2))
    m = (chroma > 22) | (luma > 60)
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m)
    sizes = ndi.sum(m, lab, range(1, n+1)) if n else []
    objs = ndi.find_objects(lab)
    print(i, "regions", n, [(int(s), (o[1].start, o[0].start)) for s, o in zip(sizes, objs)][:40])
    m = ndi.binary_dilation(m, iterations=22)
    mask = Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))
    res = Image.composite(og, up, mask)
    res.save(f"{out}/{i}.jpg", quality=95, subsampling=0)
    mask.resize((768, 1024)).save(f"{out}/mask{i}.png")
