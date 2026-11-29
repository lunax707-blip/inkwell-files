# Botanical set paper fix: soften upscale mottling in the paper only, and bring the six papers to one cream tone.
# usage: python3 paperfix.py <hi_dir 1.jpg..6.jpg> <gen_dir g1.png..g6.png, before upscale> <out_dir>
import sys, os, numpy as np, cv2
hi, gen, out = sys.argv[1], sys.argv[2], sys.argv[3]; THR = 13; os.makedirs(out, exist_ok=True)
TARGET = np.array([252.0, 226.0, 183.0])  # RGB cream
def nblur(a, w, s):
    k = 0; num = cv2.GaussianBlur(a*w[..., None], (k, k), s); den = cv2.GaussianBlur(w, (k, k), s)[..., None]
    return num/np.maximum(den, 1e-4)
for i in range(1, 7):
    im = cv2.cvtColor(cv2.imread(f"{hi}/{i}.jpg"), cv2.COLOR_BGR2RGB).astype(np.float32)
    H, W = im.shape[:2]
    og = cv2.cvtColor(cv2.imread(f"{gen}/g{i}.png"), cv2.COLOR_BGR2RGB).astype(np.float32)   # image before upscaling: smoother paper, cleaner mask
    sm = cv2.GaussianBlur(cv2.resize(og, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 0.8)
    lab = cv2.cvtColor((sm/255).astype(np.float32), cv2.COLOR_RGB2LAB)
    b = 40; border = np.concatenate([lab[:b].reshape(-1, 3), lab[-b:].reshape(-1, 3), lab[:, :b].reshape(-1, 3), lab[:, -b:].reshape(-1, 3)])
    paper = np.median(border, 0)[None, None, :]*np.ones_like(lab)
    for it in range(3):
        d = np.sqrt((((lab-paper)*np.array([1.0, 1.5, 1.5]))**2).sum(-1))
        subj = (d > THR).astype(np.uint8)
        n, lbl, st, _ = cv2.connectedComponentsWithStats(subj, connectivity=8)
        keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 150
        subj = keep[lbl].astype(np.float32)
        subj = cv2.dilate(subj, np.ones((5, 5), np.uint8))
        paper = nblur(lab, 1-subj, 60)
    subj = cv2.GaussianBlur(subj, (0, 0), 1.2)
    S = cv2.resize(subj, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    bgw = (1-S[..., 0]).clip(0, 1)
    med = np.array([np.median(im[..., c][bgw > 0.98]) for c in range(3)])
    # mottling band reduction, paper only (blurs weighted by paper so the plant does not bleed in)
    smf = cv2.resize(im, (W//4, H//4), interpolation=cv2.INTER_AREA); wsm = cv2.resize(bgw, (W//4, H//4), interpolation=cv2.INTER_AREA)
    lo = nblur(smf, wsm, 1.5); vlo = nblur(smf, wsm, 22)
    band = cv2.resize(lo - vlo, (W, H), interpolation=cv2.INTER_CUBIC)
    fixed = im - 0.75*band*(1-S)
    # one cream tone for the whole set: gain on the paper, half strength on the painted plant
    g = TARGET/med
    gain = g[None, None, :]*(1-S) + (g[None, None, :]**0.5)*S
    res = (fixed*gain).clip(0, 255).astype(np.uint8)
    cv2.imwrite(f"{out}/{i}.jpg", cv2.cvtColor(res, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 97])
    cv2.imwrite(f"{out}/mask{i}.jpg", cv2.resize((S[..., 0]*255).astype(np.uint8), (768, 1024)))
    print(i, "paper median before", med.round(0), "subject share", round(float(S.mean()), 3))
