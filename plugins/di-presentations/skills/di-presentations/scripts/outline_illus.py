"""Outline illustrations (D&I Assets file, Figma CTBomUwprcshTCZegYQcRq node 230:1010), native-ready SVG.

Construction: ink outline (centered stroke), forward lean (~6°), white / grey / light-tint fills, ONE solid accent
badge with a white glyph. Sparkles are optional: use them on one hero illustration per deck at most.
    from outline_illus import outline_svg, NAMES
    svg = outline_svg("idea-launch", ink="#4D4893", acc="#6460B5", tint="#D7D7FB", grey="#ECECF3", border=2.0)
Source geometry for the 8 Assets illustrations is assets/outline/vectors.json (read from Figma, unmodified);
new context illustrations are drawn in code below on the same construction.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = json.load(open(os.path.join(HERE, "..", "assets", "outline", "vectors.json")))
INK0, ACC0, TINT0, GREY0 = "#1A1F2B", "#0A84F5", "#CFE7FA", "#F1F2F4"
_B = [2.0]          # current border width (set per call)
_SPARK = [False]

def sw():
    return 'stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"' % (INK, _B[0])

def _xf(d, x, y, m):
    a, c, b, e = m   # [t00, t01, t10, t11]
    toks = re.findall(r"[MLCZ]|-?[\d.]+(?:e-?\d+)?", d)
    out, nums, i = [], [], 0
    for t in toks:
        if t in "MLCZ":
            out.append(t)
        else:
            nums.append(float(t))
            if len(nums) == 2:
                px, py = nums; nums = []
                out.append("%.2f %.2f" % (a * px + c * py + x, b * px + e * py + y))
    return " ".join(out)

GLYPH_STROKE = 3.0   # effective stroke of the white badge glyph after scaling
GLYPH_SCALE = 0.7   # white glyph inside a badge circle is drawn smaller than the circle (Ahmed, 2026-12-01)

def _bbox_center(ds):
    xs, ys = [], []
    for d in ds:
        n = [float(t) for t in re.findall(r"-?[\d.]+(?:e-?\d+)?", d)]
        xs += n[0::2]; ys += n[1::2]
    return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2

def _from_figma(name, border, sparkles):
    il = SRC[name]; parts = []; glyph = []; gds = []
    k = border / 3.27
    for it in il["items"]:
        spark = it["s"] == INK0 and abs(it["sw"] - 2.61) < 0.05
        if spark and not sparkles:
            continue
        d = " ".join(_xf(p[1], it["x"], it["y"], it["m"]) for p in it["p"])
        fill = it["f"] or "none"
        if it["s"] is None:
            stroke = ""
        else:
            w = it["sw"]
            if it["s"] == INK0:
                w = border if abs(w - 3.27) < 0.05 else (w * k if w < 12 else w)
            stroke = ' stroke="%s" stroke-width="%.2f" stroke-linecap="round" stroke-linejoin="round"' % (it["s"], w)
        tag = '<path d="%s" fill="%s"%s/>' % (d, fill, stroke)
        if name not in ("access-denied", "service-unavailable") and (it["s"] == "#FFFFFF" or (it["f"] == "#FFFFFF" and it["s"] is None)):
            if it["s"] == "#FFFFFF" and it["sw"] < 12:
                tag = tag.replace('stroke-width="%.2f"' % it["sw"], 'stroke-width="%.2f"' % (GLYPH_STROKE / GLYPH_SCALE))
            glyph.append(tag); gds.append(d)
        else:
            parts.append(tag)
    if glyph:
        cx, cy = _bbox_center(gds)
        parts.append('<g transform="translate(%.2f %.2f) scale(%s) translate(%.2f %.2f)">%s</g>' % (cx, cy, GLYPH_SCALE, -cx, -cy, "".join(glyph)))
    if name == "access-denied":   # shackle: ink ring = white core + border each side
        parts = [p.replace('stroke-width="17.43"', 'stroke-width="%.2f"' % (10.89 + 2 * border)) for p in parts]
    pad = border
    return ('<svg width="%s" height="%s" viewBox="%s %s %s %s" fill="none" xmlns="http://www.w3.org/2000/svg">'
            % (il["w"], il["h"], -pad, -pad, il["w"] + 2 * pad, il["h"] + 2 * pad)) + "".join(parts) + "</svg>"

# ---------------- new context illustrations (same construction)

K = 0.1   # lean: x shifts left as y grows (matches the ~6° lean of the set)
INK, ACC, TINT, GREY = INK0, ACC0, TINT0, GREY0

def sk(x, y, y0=90): return (round(x - K * (y - y0), 2), round(y, 2))
def rr(x, y, w, h, r):
    c = 0.5523 * r
    P = [("M", [(x + r, y)]), ("L", [(x + w - r, y)]), ("C", [(x + w - r + c, y), (x + w, y + r - c), (x + w, y + r)]),
         ("L", [(x + w, y + h - r)]), ("C", [(x + w, y + h - r + c), (x + w - r + c, y + h), (x + w - r, y + h)]),
         ("L", [(x + r, y + h)]), ("C", [(x + r - c, y + h), (x, y + h - r + c), (x, y + h - r)]),
         ("L", [(x, y + r)]), ("C", [(x, y + r - c), (x + r - c, y), (x + r, y)])]
    return " ".join(cmd + " " + " ".join("%s %s" % sk(*p) for p in pts) for cmd, pts in P) + " Z"
def line(x1, y1, x2, y2, col=INK, w=None):
    w = w or _B[0]
    (a, b), (c, d) = sk(x1, y1), sk(x2, y2)
    return f'<path d="M{a} {b}L{c} {d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def spark(cx, cy, r):
    q = r * 0.15
    return (f'<path d="M{cx} {cy-r}C{cx+q} {cy-q} {cx+q} {cy-q} {cx+r} {cy}C{cx+q} {cy+q} {cx+q} {cy+q} {cx} {cy+r}'
            f'C{cx-q} {cy+q} {cx-q} {cy+q} {cx-r} {cy}C{cx-q} {cy-q} {cx-q} {cy-q} {cx} {cy-r}Z" fill="#FFFFFF" {sw()}/>')
def badge(cx, cy, r, glyph):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ACC}" {sw()}/>' + f'<g transform="translate({cx} {cy}) scale({GLYPH_SCALE}) translate({-cx} {-cy})">{glyph}</g>'
def svg(body, w=224, h=180):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
WG = f'stroke="#FFFFFF" stroke-width="{GLYPH_STROKE / GLYPH_SCALE:.2f}" stroke-linecap="round" stroke-linejoin="round" fill="none"'


def spark_opt(cx, cy, r):
    return spark(cx, cy, r) if _SPARK[0] else ""

def _new(name):
    # idea-launch: idea card with a lightbulb + launch badge (arrow up)
    bulb_x, bulb_y = 92, 78
    idea = svg(
        f'<path d="{rr(82, 4, 104, 128, 13)}" fill="{GREY}" {sw()}/>'
        f'<path d="{rr(48, 24, 108, 136, 13)}" fill="#FFFFFF" {sw()}/>'
        # bulb (tint) + base, leaning
        f'<path d="M{sk(bulb_x-20,bulb_y)[0]} {bulb_y}C{sk(bulb_x-20,bulb_y-14)[0]} {bulb_y-14} {sk(bulb_x-10,bulb_y-24)[0]} {bulb_y-24} {sk(bulb_x+2,bulb_y-24)[0]} {bulb_y-24}'
        f'C{sk(bulb_x+14,bulb_y-24)[0]} {bulb_y-24} {sk(bulb_x+24,bulb_y-14)[0]} {bulb_y-14} {sk(bulb_x+24,bulb_y)[0]} {bulb_y}'
        f'C{sk(bulb_x+24,bulb_y+10)[0]} {bulb_y+10} {sk(bulb_x+15,bulb_y+15)[0]} {bulb_y+15} {sk(bulb_x+12,bulb_y+24)[0]} {bulb_y+24}'
        f'L{sk(bulb_x-8,bulb_y+24)[0]} {bulb_y+24}C{sk(bulb_x-11,bulb_y+15)[0]} {bulb_y+15} {sk(bulb_x-20,bulb_y+10)[0]} {bulb_y+10} {sk(bulb_x-20,bulb_y)[0]} {bulb_y}Z" fill="{TINT}" {sw()}/>'
        + line(bulb_x - 6, bulb_y + 32, bulb_x + 10, bulb_y + 32)
        + line(66, 128, 128, 128) + line(64, 142, 104, 142)
        + badge(160, 138, 32, f'<path d="M160 154V122M147 135L160 122L173 135" {WG}/>')
        + spark_opt(206, 26, 15) + spark_opt(20, 150, 9))
    
    # ai-assistant: chat bubbles + sparkle badge
    ai = svg(
        f'<path d="{rr(84, 6, 116, 74, 14)}" fill="{GREY}" {sw()}/>'
        + line(102, 32, 172, 32) + line(100, 52, 146, 52)
        + f'<path d="{rr(30, 56, 132, 86, 14)}" fill="#FFFFFF" {sw()}/>'
        + f'<path d="M{sk(58,142)[0]} 142L{sk(52,164)[0]} 164L{sk(82,142)[0]} 142" fill="#FFFFFF" {sw()}/>'
        + f'<path d="M{sk(56,141)[0]+2} 140.5L{sk(84,141)[0]-2} 140.5" stroke="#FFFFFF" stroke-width="4"/>'
        + "".join(f'<circle cx="{sk(x,99)[0]}" cy="99" r="7" fill="{TINT}" {sw()}/>' for x in (66, 94, 122))
        + badge(170, 136, 30, f'<path d="M170 119C171.6 131 175 134.4 187 136C175 137.6 171.6 141 170 153C168.4 141 165 137.6 153 136C165 134.4 168.4 131 170 119Z" fill="#FFFFFF"/>')
        + spark_opt(208, 96, 12) + spark_opt(16, 30, 10))
    return {"idea-launch": idea, "ai-assistant": ai}[name]

NEW = ("idea-launch", "ai-assistant")
NAMES = sorted(list(SRC) + list(NEW))

def outline_svg(name, ink="#4D4893", acc="#6460B5", tint="#D7D7FB", grey="#ECECF3", border=2.0, sparkles=False):
    if name not in NAMES:
        raise ValueError(f"unknown illustration '{name}' — options: {', '.join(NAMES)}")
    _B[0] = border; _SPARK[0] = sparkles
    svg = _new(name) if name in NEW else _from_figma(name, border, sparkles)
    for a, b in ((INK0, ink), (ACC0, acc), (TINT0, tint), (GREY0, grey)):
        svg = svg.replace(a, b)
    return svg
