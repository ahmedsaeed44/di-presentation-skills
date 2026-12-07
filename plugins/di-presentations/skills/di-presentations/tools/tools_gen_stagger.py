"""Tiles = Ahmed's gradient I (Assets 325:869: navy #1F3052 bottom-left to brand/500 #827ECC top-right, lighter #938FD8 right edge).
Generate bg-stagger-{brand}-{mode}.jpg: Ahmed's 'Stagger' I-pattern (Assets 313:867) as a cover/closing background, faded toward the text side."""
import sys
from PIL import Image, ImageDraw, ImageChops
SS = 2; W, H = 1920 * SS, 1080 * SS
CFG = {  # bg, tone A (strong), tone B (soft)
 ("corporate", "light"): ("#F6F6FF", "#B9B6EC", "#DCDBFA"),
 ("corporate", "dark"):  ("#1C1B33", "#4D4893", "#2F2C5E"),
 ("retail", "light"):    ("#F7F6F3", "#9DBFD9", "#D5E4F0"),
 ("retail", "dark"):     ("#00182A", "#23597C", "#0F3550"),
}
def make(brand, mode, out):
    bg, a, b = CFG[(brand, mode)]
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    h = 120 * SS; w = int(h * 0.39); sl = w * 0.32
    px, py = 210 * SS, 170 * SS
    import numpy as np
    tile = Image.new("RGBA", (w + 4, h + 4), (0, 0, 0, 0))
    gy, gx = np.mgrid[0:h + 4, 0:w + 4]; t = np.clip(((gx / (w + 4)) * 0.45 + (1 - gy / (h + 4)) * 0.55), 0, 1)
    c0 = np.array((0x1F, 0x30, 0x52)) if mode == "light" or brand == "retail" else np.array((0x35, 0x31, 0x6C)); c1 = np.array((0x82, 0x7E, 0xCC))
    arr = (c0[None, None, :] * (1 - t[..., None]) + c1[None, None, :] * t[..., None]).astype("uint8")
    face = Image.fromarray(arr, "RGB").convert("RGBA")
    m = Image.new("L", face.size, 0); ImageDraw.Draw(m).polygon([(2, 2 + sl), (2 + w, 2), (2 + w, 2 + h - sl), (2, 2 + h)], fill=255)
    face.putalpha(m); ImageDraw.Draw(face).line([(2 + w, 2), (2 + w, 2 + h - sl)], fill=(0x93, 0x8F, 0xD8, 255), width=3 * SS)
    for r in range(-1, H // py + 2):
        for c in range(-1, W // px + 2):
            x = c * px + (px / 2 if r % 2 else 0); y = r * py
            ft = face if r % 2 == 0 else Image.blend(Image.new("RGBA", face.size, (0, 0, 0, 0)), face, 0.0) if False else face.copy()
            if r % 2: ft.putalpha(ft.getchannel("A").point(lambda v: int(v * 0.4)))
            im.paste(ft, (int(x) - 2, int(y) - 2), ft)
    # fade pattern toward the left (text side): mask 0 at 45% width, 1 at 100%
    mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
    for x in range(W):
        t = max(0.0, (x / W - 0.42) / 0.5); t = min(1.0, t) ** 1.4
        md.line([(x, 0), (x, H)], fill=int(255 * t))
    base = Image.new("RGB", (W, H), bg)
    res = Image.composite(im, base, mask).resize((1920, 1080), Image.LANCZOS)
    res.save(out, quality=92)
if __name__ == "__main__":
    for br in ("corporate", "retail"):
        for m in ("light", "dark"):
            make(br, m, f"assets/backgrounds/bg-stagger-{br}-{m}.jpg")
