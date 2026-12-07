"""bg-brandfield-*: Ahmed's Assets frame 330:1035 — solid brand field, I-motif grid on the end half, two tones, hard edge at 52%.
Geometry copied from the frame (tile 41.8x124.9 on 1758x1021; pitch 220.7 x 294.2; dark tiles offset +110.3, -147.1)."""
from PIL import Image, ImageDraw
SS = 2; OUT_W, OUT_H = 1920, 1080
FR_W, FR_H = 1758.0, 1021.0
K = OUT_W / FR_W
CFG = {"corporate": ("#6460B5", "#484389", "#7672C2"), "retail": ("#23597C", "#143E5A", "#3C7398")}
def make(brand, out, ratio=None):
    bg, dk, lt = CFG[brand]
    im = Image.new("RGB", (OUT_W * SS, OUT_H * SS), bg); d = ImageDraw.Draw(im)
    tw, th = 41.817, 124.933
    if ratio: tw = th * ratio
    sl = tw * 0.32
    ox, oy = 920.373, -66.881; px, py = 220.68, 294.24
    yoff = -(FR_H * K - OUT_H) / 2
    def tile(x, y, col):
        x, y = x * K, y * K + yoff; w, h, s = tw * K, th * K, sl * K
        d.polygon([(x * SS, (y + s) * SS), ((x + w) * SS, y * SS), ((x + w) * SS, (y + h - s) * SS), (x * SS, (y + h) * SS)], fill=col)
    for r in range(0, 5):
        for c in range(0, 6):
            tile(ox + c * px, oy + r * py, lt)                       # light motif-2
            tile(ox + c * px + px / 2, oy + r * py + py / 2 - py, dk)  # dark motif-1 (offset half a pitch, up one row)
    # hard clip: nothing left of the edge
    d.rectangle([0, 0, int(ox * K * SS) - 1, OUT_H * SS], fill=bg)
    im.resize((OUT_W, OUT_H), Image.LANCZOS).save(out, quality=93)
if __name__ == "__main__":
    for b in CFG: make(b, f"assets/backgrounds/bg-brandfield-{b}-light.jpg"); make(b, f"assets/backgrounds/bg-brandfield-{b}-dark.jpg")
