"""Alternative cover/closing backgrounds from the I key-art board (Assets 313:867): facets, halftone, echo. Corporate light pilot."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
SS = 2; W, H = 1920 * SS, 1080 * SS
BG = "#F6F6FF"
def para(x, y, h, ratio=0.39):
    w = h * ratio; sl = w * 0.32
    return [(x, y + sl), (x + w, y), (x + w, y + h - sl), (x, y + h)]
def facets(out):
    im = Image.new("RGB", (W, H), BG)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    h = 760 * SS; x0 = 1230 * SS; y0 = 150 * SS
    for i in range(12):
        a = int(110 * (1 - i / 12)) + 12; x = x0 - i * 62 * SS
        d.polygon(para(x, y0, h, 0.39 * 1.0), fill=(130, 126, 204, a))
    layer = layer.filter(ImageFilter.GaussianBlur(10 * SS))
    front = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(front)
    fd.polygon(para(x0 + 70 * SS, y0, h), fill=(255, 255, 255, 120), outline=(130, 126, 204, 200))
    im.paste(layer, (0, 0), layer); im.paste(front, (0, 0), front)
    im.resize((1920, 1080), Image.LANCZOS).save(out, quality=92)
def halftone(out):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    h = 780 * SS; w = h * 0.39; sl = w * 0.32; x0 = 1180 * SS; y0 = 150 * SS; step = 30 * SS
    for yy in range(0, int(h), step):
        t = yy / h; r = (3 + 11 * t) * SS
        for xx in range(0, int(w), step):
            cx = x0 + xx + (sl * (1 - yy / h)) * 0 - sl * (yy / h) + sl; cy = y0 + yy
            # slanted left edge: shift x so the glyph leans
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(100 + int(30 * (1 - t)), 96 + int(30 * (1 - t)), 181 + int(20 * (1 - t))))
    im.resize((1920, 1080), Image.LANCZOS).save(out, quality=92)
def echo(out):
    im = Image.new("RGB", (W, H), BG)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    h = 700 * SS; y0 = 190 * SS; x0 = 1330 * SS
    for i in range(7, 0, -1):
        x = x0 - i * 120 * SS; a = int(150 * (1 - i / 8))
        d.polygon(para(x, y0, h), fill=(215, 215, 251, int(a * 0.8)), outline=(130, 126, 204, a))
    d.polygon(para(x0, y0, h), fill=(100, 96, 181, 255))
    im.paste(lay, (0, 0), lay)
    im.resize((1920, 1080), Image.LANCZOS).save(out, quality=92)
for n, f in (("facets", facets), ("halftone", halftone), ("echo", echo)):
    f(f"assets/backgrounds/bg-{n}-corporate-light.jpg")
