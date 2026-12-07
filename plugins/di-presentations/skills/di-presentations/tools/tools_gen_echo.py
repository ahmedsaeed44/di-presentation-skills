"""Echo backgrounds (Assets 313:867 'Echo drift') in D&I brand tokens. echo = flat brand/600 I + echoes; echo2 = refined (gradient face, edge light, soft floor shadow, blurred echoes)."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np
SS = 2; W, H = 1920 * SS, 1080 * SS
CFG = {"light": dict(bg="#F6F6FF", front="#6460B5", dk="#35316C", edge="#938FD8", echo_fill=(215, 215, 251), echo_line=(130, 126, 204)),
       "dark":  dict(bg="#1C1B33", front="#6460B5", dk="#35316C", edge="#9E9CE1", echo_fill=(77, 72, 147), echo_line=(130, 126, 204))}
def hexrgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def para(x, y, h, ratio=0.39):
    w = h * ratio; sl = w * 0.32
    return [(x, y + sl), (x + w, y), (x + w, y + h - sl), (x, y + h)]
def gradient_face(poly, h, c0, c1, bbox):
    x0, y0, x1, y1 = bbox; wv, hv = int(x1 - x0) + 2, int(y1 - y0) + 2
    gy, gx = np.mgrid[0:hv, 0:wv]; t = np.clip(0.55 * (1 - gy / hv) + 0.45 * (gx / wv), 0, 1)[..., None]
    arr = (np.array(c0) * (1 - t) + np.array(c1) * t).astype("uint8")
    face = Image.fromarray(arr, "RGB").convert("RGBA")
    m = Image.new("L", face.size, 0); ImageDraw.Draw(m).polygon([(px - x0, py - y0) for px, py in poly], fill=255); face.putalpha(m)
    return face
def make(mode, variant, out):
    c = CFG[mode]; im = Image.new("RGB", (W, H), c["bg"])
    h = (620 if variant == "echo2" else 700) * SS; y0 = (250 if variant == "echo2" else 190) * SS; x0 = 1360 * SS
    n = 7; stepx = (105 if variant == "echo2" else 120) * SS
    if variant == "echo":
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for i in range(n, 0, -1):
            a = int(150 * (1 - i / (n + 1)))
            d.polygon(para(x0 - i * stepx, y0, h), fill=c["echo_fill"] + (int(a * 0.8),), outline=c["echo_line"] + (a,))
        d.polygon(para(x0, y0, h), fill=hexrgb(c["front"]) + (255,))
        im.paste(lay, (0, 0), lay)
    else:
        # soft floor shadow
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        sd.ellipse([x0 - 900 * SS, y0 + h - 25 * SS, x0 + 260 * SS, y0 + h + 40 * SS], fill=(53, 49, 108, 70 if mode == "light" else 120))
        sh = sh.filter(ImageFilter.GaussianBlur(28 * SS)); im.paste(sh, (0, 0), sh)
        # echoes: blur grows with distance, alpha falls
        for i in range(n, 0, -1):
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            a = int(170 * (1 - i / (n + 1)) ** 1.3); poly = para(x0 - i * stepx, y0, h)
            d.polygon(poly, fill=c["echo_fill"] + (int(a * 0.9),)); d.line(poly + [poly[0]], fill=c["echo_line"] + (min(255, int(a * 1.2)),), width=2 * SS)
            lay = lay.filter(ImageFilter.GaussianBlur((0.6 + 0.9 * i) * SS)); im.paste(lay, (0, 0), lay)
        poly = para(x0, y0, h); xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        face = gradient_face(poly, h, hexrgb(c["dk"]), hexrgb(c["front"]), (min(xs), min(ys), max(xs), max(ys)))
        im.paste(face, (int(min(xs)), int(min(ys))), face)
        d = ImageDraw.Draw(im); d.line([poly[1], poly[2]], fill=hexrgb(c["edge"]), width=3 * SS)
        d.line([poly[0], poly[1]], fill=hexrgb(c["edge"]), width=2 * SS)
    im.resize((1920, 1080), Image.LANCZOS).save(out, quality=93)
if __name__ == "__main__":
    for br in ("corporate",):
        for m in ("light", "dark"):
            for v in ("echo", "echo2"): make(m, v, f"assets/backgrounds/bg-{v}-{br}-{m}.jpg")
