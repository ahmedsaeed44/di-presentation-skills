"""Extra infographic layouts (native shapes, D&I colours). LTR pilot; RTL mirroring not verified yet.
arrow_steps · funnel_bars · layer_stack · hub_cards · cycle4. Register: layouts.LAYOUTS.update(layouts_extra.LAYOUTS)."""
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.util import Pt
from pptx.oxml.ns import qn
from lxml import etree
from di_deck import W, H, M, CONTENT_W, Inches, PP_ALIGN, MSO_ANCHOR, rgb
from devices import blend, I_glyph, I_shape, I_RATIO, SL
from devices import title
I = Inches

def _shape(s, kind, x, y, w, h, fill, adj=None, line=None):
    sh = s.shapes.add_shape(kind, int(x), int(y), int(w), int(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(1.25)
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    st = sh._element.find(qn("p:style"))
    if st is not None: sh._element.remove(st)
    if adj is not None:
        for i, a in enumerate(adj): sh.adjustments[i] = a
    return sh

def _line(s, x1, y1, x2, y2, color, arrow=False, w=1.25):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, int(x1), int(y1), int(x2), int(y2))
    ln.line.color.rgb = rgb(color); ln.line.width = Pt(w)
    st = ln._element.find(qn("p:style"))
    if st is not None: ln._element.remove(st)
    if arrow:
        e = etree.SubElement(ln.line._get_or_add_ln(), qn("a:tailEnd")); e.set("type", "triangle")
    return ln

def _ramp(c, n):
    """Light -> strong brand ramp for n steps; returns [(fill, text colour)]."""
    P = c.P; lo = P["g1"] if not c.dk else P["d_line"]; hi = P["ask"] if not c.dk else P["acc"]
    out = []
    for i in range(n):
        f = blend(lo, hi, i / max(n - 1, 1)); out.append((f, "#FFFFFF" if i >= n / 2 - 0.5 else (c.C["text"] if not c.dk else "#FFFFFF")))
    return out

def _cb(c, s, T, bot):
    """Optional bottom callout (T["callout"] = (label, text)): solid brand/600 strip; returns the new content bottom."""
    if not T.get("callout"): return bot
    d, P, dk = c.d, c.P, c.dk; lab, txt = T["callout"]; h = I(0.8)
    y = bot - h + I(0.1)
    c.card(s, M, y, CONTENT_W, h, fill=P["ask"] if not dk else P["acc"], radius=I(0.15))
    d._text(s, M + I(0.35), y, I(1.5), h, lab.upper(), 11, "#FFFFFF", bold=True, anchor=MSO_ANCHOR.MIDDLE)
    d._text(s, M + I(1.9), y, CONTENT_W - I(2.3), h, txt, 15, "#FFFFFF", anchor=MSO_ANCHOR.MIDDLE)
    return bot - h - I(0.1)

def arrow_steps(c, s):
    """steps: [(name, body)] x3-5 as a descending staircase of arrows."""
    d, P, C, T = c.d, c.P, c.C, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    n = len(T["steps"]); top = I(2.15); step = I(0.7); aw = CONTENT_W / n; ah = I(1.1)
    ramp = _ramp(c, n)
    for i, (name, body) in enumerate(T["steps"]):
        x = M + i * aw; y = top + i * step
        fill, tc = ramp[i]
        _shape(s, MSO_SHAPE.PENTAGON, x, y, aw - I(0.08), ah, fill, adj=[0.35])
        d._text(s, x + I(0.3), y, I(0.8), ah, f"{i+1:02d}", 26, tc, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, x + I(0.1), y + ah + I(0.12), aw - I(0.3), I(0.4), name, 17, C["text"], bold=True)
        d._text(s, x + I(0.1), y + ah + I(0.58), aw - I(0.3), I(1.2), body, 14, C["text2"], line_spacing=1.2)

def funnel_bars(c, s):
    """stages: [(label, value, note)] x3-5, widest first; centered stepped bars with a key on the end side."""
    d, P, C, T = c.d, c.P, c.C, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    n = len(T["stages"]); top = I(2.1); bh = I(0.85); gap = I(0.12); fw = I(6.6); ramp = _ramp(c, n)[::-1]
    cx = M + fw / 2
    for i, (label, value, note) in enumerate(T["stages"]):
        w = fw * (1 - i * 0.62 / max(n - 1, 1)); y = top + i * (bh + gap)
        fill, tc = ramp[i]
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, cx - w / 2, y, w, bh, fill, adj=[0.25])
        d._text(s, cx - w / 2, y, w, bh, value, 22, tc, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        lx = M + fw + I(0.5)
        _line(s, cx + w / 2 + I(0.1), y + bh / 2, lx - I(0.1), y + bh / 2, C["line"])
        d._text(s, lx, y + I(0.02), CONTENT_W - fw - I(0.5), I(0.4), label, 16, C["text"], bold=True)
        d._text(s, lx, y + I(0.4), CONTENT_W - fw - I(0.5), I(0.4), note, 12.5, C["text2"])

def layer_stack(c, s):
    """layers: [(name, body)] x3, top layer first, drawn as stacked parallelograms with notes on the end side."""
    d, P, C, T = c.d, c.P, c.C, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    n = len(T["layers"]); top = I(2.2); lh = I(1.15); pitch = I(1.55); lw = I(5.6); ramp = _ramp(c, n)[::-1]
    for i, (name, body) in enumerate(T["layers"]):
        y = top + i * pitch; x = M + I(0.4)
        fill, tc = ramp[i]
        _shape(s, MSO_SHAPE.PARALLELOGRAM, x, y, lw, lh, fill, adj=[0.45])
        d._text(s, x + I(0.5), y, lw - I(1.0), lh, name, 17, tc, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        nx = M + lw + I(1.2)
        _line(s, x + lw - I(0.3), y + lh / 2, nx - I(0.15), y + lh / 2, C["line"])
        c.dot(s, nx - I(0.15), y + lh / 2 - I(0.06), I(0.12), P["ask"] if not c.dk else P["acc"])
        d._text(s, nx + I(0.15), y, CONTENT_W - lw - I(1.5), lh, body, 16, C["text2"], anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.2)

def hub_cards(c, s):
    """hub: centre label; spokes: [(name, body)] x4 as cards around a solid hub, joined by lines."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    top = I(2.1); bot = _cb(c, s, T, H - I(1.3)); mid_y = (top + bot) / 2; cx = M + CONTENT_W / 2
    hd = I(2.0); cw = I(3.9); chh = I(1.3)
    spots = [(M, top + I(0.1)), (M, bot - chh - I(0.1)), (M + CONTENT_W - cw, top + I(0.1)), (M + CONTENT_W - cw, bot - chh - I(0.1))]
    for (x, y), (name, body) in zip(spots, T["spokes"]):
        hx = cx - hd / 2 if x < cx else cx + hd / 2
        ex = x + cw if x < cx else x
        _line(s, ex, y + chh / 2, hx, mid_y, C["line"] if not dk else P["d_line"], w=1.5)
    _shape(s, MSO_SHAPE.OVAL, cx - hd / 2, mid_y - hd / 2, hd, hd, P["ask"] if not dk else P["acc"])
    d._text(s, cx - hd / 2 + I(0.2), mid_y - hd / 2, hd - I(0.4), hd, T["hub"], 18, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1)
    for (x, y), (name, body) in zip(spots, T["spokes"]):
        c.gcard(s, x, y, cw, chh, line=C["line"] if not dk else None, radius=I(0.15))
        two = len(name) > 24
        d._text(s, x + I(0.3), y + I(0.12), cw - I(0.6), I(0.6 if two else 0.4), name, 15, C["text"], bold=True, line_spacing=1.0)
        d._text(s, x + I(0.3), y + I(0.78 if two else 0.52), cw - I(0.6), chh - I(0.85), body, 12.5, C["text2"], line_spacing=1.1)

def cycle4(c, s):
    """nodes: [(name, body)] x4 around a loop with arrows; centre = loop name."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    top = I(2.1); bot = _cb(c, s, T, H - I(1.3)); cx = M + CONTENT_W / 2; cy = (top + bot) / 2
    nw = I(3.3); nh = I(1.2); dx = I(4.3); dy = min(I(1.7), (bot - top - nh) / 2)
    pos = [(cx - nw / 2, cy - dy - nh / 2 + I(0.1)), (cx + dx - nw / 2, cy - nh / 2), (cx - nw / 2, cy + dy - nh / 2 - I(0.1)), (cx - dx - nw / 2, cy - nh / 2)]
    col = P["ask"] if not dk else P["acc"]
    # arrows between nodes (clockwise)
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
        (ax, ay), (bx, by) = pos[a], pos[b]
        ax_, ay_ = ax + nw / 2, ay + nh / 2; bx_, by_ = bx + nw / 2, by + nh / 2
        sx = ax_ + (nw / 2 if bx_ > ax_ + 1 else (-nw / 2 if bx_ < ax_ - 1 else 0)); sy = ay_ + (nh / 2 if by_ > ay_ + 1 else (-nh / 2 if by_ < ay_ - 1 else 0))
        ex = bx_ - (nw / 2 if bx_ > ax_ + 1 else (-nw / 2 if bx_ < ax_ - 1 else 0)); ey = by_ - (nh / 2 if by_ > ay_ + 1 else (-nh / 2 if by_ < ay_ - 1 else 0))
        _line(s, sx, sy, ex, ey, C["acc"], arrow=True, w=2)
    for i, ((x, y), (name, body)) in enumerate(zip(pos, T["nodes"])):
        if i == 0: c.card(s, x, y, nw, nh, fill=col, radius=I(0.15)); tc, bc = "#FFFFFF", "#FFFFFF"
        else: c.gcard(s, x, y, nw, nh, line=C["line"] if not dk else None, radius=I(0.15)); tc, bc = C["text"], C["text2"]
        d._text(s, x + I(0.3), y + I(0.12), nw - I(0.6), I(0.4), f"{i+1}  {name}", 16, tc, bold=True)
        d._text(s, x + I(0.3), y + I(0.55), nw - I(0.6), nh - I(0.6), body, 13, bc, line_spacing=1.15)
    d._text(s, cx - I(1.2), cy - I(0.4), I(2.4), I(0.8), T["centre"], 16, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

def nested_circles(c, s):
    """rings: [(value, caption)] x3 largest first, nested at the bottom of a half-visible circle; notes: [(title, body)] x3 on the start side with leader lines."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    top = I(2.0); bot = H - I(1.3); R = (bot - top) * 0.98; cxr = M + CONTENT_W - R / 2 - I(0.3); base = bot
    ramp = _ramp(c, 3)
    sizes = [R, R * 0.66, R * 0.36]; lys = []
    for i, (val, cap) in enumerate(T["rings"]):
        dia = sizes[i]; x = cxr - dia / 2; y = base - dia
        fill, tc = ramp[i]
        _shape(s, MSO_SHAPE.OVAL, x, y, dia, dia, fill)
        ty = y + dia * (0.12 if i < 2 else 0.3)
        d._text(s, x, ty, dia, I(0.5), val, 26 if i < 2 else 24, tc, bold=True, align=PP_ALIGN.CENTER)
        d._text(s, x, ty + I(0.45), dia, I(0.3), cap, 12.5, tc, align=PP_ALIGN.CENTER)
        ly = ty + I(0.25); lys.append(ly)
        _line(s, M + I(4.4), ly, x + dia / 2 - I(0.9), ly, P["ask"] if not dk else P["acc"], w=1)
    nh = (bot - top) / 3
    for i, (name, body) in enumerate(T["notes"]):
        y = lys[i] - I(0.25) - I(0.05)
        c.dot(s, M + I(4.3), lys[i] - I(0.06), I(0.12), P["ask"] if not dk else P["acc"])
        d._text(s, M, y + I(0.05), I(4.1), I(0.4), name, 16, C["eb"], bold=True)
        d._text(s, M, y + I(0.45), I(4.1), nh - I(0.5), body, 13.5, C["text2"], line_spacing=1.2)

def timeline_pills(c, s):
    """steps: [(name, body, duration)] x3-5 along a horizontal line, cards alternate above/below, duration pill on each."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    n = len(T["steps"]); ly = I(3.4) if T.get("below") else I(4.2); cw = CONTENT_W / n; col = P["ask"] if not dk else P["acc"]
    d._rect(s, M, ly - I(0.015), CONTENT_W, I(0.03), fill=col)
    for i, (name, body, dur) in enumerate(T["steps"]):
        cx = M + i * cw + cw / 2; up = (i % 2 == 0) and not T.get("below")
        ex = I(0.28) * ((len(name) - 1) // 20)   # extra height when the name wraps
        c.dot(s, cx - I(0.11), ly - I(0.11), I(0.22), col)
        if up:
            d._rect(s, cx - I(0.01), I(3.3), I(0.02), ly - I(3.3), fill=C["line"])
            d._rect(s, cx - I(0.01), ly, I(0.02), I(0.55), fill=C["line"])   # grey line below the dot on every marker
            d._text(s, cx - cw / 2 + I(0.1), I(2.05) - ex, cw - I(0.2), I(0.4) + ex, name, 16, C["text"], bold=True)
            d._text(s, cx - cw / 2 + I(0.1), I(2.45), cw - I(0.2), I(0.8), body, 12.5, C["text2"], line_spacing=1.15)
        else:
            d._rect(s, cx - I(0.01), ly, I(0.02), I(0.55), fill=C["line"])
            d._text(s, cx - cw / 2 + I(0.1), ly + I(0.65), cw - I(0.2), I(0.4) + ex, name, 16, C["text"], bold=True)
            d._text(s, cx - cw / 2 + I(0.1), ly + I(1.05) + ex, cw - I(0.2), I(0.8), body, 12.5, C["text2"], line_spacing=1.15)
        pw = I(1.5); py = (ly - I(0.62)) if up else (ly + I(0.25) - I(0.0))
        if up: py = I(3.3) - I(0.45)
        else: py = ly + I(0.0) - I(0.0)
        px = cx - pw / 2
        pyy = (I(3.3) - I(0.12)) if up else (ly - I(0.62))
        d._rect(s, px, pyy if not up else pyy, pw, I(0.34), fill=P["tint"] if not dk else P["d_card"], radius=I(0.17))
        d._text(s, px, pyy if not up else pyy, pw, I(0.34), dur, 11.5, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

def stat_stack(c, s):
    """lead: (headline, body); stats: [(value, caption)] x3 as stacked cards on the end side, growing in width."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    top = I(2.1); bot = H - I(1.3); lw = I(4.8); rx = M + lw + I(0.6); rw = CONTENT_W - lw - I(0.6); n = len(T["stats"]); gap = I(0.2); sh = (bot - top - gap * (n - 1)) / n
    head, body = T["lead"]
    d._text(s, M, top + I(0.1), lw, I(1.4), head, 24, C["eb"], bold=True, line_spacing=1.1)
    d._text(s, M, top + I(1.6), lw, I(2.4), body, 15, C["text2"], line_spacing=1.25)
    for i, (val, cap) in enumerate(T["stats"]):
        w = rw * (0.62 + 0.19 * i); y = top + i * (sh + gap); x = rx + rw - w
        if i == n - 1: c.card(s, x, y, w, sh, fill=P["ask"] if not dk else P["acc"], radius=I(0.15)); tc = "#FFFFFF"
        else: c.gcard(s, x, y, w, sh, line=C["line"] if not dk else None, radius=I(0.15)); tc = C["eb"]
        d._text(s, x + I(0.4), y + sh * 0.12, w - I(0.8), sh * 0.55, val, 32, tc, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, x + I(0.4), y + sh * 0.62, w - I(0.8), sh * 0.3, cap, 12, "#FFFFFF" if i == n - 1 else C["text2"])

def venn2(c, s):
    """left / right: (name, [points]); overlap: (name, [points]) two overlapping circles with the shared area named."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    top = I(2.0); bot = H - I(1.3); dia = (bot - top) * 0.98; cy = (top + bot) / 2; cx = M + CONTENT_W / 2
    lo, hi = P["g1"] if not dk else P["d_line"], P["ask"] if not dk else P["acc"]
    ov = dia * 0.35
    _shape(s, MSO_SHAPE.OVAL, cx - dia + ov / 2, cy - dia / 2, dia, dia, lo)
    r = _shape(s, MSO_SHAPE.OVAL, cx - ov / 2, cy - dia / 2, dia, dia, hi)
    from pptx.oxml.ns import qn as _qn
    sf = r.fill._xPr.find(_qn("a:solidFill")); clr = sf[0]; a = etree.SubElement(clr, _qn("a:alpha")); a.set("val", "90000")
    lx = cx - dia + ov / 2; rxx = cx - ov / 2
    for (name, pts), x, w, tc in ((T["left"], lx + I(0.3), dia - ov - I(0.3), C["text"] if not dk else "#FFFFFF"), (T["right"], rxx + ov + I(0.1), dia - ov - I(0.3), "#FFFFFF")):
        d._text(s, x, cy - I(1.0), w, I(0.4), name, 18, tc, bold=True, align=PP_ALIGN.CENTER)
        d._text(s, x, cy - I(0.45), w, I(1.6), pts, 14, tc, line_spacing=1.2, space_after=6, align=PP_ALIGN.CENTER)
    name, pts = T["overlap"]
    d._text(s, rxx, cy - I(1.1), ov, I(0.6), name, 16, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, line_spacing=1.05)
    d._text(s, rxx + I(0.1), cy - I(0.45), ov - I(0.2), I(1.3), pts, 13, "#FFFFFF", align=PP_ALIGN.CENTER, line_spacing=1.1)

def _islice(s, x, y, w, h, y1, y2, fill, first, last, alpha=1.0):
    """Horizontal slice [y1, y2] of an I of box (x, y, w, h) as a native freeform (slanted top on the first slice, slanted bottom on the last)."""
    o = w * SL
    def left_top(): return y + o
    top_l = (x, (y + o) if first else y1); top_r = (x + w, y if first else y1)
    bot_r = (x + w, (y + h - o) if last else y2); bot_l = (x, y + h if last else y2)
    ff = s.shapes.build_freeform(int(top_l[0]), int(top_l[1]), scale=1.0)
    ff.add_line_segments([(int(top_r[0]), int(top_r[1])), (int(bot_r[0]), int(bot_r[1])), (int(bot_l[0]), int(bot_l[1]))], close=True)
    sh = ff.convert_to_shape()
    st = sh._element.find(qn("p:style"))
    if st is not None: sh._element.remove(st)
    sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill); sh.line.fill.background(); sh.shadow.inherit = False
    return sh

def i_layers(c, s):
    """One big Alinma I (logo proportions) cut into 3 slices; values inside, titles + notes on both sides with leader lines.
    slices: [(value, caption, title, body)] top to bottom; sides alternate start/end."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    top = I(1.95); bot = H - I(1.25); h = bot - top; w = h * I_RATIO; x = M + CONTENT_W / 2 - w / 2
    n = len(T["slices"]); ramp = _ramp(c, n); sh_ = h / n; col = P["ask"] if not dk else P["acc"]
    for i, (val, cap, title, body) in enumerate(T["slices"]):
        y1 = top + i * sh_; y2 = y1 + sh_
        _islice(s, x, top, w, h, y1, y2 - (I(0.04) if i < n - 1 else 0), ramp[i][0], i == 0, i == n - 1)
        cy = (y1 + y2) / 2 + (I(0.12) if i == 0 else (-I(0.12) if i == n - 1 else 0))
        tc = ramp[i][1]
        d._text(s, x, cy - I(0.4), w, I(0.5), val, 22, tc, bold=True, align=PP_ALIGN.CENTER)
        d._text(s, x, cy + I(0.05), w, I(0.3), cap, 11, tc, align=PP_ALIGN.CENTER)
        left = i % 2 == 0; bw = (CONTENT_W - w) / 2 - I(0.5)
        if left:
            _line(s, M + bw + I(0.2), cy, x - I(0.05), cy, col, w=1); c.dot(s, M + bw + I(0.1), cy - I(0.06), I(0.12), col)
            tx = M; al = PP_ALIGN.RIGHT
        else:
            _line(s, x + w + I(0.05), cy, x + w + (CONTENT_W - w) / 2 - bw - I(0.1), cy, col, w=1); c.dot(s, x + w + (CONTENT_W - w) / 2 - bw - I(0.14), cy - I(0.06), I(0.12), col)
            tx = x + w + (CONTENT_W - w) / 2 + I(0.0) - I(0.0) + I(0.0); tx = M + CONTENT_W - bw; al = PP_ALIGN.LEFT
        d._text(s, tx, cy - I(0.65), bw, I(0.4), title, 16, C["eb"], bold=True, align=al)
        d._text(s, tx, cy - I(0.25), bw, I(0.9), body, 13, C["text2"], line_spacing=1.2, align=al)

def i_stairs(c, s):
    """steps: [(name, body)] x3-5 as I glyphs rising in height (logo proportions), number inside, text beside each."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    n = len(T["steps"]); base = H - I(1.35); colw = CONTENT_W / n; ramp = _ramp(c, n); hmin = I(1.5); hmax = I(3.5)
    for i, (name, body) in enumerate(T["steps"]):
        h = hmin + (hmax - hmin) * i / max(n - 1, 1); w = h * I_RATIO; x = M + i * colw; y = base - h
        I_glyph(s, x, y, h, fill=ramp[i][0])
        d._text(s, x, y + h * 0.45, w, I(0.5), f"{i+1:02d}", 22, ramp[i][1], bold=True, align=PP_ALIGN.CENTER)
        tx = x + w + I(0.15); tw = colw - w - I(0.3)
        d._text(s, tx, y, tw, I(0.7), name, 15, C["text"], bold=True, line_spacing=1.05)
        d._text(s, tx, y + I(0.75), tw, I(1.4), body, 12.5, C["text2"], line_spacing=1.15)

def timeline_i(c, s):
    """Same idea as timeline_pills but the markers are Alinma I glyphs (logo proportions) standing on the line."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    n = len(T["steps"]); ly = I(4.35); cw = CONTENT_W / n; col = P["ask"] if not dk else P["acc"]; mh = I(0.95)
    d._rect(s, M, ly - I(0.015), CONTENT_W, I(0.03), fill=col)
    for i, (name, body, dur) in enumerate(T["steps"]):
        cx = M + i * cw + cw / 2; up = i % 2 == 0
        d._rect(s, cx - I(0.01), ly, I(0.02), I(0.35), fill=C["line"])   # grey line below the marker
        I_glyph(s, cx - mh * I_RATIO / 2, ly - mh, mh, fill=col if i == n - 1 else (P["g1"] if not dk else P["d_line"]))
        pw = I(1.3); pill_y = I(1.95) if up else ly + I(1.65)
        d._rect(s, cx - pw / 2, pill_y, pw, I(0.32), fill=P["tint"] if not dk else P["d_card"], radius=I(0.16))
        d._text(s, cx - pw / 2, pill_y, pw, I(0.32), dur, 11.5, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        ny = I(2.4) if up else ly + I(0.45)
        d._text(s, cx - cw / 2 + I(0.1), ny, cw - I(0.2), I(0.4), name, 17, C["text"], bold=True, align=PP_ALIGN.CENTER)
        d._text(s, cx - cw / 2 + I(0.1), ny + I(0.45), cw - I(0.2), I(0.9), body, 13, C["text2"], line_spacing=1.15, align=PP_ALIGN.CENTER)

def i_overlap(c, s):
    """Two Alinma I glyphs overlapping (logo proportions, translucent); left/right: (name, [points]); overlap: (name, text)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    top = I(1.95); bot = H - I(1.85); h = bot - top; w = h * I_RATIO; cx = M + CONTENT_W / 2; off = w * 0.55
    lo, hi = P["g1"] if not dk else P["d_line"], P["ask"] if not dk else P["acc"]
    I_glyph(s, cx - w / 2 - off / 2, top, h, fill=lo)
    I_glyph(s, cx - w / 2 + off / 2, top, h, fill=hi, alpha=0.8)
    sw = (CONTENT_W - w - off) / 2 - I(0.5); lx = cx - w / 2 - off / 2; rx_ = cx + w / 2 + off / 2
    my = top + h / 2 - I(1.1) + I(0.25)
    for (name, pts), x, col, ex in ((T["left"], M, lo, lx + w * 0.1), (T["right"], M + CONTENT_W - sw, hi, rx_ - w * 0.1)):
        d._text(s, x, top + h / 2 - I(1.1), sw, I(0.5), name, 20, C["eb"], bold=True, align=PP_ALIGN.LEFT)
        d._text(s, x, top + h / 2 - I(0.5), sw, I(1.6), pts, 15, C["text2"], bullets=True, line_spacing=1.2, space_after=6, align=PP_ALIGN.LEFT)
    # leader lines: each heading points at its own I
    ac = P["ask"] if not dk else P["acc"]
    _line(s, M + I(2.5), my, lx + w * 0.35, my, ac, w=1); c.dot(s, lx + w * 0.35 - I(0.06), my - I(0.06), I(0.12), ac)
    _line(s, M + CONTENT_W - sw - I(0.1), my, rx_ - w * 0.35, my, ac, w=1); c.dot(s, rx_ - w * 0.35 - I(0.06), my - I(0.06), I(0.12), ac)
    # overlap: dot in the shared area + leader down to its name
    name, txt = T["overlap"]; oy = top + h * 0.72
    c.dot(s, cx - I(0.06), oy - I(0.06), I(0.12), "#FFFFFF")
    _line(s, cx, oy + I(0.06), cx, bot + I(0.2), ac, w=1)
    d._text(s, cx - I(2.2), bot + I(0.22), I(4.4), I(0.4), name, 16, C["eb"], bold=True, align=PP_ALIGN.CENTER)
    d._text(s, cx - I(3.0), bot + I(0.62), I(6.0), I(0.5), txt or "Where customer needs and bank capability overlap", 12, C["text2"], align=PP_ALIGN.CENTER)

def numbered_points(c, s):
    """points: [(title, body)] x4-6, two columns, numbered; vertical ramp bar per column links the cards."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    pts = T["points"]; n = len(pts); per = (n + 1) // 2; ramp = _ramp(c, n)
    top = I(2.1); bot = _cb(c, s, T, H - I(1.3)); gap = I(0.18); ch = (bot - top - gap * (per - 1)) / per
    colw = (CONTENT_W - I(0.5)) / 2; nb = I(0.62)
    for k, (title, body) in enumerate(pts):
        col, row = divmod(k, per); x0 = M + col * (colw + I(0.5)); y = top + row * (ch + gap)
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x0 + I(0.04), y, I(0.05), ch, ramp[k][0], adj=[0.5])
        c.gcard(s, x0 + I(0.35), y, colw - I(0.35), ch, line=C["line"] if not dk else None, radius=I(0.12))
        b = _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x0 + I(0.6), y + (ch - nb) / 2, nb, nb, ramp[k][0], adj=[0.25])
        d._text(s, x0 + I(0.6), y + (ch - nb) / 2, nb, nb, f"{k+1:02d}", 18, ramp[k][1], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        tx = x0 + I(0.6) + nb + I(0.3); tw = colw - I(0.35) - nb - I(0.95)
        d._text(s, tx, y + ch * 0.14, tw, I(0.4), title, 16, C["eb"], bold=True)
        d._text(s, tx, y + ch * 0.14 + I(0.4), tw, ch * 0.55, body, 13, C["text2"], line_spacing=1.15)

def key_numbers(c, s):
    """lead: (headline, highlighted, total, caption): grid of small Alinma I's with `highlighted` of `total` filled; stats: [(value, caption)] x2-3 below the headline."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    head, hl, total, cap = T["lead"]; lo = P["g1"] if not dk else P["d_line"]; hi = P["ask"] if not dk else C["eb"]
    top = I(2.1); bot = H - I(1.3); lw = I(5.6)
    d._text(s, M, top, lw, I(1.6), head, 26, C["eb"], bold=True, line_spacing=1.1)
    d._text(s, M, top + I(1.7), lw, I(0.6), cap, 13, C["text2"])
    stats = T["stats"]; sw = lw / len(stats)
    for i, (val, sc) in enumerate(stats):
        d._text(s, M + i * sw, bot - I(1.3), sw, I(0.7), val, 34, hi, bold=True)
        d._text(s, M + i * sw, bot - I(0.6), sw - I(0.1), I(0.6), sc, 12, C["text2"], line_spacing=1.1)
    cols = min(total, 8); rows = (total + cols - 1) // cols; gx = M + lw + I(0.8); gw = CONTENT_W - lw - I(0.8); gh = (bot - top) - I(0.7)
    sx = gw / cols; sy = gh / rows
    ih = min(sy * 0.8, sx / I_RATIO * 0.6); iw = ih * I_RATIO
    for k in range(total):
        r_, c_ = divmod(k, cols)
        I_glyph(s, gx + c_ * sx + (sx - iw) / 2, top + r_ * sy + (sy - ih) / 2, ih, fill=hi if k < hl else lo, alpha=1 if k < hl else 0.55)
    ly = bot - I(0.35); lh = I(0.3)
    I_glyph(s, gx, ly, lh, fill=hi); d._text(s, gx + I(0.3), ly - I(0.02), I(2.2), I(0.35), T.get("legend", ("Ready", "Not yet"))[0], 12, C["text2"])
    I_glyph(s, gx + I(2.0), ly, lh, fill=lo, alpha=0.55); d._text(s, gx + I(2.3), ly - I(0.02), I(2.2), I(0.35), T.get("legend", ("Ready", "Not yet"))[1], 12, C["text2"])

def list_columns(c, s):
    """cols: [(title, [items], tag)] x2-4: equal columns, tinted by rank (first = strongest); optional note under them."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    cols = T["cols"]; n = len(cols); gap = I(0.3); cw = (CONTENT_W - gap * (n - 1)) / n; top = I(2.1); bot = H - I(1.45) - (I(0.5) if T.get("note") else 0)
    ramp = _ramp(c, n)[::-1]
    for i, (name, items, tag) in enumerate(cols):
        x = M + i * (cw + gap)
        c.gcard(s, x, top, cw, bot - top, line=C["line"] if not dk else None, radius=I(0.15))
        _shape(s, MSO_SHAPE.RECTANGLE, x, top + I(0.3), I(0.08), I(0.5), ramp[i][0])
        d._text(s, x + I(0.3), top + I(0.25), cw - I(0.5), I(0.6), name, 20, C["eb"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        if tag: d._text(s, x + I(0.3), top + I(0.85), cw - I(0.5), I(0.3), tag, 12, C["text2"])
        d._text(s, x + I(0.3), top + I(1.3), cw - I(0.5), bot - top - I(1.4), items, 15, C["text"], bullets=True, line_spacing=1.2, space_after=6)
    if T.get("note"): d._text(s, M, bot + I(0.15), CONTENT_W, I(0.4), T["note"], 12, C["text2"])

def lead_flow(c, s):
    """stages: [(name, [lines], kind)] x4, kind = 'ai' | 'manual' | 'auto'. Cards in a row; dashed arrow into a manual stage, solid into an automated one; '!' marks a gap; legend below."""
    from pptx.enum.dml import MSO_LINE
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    st = T["stages"]; n = len(st); gap = I(0.5); cw = (CONTENT_W - gap * (n - 1)) / n; top = I(2.2); ch = I(3.3); acc = P["ask"] if not dk else P["acc"]
    warn = "#D9A131"
    for i, (name, lines, kind) in enumerate(st):
        x = M + i * (cw + gap)
        if kind == "ai": c.card(s, x, top, cw, ch, fill=acc); tc, bc = "#FFFFFF", "#FFFFFF"
        else: c.gcard(s, x, top, cw, ch, line=C["line"] if not dk else None, radius=I(0.15)); tc, bc = C["eb"], C["text2"]
        d._text(s, x + I(0.25), top + I(0.2), cw - I(0.5), I(0.7), name, 18, tc, bold=True, line_spacing=1.05)
        d._text(s, x + I(0.25), top + I(1.05), cw - I(0.5), ch - I(1.1), lines, 14, bc, bullets=len(lines) > 1 if isinstance(lines, list) else False, line_spacing=1.15, space_after=4)
        if kind == "manual":
            _shape(s, MSO_SHAPE.OVAL, x + cw - I(0.5), top - I(0.2), I(0.4), I(0.4), warn)
            d._text(s, x + cw - I(0.5), top - I(0.2), I(0.4), I(0.4), "!", 14, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            d._text(s, x, top + ch + I(0.1), cw, I(0.3), "Gap · manual process", 11, C["text2"])
        if i > 0:
            ln = _line(s, x - gap + I(0.05), top + ch / 2, x - I(0.05), top + ch / 2, acc, arrow=True, w=2)
            if kind == "manual": ln.line.dash_style = MSO_LINE.DASH
            lbl = (T.get("arrow_labels") or {}).get(i)
            if lbl: d._text(s, x - gap - I(0.2), top + ch / 2 - I(0.4), gap + I(0.4), I(0.3), lbl, 11, C["text2"], bold=True, align=PP_ALIGN.CENTER)
    ly = H - I(1.15)
    _line(s, M, ly + I(0.15), M + I(0.6), ly + I(0.15), acc, arrow=True, w=2); d._text(s, M + I(0.7), ly, I(1.6), I(0.3), "Automated", 11, C["text2"])
    l2 = _line(s, M + I(2.4), ly + I(0.15), M + I(3.0), ly + I(0.15), acc, arrow=True, w=2); l2.line.dash_style = MSO_LINE.DASH; d._text(s, M + I(3.1), ly, I(1.6), I(0.3), "Manual", 11, C["text2"])
    _shape(s, MSO_SHAPE.OVAL, M + I(4.4), ly + I(0.02), I(0.26), I(0.26), warn); d._text(s, M + I(4.4), ly + I(0.02), I(0.26), I(0.26), "!", 10, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    d._text(s, M + I(4.75), ly, I(1.6), I(0.3), "Gap", 11, C["text2"])
    _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, M + I(5.6), ly + I(0.02), I(0.4), I(0.26), acc, adj=[0.3]); d._text(s, M + I(6.1), ly, I(1.6), I(0.3), "AI", 11, C["text2"])

def product_rows(c, s):
    """rows: [(name, source, rule, channels)] x2-4 as full-width cards: name | source pill | rule | channels. cols: header labels (4)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    rows = T["rows"]; n = len(rows); top = I(2.5); bot = H - I(1.3); gap = I(0.2); rh = (bot - top - gap * (n - 1)) / n
    xs = [M + I(0.3), M + I(2.9), M + I(4.5), M + I(9.6)]; ws = [I(2.4), I(1.4), I(4.9), I(2.2)]
    for x, w, lab in zip(xs, ws, T["cols"]): d._text(s, x, I(2.1), w, I(0.3), lab.upper(), 11, C["text2"], bold=True)
    acc = P["ask"] if not dk else P["acc"]
    for i, (name, src, rule, ch) in enumerate(rows):
        y = top + i * (rh + gap)
        c.gcard(s, M, y, CONTENT_W, rh, line=C["line"] if not dk else None, radius=I(0.15))
        _shape(s, MSO_SHAPE.RECTANGLE, M, y + I(0.25), I(0.08), rh - I(0.5), acc)
        d._text(s, xs[0], y, ws[0], rh, name, 17, C["eb"], bold=True, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, xs[1], y + rh / 2 - I(0.18), I(1.1), I(0.36), P["tint"] if not dk else P["d_card"], adj=[0.5])
        d._text(s, xs[1], y + rh / 2 - I(0.18), I(1.1), I(0.36), src, 12, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, xs[2], y, ws[2], rh, rule, 14, C["text"], anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.15)
        d._text(s, xs[3], y, ws[3], rh, ch, 14, C["text"], anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.2)

def risk_spectrum(c, s):
    """low / high: (heading, [items]); axis=(low_label, high_label). A gradient bar from low to high with each side's drivers under its end; no background cards."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"])
    lo = P["g1"] if not dk else P["d_line"]; hi = P["ask"] if not dk else P["acc"]
    half = CONTENT_W / 2; by = I(2.5); bh = I(0.5)
    bar = _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, M, by, CONTENT_W, bh, lo, adj=[0.5])
    bar.fill.gradient(); bar.fill.gradient_angle = 0
    st = bar.fill.gradient_stops; st[0].color.rgb = rgb(lo); st[0].position = 0; st[1].color.rgb = rgb(hi); st[1].position = 1
    lab_lo, lab_hi = T["axis"]
    d._text(s, M + I(0.25), by, I(3), bh, lab_lo, 13, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
    d._text(s, M + CONTENT_W - I(3.25), by, I(3), bh, lab_hi, 13, "#FFFFFF", bold=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    for (head, items), x, col in ((T["low"], M, lo), (T["high"], M + half + I(0.3), hi)):
        _shape(s, MSO_SHAPE.RECTANGLE, x, by + bh + I(0.35), I(0.6), I(0.05), col)
        d._text(s, x, by + bh + I(0.5), half - I(0.5), I(0.5), head, 22, C["eb"], bold=True)
        d._text(s, x, by + bh + I(1.2), half - I(0.5), I(2.2), items, 17, C["text"], bullets=True, line_spacing=1.2, space_after=10)


def dashboard(c, s):
    """One-slide use-case dashboard (LTR). T: title, meta=[(hdr,val)]x5, area, side, desc, kpis=[(label,value)] (first = total),
    bars=(heading, cats, {series: vals}), donut=(heading, [(label, pct)]), drivers=(heading, [(title, kind red|green, [items])]),
    milestones=[(name, date, status)], comments=[...], progress, nxt."""
    from pptx.chart.data import CategoryChartData
    from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
    d, P, C, dk, T, ST = c.d, c.P, c.C, c.dk, c.T, c.ST
    c.pattern(s)
    solid = P["ask"] if not dk else P["acc"]; tint = P["tint"] if not dk else P["d_card"]; white = "#FFFFFF"
    zone = blend(P["g1"], "#FFFFFF", 0.55) if not dk else P["d_line"]
    pn = C["text"] if not dk else white
    d._text(s, M, I(0.38), I(5.3), I(0.8), T["title"], 24, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # meta table
    mx = M + I(4.9); mw = CONTENT_W - I(4.9); n = len(T["meta"]); cw = mw / n
    for i, (h, v) in enumerate(T["meta"]):
        x = mx + i * cw
        d._rect(s, x + I(0.01), I(0.3), cw - I(0.02), I(0.34), fill=solid)
        d._text(s, x, I(0.3), cw, I(0.34), h, 10, white, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        d._rect(s, x + I(0.01), I(0.65), cw - I(0.02), I(0.62), fill=tint)
        d._text(s, x + I(0.06), I(0.65), cw - I(0.12), I(0.62), v, 10.5, C["text"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0, space_after=0)
    # main panel
    py, ph = I(1.55), I(2.95)
    d._rect(s, M + I(1.0), I(1.3), I(1.8), I(0.45), fill=tint, radius=I(0.15))
    d._rect(s, M, py, I(0.7), ph, fill=P["hero"] if not dk else P["acc"], radius=I(0.22))
    tb = d._text(s, M - I(1.12), py + ph / 2 - I(0.2), ph, I(0.4), T["side"], 13, white, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, mirror=False)
    tb.rotation = 270; tb.left = int(M + I(0.35) - ph / 2); 
    bx = M + I(0.5); bw = CONTENT_W - I(0.5)
    d._rect(s, bx, py, bw, ph, fill=tint, radius=I(0.22))
    d._text(s, M + I(1.0), I(1.33), I(1.8), I(0.22), T["area"], 12, C["text"], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, space_after=0)
    d._text(s, bx + I(0.3), py + I(0.17), bw - I(0.6), I(0.5), T["desc"], 12, C["text"], line_spacing=1.05, space_after=0)
    zy = py + I(0.75); zh = ph - I(0.85); x = bx + I(0.3)
    # KPI stack
    kw = I(1.6); n = len(T["kpis"]); kh = (zh - I(0.06) * (n - 1)) / n
    ramp = [(white, C["text"] if not dk else P["d_card"])] + [(blend(P["hero"], P["ask"], i / max(n - 2, 1)), white) for i in range(n - 1)]
    ramp = [(white, "#1B1B22")] + [(P["hero"], white), (blend(P["hero"], P["g1"], 0.35), white), (blend(P["hero"], P["g1"], 0.65), white)][:n - 1]
    for i, (lab, val) in enumerate(T["kpis"]):
        f, tc = ramp[i]; y = zy + i * (kh + I(0.06))
        d._rect(s, x, y, kw, kh, fill=f, radius=I(0.1))
        d._text(s, x + I(0.05), y + I(0.05), kw - I(0.1), I(0.2), lab, 9.5, tc, align=PP_ALIGN.CENTER, line_spacing=0.95, space_after=0)
        d._text(s, x + I(0.05), y + I(0.23), kw - I(0.1), I(0.25), val, 14, tc, bold=True, align=PP_ALIGN.CENTER, space_after=0)
    # zones: bars | donut | drivers
    zx = x + kw + I(0.25); zw_all = bx + bw - I(0.3) - zx; gap = I(0.2)
    w1, w2 = zw_all * 0.35, zw_all * 0.23; w3 = zw_all - w1 - w2 - 2 * gap
    def head(xx, ww, txt):
        d._rect(s, xx + I(0.15), zy - I(0.02), ww - I(0.3), I(0.3), fill=white if not dk else P["d_card"], radius=I(0.1))
        d._text(s, xx, zy - I(0.02), ww, I(0.3), txt, 11, C["text"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    for xx in (zx + w1 + gap / 2, zx + w1 + w2 + gap * 1.5):
        d._rect(s, xx, zy + I(0.02), I(0.015), zh - I(0.05), fill=C["line"] if not dk else P["d_line"])
    # bars
    hd, cats, ser = T["bars"]; head(zx, w1, hd)
    cd = CategoryChartData(); cd.categories = cats
    for k, v in ser.items(): cd.add_series(k, v)
    gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, int(zx), int(zy + I(0.3)), int(w1), int(zh - I(0.3)), cd); ch = gf.chart
    ch.font.size = Pt(9); ch.font.name = d.font; ch.font.color.rgb = rgb(C["text2"])
    ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(9)
    va = ch.value_axis; va.visible = False; va.has_major_gridlines = False
    ch.category_axis.format.line.color.rgb = rgb(C["line"]); ch.category_axis.tick_labels.font.size = Pt(9)
    pl = ch.plots[0]; pl.gap_width = 60; pl.overlap = -5
    sc = [P["hero"] if not dk else white, P["ask"] if not dk else P["acc"], P["g1"] if not dk else P["d_line"]]
    for i, sr in enumerate(pl.series):
        sr.format.fill.solid(); sr.format.fill.fore_color.rgb = rgb(sc[i]); sr.invert_if_negative = False
        sr.data_labels.show_value = True; sr.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
        sr.data_labels.font.size = Pt(9); sr.data_labels.font.bold = (i == 0); sr.data_labels.font.color.rgb = rgb(C["text"])
    # donut
    hd, parts = T["donut"]; x2 = zx + w1 + gap; head(x2, w2, hd)
    cd = CategoryChartData(); cd.categories = [f"{a} {b}%" for a, b in parts]; cd.add_series("Share", [b for _, b in parts])
    gf = s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT, int(x2), int(zy + I(0.3)), int(w2), int(zh - I(0.3)), cd); ch = gf.chart
    ch.font.size = Pt(9); ch.font.name = d.font; ch.font.color.rgb = rgb(C["text2"])
    ch.has_title = False
    ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(9)
    pl = ch.plots[0]; dc = [P["ask"] if not dk else C["acc"], P["g1"] if not dk else P["d_text2"]]
    for i, pt in enumerate(pl.series[0].points):
        pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(dc[i % 2]); pt.format.line.color.rgb = rgb(tint); pt.format.line.width = Pt(2)
    hole = ch._chartSpace.find(".//" + qn("c:holeSize"))
    if hole is not None: hole.set("val", "62")
    # drivers
    hd, groups = T["drivers"]; x3 = zx + w1 + w2 + 2 * gap; head(x3, w3, hd)
    gy = zy + I(0.42)
    for title_, kind, items in groups:
        col = ST["red"] if kind == "red" else ST["green"]
        d._text(s, x3 + I(0.15), gy, w3 - I(0.3), I(0.28), title_, 12, col, bold=True, space_after=0)
        d._text(s, x3 + I(0.15), gy + I(0.27), w3 - I(0.3), I(0.5), items, 10, C["text"], bullets=True, line_spacing=1.0, space_after=2)
        cpl = max(10, int((w3 - I(0.6)) / I(0.068)))
        gy += I(0.27) + sum(-(-len(t) // cpl) for t in items) * I(0.165) + I(0.05) * len(items) + I(0.12)
    # milestones + comments
    ty = py + ph + I(0.14); mw_ = I(6.5); cx = M + mw_ + I(0.15); cwid = CONTENT_W - mw_ - I(0.15)
    cols = [mw_ - I(2.2), I(1.2), I(1.0)]; hh = I(0.3); rh = I(0.27)
    xx = M
    for (lab, wd) in zip(("Milestones", "Target date", "Status"), cols):
        d._rect(s, xx + I(0.01), ty, wd - I(0.02), hh, fill=solid)
        d._text(s, xx + I(0.1), ty, wd - I(0.2), hh, lab, 11, white, bold=True, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.LEFT if lab == "Milestones" else PP_ALIGN.CENTER, space_after=0)
        xx += wd
    for i, (nm, dt, stt) in enumerate(T["milestones"]):
        y = ty + hh + i * rh; xx = M
        d._rect(s, M, y + I(0.01), mw_, rh - I(0.02), fill=tint if i % 2 == 0 else (white if not dk else P["d_bg"]))
        d._text(s, xx + I(0.15), y, cols[0] - I(0.2), rh, nm, 10.5, C["text"], anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        d._text(s, xx + cols[0], y, cols[1], rh, dt, 10.5, C["text"], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, space_after=0)
        d._text(s, xx + cols[0] + cols[1], y, cols[2], rh, stt, 10.5, ST["green"] if stt == "Completed" else C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, space_after=0)
    d._rect(s, cx, ty, cwid, hh, fill=solid)
    d._text(s, cx + I(0.15), ty, cwid, hh, "Comments", 11, white, bold=True, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    d._rect(s, cx, ty + hh, cwid, rh * len(T["milestones"]), fill=tint)
    d._text(s, cx + I(0.15), ty + hh + I(0.1), cwid - I(0.3), rh * len(T["milestones"]) - I(0.1), T["comments"], 10, C["text"], bullets=True, line_spacing=1.0, space_after=3)
    # progress / next actions
    gy = ty + hh + rh * len(T["milestones"]) + I(0.1); hw = (CONTENT_W - I(0.1)) / 2
    for i, (lab, txt) in enumerate((("Progress", T["progress"]), ("Next actions", T["nxt"]))):
        x0 = M + i * (hw + I(0.1))
        d._rect(s, x0, gy, hw, I(0.28), fill=solid)
        d._text(s, x0, gy, hw, I(0.28), lab, 11, white, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        d._rect(s, x0, gy + I(0.28), hw, I(0.4), fill=tint)
        d._text(s, x0 + I(0.15), gy + I(0.28), hw - I(0.3), I(0.4), txt, 10.5, C["text"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    c._hf(s, getattr(d, "chrome_style", "d"), "")
    d.n_content = getattr(d, "n_content", 0) + 1



# Container rule (card vs open), decided by the block's role, not by taste:
#   action   -> solid card  (decision/next step the reader must act on)
#   group    -> soft card   (parallel peers read as units side by side, e.g. Salary track | Balance track) -- only when >= 2 peers
#   evidence -> open        (hero number, chart: the title makes the claim, the data proves it; a frame adds weight, not meaning)
#   explain / sequence / meta -> open
# Limits per slide: one solid card, at most two soft cards.
ROLE_CONTAINER = {"action": "solid", "group": "soft", "evidence": "open", "explain": "open", "sequence": "open", "meta": "open"}
def container_for(role, peers=1):
    k = ROLE_CONTAINER.get(role, "open")
    return "open" if (k == "soft" and peers < 2) else k

def dash_insight(c, s):
    """Use-case dashboard, D&I direction (LTR): insight title, meta chips, hero number + proportional bar, chart card, drivers card, milestone timeline, status card.
    T: section, title, meta=[(label,value)], hero=(value, caption, [(label, n)], (valid_label, [(name, pct)])),
    chart=(headline, cats, {series: vals}), drivers=(heading, [(icon, title, kind, [items])]),
    milestones=[(name, date)], status=(label, [lines], next_label, next_text)."""
    from pptx.chart.data import CategoryChartData
    from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
    d, P, C, dk, T, ST = c.d, c.P, c.C, c.dk, c.T, c.ST
    c.chrome(s, T["section"], 1, T["title"], None)
    solid = P["ask"] if not dk else P["acc"]; tint = P["tint"] if not dk else P["d_card"]; white = "#FFFFFF"
    line = C["line"] if not dk else None; gap = I(0.15)
    # meta chips
    x = M; y = I(1.68)
    v4 = bool(T.get("v4"))
    if v4:
        d._text(s, M + I(1.7), H - I(0.55), CONTENT_W - I(3.4), I(0.3), "  ·  ".join(f"{l} {v}" for l, v in T["meta"]), 10, C["text2"], anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    for lab, val in ([] if v4 else T["meta"]):
        w = I(0.075) * (len(lab) + len(val)) + I(0.55)
        d._rect(s, x, y, w, I(0.34), fill=tint, radius=I(0.17))
        d._text(s, x + I(0.18), y, w, I(0.34), lab, 10, C["text2"], anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        d._text(s, x + I(0.18) + I(0.068) * len(lab) + I(0.1), y, w, I(0.34), val, 11, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        x += w + I(0.12)
    op = set(T["open"]) if "open" in T else {k for k, role in (("hero", "evidence"), ("chart", "evidence"), ("drivers", "explain"), ("timeline", "sequence")) if container_for(role) == "open"}; by = I(1.8) if v4 else I(2.2); bh = I(2.95) if v4 else I(2.95)
    card = lambda k, *a, **kw: None if k in op else c.gcard(s, *a, **kw)
    w1, w2 = I(3.5), I(4.7); w3 = CONTENT_W - w1 - w2 - 2 * gap
    # 1 hero
    val, cap, segs, valid = T["hero"]; vl, vparts = valid if valid else (None, None); hbar = T.get("hero_bar", True)
    card("hero", M, by, w1, bh, line=line, radius=I(0.15)); ox = -I(0.3) if "hero" in op else 0
    d._text(s, M + I(0.3) + ox, by + I(0.12), w1 - I(0.6), I(0.75), val, 44, C["eb"], bold=True, space_after=0)
    d._text(s, M + I(0.3) + ox, by + I(0.92), w1 - I(0.6), I(0.3), cap, 12, C["text2"], space_after=0)
    tot = sum(n for _, n in segs if not isinstance(n, str)) or 1; bw = w1 - I(0.6); sx = M + I(0.3) + ox; sy = by + I(1.3)
    cols = [P["hero"] if not dk else white, solid if not dk else P["acc"], P["g1"] if not dk else P["d_text2"]]
    xx = sx
    if not hbar: sy -= I(0.2)
    for i, (lab, n) in enumerate(segs if hbar else []):
        sw = bw * n / tot
        d._rect(s, xx, sy, sw - I(0.03), I(0.2), fill=cols[i])
        xx += sw
    for i, (lab, n) in enumerate(segs):
        yy = sy + I(0.28) + i * I(0.23)
        d._rect(s, sx, yy + I(0.06), I(0.12), I(0.12), fill=cols[i], radius=I(0.06))
        d._text(s, sx + I(0.22), yy, I(1.8), I(0.24), lab, 11, C["text"], space_after=0)
        d._text(s, sx + I(1.8), yy, bw - I(1.8), I(0.24), (n if isinstance(n, str) else f"{n:,}"), 11, C["text"], bold=True, align=PP_ALIGN.RIGHT, space_after=0)
    if vparts:
        vy = by + bh - I(0.62)
        d._text(s, sx, vy - I(0.02), bw, I(0.2), vl, 10, C["text2"], space_after=0)
        vx = sx
        for i, (nm, pct) in enumerate(vparts):
            sw = bw * pct / 100
            d._rect(s, vx, vy + I(0.2), sw - I(0.03), I(0.1), fill=solid if i == 0 else (P["g1"] if not dk else P["d_line"]))
            vx += sw
        d._text(s, sx, vy + I(0.34), bw, I(0.2), f"{vparts[0][0]} {vparts[0][1]}%  ·  {vparts[1][0]} {vparts[1][1]}%", 10, C["text"], bold=True, space_after=0)
    # 2 chart
    x2 = M + w1 + gap; hd, cats, ser = T["chart"]
    card("chart", x2, by, w2, bh, line=line, radius=I(0.15))
    if "chart" in op: x2 -= I(0.3)
    d._text(s, x2 + I(0.3), by + I(0.15), w2 - I(0.6), I(0.5), hd, 14, C["text"], bold=True, line_spacing=1.05, space_after=0)
    cd = CategoryChartData(); cd.categories = cats
    for k, v in ser.items(): cd.add_series(k, v)
    ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, int(x2 + I(0.2)), int(by + I(0.85)), int(w2 - I(0.4)), int(bh - I(0.95)), cd).chart
    ch.font.size = Pt(10); ch.font.name = d.font; ch.font.color.rgb = rgb(C["text2"]); ch.has_title = False
    ch.has_legend = len(ser) > 1
    if ch.has_legend: ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(10)
    ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
    ch.category_axis.format.line.color.rgb = rgb(C["line"])
    pl = ch.plots[0]; pl.gap_width = 55; pl.overlap = -5
    for i, sr in enumerate(pl.series):
        sr.format.fill.solid(); sr.format.fill.fore_color.rgb = rgb(cols[i] if len(ser) > 1 else solid); sr.invert_if_negative = False
        sr.data_labels.show_value = True; sr.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
        sr.data_labels.font.size = Pt(10); sr.data_labels.font.bold = (i == 0); sr.data_labels.font.color.rgb = rgb(C["text"])
    # 3 drivers
    x3 = x2 + w2 + gap; hd, groups = T["drivers"]
    card("drivers", x3, by, w3, bh, line=line, radius=I(0.15))
    d._text(s, x3 + I(0.3), by + I(0.15), w3 - I(0.6), I(0.3), hd, 14, C["text"], bold=True, space_after=0)
    gy = by + I(0.65)
    for ic, tt, kind, items in groups:
        col = {"red": ST["red_icon"], "green": ST["green_icon"]}.get(kind, C["eb"]); bg = {"red": ST["red_bg"], "green": ST["green_bg"]}.get(kind, tint)
        d._rect(s, x3 + I(0.3), gy, I(0.42), I(0.42), fill=bg, radius=I(0.21))
        c.icon(s, ic, x3 + I(0.3) + I(0.09), gy + I(0.09), I(0.24), col)
        d._text(s, x3 + I(0.85), gy + I(0.02), w3 - I(1.1), I(0.3), tt, 14, {"red": ST["red"], "green": ST["green"]}.get(kind, C["text"]), bold=True, space_after=0)
        d._text(s, x3 + I(0.85), gy + I(0.34), w3 - I(1.1), I(0.8), items, 11, C["text"], line_spacing=1.0, space_after=3)
        gy += I(1.05)
    # row C: timeline + status
    cy = by + bh + gap; chh = (I(6.55) if v4 else I(6.7)) - cy; tw = I(6.9)
    card("timeline", M, cy, tw, chh, line=line, radius=I(0.15))
    if not T.get("milestones"):
        nh, nl_ = T["notes"]
        d._text(s, M, cy + I(0.16), tw, I(0.25), nh, 12, C["text"], bold=True, space_after=0)
        d._text(s, M, cy + I(0.5), tw - I(0.3), chh - I(0.5), nl_, 11, C["text2"], line_spacing=1.05, space_after=6)
    n = max(len(T.get("milestones") or []), 1); cw = (tw - I(0.4)) / n; ly = cy + (I(0.72) if v4 else I(0.58))
    if v4 and T.get("milestones"): d._text(s, M, cy + I(0.16), tw, I(0.25), f"{n} of {n} milestones completed", 12, C["text"], bold=True, space_after=0)
    if T.get("milestones"): d._rect(s, M + I(0.2) + cw / 2, ly - I(0.01), cw * (n - 1), I(0.02), fill=solid)
    for i, (nm, dt) in enumerate(T.get("milestones") or []):
        cx = M + I(0.2) + i * cw + cw / 2
        d._rect(s, cx - I(0.01), ly, I(0.02), I(0.2), fill=C["line"] if not dk else P["d_line"])
        c.dot(s, cx - I(0.13), ly - I(0.13), I(0.26), solid)
        c.icon(s, "check", cx - I(0.09), ly - I(0.09), I(0.18), white)
        d._text(s, cx - cw / 2 + I(0.08), ly + I(0.25), cw - I(0.16), I(0.45), nm, 11, C["text"], bold=not v4, align=PP_ALIGN.CENTER, line_spacing=1.0, space_after=0)
        d._text(s, cx - cw / 2 + I(0.08), (ly + I(0.66)) if v4 else (cy + I(0.12)), cw - I(0.16), I(0.2), dt, 10, C["eb"], bold=True, align=PP_ALIGN.CENTER, space_after=0)
    sx2 = M + tw + gap; sw2 = CONTENT_W - tw - gap
    c.card(s, sx2, cy, sw2, chh, fill=solid, radius=I(0.15))
    lab, lines, nl, nt = T["status"]
    if v4:
        d._text(s, sx2 + I(0.3), cy + I(0.22), sw2 - I(0.6), I(0.2), nl.upper(), 10, white, bold=True, space_after=0)
        d._text(s, sx2 + I(0.3), cy + I(0.5), sw2 - I(0.6), I(0.4), nt, 20, white, bold=True, space_after=0)
        d._text(s, sx2 + I(0.3), cy + I(1.08), sw2 - I(0.6), I(0.4), lines, 11, white, line_spacing=1.0, space_after=3)
        d.n_content = getattr(d, "n_content", 0); return
    d._text(s, sx2 + I(0.3), cy + I(0.12), sw2 - I(0.6), I(0.2), lab.upper(), 10, white, bold=True, space_after=0)
    d._text(s, sx2 + I(0.3), cy + I(0.36), sw2 - I(0.6), I(0.6), lines, 11, white, line_spacing=1.0, space_after=3)
    d._text(s, sx2 + I(0.3), cy + chh - I(0.32), sw2 - I(0.6), I(0.25), nl + ": " + nt, 11, white, bold=True, space_after=0)
    d.n_content = getattr(d, "n_content", 0)


def charts3(c, s):
    """Three open charts side by side. T: section, title, charts=[(heading, cats, {series: vals})] x2-3, optional callout=(label, text)."""
    from pptx.chart.data import CategoryChartData
    from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T.get("source"))
    top = I(2.0); bot = _cb(c, s, T, H - I(1.0)); n = len(T["charts"]); gap = I(0.4); cw = (CONTENT_W - gap * (n - 1)) / n
    cols = [P["hero"] if not dk else "#FFFFFF", P["g1"] if not dk else P["d_text2"]]
    for i, (hd, cats, ser) in enumerate(T["charts"]):
        x = M + i * (cw + gap)
        d._text(s, x, top, cw, I(0.35), hd, 14, C["text"], bold=True, space_after=0)
        d._rect(s, x, top + I(0.4), I(0.5), I(0.04), fill=P["ask"] if not dk else P["acc"])
        cd = CategoryChartData(); cd.categories = cats
        for k, v in ser.items(): cd.add_series(k, v)
        ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, int(d._x(x, cw)), int(top + I(0.55)), int(cw), int(bot - top - I(0.55)), cd).chart
        ch.font.size = Pt(10); ch.font.name = d.font; ch.font.color.rgb = rgb(C["text2"]); ch.has_title = False
        ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(10)
        ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
        ch.category_axis.format.line.color.rgb = rgb(C["line"])
        pl = ch.plots[0]; pl.gap_width = 60; pl.overlap = -5
        for j, sr in enumerate(pl.series):
            sr.format.fill.solid(); sr.format.fill.fore_color.rgb = rgb(cols[j % 2]); sr.invert_if_negative = False
            sr.data_labels.show_value = True; sr.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
            sr.data_labels.font.size = Pt(10); sr.data_labels.font.color.rgb = rgb(C["text"])

def statement_status(c, s):
    """One big statement + status. T: section, title, statement, meta=[(label,value)], progress, nxt."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], None)
    solid = P["ask"] if not dk else P["acc"]; tint = P["tint"] if not dk else P["d_card"]
    d._rect(s, M, I(2.2), I(0.9), I(0.07), fill=solid)
    d._text(s, M, I(2.45), I(10.2), I(1.8), T["statement"], 26, C["text"], bold=True, line_spacing=1.15)
    x = M
    for lab, val in T["meta"]:
        w = I(0.075) * (len(lab) + len(val)) + I(0.55)
        d._rect(s, x, I(4.3), w, I(0.34), fill=tint, radius=I(0.17))
        d._text(s, x + I(0.18), I(4.3), w, I(0.34), lab, 10, C["text2"], anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        d._text(s, x + I(0.18) + I(0.068) * len(lab) + I(0.1), I(4.3), w, I(0.34), val, 11, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        x += w + I(0.12)
    d._text(s, M, I(5.1), I(5.4), I(0.25), "PROGRESS", 10, C["eb"], bold=True, space_after=0)
    d._text(s, M, I(5.4), I(5.4), I(0.8), T["progress"], 14, C["text"], space_after=0)
    cx = M + I(6.2); cw = CONTENT_W - I(6.2)
    c.card(s, cx, I(4.95), cw, I(1.35), fill=solid, radius=I(0.15))
    d._text(s, cx + I(0.3), I(5.15), cw - I(0.6), I(0.2), "NEXT", 10, "#FFFFFF", bold=True, space_after=0)
    d._text(s, cx + I(0.3), I(5.5), cw - I(0.6), I(0.6), T["nxt"], 20, "#FFFFFF", bold=True, space_after=0)

def persona_row(c, s):
    """Seven personas in one row. T: section, title, personas=[(name, icon, count_or_None, status_or_None)], optional note."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T.get("source"))
    n = len(T["personas"]); cw = CONTENT_W / n; y = I(2.5)
    tint = P["tint"] if not dk else P["d_card"]
    for i, (nm, ic, cnt, st) in enumerate(T["personas"]):
        x = M + i * cw; cx = x + cw / 2
        c.icon(s, ic, cx - I(0.35), y, I(0.7), C["eb"])
        d._text(s, x + I(0.05), y + I(1.0), cw - I(0.1), I(0.35), nm, 14, C["text"], bold=True, align=PP_ALIGN.CENTER, space_after=0)
        if cnt:
            d._text(s, x, y + I(1.5), cw, I(0.5), cnt, 26, C["eb"], bold=True, align=PP_ALIGN.CENTER, space_after=0)
            d._text(s, x, y + I(2.0), cw, I(0.25), "customers", 10, C["text2"], align=PP_ALIGN.CENTER, space_after=0)
        elif st:
            pw = I(1.3)
            d._rect(s, cx - pw / 2, y + I(1.55), pw, I(0.34), fill=tint, radius=I(0.17))
            d._text(s, cx - pw / 2, y + I(1.55), pw, I(0.34), st, 11, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        if i < n - 1: d._rect(s, x + cw - I(0.005), y + I(0.1), I(0.01), I(2.2), fill=C["line"] if not dk else P["d_line"])
    if T.get("note"): d._text(s, M, I(5.6), CONTENT_W, I(0.6), T["note"], 14, C["text2"], space_after=0)


def before_after_big(c, s):
    """One before/after contrast with big values. T: section, title, before=(value, caption), after=(value, caption), delta=(value, caption), note."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], None)
    solid = P["ask"] if not dk else P["acc"]; tint = P["tint"] if not dk else P["d_card"]
    y = I(2.3); h = I(2.4); bw = I(3.5); aw = I(0.8)
    d._text(s, M, y + I(0.1), bw, I(1.0), T["before"][0], 44, C["text2"], bold=True, space_after=0)
    d._text(s, M, y + I(1.15), bw, I(0.3), T["before"][1], 14, C["text2"], space_after=0)
    c.icon(s, "arrow-right", M + bw + I(0.1), y + I(0.55), I(0.6), C["eb"])
    ax = M + bw + aw
    c.card(s, ax, y, I(4.0), h, fill=solid, radius=I(0.15))
    d._text(s, ax + I(0.4), y + I(0.4), I(3.3), I(1.0), T["after"][0], 44, "#FFFFFF", bold=True, space_after=0)
    d._text(s, ax + I(0.4), y + I(1.5), I(3.3), I(0.3), T["after"][1], 14, "#FFFFFF", space_after=0)
    dx = ax + I(4.0) + I(0.4)
    d._text(s, dx, y + I(0.1), CONTENT_W - (dx - M), I(1.0), T["delta"][0], 38, C["eb"], bold=True, space_after=0)
    d._text(s, dx, y + I(1.15), CONTENT_W - (dx - M), I(0.6), T["delta"][1], 14, C["text2"], space_after=0)
    d._rect(s, M, I(5.2), CONTENT_W, I(0.012), fill=C["line"] if not dk else P["d_line"])
    d._text(s, M, I(5.4), CONTENT_W, I(0.8), T["note"], 14, C["text2"], space_after=0)


def kpi_illu(c, s):
    """Open KPIs with one outline illustration on the end side. T: section, title, kpis=[(label, value, caption|None)] x2-3, illu (name), callout=(label, text)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T.get("source"))
    top = I(2.1); bot = _cb(c, s, T, H - I(1.0)); n = len(T["kpis"]); iw = I(3.8)
    cw = (CONTENT_W - iw - I(0.4)) / n
    for i, (lab, val, cap) in enumerate(T["kpis"]):
        x = M + i * cw
        if i: d._rect(s, x - I(0.2), top + I(0.2), I(0.012), bot - top - I(0.6), fill=C["line"] if not dk else P["d_line"])
        d._text(s, x, top + I(0.3), cw - I(0.4), I(0.3), lab, 12, C["text2"], space_after=0)
        d._text(s, x, top + I(0.8), cw - I(0.1), I(0.9), val, 44, C["eb"], bold=True, space_after=0)
        if cap: d._text(s, x, top + I(1.8), cw - I(0.4), I(0.3), cap, 11, C["text2"], space_after=0)
    d._illu(s, T["illu"], W - M - iw + I(0.3), top, bot - top - I(0.1), dark=dk)


def agenda_grid(c, s):
    """Open 2x3 agenda: big number, name, one line each; whole tile is a link target (d._tiles). T: section, title, items=[(name, line)]."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 0, T["title"], None)
    items = T["items"]; cols = 2; rows = -(-len(items) // cols); gap = I(0.5)
    cw = (CONTENT_W - gap) / cols; top = I(2.0); rh = ((I(5.3) if T.get("i_strip") else H - I(1.3)) - top) / rows
    d._tiles = []
    for i, (nm, line) in enumerate(items):
        x = M + (i % cols) * (cw + gap); y = top + (i // cols) * rh
        d._rect(s, x, y, cw, I(0.012), fill=C["line"] if not dk else P["d_line"])
        d._text(s, x, y + I(0.2), I(1.2), I(0.8), f"{i + 1:02d}", 38, C["eb"], bold=True, space_after=0)
        d._text(s, x + I(1.3), y + I(0.25), cw - I(1.4), I(0.4), nm, 20, C["text"], bold=True, space_after=0)
        d._text(s, x + I(1.3), y + I(0.75), cw - I(1.4), I(0.6), line, 12, C["text2"], line_spacing=1.1, space_after=0)
        hit = d._rect(s, x, y, cw, rh - I(0.1), fill=None)
        hit.fill.background(); hit.line.fill.background()
        d._tiles.append(hit)
    if T.get("i_strip"):
        n = len(items); base = I(6.5); lo = P["g1"] if not dk else P["d_line"]; hi = P["ask"] if not dk else P["acc"]
        d._rect(s, M, base, CONTENT_W, I(0.012), fill=C["line"] if not dk else P["d_line"])
        step = CONTENT_W / n
        for i in range(n):
            hh = I(0.45) + i * I(0.1); x = M + i * step + (step - hh * 0.39) / 2
            c.glyph(s, x, base - hh - I(0.04), hh, fill=blend(lo, hi, i / max(n - 1, 1)))
            d._text(s, M + i * step, base + I(0.02), step, I(0.2), f"{i + 1:02d}", 10, C["text2"], align=PP_ALIGN.CENTER, space_after=0)


def agenda_i(c, s):
    """Agenda as a staircase of Alinma I's (logo proportions), growing left to right; each column is a link target (d._tiles). T: section, title, items=[(name, line)] x3-6."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 0, T["title"], None)
    items = T["items"]; n = len(items); step = CONTENT_W / n; base = I(4.2); lo = P["g1"] if not dk else P["d_line"]; hi = P["ask"] if not dk else P["acc"]
    d._tiles = []
    d._rect(s, M, base, CONTENT_W, I(0.012), fill=C["line"] if not dk else P["d_line"])
    for i, (nm, line) in enumerate(items):
        hh = I(0.8) + i * I(0.3); x = M + i * step
        c.glyph(s, x + I(0.05), base - hh - I(0.05), hh, fill=blend(lo, hi, i / max(n - 1, 1)))
        d._text(s, x + I(0.05), base + I(0.2), step - I(0.2), I(0.4), f"{i + 1:02d}", 20, C["eb"], bold=True, space_after=0)
        d._text(s, x + I(0.05), base + I(0.62), step - I(0.25), I(0.6), nm, 14, C["text"], bold=True, line_spacing=1.05, space_after=0)
        d._text(s, x + I(0.05), base + I(1.5), step - I(0.25), I(0.7), line, 11, C["text2"], line_spacing=1.05, space_after=0)
        hit = d._rect(s, x, I(1.8), step - I(0.1), I(4.9) - I(1.8) + I(0.4), fill=None); hit.fill.background(); hit.line.fill.background()
        d._tiles.append(hit)


# ============================================================ maturity matrix (items placed on two ordinal axes)
def maturity_matrix(c, s):
    """cols: [label] (x axis, left to right) · rows: [label] (y axis, top to bottom) · cells: {(row, col): [names]} · x_title / y_title.
    Use when many items carry two ordinal ratings: the position is the message, so names sit where they belong."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    calm = bool(getattr(d, "calm", False) or T.get("calm"))
    c.chrome(s, T["section"], 1, T["title"], T.get("source"))
    top = I(1.95); lab_w = I(1.5); gx = M + lab_w; gw = CONTENT_W - lab_w
    nc = len(T["cols"]); nr = len(T["rows"]); cw = gw / nc
    avail = I(5.95) - (top + I(0.68))
    wts = [max(2, max((len(T["cells"].get((i, j), [])) for j in range(nc)), default=0)) for i in range(nr)]
    hs = [avail * w / sum(wts) for w in wts]; ys = [top + I(0.68) + sum(hs[:i]) for i in range(nr)]
    d._text(s, gx, top, gw, I(0.3), T["x_title"], 11, C["text3"], bold=True, align=PP_ALIGN.CENTER)
    for j, lab in enumerate(T["cols"]):
        if calm:
            d._text(s, gx + j * cw, top + I(0.32), cw, I(0.3), lab, 11, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            d._rect(s, gx + j * cw + I(0.03), top + I(0.62), cw - I(0.06), I(0.025), fill=P["ask"] if not dk else P["acc"])
        else:
            d._rect(s, gx + j * cw + I(0.03), top + I(0.32), cw - I(0.06), I(0.3), fill=P["ask"] if not dk else P["acc"], radius=I(0.05))
            d._text(s, gx + j * cw, top + I(0.32), cw, I(0.3), lab, 11, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    d._text(s, M, top, lab_w - I(0.1), I(0.3), T["y_title"], 11, C["text3"], bold=True)
    for i, lab in enumerate(T["rows"]):
        y = ys[i]; rh = hs[i]
        if calm:
            d._rect(s, M, y + I(0.03), I(0.04), rh - I(0.06), fill=P["ask"] if not dk else P["acc"], radius=I(0.02))
            d._text(s, M + I(0.14), y + I(0.03), lab_w - I(0.25), rh - I(0.06), lab, 11, C["eb"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        else:
            d._rect(s, M, y + I(0.03), lab_w - I(0.1), rh - I(0.06), fill=P["ask"] if not dk else P["acc"], radius=I(0.05))
            d._text(s, M, y + I(0.03), lab_w - I(0.1), rh - I(0.06), lab, 11, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        for j in range(nc):
            names = T["cells"].get((i, j), [])
            d._rect(s, gx + j * cw + I(0.03), y + I(0.03), cw - I(0.06), rh - I(0.06), fill=(C["card"] if calm else C["soft"]) if not dk else P["d_card"], line=None if dk else C["line"], radius=I(0.06))
            if names:
                d._text(s, gx + j * cw + I(0.1), y + I(0.08), cw - I(0.2), rh - I(0.16), names, 10, C["text"], line_spacing=1.1, space_after=2, anchor=MSO_ANCHOR.MIDDLE)


def _cond_note(T):
    cs = {r[2] for r in T["items"]}
    return ("Condition: " + cs.pop()) if len(cs) == 1 else None


def checklist_steps(c, s):
    """items: [(deliverable, owner, condition)] in order. Numbered rows with an owner chip; a single shared condition moves to the subtitle."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T.get("source"))
    note = _cond_note(T)
    if note: d._text(s, M, I(1.45), CONTENT_W, I(0.3), note, 12, C["text3"])
    n = len(T["items"]); top = I(1.9); avail = I(5.95) - top; gap = I(0.1)
    rh = min(I(0.8), (avail - gap * (n - 1)) / n)
    for i, (item, owner, cond) in enumerate(T["items"]):
        y = top + i * (rh + gap)
        d._rect(s, M, y, CONTENT_W, rh, fill=C["soft"] if not dk else P["d_card"], line=None if dk else C["line"], radius=I(0.1))
        bs = min(I(0.46), rh - I(0.2)); by = y + (rh - bs) / 2
        d._rect(s, M + I(0.18), by, bs, bs, fill=P["ask"] if not dk else P["acc"], radius=bs / 2)
        d._text(s, M + I(0.18), by, bs, bs, str(i + 1), 14, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, M + I(0.85), y, I(5.9), rh, item, 14, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        ow = I(3.9); ox = M + CONTENT_W - ow - I(0.2); oh = I(0.34)
        d._rect(s, ox, y + (rh - oh) / 2, ow, oh, fill="#FFFFFF" if not dk else P["d_bg"] if "d_bg" in P else P["d_card"], line=C["line"], radius=oh / 2)
        d._text(s, ox, y + (rh - oh) / 2, ow, oh, owner if not note else owner, 11, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        if not note:
            d._text(s, ox - I(2.7), y, I(1.8), rh, cond, 11, C["text3"], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)


def checklist_lanes(c, s):
    """items grouped into one lane per owner; numbers keep the original order across lanes."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    if not 2 <= len({r[1] for r in T["items"]}) <= 4: return checklist_steps(c, s)   # one owner: lanes add nothing; 5+ owners: lanes get too narrow
    c.chrome(s, T["section"], 1, T["title"], T.get("source"))
    note = _cond_note(T)
    if note: d._text(s, M, I(1.45), CONTENT_W, I(0.3), note, 12, C["text3"])
    lanes = {}
    for i, (item, owner, cond) in enumerate(T["items"]): lanes.setdefault(owner, []).append((i + 1, item if note else f"{item}  ·  {cond}"))
    k = len(lanes); gap = I(0.2); lw = (CONTENT_W - gap * (k - 1)) / k; top = I(1.9)
    for li, (owner, its) in enumerate(lanes.items()):
        x = M + li * (lw + gap)
        d._rect(s, x, top, lw, I(0.5), fill=P["ask"] if not dk else P["acc"], radius=I(0.08))
        d._text(s, x, top, lw, I(0.5), owner, 12, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        ch = min(I(0.95), (I(5.95) - top - I(0.62)) / max(len(its), 3))
        for j, (num, item) in enumerate(its):
            y = top + I(0.62) + j * (ch + I(0.1))
            d._rect(s, x, y, lw, ch, fill=C["soft"] if not dk else P["d_card"], line=None if dk else C["line"], radius=I(0.1))
            d._text(s, x + I(0.15), y, I(0.5), ch, f"{num:02d}", 16, C["acc"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
            d._text(s, x + I(0.7), y, lw - I(0.85), ch, item, 12, C["text"], anchor=MSO_ANCHOR.MIDDLE)


def agenda_toc(c, s):
    """Table of contents with slide numbers: number, name, one line, count chip, page range at the end. T: section, title, items=[(name, line, pages, count)]."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 0, T["title"], None)
    items = T["items"]; n = len(items); top = I(1.9); rh = min(I(0.58), (I(6.05) - top) / n)
    d._tiles = []
    for i, (nm, line, pages, cnt) in enumerate(items):
        y = top + i * rh
        d._rect(s, M, y, CONTENT_W, I(0.012), fill=C["line"] if not dk else P["d_line"])
        d._text(s, M, y, I(0.8), rh, f"{i + 1:02d}", 18, C["eb"], bold=True, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        d._text(s, M + I(0.85), y, I(4.2), rh, nm, 15, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        d._text(s, M + I(5.1), y, I(4.4), rh, line, 11, C["text2"], anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05, space_after=0)
        if cnt:
            d._rect(s, M + I(9.65), y + (rh - I(0.3)) / 2, I(0.95), I(0.3), fill=C["soft"] if not dk else P["d_card"], radius=I(0.15))
            d._text(s, M + I(9.65), y + (rh - I(0.3)) / 2, I(0.95), I(0.3), cnt, 10, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, M + CONTENT_W - I(1.2), y, I(1.2), rh, pages, 12, C["text3"], bold=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    d._rect(s, M, top + n * rh, CONTENT_W, I(0.012), fill=C["line"] if not dk else P["d_line"])


# ============================================================ reference-inspired options (2026-12-07)
# Patterns taken from the AI & RBG reference deck, drawn in the D&I system (own colours, tokens, Arial/DS fonts):
# eyebrow + action title + inline meta line, numbered portfolio cards, hero stat card, tile row with one highlighted tile,
# use-case cards with a check-icon progress list, "where each goes next" table rows.
def _ehead(c, s, eyebrow, ttl, meta=None):
    d, P, C, T = c.d, c.P, c.C, c.T
    d._text(s, M, I(0.38), CONTENT_W, I(0.26), eyebrow.upper(), 10, C["eb"], bold=True)
    d._text(s, M, I(0.66), CONTENT_W, I(0.6), ttl, 28 if len(ttl) <= 55 else 22, C["text"], bold=True, line_spacing=1.0)
    if meta:
        x = M
        for k, v in meta:
            d._text(s, x, I(1.28), I(3), I(0.26), k, 10, C["text3"])
            kw = I(0.075) * len(k) + I(0.08)
            d._text(s, x + kw, I(1.28), I(3.6), I(0.26), v, 10, C["text"], bold=True)
            x += kw + I(0.075) * len(v) + I(0.35)

def _efoot(c, s):
    d, C = c.d, c.C
    fy = H - I(0.55)
    d._rect(s, M, fy - I(0.12), CONTENT_W, I(0.012), fill=C["line"])
    d._logo(s, C["logo"], M, fy, I(0.26))
    right = f"{d.classification}   ·   {d.n}" if d.classification else str(d.n)
    d._text(s, W - M - I(4), fy, I(4), I(0.3), right, 10, C["text3"], align=PP_ALIGN.LEFT if c.rtl else PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    d._text(s, M + I(1.0), fy, I(5), I(0.3), d.footer_text, 10, C["text3"], anchor=MSO_ANCHOR.MIDDLE)

def _ecard(c, s, x, y, w, h, hero=False):
    d, P, C, dk = c.d, c.P, c.C, c.dk
    if hero: return d._rect(s, x, y, w, h, fill=P["hero"] if not dk else P["ask"], radius=I(0.12))
    return d._rect(s, x, y, w, h, fill=C["card"] if not dk else P["d_card"], line=None if dk else C["line"], radius=I(0.12))

def _ctitle(c, s, x, y, w, text, icon=None):
    """Card title with its icon in a soft circle (icons carry meaning: one per card, same size)."""
    d, P, C, dk = c.d, c.P, c.C, c.dk
    if icon:
        sz = I(0.38); cy = y - I(0.04)
        d._rect(s, x, cy, sz, sz, fill=C["soft"] if not dk else P["d_line"], radius=sz / 2)
        c.icon(s, icon, x + sz * 0.25, cy + sz * 0.25, sz * 0.5, P["ask"] if not dk else C["eb"])
        x += I(0.5); w -= I(0.5)
    d._text(s, x, y, w, I(0.3), text, 12, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE)

def ref_cards(c, s):
    """Numbered portfolio cards. T: eyebrow, title, items=[(title, line, count_label)] (4-8), cols (default 4 if >6 else 3)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    _ehead(c, s, T["eyebrow"], T["title"], T.get("meta")); _efoot(c, s)
    its = T["items"]; cols = T.get("cols", 4 if len(its) > 6 else 3); rows = -(-len(its) // cols); g = I(0.2)
    cw = (CONTENT_W - g * (cols - 1)) / cols; top = I(1.9); ch = min(I(2.1), (I(6.0) - top - g * (rows - 1)) / rows)
    for i, (nm, line, cnt) in enumerate(its):
        x = M + (i % cols) * (cw + g); y = top + (i // cols) * (ch + g)
        _ecard(c, s, x, y, cw, ch)
        d._text(s, x + I(0.2), y + I(0.16), I(0.8), I(0.3), f"{i + 1:02d}", 16, C["eb"], bold=True)
        d._text(s, x + I(0.2), y + I(0.55), cw - I(0.4), I(0.5), nm, 14, C["text"], bold=True, line_spacing=1.05)
        d._text(s, x + I(0.2), y + I(1.0) + (I(0.22) if len(nm) > 26 else 0), cw - I(0.4), ch - I(1.45), line, 11, C["text2"], line_spacing=1.1)
        if cnt:
            d._rect(s, x + I(0.2), y + ch - I(0.42), I(1.35), I(0.26), fill=C["soft"] if not dk else P["d_line"], radius=I(0.13))
            d._text(s, x + I(0.2), y + ch - I(0.42), I(1.35), I(0.26), cnt, 10, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

def ref_hero_stat(c, s):
    """Hero stat card + breakdown rows (left), chart card (right). T: eyebrow, title, meta, hero=(value, label, sub),
    rows=[(label, value)], chart=dict(title, categories, series, kind, takeaway)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    _ehead(c, s, T["eyebrow"], T["title"], T.get("meta")); _efoot(c, s)
    lw = I(4.1); top = I(1.9); hv, hl, hs = T["hero"]
    _ecard(c, s, M, top, lw, I(1.75), hero=True)
    d._text(s, M + I(0.25), top + I(0.15), lw - I(0.5), I(0.26), hl, 10, P["d_text2"])
    d._text(s, M + I(0.25), top + I(0.45), lw - I(0.5), I(0.8), hv, 44, "#FFFFFF", bold=True, line_spacing=1.0)
    d._text(s, M + I(0.25), top + I(1.3), lw - I(0.5), I(0.4), hs, 10, P["d_text2"], line_spacing=1.1)
    ry = top + I(1.9); rows = T["rows"]; rh = min(I(0.5), (I(6.0) - ry) / len(rows)); tones = [P["ask"] if not dk else P["acc"], P["acc"], P["g1"]]
    _ecard(c, s, M, ry, lw, rh * len(rows) + I(0.1))
    for i, (lab, val) in enumerate(rows):
        y = ry + I(0.05) + i * rh
        d._rect(s, M + I(0.2), y + rh / 2 - I(0.07), I(0.14), I(0.14), fill=tones[i % 3], radius=I(0.03))
        d._text(s, M + I(0.5), y, lw - I(1.4), rh, lab, 11, C["text"], anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, M + lw - I(1.0), y, I(0.8), rh, str(val), 14, C["text"], bold=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    cx = M + lw + I(0.25); cw = CONTENT_W - lw - I(0.25); ch = T["chart"]
    _ecard(c, s, cx, top, cw, I(6.0) - top)
    _ctitle(c, s, cx + I(0.25), top + I(0.15), cw - I(0.5), ch["title"], "trending-up")
    d.chart_at(s, cx + I(0.2), top + I(0.55), cw - I(0.4), I(6.0) - top - I(1.35), ch["categories"], ch["series"], kind=ch.get("kind", "bar"))
    if ch.get("takeaway"): d._text(s, cx + I(0.25), I(6.0) - I(0.7), cw - I(0.5), I(0.55), ch["takeaway"], 10, C["text2"], line_spacing=1.1)

def ref_tiles(c, s):
    """Tile row with one highlighted tile + two cards underneath. T: eyebrow, title, meta, tiles=[(value, label)], hi=index,
    bars=dict(title, items=[(label, value, share 0-1)]), note=dict(title, body=[...])."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    _ehead(c, s, T["eyebrow"], T["title"], T.get("meta")); _efoot(c, s)
    tl = T["tiles"]; n = len(tl); g = I(0.2); tw = (CONTENT_W - g * (n - 1)) / n; top = I(1.9); th = I(1.15)
    for i, (v, lab) in enumerate(tl):
        x = M + i * (tw + g); hi = i == T.get("hi", -1)
        _ecard(c, s, x, top, tw, th, hero=hi)
        d._text(s, x + I(0.2), top + I(0.12), tw - I(0.4), I(0.6), str(v), 28, "#FFFFFF" if hi else C["text"], bold=True, line_spacing=1.0)
        d._text(s, x + I(0.2), top + I(0.78), tw - I(0.4), I(0.3), lab, 10, P["d_text2"] if hi else C["text2"])
    by = top + th + g; bh = I(6.0) - by; bw = (CONTENT_W - g) * 0.6
    _ecard(c, s, M, by, bw, bh); b = T["bars"]
    _ctitle(c, s, M + I(0.25), by + I(0.15), bw - I(0.5), b["title"], "gauge")
    it = b["items"]; rh = min(I(0.5), (bh - I(0.7)) / len(it))
    for i, (lab, val, sh) in enumerate(it):
        y = by + I(0.6) + i * rh
        d._text(s, M + I(0.25), y, I(2.4), rh, lab, 11, C["text"], anchor=MSO_ANCHOR.MIDDLE)
        tx = M + I(2.7); tww = bw - I(2.7) - I(1.0)
        d._rect(s, tx, y + rh / 2 - I(0.07), tww, I(0.14), fill=C["line"], radius=I(0.07))
        d._rect(s, tx, y + rh / 2 - I(0.07), max(I(0.1), tww * sh), I(0.14), fill=P["ask"] if not dk else P["acc"], radius=I(0.07))
        d._text(s, M + bw - I(0.95), y, I(0.7), rh, str(val), 12, C["text"], bold=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    nx = M + bw + g; nw = CONTENT_W - bw - g; nt = T["note"]
    _ecard(c, s, nx, by, nw, bh)
    _ctitle(c, s, nx + I(0.25), by + I(0.15), nw - I(0.5), nt["title"], "info")
    d._text(s, nx + I(0.25), by + I(0.6), nw - I(0.5), bh - I(0.75), nt["body"], 11, C["text2"], line_spacing=1.2, space_after=8)

def ref_usecase(c, s):
    """Use-case slide, card variant. T: eyebrow, title, meta=[(k, v)], summary, scale=[(label, value, max)], gaps=[(code, text)],
    done=[text] (check list), next=[(action, status, date)]."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    _ehead(c, s, T["eyebrow"], T["title"], T.get("meta")); _efoot(c, s)
    top = I(1.8); g = I(0.2); h1 = I(2.3); w1 = (CONTENT_W - 2 * g); bot = I(6.55)
    ws = [w1 * 0.36, w1 * 0.24, w1 * 0.40]; xs = [M, M + ws[0] + g, M + ws[0] + ws[1] + 2 * g]
    for x, w in zip(xs, ws): _ecard(c, s, x, top, w, h1)
    _ctitle(c, s, xs[0] + I(0.2), top + I(0.15), ws[0] - I(0.4), "Summary", "file-text")
    d._text(s, xs[0] + I(0.2), top + I(0.68), ws[0] - I(0.4), h1 - I(0.8), T["summary"], 11, C["text2"], line_spacing=1.2)
    _ctitle(c, s, xs[1] + I(0.2), top + I(0.15), ws[1] - I(0.4), "Where it stands", "gauge")
    for i, (lab, val, mx) in enumerate(T["scale"]):
        y = top + I(0.75) + i * I(0.75)
        d._text(s, xs[1] + I(0.2), y, ws[1] * 0.65, I(0.25), lab, 10, C["text2"], bold=True)
        d._text(s, xs[1] + ws[1] - I(0.9), y, I(0.7), I(0.25), f"{val} of {mx}", 10, C["text"], bold=True, align=PP_ALIGN.RIGHT)
        sg = I(0.05); sw_ = (ws[1] - I(0.4) - sg * (mx - 1)) / mx
        for k in range(mx):
            d._rect(s, xs[1] + I(0.2) + k * (sw_ + sg), y + I(0.32), sw_, I(0.16), fill=(P["ask"] if not dk else P["acc"]) if k < val else C["line"], radius=I(0.05))
    _ctitle(c, s, xs[2] + I(0.2), top + I(0.15), ws[2] - I(0.4), "Top open gaps", "triangle-alert")
    gp = T["gaps"]; ln = [2 if len(t) > 52 else 1 for _, t in gp]; unit = (h1 - I(0.8)) / max(1, sum(ln) + 0.45 * len(gp)); unit = min(unit, I(0.2)); y = top + I(0.7)
    for (code, tx), l in zip(gp, ln):
        gh = unit * (l + 0.45)
        d._rect(s, xs[2] + I(0.2), y + I(0.01), I(0.4), I(0.22), fill=C["soft"] if not dk else P["d_line"], radius=I(0.06))
        d._text(s, xs[2] + I(0.2), y + I(0.01), I(0.4), I(0.22), code, 10, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, xs[2] + I(0.72), y, ws[2] - I(0.9), gh, tx, 10, C["text"], anchor=MSO_ANCHOR.TOP, line_spacing=1.05)
        y += gh
    y2 = top + h1 + g; h2 = bot - y2; wl = w1 * 0.36; wr = w1 - wl
    _ecard(c, s, M, y2, wl, h2); _ecard(c, s, M + wl + g, y2, wr + g * 0 - g + g, h2) if False else _ecard(c, s, M + wl + g, y2, CONTENT_W - wl - g, h2)
    _ctitle(c, s, M + I(0.2), y2 + I(0.12), wl - I(0.4), "Progress", "circle-check")
    dn = T.get("done") or ["No completed actions yet"]
    for i, t in enumerate(dn[:4]):
        yy = y2 + I(0.62) + i * I(0.42)
        if T.get("done"): c.icon(s, "circle-check", M + I(0.2), yy + I(0.02), I(0.2), P["ask"] if not dk else C["eb"])
        d._text(s, M + (I(0.5) if T.get("done") else I(0.2)), yy, wl - I(0.7), I(0.4), t, 10, C["text"] if T.get("done") else C["text3"], line_spacing=1.05)
    nx = M + wl + g; nw = CONTENT_W - wl - g
    _ctitle(c, s, nx + I(0.2), y2 + I(0.12), nw - I(0.4), "Next actions", "arrow-right")
    rows = T["next"]; rh = min(I(0.4), (h2 - I(0.65)) / max(1, len(rows)))
    for i, (a, st, dt) in enumerate(rows):
        yy = y2 + I(0.62) + i * rh
        if i: d._rect(s, nx + I(0.2), yy - I(0.02), nw - I(0.4), I(0.01), fill=C["line"])
        d._text(s, nx + I(0.2), yy, nw * 0.62, rh, a, 10, C["text"], anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        d._text(s, nx + nw * 0.68, yy, nw * 0.15, rh, st, 10, C["eb"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, nx + nw * 0.84, yy, nw * 0.14, rh, dt, 10, C["text3"], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)

def ref_next_table(c, s):
    """Row table 'where each item goes next'. T: eyebrow, title, cols=[3 labels], rows=[(name, progress, next)]."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    _ehead(c, s, T["eyebrow"], T["title"], T.get("meta")); _efoot(c, s)
    rows = T["rows"]; top = I(1.9); hh = I(0.3); rh = min(I(0.6), (I(6.0) - top - hh - I(0.1)) / len(rows))
    x1, x2, x3 = M + I(0.2), M + I(3.9), M + I(8.0); w1, w2, w3 = I(3.5), I(4.0), CONTENT_W - I(8.2)
    for x, w, lab in ((x1, w1, T["cols"][0]), (x2, w2, T["cols"][1]), (x3, w3, T["cols"][2])): d._text(s, x, top, w, hh, lab, 10, C["text3"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
    for i, (a, b, n) in enumerate(rows):
        y = top + hh + I(0.05) + i * rh
        _ecard(c, s, M, y, CONTENT_W, rh - I(0.08))
        d._text(s, x1, y, w1, rh - I(0.08), a, 11, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        d._text(s, x2, y, w2, rh - I(0.08), b, 10, C["text2"], anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        d._text(s, x3, y, w3, rh - I(0.08), n, 10, C["text2"], anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)


# ============================================================ reference set 2 (2026-12-08): four more forms, additions only
# Gantt plan, SWOT, side panel, icon-top cards. Drawn in the D&I system.
def gantt(c, s):
    """Month-by-month plan. T: section, title, source, months=[12 labels], rows=[(workstream, [(start, end, label)])] (0-based month index, end inclusive),
    milestones=[(month_pos, label)] (pos may be fractional, e.g. 2.5 = mid-March), now=month index (optional, highlights bars that contain it)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T.get("source"))
    mo = T["months"]; rows = T["rows"]; ms = T.get("milestones") or []; now = T.get("now")
    lw = I(2.5); gx = M + lw; gw = CONTENT_W - lw; cw = gw / len(mo); top = I(1.85); hh = I(0.4)
    bot = I(6.1) - (I(0.75) if ms else 0); rh = min(I(0.75), (bot - top - hh) / len(rows))
    d._rect(s, gx, top, gw, hh, fill=C["soft"] if not dk else P["d_card"], radius=I(0.08))
    for i, m in enumerate(mo):
        hi = now is not None and i == now
        d._text(s, gx + i * cw, top, cw, hh, m, 10, C["eb"] if hi else C["text2"], bold=hi, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    gy = top + hh + I(0.08); gh = rh * len(rows)
    for i in range(1, len(mo)):
        d._rect(s, gx + i * cw, gy, I(0.01), gh, fill=C["line"] if not dk else P["d_line"])
    if now is not None:
        nx = gx + (now + 0.5) * cw
        d._rect(s, nx - I(0.008), gy - I(0.05), I(0.016), gh + I(0.05), fill=C["eb"])
    for r, (ws, bars) in enumerate(rows):
        y = gy + r * rh
        if r: d._rect(s, M, y, CONTENT_W, I(0.01), fill=C["line"] if not dk else P["d_line"])
        d._text(s, M, y, lw - I(0.15), rh, ws, 12, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0, space_after=0)
        for a, b, lab in bars:
            live = now is not None and a <= now <= b
            bx = gx + a * cw + I(0.05); bw = (b - a + 1) * cw - I(0.1); bh = min(I(0.38), rh - I(0.2)); by = y + (rh - bh) / 2
            if not dk: fill, tc, ln = (P["ask"], "#FFFFFF", None) if live else (P["g1"], C["text"], None)
            else: fill, tc, ln = (P["acc_d"], P["d_bg"], None) if live else (P["d_card"], "#FFFFFF", P["d_line"])
            d._rect(s, bx, by, bw, bh, fill=fill, line=ln, radius=bh / 2)
            if I(0.064) * len(lab) + I(0.2) < bw: d._text(s, bx + I(0.1), by, bw - I(0.2), bh, lab, 10, tc, bold=live, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    if ms:
        my = gy + gh + I(0.2)
        d._text(s, M, my, lw - I(0.15), I(0.5), "Milestones", 11, C["text3"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        d._rect(s, gx, my + I(0.25), gw, I(0.012), fill=C["line"] if not dk else P["d_line"])
        for pos, lab in ms:
            x = gx + (pos + 0.5) * cw
            _shape(s, MSO_SHAPE.DIAMOND, c.X(x - I(0.1), I(0.2)), my + I(0.15), I(0.2), I(0.2), P["ask"] if not dk else C["eb"])
            d._text(s, x - I(0.9), my + I(0.38), I(1.8), I(0.3), lab, 10, C["text2"], align=PP_ALIGN.CENTER, space_after=0)

def swot(c, s):
    """SWOT in a 2x2: helpful left, harmful right; internal top, external bottom. T: section, title, source,
    quads=[(name, [points])] x4 in the order Strengths, Weaknesses, Opportunities, Threats."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T.get("source"))
    ax = I(0.45); top = I(2.15); g = I(0.2); bot = I(6.1)
    cw = (CONTENT_W - ax - g) / 2; ch = (bot - top - g) / 2
    for j, lab in enumerate(("Helpful", "Harmful")):
        d._text(s, M + ax + j * (cw + g), I(1.8), cw, I(0.3), lab.upper(), 10, C["text3"], bold=True, align=PP_ALIGN.CENTER)
    for i, lab in enumerate(("Internal", "External")):
        tb = d._text(s, M - ch / 2 + ax / 2 - I(0.15), top + i * (ch + g) + ch / 2 - I(0.15), ch, I(0.3), lab.upper(), 10, C["text3"], bold=True, align=PP_ALIGN.CENTER)
        tb.rotation = -90
    good = P["ask"] if not dk else C["eb"]; bad = C["text3"]
    for k, (name, pts) in enumerate(T["quads"]):
        r, col = divmod(k, 2); x = M + ax + col * (cw + g); y = top + r * (ch + g)
        _ecard(c, s, x, y, cw, ch)
        d._rect(s, x + I(0.25), y, I(0.9), I(0.06), fill=good if col == 0 else bad)
        d._text(s, x + cw - I(1.35), y + I(0.05), I(1.1), I(1.1), name[0], 54, C["soft"] if not dk else P["d_line"], bold=True, align=PP_ALIGN.RIGHT, space_after=0)
        d._text(s, x + I(0.25), y + I(0.22), cw - I(1.6), I(0.4), name, 16, good if col == 0 else C["text"], bold=True)
        d._text(s, x + I(0.25), y + I(0.72), cw - I(1.3), ch - I(0.85), pts, 12, C["text2"], bullets=True, line_spacing=1.15, space_after=4)

def side_panel(c, s):
    """Section number, title and lead in a tinted panel at the start side; rows of checks at the end side.
    T: number ('01'), title, lead, rows=[(tag, name, body)] 3-6, note (optional line under the rows)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    pw = I(4.3)
    d._rect(s, 0, 0, pw, H, fill=C["soft"] if not dk else P["d_card"])
    d._text(s, M, I(0.7), I(1.5), I(0.4), "→ " + T["number"], 16, C["eb"], bold=True)
    title(d, s, M, I(1.2), pw - M - I(0.4), I(1.6), T["title"], 28, C["text"], lines=1.05)
    d._text(s, M, I(2.9), pw - M - I(0.4), I(2.5), T["lead"], 14, C["text2"], line_spacing=1.25)
    d._logo(s, C["logo"], M, H - I(0.6), I(0.26))
    n = d.prs.slides.index(s) + 1
    d._text(s, W - M - I(1), H - I(0.6), I(1), I(0.3), f"{n:02d}", 12, C["eb"], bold=True, align=PP_ALIGN.LEFT if c.rtl else PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    x = pw + I(0.5); w = W - x - M; rows = T["rows"]; top = I(0.8); bot = I(6.4) - (I(0.6) if T.get("note") else 0)
    rh = (bot - top) / len(rows)
    for i, (tag, nm, body) in enumerate(rows):
        y = top + i * rh
        if i: d._rect(s, x, y, w, I(0.01), fill=C["line"] if not dk else P["d_line"])
        d._rect(s, x, y + I(0.2), I(1.0), I(0.3), fill=P["ask"] if not dk else P["acc"], radius=I(0.15))
        d._text(s, x, y + I(0.2), I(1.0), I(0.3), tag, 10, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        d._text(s, x + I(1.25), y + I(0.15), I(2.6), rh - I(0.2), nm, 14, C["text"], bold=True, line_spacing=1.05)
        d._text(s, x + I(4.0), y + I(0.15), w - I(4.0), rh - I(0.2), body, 12, C["text2"], line_spacing=1.15)
    if T.get("note"):
        d._rect(s, x, bot + I(0.1), w, I(0.5), fill=C["soft"] if not dk else P["d_card"], radius=I(0.1))
        c.icon(s, "circle-check", x + I(0.15), bot + I(0.22), I(0.26), C["eb"])
        d._text(s, x + I(0.55), bot + I(0.1), w - I(0.7), I(0.5), T["note"], 12, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
    d.n_content = getattr(d, "n_content", 0) + 1

def icon_cards(c, s):
    """3-4 cards, each with its icon in a solid circle sitting on the card's top edge. One card may be the hero.
    T: section, title, source, cards=[(icon, name, body)], hi (index, optional), callout (label, text) optional."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T.get("source"))
    cs = T["cards"]; n = len(cs); g = I(0.3); cw = (CONTENT_W - g * (n - 1)) / n
    top = I(2.45); bot = _cb(c, s, T, I(6.15)); ch = bot - top; ic = I(0.8)
    for i, (icn, nm, body) in enumerate(cs):
        x = M + i * (cw + g); hi = i == T.get("hi", -1)
        _ecard(c, s, x, top, cw, ch, hero=hi)
        cx = x + cw / 2 - ic / 2
        d._rect(s, cx - I(0.07), top - ic / 2 - I(0.07), ic + I(0.14), ic + I(0.14), fill=C["bg"], radius=(ic + I(0.14)) / 2)
        d._rect(s, cx, top - ic / 2, ic, ic, fill=("#FFFFFF" if hi else (P["ask"] if not dk else P["acc"])), radius=ic / 2)
        c.icon(s, icn, cx + ic * 0.27, top - ic / 2 + ic * 0.27, ic * 0.46, P["ask"] if hi else "#FFFFFF")
        d._text(s, x + I(0.25), top + ic / 2 + I(0.2), cw - I(0.5), I(0.6), nm, 16, "#FFFFFF" if hi else C["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.05)
        d._rect(s, x + cw / 2 - I(0.25), top + ic / 2 + I(0.85), I(0.5), I(0.03), fill=P["g1"] if hi or dk else P["acc"])
        d._text(s, x + I(0.3), top + ic / 2 + I(1.05), cw - I(0.6), ch - ic / 2 - I(1.2), body, 12, (P["d_text2"] if not dk else "#FFFFFF") if hi else C["text2"], align=PP_ALIGN.CENTER, line_spacing=1.2)

LAYOUTS = {
    "gantt": gantt, "swot": swot, "side_panel": side_panel, "icon_cards": icon_cards,
    "ref_cards": ref_cards, "ref_hero_stat": ref_hero_stat, "ref_tiles": ref_tiles, "ref_usecase": ref_usecase, "ref_next_table": ref_next_table,
    "agenda_toc": agenda_toc,
    "checklist_steps": checklist_steps, "checklist_lanes": checklist_lanes,
    "maturity_matrix": maturity_matrix,"agenda_i": agenda_i, "agenda_grid": agenda_grid, "kpi_illu": kpi_illu, "before_after_big": before_after_big, "charts3": charts3, "statement_status": statement_status, "persona_row": persona_row, "dashboard": dashboard, "dash_insight": dash_insight, "risk_spectrum": risk_spectrum, "product_rows": product_rows, "list_columns": list_columns, "lead_flow": lead_flow, "numbered_points": numbered_points, "key_numbers": key_numbers, "i_layers": i_layers, "i_stairs": i_stairs, "timeline_i": timeline_i, "i_overlap": i_overlap,"nested_circles": nested_circles, "timeline_pills": timeline_pills, "stat_stack": stat_stack, "venn2": venn2,"arrow_steps": arrow_steps, "funnel_bars": funnel_bars, "layer_stack": layer_stack, "hub_cards": hub_cards, "cycle4": cycle4}
