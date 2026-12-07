"""bg-brandplane-*: Ahmed's Assets frame 332:1183 — deep brand field with one large translucent gradient I-plane bleeding off the bottom end, light edge on its right."""
from PIL import Image, ImageDraw
import numpy as np
SS = 2; OW, OH = 1920, 1080; FW, FH = 1758.0, 1021.0; K = OW / FW; YO = -(FH * K - OH) / 2
CFG = {"corporate": ("#4D4893", (66, 61, 136), (101, 96, 171), (138, 134, 201)), "retail": ("#123A55", (14, 48, 72), (60, 115, 152), (126, 171, 204))}
def make(brand, out):
    bg, c0, c1, edge = CFG[brand]
    W, H = OW * SS, OH * SS
    im = Image.new("RGB", (W, H), bg)
    def P(x, y): return ((x * K) * SS, (y * K + YO) * SS)
    poly = [P(1079, 352), P(1703, 143), P(1703, 1160), P(1079, 1160)]
    x0 = poly[0][0]; x1 = poly[1][0]
    gx = np.clip((np.arange(W) - x0) / (x1 - x0), 0, 1)[None, :, None]
    arr = (np.array(c0) * (1 - gx) + np.array(c1) * gx).astype("uint8"); arr = np.repeat(arr, H, axis=0)
    grad = Image.fromarray(arr, "RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    im.paste(grad, (0, 0), m)
    ew = 13 * K * SS; ImageDraw.Draw(im).polygon([poly[1], (poly[1][0] + ew, poly[1][1] - ew * 0.33 * 0), (poly[2][0] + ew, poly[2][1]), poly[2]], fill=edge)
    im.resize((OW, OH), Image.LANCZOS).save(out, quality=93)
if __name__ == "__main__":
    for b in CFG:
        for m in ("light", "dark"): make(b, f"assets/backgrounds/bg-brandplane-{b}-{m}.jpg")
