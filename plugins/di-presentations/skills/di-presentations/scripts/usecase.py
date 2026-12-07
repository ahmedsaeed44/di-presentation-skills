"""Use-case one-pager ("use_case" layout) — the D&I status-dashboard slide, one per AI use case.

Anatomy (matches the RBG/AI alignment decks):
  title (use-case name) + optional headline · "Prediction details" strip top-end (date, records, …)
  one or more tabbed panels (vertical tab with the use-case / section name) holding rows of blocks
  bottom: Progress | Next actions table · Source · footer (logo, classification · number)

Blocks (content keys in references/layouts.md): kpis · funnel · chart · donut · text · facts · pills · before_after · table.
Everything is drawn with the library primitives and the brand palette; charts are native and editable.
"""
from pptx.enum.chart import XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Pt
from di_deck import W, H, M, CONTENT_W, Inches, qn, rgb
from devices import I_glyph, I_RATIO

I = Inches
GAP = I(0.15)       # between blocks and rows
PAD = I(0.14)       # card padding
TAB_W = I(0.42)     # vertical tab width
PANEL_X = M + I(0.3)
PANEL_W = W - M - PANEL_X
INNER_X = M + I(0.65)             # content starts right of the tab
INNER_W = W - M - I(0.25) - INNER_X


def _rot_text(c, s, cx, cy, w, h, text, size, color):
    """Text rotated 270° (reads bottom → top), centred on (cx, cy); w/h are the box size before rotation."""
    tb = c.d._text(s, cx - w / 2, cy - h / 2, w, h, text, size, color, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, mirror=False)
    tb.rotation = 90 if c.rtl else 270
    return tb


def _calm(c):
    """Calm treatment: neutral surfaces + hairlines, colour only on text, thin bars and data. Set d.calm = True or T['calm']."""
    return bool(getattr(c.d, "calm", False) or c.T.get("calm"))


def _card(c, s, x, y, w, h, tint=False):
    d, C, P = c.d, c.C, c.P
    if tint:   # one light-tinted card for the block that carries the message (block key: tint=True)
        return d._rect(s, x, y, w, h, fill=C["soft"] if not c.dk else d.t["tint_soft"], radius=I(0.12))
    return d._rect(s, x, y, w, h, fill=C["card"] if not c.dk else P["d_card"], line=None if c.dk else C["line"], radius=I(0.12))


def _head(c, s, x, y, w, text):
    if not text: return y
    c.d._text(s, x, y, w, I(0.26), text, 11, c.C["text2"], bold=True)
    return y + I(0.28)


# ------------------------------------------------------------------ blocks
def b_kpis(c, s, b, x, y, w, h):
    """items: [(value, label)] or [(value, label, icon)] · cols (default 2) · hero (index drawn in the accent colour)."""
    d, C, P = c.d, c.C, c.P
    items = b["items"]; cols = b.get("cols", 2 if len(items) > 2 else len(items)); rows = -(-len(items) // cols)
    y0 = _head(c, s, x, y, w, b.get("title")); g = I(0.12)
    tw = (w - (cols - 1) * g) / cols; th = min(I(1.0), (y + h - y0 - (rows - 1) * g) / rows)
    big = 22 if th >= I(0.95) else (18 if th >= I(0.7) else 15)
    for i, it in enumerate(items):
        val, lab, icon = (tuple(it) + (None,))[:3]
        tx = x + (i % cols) * (tw + g); ty = y0 + (i // cols) * (th + g); hero = i == b.get("hero", -1)
        d._rect(s, tx, ty, tw, th, fill=(P["ask"] if not c.dk else P["acc"]) if hero else C["soft"], radius=I(0.1))
        vcol = "#FFFFFF" if hero else C["eb"]; lcol = "#FFFFFF" if hero else C["text2"]
        off = 0; size = big
        if icon and hasattr(c, "chip"):
            csz = min(I(0.4), th * 0.42); c.chip(s, icon, tx + I(0.12), ty + I(0.08), csz, on_dark=hero); off = csz + I(0.08)
        avail = tw - I(0.24) - off
        while size > 13 and len(str(val)) * size * 0.62 / 72 * 914400 > avail: size -= 1   # keep the value on one line
        d._text(s, tx + I(0.12) + off, ty + I(0.05), tw - I(0.24) - off, th * 0.5, val, size, vcol, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, tx + I(0.12), ty + th * 0.57, tw - I(0.24), th * 0.4, lab, 10, lcol, line_spacing=1.1)


def b_funnel(c, s, b, x, y, w, h):
    """steps: [(label, value)] top → bottom; the funnel takes the start 58% of the width, labels sit beside each step."""
    d, C, P = c.d, c.C, c.P
    steps = b["steps"]; n = len(steps); y0 = _head(c, s, x, y, w, b.get("title"))
    shades = c.d.t["seq"]
    fw0 = w * 0.58; sh = (y + h - y0 - (n - 1) * I(0.05)) / n
    for i, (lab, val) in enumerate(steps):
        fw = fw0 * (1 - 0.16 * i); fx = x + (fw0 - fw) / 2; fy = y0 + i * (sh + I(0.05))
        shp = s.shapes.add_shape(MSO_SHAPE.FLOWCHART_MANUAL_OPERATION, int(c.X(fx, fw)), int(fy), int(fw), int(sh))
        shp.fill.solid(); shp.fill.fore_color.rgb = rgb(shades[min(4, 1 + i)])
        shp.line.fill.background(); shp.shadow.inherit = False
        st = shp._element.find(qn("p:style"))
        if st is not None: shp._element.remove(st)
        d._text(s, fx, fy, fw, sh, val, 14 if sh >= I(0.42) else 11, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, x + fw0 + I(0.12), fy, w - fw0 - I(0.12), sh, lab, 10, C["text2"], anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1)


def b_chart(c, s, b, x, y, w, h):
    """kind bar | column_stacked | line | donut (drawn as a pie with outside labels in a card) · categories · series {name: values} · unit · labels (bool) · legend (bool)."""
    y0 = _head(c, s, x, y, w, b.get("title"))
    c.d.chart_at(s, x, y0, w, y + h - y0, b["categories"], b["series"], kind=b.get("kind", "bar"), unit=b.get("unit"),
                 labels=b.get("labels"), legend=b.get("legend"),   # None = chart_at decides (donut/pie labels on; legend only for multi-series)
                 font=b.get("font", 10), axis=b.get("axis", not (b.get("labels") and b.get("kind", "bar") != "line")),
                 bg=c.C["card"] if not c.dk else c.P["d_card"])


def b_text(c, s, b, x, y, w, h):
    """body: str or [str] · bullets (bool) · size."""
    y0 = _head(c, s, x, y, w, b.get("title"))
    if b.get("icon") and hasattr(c, "chip"):
        csz = I(0.62); c.chip(s, b["icon"], x + (w - csz if c.rtl else 0), y0 + I(0.05), csz); w -= csz + I(0.2)
        if not c.rtl: x += csz + I(0.2)
    c.d._text(s, x, y0, w, y + h - y0, b["body"], b.get("size", 11), c.C["text"], bullets=b.get("bullets", isinstance(b["body"], list)),
              line_spacing=1.25, space_after=4)


def b_facts(c, s, b, x, y, w, h):
    """items: [(label, value)] as a two-column list with hairlines."""
    d, C = c.d, c.C
    y0 = _head(c, s, x, y, w, b.get("title")); n = len(b["items"]); rh = max(I(0.24), min(I(0.36), (y + h - y0) / n))
    for i, (k, v) in enumerate(b["items"]):
        ry = y0 + i * rh
        d._text(s, x, ry, w * 0.62, rh, k, 10, C["text2"], anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, x + w * 0.62, ry, w * 0.38, rh, v, 11, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.LEFT if c.rtl else PP_ALIGN.RIGHT)
        if i < n - 1: c.hr(s, x, ry + rh - I(0.01), w, C["line"])


def b_pills(c, s, b, x, y, w, h):
    """items: [str] or [(text, tone)] tone green|amber|red|neutral · stacked rounded chips."""
    d, C, ST, P = c.d, c.C, c.ST, c.P
    y0 = _head(c, s, x, y, w, b.get("title")); items = b["items"]; n = len(items); g = I(0.1)
    ph = min(I(0.42), (y + h - y0 - (n - 1) * g) / n)
    for i, it in enumerate(items):
        text, tone = (it, "neutral") if isinstance(it, str) else it
        py = y0 + i * (ph + g)
        if tone == "neutral":
            d._rect(s, x, py, w, ph, fill=C["card"] if not c.dk else P["d_card"], line=C["acc"], radius=ph / 2)
            col = C["text"]
        else:
            d._rect(s, x, py, w, ph, fill=ST[tone + "_bg"], radius=ph / 2); col = ST[tone]
        d._text(s, x + I(0.15), py, w - I(0.3), ph, text, 10, col, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def b_before_after(c, s, b, x, y, w, h):
    """before (value, label) · after (value, label) · result (value, label): two discs, an arrow, a result ring."""
    d, C, P = c.d, c.C, c.P
    y0 = _head(c, s, x, y, w, b.get("title")); ah = y + h - y0
    dia = min(I(1.15), ah - I(0.45)); cy = y0 + (ah - I(0.4)) / 2
    bx = x + w * 0.12; ax = x + w * 0.42; rx = x + w * 0.74
    for (val, lab), cx, fill, tcol in ((b["before"], bx, P["ask"] if not c.dk else P["d_card"], "#FFFFFF"), (b["after"], ax, C["acc"], "#FFFFFF")):
        c.dot(s, cx - dia / 2, cy - dia / 2, dia, fill)
        d._text(s, cx - dia / 2, cy - dia / 2, dia, dia, val, 18, tcol, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, cx - dia / 2 - I(0.2), cy + dia / 2 + I(0.04), dia + I(0.4), I(0.3), lab, 10, C["text2"], align=PP_ALIGN.CENTER)
    c.icon(s, "arrow-right", (bx + ax) / 2 - I(0.14), cy - I(0.14), I(0.28), C["acc"])
    rd = min(I(1.5), ah - I(0.2))
    c.dot(s, rx - rd / 2, cy - rd / 2, rd, P["ask"] if not c.dk else P["acc"])
    c.dot(s, rx - rd / 2 + I(0.08), cy - rd / 2 + I(0.08), rd - I(0.16), C["card"] if not c.dk else P["d_bg"])
    d._text(s, rx - rd / 2, cy - rd / 2 + I(0.1), rd, rd * 0.55, b["result"][0], 20, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    d._text(s, rx - rd / 2 + I(0.1), cy + rd * 0.12, rd - I(0.2), rd * 0.3, b["result"][1], 9, C["text2"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.TOP)


def b_table(c, s, b, x, y, w, h):
    """cols [str] · rows [[str]] · numeric (col idx tuple) · widths (weights) · a compact table on the card."""
    d, C, P = c.d, c.C, c.P
    y0 = _head(c, s, x, y, w, b.get("title")); cols = b["cols"]; rows = b["rows"]; nc = len(cols)
    wt = b.get("widths", [1] * nc); tot = sum(wt); xs = [x]
    for k in wt: xs.append(xs[-1] + w * k / tot)
    rh = max(I(0.3), min(I(0.5), (y + h - y0) / (len(rows) + 1))); num = set(b.get("numeric", range(1, nc)))
    d._rect(s, x, y0, w, rh, fill=P["ask"] if not c.dk else P["acc"], radius=I(0.06))
    for j, hd in enumerate(cols):
        al = PP_ALIGN.CENTER
        d._text(s, xs[j] + I(0.08), y0, xs[j + 1] - xs[j] - I(0.16), rh, hd, 10, "#FFFFFF", bold=True, align=al, anchor=MSO_ANCHOR.MIDDLE)
    for r, row in enumerate(rows):
        ry = y0 + (r + 1) * rh; strong = b.get("strong_last") and r == len(rows) - 1
        for j, val in enumerate(row):
            al = (PP_ALIGN.LEFT if c.rtl else PP_ALIGN.RIGHT) if j in num else (PP_ALIGN.RIGHT if c.rtl else PP_ALIGN.LEFT)
            col = C["text"]
            if j in num and j >= nc - 2 and r < len(rows): col = c.ST["green"] if b.get("growth") else C["text"]
            d._text(s, xs[j] + I(0.08), ry, xs[j + 1] - xs[j] - I(0.16), rh, str(val), 10, col, bold=(j == 0 or strong), align=al, anchor=MSO_ANCHOR.MIDDLE)
        c.hr(s, x, ry + rh - I(0.01), w, C["line"])


def b_scale(c, s, b, x, y, w, h):
    """Ordinal ratings as segmented bars. items: [(label, value, max)] or [(label, value, max, caption)]; lit segments = value."""
    d, C, P = c.d, c.C, c.P
    y0 = _head(c, s, x, y, w, b.get("title")); items = b["items"]; n = len(items)
    rh = min(I(0.85), (y + h - y0) / n)
    for i, it in enumerate(items):
        lab, val, mx = it[:3]; cap = it[3] if len(it) > 3 else f"{val} of {mx}"
        ry = y0 + i * rh
        d._text(s, x, ry, w * 0.72, I(0.26), lab, 10, C["text2"], bold=True)
        d._text(s, x + w * 0.7, ry, w * 0.3, I(0.26), cap, 10, C["text"], bold=True, align=PP_ALIGN.LEFT if c.rtl else PP_ALIGN.RIGHT)
        g = I(0.05); sw_ = (w - g * (mx - 1)) / mx; sy = ry + I(0.3)
        for k in range(mx):
            sx = x + k * (sw_ + g) if not c.rtl else x + w - (k + 1) * sw_ - k * g
            d._rect(s, sx, sy, sw_, I(0.16), fill=(P["ask"] if not c.dk else C["eb"]) if k < val else C["line"], radius=I(0.05))


def b_gaps(c, s, b, x, y, w, h):
    """Coded findings. items: [(code, text)]; the code sits in a badge, the text wraps beside it."""
    d, C, P = c.d, c.C, c.P
    y0 = _head(c, s, x, y, w, b.get("title")); items = b["items"]; bw_ = I(0.42); cpl = max(20, int((w - bw_ - I(0.15)) / I(1) * 9.5))
    lines = [-(-len(t) // cpl) for _, t in items]; unit = (y + h - y0) / max(1, sum(max(1, l) for l in lines) + 0.55 * len(items))
    unit = min(unit, I(0.21)); ry = y0
    for (code, text), l in zip(items, lines):
        rh = unit * (max(1, l) + 0.55)
        calm = _calm(c)
        d._rect(s, x, ry + I(0.02), bw_, min(I(0.26), rh - I(0.04)), fill=(C["soft"] if not c.dk else P["d_card"]) if calm else (P["ask"] if not c.dk else P["acc"]), line=(C["line"] if calm else None), radius=I(0.06))
        d._text(s, x, ry + I(0.02), bw_, min(I(0.26), rh - I(0.04)), code, 10, C["eb"] if calm else "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, x + bw_ + I(0.12), ry, w - bw_ - I(0.12), rh, text, 10, C["text"], anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1)
        ry += rh


BLOCKS = {"kpis": b_kpis, "funnel": b_funnel, "chart": b_chart, "text": b_text, "facts": b_facts, "pills": b_pills,
          "before_after": b_before_after, "scale": b_scale, "gaps": b_gaps, "table": b_table}


# ------------------------------------------------------------------ the slide
def use_case(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    rtl = c.rtl
    if hasattr(c, "pattern"): c.pattern(s)          # v2 canvas pattern, top-end corner, behind everything
    # --- title + headline
    d._text(s, M, I(0.38), W - 2 * M - I(7.4) - I(0.2), I(0.9), T["title"], 20, C["eb"], bold=True, anchor=MSO_ANCHOR.TOP)
    if T.get("headline"):
        d._text(s, M, I(0.88), W - 2 * M - I(7.4) - I(0.2), I(0.6), T["headline"], 11, C["text2"], line_spacing=1.15)
    # --- prediction details strip (top end)
    det = T.get("details") or []
    if det:
        sw = min(I(7.4), I(2.5) * len(det)); sx = W - M - sw; cw = sw / len(det); hh = I(0.32); vh = I(0.62)
        if _calm(c):
            d._rect(s, sx, I(0.4), sw, hh + vh + I(0.03), fill=C["card"] if not dk else P["d_card"], line=None if dk else C["line"], radius=I(0.1))
        for j, (k, v) in enumerate(det):
            cx = sx + j * cw
            if _calm(c):
                if j: d._rect(s, cx, I(0.5), I(0.012), hh + vh - I(0.18), fill=C["line"])
                d._text(s, cx + I(0.1), I(0.46), cw - I(0.2), I(0.26), k, 10, C["text3"], bold=True, line_spacing=1.0)
                d._text(s, cx + I(0.1), I(0.72), cw - I(0.2), I(0.3), v, 11, C["text"], bold=True, line_spacing=1.05)
                continue
            d._rect(s, cx + I(0.02), I(0.4), cw - I(0.04), hh, fill=C["acc"] if not dk else P["acc"], radius=I(0.05))
            d._text(s, cx + I(0.05), I(0.4), cw - I(0.1), hh, k, 10, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
            d._rect(s, cx + I(0.02), I(0.4) + hh + I(0.03), cw - I(0.04), vh, fill=C["soft"] if not dk else P["d_card"], radius=I(0.05))
            d._text(s, cx + I(0.05), I(0.4) + hh + I(0.03), cw - I(0.1), vh, v, 10, C["text"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1)
    # --- unit chip ("Retail Banking")
    top = I(1.62)
    if T.get("unit"):
        d._rect(s, M + I(0.45), top - I(0.17), I(2.9), I(0.34), fill=C["soft"] if not dk else P["d_card"], radius=I(0.1))
        d._text(s, M + I(0.6), top - I(0.17), I(2.7), I(0.34), T["unit"], 11, C["eb"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
    # --- panels
    has_pn = bool(T.get("progress") or T.get("next"))
    def _ln(items):
        items = items if isinstance(items, list) else [items]
        return sum(-(-len(t) // 62) for t in items)
    pn_lines = max(_ln(T.get("progress", [])), _ln(T.get("next", [])), 2) if has_pn else 0
    bh_pn = max(I(0.78), I(0.14) + I(0.19) * pn_lines)
    bottom = (I(6.4) - I(0.42) - bh_pn) if has_pn else I(6.3)
    panels = T.get("panels") or [dict(tab=T.get("tab", T["title"]), overview=T.get("overview"), rows=T["rows"])]
    tot = sum(p.get("h", 1) for p in panels); py = top + I(0.1); avail = bottom - py - GAP * (len(panels) - 1)
    for p in panels:
        ph = avail * p.get("h", 1) / tot
        if _calm(c):
            d._rect(s, M, py, TAB_W - I(0.12), ph, fill=C["soft"] if not dk else P["d_card"], radius=I(0.1))
            d._rect(s, M if not rtl else W - M - I(0.05), py + I(0.12), I(0.05), ph - I(0.24), fill=P["ask"] if not dk else P["acc"], radius=I(0.02))
            ih = I(0.3); tw_ = TAB_W - I(0.12); ix = (M if not rtl else W - M - tw_) + (tw_ - ih * I_RATIO) / 2
            I_glyph(s, ix, py + I(0.16), ih, fill=P["ask"] if not dk else P["acc"])      # the Alinma I, never mirrored, logo proportions
            _rot_text(c, s, M + tw_ / 2 if not rtl else W - M - tw_ / 2, py + I(0.16) + ih + (ph - ih - I(0.2)) / 2, ph - ih - I(0.4), TAB_W, p.get("tab", ""), 11, C["eb"])
        else:
            d._rect(s, PANEL_X, py, PANEL_W, ph, fill=C["soft"] if not dk else d.t["tint_soft"], radius=I(0.25))
            d._rect(s, M, py, TAB_W, ph, fill=P["ask"] if not dk else P["acc"], radius=I(0.16))
            _rot_text(c, s, M + TAB_W / 2 if not rtl else W - M - TAB_W / 2, py + ph / 2, ph - I(0.3), TAB_W, p.get("tab", ""), 11, "#FFFFFF")
        iy = py + I(0.18); ib = py + ph - I(0.18)
        if p.get("overview"):
            d._text(s, INNER_X, iy, INNER_W, I(0.5), p["overview"], 11, C["text"], line_spacing=1.25)
            iy += I(0.55)
        rows = p["rows"]; rt = sum(r.get("h", 1) if isinstance(r, dict) else 1 for r in rows)
        ravail = ib - iy - GAP * (len(rows) - 1); ry = iy
        for r in rows:
            blocks = r["blocks"] if isinstance(r, dict) else r; rh = ravail * (r.get("h", 1) if isinstance(r, dict) else 1) / rt
            bt = sum(b.get("w", 1) for b in blocks); bavail = INNER_W - GAP * (len(blocks) - 1); bx = INNER_X
            for b in blocks:
                bw = bavail * b.get("w", 1) / bt
                if b["type"] not in BLOCKS: raise ValueError(f"unknown block '{b['type']}' — options: {', '.join(BLOCKS)}")
                if not b.get("bare"): _card(c, s, bx, ry, bw, rh, tint=b.get("tint", False))
                BLOCKS[b["type"]](c, s, b, bx + PAD, ry + PAD, bw - 2 * PAD, rh - 2 * PAD)
                bx += bw + GAP
            ry += rh + GAP
        py += ph + GAP
    # --- progress | next actions
    if has_pn:
        ty = bottom + I(0.12); hh = I(0.3); bh = bh_pn; half = CONTENT_W / 2
        for j, (hd, body) in enumerate(((T.get("progress_label", "التقدم" if rtl else "Progress"), T.get("progress", [])),
                                        (T.get("next_label", "الخطوات التالية" if rtl else "Next actions"), T.get("next", [])))):
            x = M + j * half
            if _calm(c):
                d._text(s, x + I(0.25), ty, half - I(0.5), hh, hd, 11, C["eb"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
                d._rect(s, x + (I(0.03) if j else 0), ty + hh - I(0.02), half - I(0.03), I(0.02), fill=P["ask"] if not dk else P["acc"])
            else:
                d._rect(s, x + (I(0.03) if j else 0), ty, half - I(0.03), hh, fill=P["ask"] if not dk else P["acc"])
                d._text(s, x, ty, half, hh, hd, 11, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            d._rect(s, x + (I(0.03) if j else 0), ty + hh, half - I(0.03), bh, fill=None if _calm(c) else (C["card"] if not dk else P["d_card"]), line=None if (dk or _calm(c)) else C["line"])
            items = body if isinstance(body, list) else [body]
            d._text(s, x + I(0.25), ty + hh + I(0.1), half - I(0.5), bh - I(0.15), items, 10, C["text"], bullets=len(items) > 1, line_spacing=1.2, space_after=3)
    # --- source + footer
    if T.get("source"): d._text(s, M, H - I(0.98), CONTENT_W, I(0.3), T["source"], 10, C["text3"])
    fy = H - I(0.55)
    d._rect(s, M, fy - I(0.12), CONTENT_W, I(0.012), fill=C["line"])
    d._logo(s, C["logo"], M, fy, I(0.26))
    right = f"{d.classification}   ·   {d.n}" if d.classification else str(d.n)
    d._text(s, W - M - I(4), fy, I(4), I(0.3), right, 10, C["text3"], align=PP_ALIGN.LEFT if rtl else PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    d._text(s, M + I(1.0), fy, I(5), I(0.3), d.footer_text, 10, C["text3"], anchor=MSO_ANCHOR.MIDDLE)
