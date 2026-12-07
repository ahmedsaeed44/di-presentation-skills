"""Pre-renders the Aurora backdrop (AURORA-05) as PNG layers for decks.
Token values: color/background/aurora/start brand/500 #827ECC -> /end blush/200 #FED0D0 (same in Corporate and Retail),
effect/blur/aurora 200, opacity Light 25 (Soft) / 35 (Strong), Dark 14 / 20. One centered top wash, mirrored for RTL.
"""
import os, numpy as np
from PIL import Image, ImageFilter
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "aurora")
W, H = 1920, 1080
START, END = np.array([0x82, 0x7E, 0xCC]), np.array([0xFE, 0xD0, 0xD0])
def wash(opacity, rtl=False):
    t = np.linspace(0, 1, W)[None, :, None]
    if rtl: t = 1 - t
    rgb = (START * (1 - t) + END * t).repeat(H, 0).astype(np.uint8)
    mask = Image.new("L", (W, H), 0)
    from PIL import ImageDraw
    # one centered top wash: ellipse ~64% wide, bleeding off the top edge
    ImageDraw.Draw(mask).ellipse([W * 0.18, -H * 0.42, W * 0.82, H * 0.42], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(200 * W / 1440 / 2))   # Figma blur 200 at 1440 → Gaussian sigma ≈ blur/2
    a = (np.asarray(mask).astype(float) * opacity / 100).astype(np.uint8)
    return Image.fromarray(np.dstack([rgb, a]), "RGBA")
os.makedirs(OUT, exist_ok=True)
for name, op in {"light-soft": 25, "light-strong": 35, "dark-soft": 14, "dark-strong": 20}.items():
    for d in ("ltr", "rtl"):
        wash(op, d == "rtl").save(os.path.join(OUT, f"aurora-{name}-{d}.png"), optimize=True)
print("ok")
