# Put the sky of the image from before the upscale back (Lanczos enlarged, tone matched), because the classic upscale
# makes large smooth skies blotchy. Sky = smooth area of the earlier image connected to the top edge.
# usage: python3 skyfix.py <gen_dir> <defleck out_dir> <out_dir> [trim]
import sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
gen, fix, out = sys.argv[1:4]; trim = float(sys.argv[4]) if len(sys.argv) > 4 else 0.035; TH = float(sys.argv[5]) if len(sys.argv) > 5 else 9
os.makedirs(out, exist_ok=True)
def prep(im):
    w, h = im.size; cx, cy = int(w*trim), int(h*trim)
    return im.crop((cx, cy, w-cx, h-cy)).resize((3072, 4096), Image.LANCZOS)
for i in range(1, 7):
    og = prep(Image.open(f"{gen}/{i}.png").convert("RGB")); up = Image.open(f"{fix}/{i}.jpg").convert("RGB")
    small = og.resize((768, 1024), Image.LANCZOS); g = np.asarray(small.convert("L")).astype(np.float32)
    gb = ndi.gaussian_filter(g, 2.5); gm = np.hypot(ndi.sobel(gb, 0), ndi.sobel(gb, 1)); act = ndi.gaussian_filter(gm, 3)
    smooth = act < TH
    smooth = ndi.binary_opening(smooth, iterations=2); smooth[:8, :] |= smooth[8:9, :]; smooth[:, :8] |= smooth[:, 8:9]; smooth[:, -8:] |= smooth[:, -9:-8]
    lab, n = ndi.label(smooth); top = set(np.unique(lab[0:6, :])) - {0}
    sky = np.isin(lab, list(top)); sky = ndi.binary_fill_holes(sky); sky = ndi.binary_erosion(sky, iterations=5, border_value=1)
    print(i, "sky share", round(float(sky.mean()), 3), "lowest row", int(np.where(sky.any(axis=1))[0].max()) if sky.any() else None)
    mask = Image.fromarray((sky*255).astype(np.uint8)).resize((3072, 4096), Image.BILINEAR).filter(ImageFilter.GaussianBlur(14))
    a = np.asarray(up).astype(np.float32); b = np.asarray(og).astype(np.float32)
    diff = np.stack([ndi.gaussian_filter(a[..., c] - b[..., c], 60) for c in range(3)], axis=2)
    ogm = Image.fromarray(np.clip(b + diff, 0, 255).astype(np.uint8))
    Image.composite(ogm, up, mask).save(f"{out}/{i}.jpg", quality=95, subsampling=0)
    mask.resize((384, 512)).save(f"{out}/skymask{i}.png")
