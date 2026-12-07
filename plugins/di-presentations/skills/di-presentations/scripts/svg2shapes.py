"""SVG → native, editable PowerPoint shapes (DrawingML custGeom).

Lets the deck use D&I icons (assets/di-icons.svg) and illustrations that Claude writes as SVG for the
context of each slide, without any rasterizer. Every SVG element becomes one freeform shape that spans
the whole drawing box, so coordinates stay in viewBox units.

Supported: path (M L H V C S Q T A Z, abs + rel), circle, ellipse, rect (rx), line, polyline, polygon;
fill (#hex | none | currentColor | url(#linearGradient)), fill-opacity, stroke, stroke-width,
stroke-opacity, stroke-linecap/linejoin, opacity. Not supported: filters, masks, text, transforms.
"""
from __future__ import annotations
import math, re, xml.etree.ElementTree as ET
from lxml import etree
from pptx.oxml.ns import qn
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Emu

SVGNS = "{http://www.w3.org/2000/svg}"
K = 1000  # path units per viewBox unit

# ------------------------------------------------------------------ path parsing
_tok = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?")

def _arc_to_beziers(x1, y1, rx, ry, phi, fa, fs, x2, y2):
    if rx == 0 or ry == 0:
        return [("L", (x2, y2))]
    phi = math.radians(phi); c, s = math.cos(phi), math.sin(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    x1p, y1p = c * dx + s * dy, -s * dx + c * dy
    rx, ry = abs(rx), abs(ry)
    lam = x1p ** 2 / rx ** 2 + y1p ** 2 / ry ** 2
    if lam > 1: rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p
    den = rx * rx * y1p * y1p + ry * ry * x1p * x1p
    co = math.sqrt(max(0, num / den)) * (-1 if fa == fs else 1)
    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx
    cx, cy = c * cxp - s * cyp + (x1 + x2) / 2, s * cxp + c * cyp + (y1 + y2) / 2
    ang = lambda ux, uy, vx, vy: math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
    t1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dt = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not fs and dt > 0: dt -= 2 * math.pi
    if fs and dt < 0: dt += 2 * math.pi
    n = max(1, math.ceil(abs(dt) / (math.pi / 2))); d = dt / n
    out = []
    for i in range(n):
        a1, a2 = t1 + i * d, t1 + (i + 1) * d
        k = 4 / 3 * math.tan((a2 - a1) / 4)
        p = lambda a: (cx + rx * math.cos(a) * c - ry * math.sin(a) * s, cy + rx * math.cos(a) * s + ry * math.sin(a) * c)
        dp = lambda a: (-rx * math.sin(a) * c - ry * math.cos(a) * s, -rx * math.sin(a) * s + ry * math.cos(a) * c)
        (px1, py1), (px2, py2) = p(a1), p(a2); (dx1, dy1), (dx2, dy2) = dp(a1), dp(a2)
        out.append(("C", (px1 + k * dx1, py1 + k * dy1), (px2 - k * dx2, py2 - k * dy2), (px2, py2)))
    return out

def parse_path(d):
    """→ list of subpaths; each = list of ('M',p) ('L',p) ('C',p1,p2,p) ('Z',)"""
    toks = _tok.findall(d); i = 0; cmd = None
    cur = (0.0, 0.0); start = cur; last_c = None; last_q = None; segs = []
    def num():
        nonlocal i; v = float(toks[i]); i += 1; return v
    while i < len(toks):
        if re.match(r"[A-Za-z]", toks[i]): cmd = toks[i]; i += 1
        rel = cmd.islower(); C = cmd.upper(); ox, oy = cur if rel else (0, 0)
        if C == "Z":
            segs.append(("Z",)); cur = start; last_c = last_q = None; continue
        if C == "M":
            cur = (ox + num(), oy + num()); start = cur; segs.append(("M", cur)); cmd = "l" if rel else "L"; last_c = last_q = None
        elif C == "L":
            cur = (ox + num(), oy + num()); segs.append(("L", cur)); last_c = last_q = None
        elif C == "H":
            cur = ((cur[0] if rel else 0) + num(), cur[1]); segs.append(("L", cur)); last_c = last_q = None
        elif C == "V":
            cur = (cur[0], (cur[1] if rel else 0) + num()); segs.append(("L", cur)); last_c = last_q = None
        elif C == "C":
            p1 = (ox + num(), oy + num()); p2 = (ox + num(), oy + num()); p = (ox + num(), oy + num())
            segs.append(("C", p1, p2, p)); last_c = p2; cur = p; last_q = None
        elif C == "S":
            p1 = (2 * cur[0] - last_c[0], 2 * cur[1] - last_c[1]) if last_c else cur
            p2 = (ox + num(), oy + num()); p = (ox + num(), oy + num())
            segs.append(("C", p1, p2, p)); last_c = p2; cur = p; last_q = None
        elif C in ("Q", "T"):
            if C == "Q": q = (ox + num(), oy + num())
            else: q = (2 * cur[0] - last_q[0], 2 * cur[1] - last_q[1]) if last_q else cur
            p = (ox + num(), oy + num())
            segs.append(("C", (cur[0] + 2 / 3 * (q[0] - cur[0]), cur[1] + 2 / 3 * (q[1] - cur[1])),
                         (p[0] + 2 / 3 * (q[0] - p[0]), p[1] + 2 / 3 * (q[1] - p[1])), p)); last_q = q; cur = p; last_c = None
        elif C == "A":
            rx, ry, phi, fa, fs = num(), num(), num(), num(), num(); p = (ox + num(), oy + num())
            segs += _arc_to_beziers(cur[0], cur[1], rx, ry, phi, int(fa), int(fs), p[0], p[1]); cur = p; last_c = last_q = None
    return segs

def _ellipse(cx, cy, rx, ry):
    k = 0.5523
    return [("M", (cx + rx, cy)), ("C", (cx + rx, cy + k * ry), (cx + k * rx, cy + ry), (cx, cy + ry)),
            ("C", (cx - k * rx, cy + ry), (cx - rx, cy + k * ry), (cx - rx, cy)),
            ("C", (cx - rx, cy - k * ry), (cx - k * rx, cy - ry), (cx, cy - ry)),
            ("C", (cx + k * rx, cy - ry), (cx + rx, cy - k * ry), (cx + rx, cy)), ("Z",)]

def _rect(x, y, w, h, rx=0.0):
    if not rx: return [("M", (x, y)), ("L", (x + w, y)), ("L", (x + w, y + h)), ("L", (x, y + h)), ("Z",)]
    rx = min(rx, w / 2, h / 2); k = 0.5523 * rx
    return [("M", (x + rx, y)), ("L", (x + w - rx, y)), ("C", (x + w - rx + k, y), (x + w, y + rx - k), (x + w, y + rx)),
            ("L", (x + w, y + h - rx)), ("C", (x + w, y + h - rx + k), (x + w - rx + k, y + h), (x + w - rx, y + h)),
            ("L", (x + rx, y + h)), ("C", (x + rx - k, y + h), (x, y + h - rx + k), (x, y + h - rx)),
            ("L", (x, y + rx)), ("C", (x, y + rx - k), (x + rx - k, y), (x + rx, y)), ("Z",)]

def element_segs(el):
    tag = el.tag.replace(SVGNS, ""); f = lambda k, dflt=0.0: float(el.get(k, dflt))
    if tag == "path": return parse_path(el.get("d", ""))
    if tag == "circle": return _ellipse(f("cx"), f("cy"), f("r"), f("r"))
    if tag == "ellipse": return _ellipse(f("cx"), f("cy"), f("rx"), f("ry"))
    if tag == "rect": return _rect(f("x"), f("y"), f("width"), f("height"), f("rx", el.get("ry", 0)))
    if tag == "line": return [("M", (f("x1"), f("y1"))), ("L", (f("x2"), f("y2")))]
    if tag in ("polyline", "polygon"):
        nums = [float(v) for v in re.findall(r"[-+]?(?:\d*\.\d+|\d+)", el.get("points", ""))]
        pts = list(zip(nums[::2], nums[1::2]))
        segs = [("M", pts[0])] + [("L", p) for p in pts[1:]]
        return segs + ([("Z",)] if tag == "polygon" else [])
    return None

# ------------------------------------------------------------------ DrawingML
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
def _a(tag, **attrs):
    el = etree.Element(qn("a:" + tag))
    for k, v in attrs.items(): el.set(k, str(v))
    return el

NAMED = {"white": "FFFFFF", "black": "000000"}

def _color(hexv, alpha=None):
    v = NAMED.get(hexv.strip().lower(), hexv.strip().lstrip("#"))
    if len(v) == 3: v = "".join(ch * 2 for ch in v)
    c = _a("srgbClr", val=v.upper())
    if alpha is not None and alpha < 1: c.append(_a("alpha", val=int(alpha * 100000)))
    return c

def _custgeom(segs, vbw, vbh, filled, stroked):
    g = _a("custGeom")
    for t in ("avLst", "gdLst", "ahLst", "cxnLst"): g.append(_a(t))
    g.append(_a("rect", l="0", t="0", r="r", b="b"))
    pl = _a("pathLst"); g.append(pl)
    p = _a("path", w=int(vbw * K), h=int(vbh * K))
    if not filled: p.set("fill", "none")
    if not stroked: p.set("stroke", "0")
    pl.append(p)
    P = lambda pt: _a("pt", x=int(round(pt[0] * K)), y=int(round(pt[1] * K)))
    for s in segs:
        if s[0] == "M": e = _a("moveTo"); e.append(P(s[1])); p.append(e)
        elif s[0] == "L": e = _a("lnTo"); e.append(P(s[1])); p.append(e)
        elif s[0] == "C": e = _a("cubicBezTo"); [e.append(P(q)) for q in s[1:]]; p.append(e)
        elif s[0] == "Z": p.append(_a("close"))
    return g

def _style(el, inherited):
    st = dict(inherited)
    for k in ("fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin", "fill-opacity", "stroke-opacity", "opacity"):
        if el.get(k) is not None: st[k] = el.get(k)
    for kv in (el.get("style") or "").split(";"):
        if ":" in kv: k, v = kv.split(":", 1); st[k.strip()] = v.strip()
    return st

def _gradients(root):
    out = {}
    for g in root.iter(SVGNS + "linearGradient"):
        stops = []
        for s in g.iter(SVGNS + "stop"):
            stops.append((float(s.get("offset", 0)), s.get("stop-color", "#000"), float(s.get("stop-opacity", 1))))
        x1, y1, x2, y2 = (float(g.get(k, d)) for k, d in (("x1", 0), ("y1", 0), ("x2", 1), ("y2", 0)))
        out[g.get("id")] = (stops, math.degrees(math.atan2(y2 - y1, x2 - x1)) % 360)
    return out

def add_svg(slide, svg, x, y, w=None, h=None, color="#000000", stroke_width=None, mirror=False):
    """Insert an SVG string as native shapes. Size: give w or h (other keeps aspect). currentColor → color.
    stroke_width overrides strokes in viewBox units (e.g. 1.5 for D&I icons at 24). Returns the group shape."""
    root = ET.fromstring(svg)
    vb = [float(v) for v in (root.get("viewBox") or f"0 0 {root.get('width')} {root.get('height')}").split()]
    vbw, vbh = vb[2], vb[3]
    if w is None: w = int(h * vbw / vbh)
    if h is None: h = int(w * vbh / vbw)
    scale = w / vbw  # EMU per viewBox unit
    grads = _gradients(root)
    grp = slide.shapes.add_group_shape()
    base = {"fill": root.get("fill", "#000000"), "stroke": root.get("stroke", "none"), "stroke-width": root.get("stroke-width", "1"),
            "stroke-linecap": root.get("stroke-linecap", "butt"), "stroke-linejoin": root.get("stroke-linejoin", "miter")}
    def walk(node, inh):
        for el in node:
            tag = el.tag.replace(SVGNS, "")
            if tag in ("defs", "title", "desc", "linearGradient"): continue
            st = _style(el, inh)
            if tag == "g": walk(el, st); continue
            segs = element_segs(el)
            if not segs: continue
            if mirror: segs = [(s[0],) + tuple((vbw - p[0], p[1]) for p in s[1:]) for s in segs]
            fill, stroke = st.get("fill", "none"), st.get("stroke", "none")
            filled, stroked = fill not in ("none", "transparent"), stroke not in ("none", "transparent")
            sp = grp.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
            spPr = sp._element.spPr
            spPr.remove(spPr.find(qn("a:prstGeom")))
            xfrm = spPr.find(qn("a:xfrm"))
            xfrm.addnext(_custgeom(segs, vbw, vbh, filled, stroked))
            stl = sp._element.find(qn("p:style"))
            if stl is not None: sp._element.remove(stl)
            op = float(st.get("opacity", 1))
            geom = spPr.find(qn("a:custGeom"))
            if filled:
                fo = float(st.get("fill-opacity", 1)) * op
                m = re.match(r"url\(#(.+)\)", fill)
                if m and m.group(1) in grads:
                    stops, ang = grads[m.group(1)]
                    gf = _a("gradFill", rotWithShape="1"); gl = _a("gsLst")
                    for off, col, a in stops:
                        gs = _a("gs", pos=int(off * 100000)); gs.append(_color(col if col != "currentColor" else color, a * fo)); gl.append(gs)
                    gf.append(gl); gf.append(_a("lin", ang=int((180 - ang if mirror else ang) * 60000), scaled="0"))
                    geom.addnext(gf); last = gf
                else:
                    sf = _a("solidFill"); sf.append(_color(color if fill == "currentColor" else fill, fo)); geom.addnext(sf); last = sf
            else:
                nf = _a("noFill"); geom.addnext(nf); last = nf
            ln = _a("ln")
            if stroked:
                sw = float(stroke_width if stroke_width is not None else st.get("stroke-width", 1))
                ln.set("w", str(int(sw * scale)))
                ln.set("cap", {"round": "rnd", "square": "sq"}.get(st.get("stroke-linecap"), "flat"))
                sf = _a("solidFill"); sf.append(_color(color if stroke == "currentColor" else stroke, float(st.get("stroke-opacity", 1)) * op)); ln.append(sf)
                ln.append(_a("round") if st.get("stroke-linejoin") == "round" else _a("miter", lim="800000"))
            else:
                ln.append(_a("noFill"))
            last.addnext(ln)
            sp.text_frame.text = ""
    walk(root, base)
    return grp

def icon_svg(name, sprite_path):
    """Return a standalone <svg> for a D&I icon from the sprite."""
    txt = open(sprite_path, encoding="utf-8").read()
    m = re.search(r'<symbol id="%s"([^>]*)>(.*?)</symbol>' % re.escape(name), txt, re.S)
    if not m: raise ValueError(f"icon '{name}' not in D&I set")
    return f'<svg xmlns="http://www.w3.org/2000/svg"{m.group(1)}>{m.group(2)}</svg>'
