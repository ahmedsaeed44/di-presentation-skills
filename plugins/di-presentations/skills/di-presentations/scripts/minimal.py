"""Minimal style for di-presentations: flat canvas, eyebrow + title, hairline cards, small line icons, no illustration or pattern.
Reference: Ahmed's 'Super Interface' deck (2026-12-01). Use with a Deck made with style="signature" (tokens/mirroring); never mix with signature slides in one deck."""
from di_deck import W, H, M, CONTENT_W, Inches, PP_ALIGN, MSO_ANCHOR
from devices import PAL, mode_colors, track
from layouts import Ctx
I = Inches
DARK_BG = {"corporate": "#1C1B33", "retail": "#00182A"}
DARK_TILE = {"corporate": "#2A2850", "retail": "#0B2C44"}
DARK_LINE = {"corporate": "#3D3A6E", "retail": "#1E4663"}
LIGHT_BG = "#F7F7FB"; CARD_LINE = "#E6E5F0"

def _ctx(d): return Ctx(d, {})

def _head(d, s, eyebrow, title_, dark=False, size=30):
    P = PAL[d.theme]; col = "#FFFFFF" if dark else "#14142B"
    track(d._text(s, M, I(0.62), CONTENT_W, I(0.3), eyebrow.upper(), 10.5, "#BBBBF2" if dark else P["brand"], bold=True), 150)
    track(d._text(s, M, I(0.98), CONTENT_W, I(1.0), title_, size, col, bold=True, line_spacing=1.1), -int(size * 2))

def cover(d, eyebrow, title_, subtitle, icons):
    """Dark flat cover with a 3x3 tile grid of D&I icons (one tile highlighted)."""
    P = PAL[d.theme]; c = _ctx(d); s = d._slide(DARK_BG[d.theme])
    track(d._text(s, M, I(2.2), I(6.8), I(0.3), eyebrow.upper(), 10.5, "#BBBBF2", bold=True), 150)
    track(d._text(s, M, I(2.6), I(6.8), I(2.0), title_, 46, "#FFFFFF", bold=True, line_spacing=1.05), -90)
    d._text(s, M, I(4.65), I(6), I(0.9), subtitle, 14, "#C9C8E6", line_spacing=1.3)
    d._logo(s, "alinma-logo-white.png", M, I(0.6), I(0.4))
    t = I(1.0); g = I(0.2); gx = W - M - 3 * t - 2 * g; gy = I(1.9)
    for k, ic in enumerate(icons[:9]):
        x = gx + (k % 3) * (t + g); y = gy + (k // 3) * (t + g); hi = k == 4
        d._rect(s, x, y, t, t, fill=P["acc"] if hi else DARK_TILE[d.theme], line=None if hi else DARK_LINE[d.theme], radius=I(0.18))
        c.icon(s, ic, x + t * 0.3, y + t * 0.3, t * 0.4, "#FFFFFF" if hi else "#BBBBF2")
    return s

def cards_row(d, eyebrow, title_, items, mode="light", arrows=False, n_label=False):
    """items: [(icon, heading, body)] 3-5 hairline cards in one row; arrows=True draws → between (steps)."""
    P = PAL[d.theme]; c = _ctx(d); dark = mode == "dark"
    s = d._slide(DARK_BG[d.theme] if dark else LIGHT_BG); _head(d, s, eyebrow, title_, dark)
    n = len(items); gap = I(0.45 if arrows else 0.22); cw = (CONTENT_W - (n - 1) * gap) / n; y = I(2.55); h = I(3.3)
    for i, (ic, hd, body) in enumerate(items):
        x = M + i * (cw + gap)
        d._rect(s, x, y, cw, h, fill=DARK_TILE[d.theme] if dark else "#FFFFFF", line=DARK_LINE[d.theme] if dark else CARD_LINE, radius=I(0.14))
        if n_label: d._text(s, x + I(0.28), y + I(0.25), I(0.6), I(0.25), f"{i+1:02d}", 10.5, "#BBBBF2" if dark else P["brand"], bold=True)
        c.icon(s, ic, x + I(0.28), y + I(0.62 if n_label else 0.35), I(0.42), "#BBBBF2" if dark else P["acc"])
        d._text(s, x + I(0.28), y + I(1.35), cw - I(0.5), I(0.7), hd, 15, "#FFFFFF" if dark else "#14142B", bold=True, line_spacing=1.1)
        d._text(s, x + I(0.28), y + I(2.0), cw - I(0.5), h - I(2.1), body, 12.5, "#C9C8E6" if dark else "#55556B", line_spacing=1.3)
        if arrows and i < n - 1: c.icon(s, "arrow-right", x + cw + (gap - I(0.26)) / 2, y + h / 2 - I(0.13), I(0.26), P["acc"])
    return s

def contrast(d, eyebrow, title_, left, right):
    """Two cards: left light ('For employees'), right dark ('For the bank'). left/right = (icon, heading, [bullets])."""
    P = PAL[d.theme]; c = _ctx(d); s = d._slide(LIGHT_BG); _head(d, s, eyebrow, title_)
    gap = I(0.3); cw = (CONTENT_W - gap) / 2; y = I(2.55); h = I(3.5)
    for i, (ic, hd, bl) in enumerate((left, right)):
        x = M + i * (cw + gap); dk = i == 1
        d._rect(s, x, y, cw, h, fill=DARK_BG[d.theme] if dk else "#FFFFFF", line=None if dk else CARD_LINE, radius=I(0.14))
        c.icon(s, ic, x + I(0.35), y + I(0.38), I(0.32), "#BBBBF2" if dk else P["acc"])
        d._text(s, x + I(0.85), y + I(0.38), cw - I(1.2), I(0.35), hd, 15, "#FFFFFF" if dk else "#14142B", bold=True, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, x + I(0.35), y + I(1.0), cw - I(0.7), h - I(1.2), bl, 13, "#C9C8E6" if dk else "#55556B", bullets=True, line_spacing=1.3, space_after=10)
    return s

def idea(d, text, eyebrow="The idea"):
    """Solid brand statement slide."""
    P = PAL[d.theme]; s = d._slide(P["acc"])
    track(d._text(s, M, I(2.5), I(8), I(0.3), eyebrow.upper(), 10.5, "#E4E3FD", bold=True), 150)
    track(d._text(s, M, I(2.95), I(10.5), I(2.5), text, 34, "#FFFFFF", bold=True, line_spacing=1.12), -68)
    return s

def shots_dark(d, eyebrow, title_, rows):
    """Dark 'live preview' slide: rows [(label, image_path, lead, body)]; screenshot left in a light frame, explanation right."""
    from PIL import Image
    P = PAL[d.theme]; s = d._slide(DARK_BG[d.theme]); _head(d, s, eyebrow, title_, True, 28)
    n = len(rows); y0 = I(2.45); gap = I(0.18); rh = (I(4.4) - (n - 1) * gap) / n
    for i, (label, img, lead, body) in enumerate(rows):
        y = y0 + i * (rh + gap)
        d._rect(s, M, y, I(2.3), rh, fill=DARK_TILE[d.theme], line=DARK_LINE[d.theme], radius=I(0.12))
        track(d._text(s, M + I(0.22), y + I(0.15), I(1.9), I(0.25), "GUARDRAIL" if i < 2 else "FOLLOW-UP", 9, "#BBBBF2", bold=True), 150)
        d._text(s, M + I(0.22), y + I(0.45), I(1.9), rh - I(0.5), label, 14, "#FFFFFF", bold=True, line_spacing=1.1)
        iw, ih = Image.open(img).size; sw = I(5.4); h_ = rh - I(0.06); w_ = h_ * iw / ih
        if w_ > sw: w_ = sw; h_ = w_ * ih / iw
        px = M + I(2.55)
        d._rect(s, px, y + (rh - h_) / 2 - I(0.03), w_ + I(0.06), h_ + I(0.06), fill="#FFFFFF", radius=I(0.06))
        s.shapes.add_picture(img, int(d._x(px + I(0.03), w_)), int(y + (rh - h_) / 2), width=int(w_))
        ex = px + sw + I(0.3)
        d._text(s, ex, y, W - M - ex, rh, [lead, body], 13, "#C9C8E6", line_spacing=1.25, space_after=4, anchor=MSO_ANCHOR.MIDDLE)
    return s

def callouts(d, eyebrow, title_, image, steps, facts, quote_label, quote):
    """Light slide: screenshot left, numbered callouts middle, evaluator facts + quote right. facts = [(label, value, icon)]."""
    from PIL import Image
    P = PAL[d.theme]; c = _ctx(d); s = d._slide(LIGHT_BG); _head(d, s, eyebrow, title_, False, 26)
    y0 = I(2.55); iw, ih = Image.open(image).size; h_ = I(3.9); w_ = h_ * iw / ih
    if w_ > I(4.6): w_ = I(4.6); h_ = w_ * ih / iw
    d._rect(s, M, y0, w_ + I(0.08), h_ + I(0.08), fill="#FFFFFF", line=CARD_LINE, radius=I(0.08))
    s.shapes.add_picture(image, int(d._x(M + I(0.04), w_)), int(y0 + I(0.04)), width=int(w_))
    cx = M + w_ + I(0.45)
    for k, (lead, txt) in enumerate(steps):
        yy = y0 + I(0.1) + k * (h_ / len(steps))
        d._rect(s, cx, yy, I(0.34), I(0.34), fill=P["acc"], radius=I(0.17))
        d._text(s, cx, yy, I(0.34), I(0.34), str(k + 1), 11, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, cx + I(0.5), yy - I(0.02), I(2.4), I(0.7), [lead, txt], 12, "#55556B", line_spacing=1.15)
    rx = cx + I(3.1); rw = W - M - rx
    for j, (k, v, ic) in enumerate(facts):
        yy = y0 + j * I(0.66)
        d._rect(s, rx, yy, rw, I(0.56), fill="#FFFFFF", line=CARD_LINE, radius=I(0.1))
        c.icon(s, ic, rx + I(0.18), yy + I(0.16), I(0.24), P["acc"])
        d._text(s, rx + I(0.6), yy, rw - I(1.8), I(0.56), k, 12, "#55556B", anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, rx + rw - I(1.2), yy, I(1.05), I(0.56), v, 13, "#14142B", bold=True, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
    qy = y0 + len(facts) * I(0.66) + I(0.2)
    track(d._text(s, rx, qy, rw, I(0.25), quote_label.upper(), 9.5, P["brand"], bold=True), 150)
    d._text(s, rx, qy + I(0.3), rw, I(1.2), quote, 13, "#14142B", bold=True, line_spacing=1.25)
    return s

def closing(d, title_, line):
    P = PAL[d.theme]; s = d._slide(DARK_BG[d.theme])
    d._logo(s, "alinma-logo-white.png", M, I(0.6), I(0.4))
    track(d._text(s, M, I(3.0), I(8), I(1.0), title_, 46, "#FFFFFF", bold=True), -90)
    d._text(s, M, I(4.1), I(8), I(0.5), line, 14, "#C9C8E6")
    return s
