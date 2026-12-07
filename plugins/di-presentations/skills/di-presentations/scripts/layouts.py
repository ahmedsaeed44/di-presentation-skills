"""Content layouts for di-presentations (P1 set, 12). Use layouts.add(deck, name, content). Content keys: references/layouts.md."""
import os
from di_deck import W, H, M, CONTENT_W, ASSETS, Inches, PP_ALIGN, MSO_ANCHOR, qn
from devices import PAL, STATUS, mode_colors, eyebrow, title, I_shape, I_glyph, tracker, dot, harvey, chrome, ipat, blend, SL
from svg2shapes import add_svg, icon_svg
from usecase import use_case

I = Inches
SPRITE = os.path.join(ASSETS, "di-icons.svg")
SECTIONS = 5

class Ctx:
    def __init__(self, d, T, tag=False):
        mode = d.mode if d.sig else "light"
        self.d, self.P, self.dk, self.T = d, PAL[d.theme], mode == "dark", T
        self.C = mode_colors(self.P, self.dk); self.ST = STATUS[mode]
        self.rtl = d.rtl; self.show_tag = tag
        self.label = f"{self.P['name']} · {mode} · {'AR' if d.rtl else 'EN'}"
    def X(self, x, w): return self.d._x(x, w)             # mirror for shapes that don't mirror themselves
    def icon(self, s, name, x, y, size, color):
        if self.rtl and name in ("arrow-right", "arrow-left"): name = "arrow-left" if name == "arrow-right" else "arrow-right"
        return add_svg(s, icon_svg(name, SPRITE), self.X(x, size), y, w=size, color=color, stroke_width=1.75)
    def hr(self, s, x, y, w, color): self.d._rect(s, x, y, w, I(0.012), fill=color)
    def tag(self, s, t):
        if not self.show_tag: return
        self.d._text(s, W - M - I(5), I(0.1), I(5), I(0.3), f"{t} · {self.label}", 10, self.C["text3"], align=PP_ALIGN.LEFT if self.rtl else PP_ALIGN.RIGHT)
    def glyph(self, s, x, y, h, **kw): return I_glyph(s, self.X(x, h * 0.39), y, h, **kw)
    def dot(self, s, x, y, dia, fill): return dot(s, self.X(x, dia), y, dia, fill)
    def harvey(self, s, x, y, dia, level, on, off):
        """Rating dots. Empty dots are hollow rings (stroke >= 3:1 on every card/tint), never a pale fill."""
        ring = "#A3A3B0" if self.dk else "#6D6D7A"
        for i in range(4):
            xi = x + i * (dia + I(0.05))
            if i < level: self.dot(s, xi, y, dia, on)
            else: dot(s, self.X(xi, dia), y, dia, "#FFFFFF" if not self.dk else self.P["d_card"], line=ring)
    def chrome(self, s, section, current, headline, source=None):
        d, C = self.d, self.C
        self.pattern(s)
        current = getattr(self, "current", None) if getattr(self, "current", None) is not None else self.T.get("current_section", current)
        from devices import tracker as _tr
        # tracker glyphs mirrored one by one
        for i in range(SECTIONS):
            self.glyph(s, M + i * I(0.2), I(0.52), I(0.22), fill=C["eb"] if i == current else C["line"])
        d._text(s, M + I(0.2) * SECTIONS + I(0.1), I(0.47), I(6), I(0.3), section, 11, C["text2"])
        title(d, s, M, I(0.88), CONTENT_W, I(0.9), headline, 26, C["text"], lines=1.1)
        cs = getattr(d, "chrome_style", "d")
        if cs == "a":
            d._logo(s, C["logo"], M, H - I(0.55), I(0.26))
        else:
            self._hf(s, cs, section)
        if source: d._text(s, M, H - I(1.0), CONTENT_W, I(0.3), source, 10, C["text3"])
        d.n_content = getattr(d, "n_content", 0) + 1
    def _hf(self, s, cs, section):
        """Header/footer options (d.chrome_style): b top bar + centred deck name + page chip; c running header + section/page footer; d quiet footer with page number."""
        d, C, P = self.d, self.C, self.P
        n = d.prs.slides.index(s) + 1; fy = H - I(0.55); rtl = getattr(d, "rtl", False)
        al = PP_ALIGN.LEFT if rtl else PP_ALIGN.RIGHT; ft = d.footer_text; cl = d.classification or ""
        acc = C["acc"]
        if cs == "b":
            d._rect(s, 0, 0, W, I(0.09), fill=P["ask"] if not self.dk else P["acc"])
            d._logo(s, C["logo"], M, fy, I(0.26))
            d._text(s, M + I(1.4), fy, CONTENT_W - I(3.2), I(0.3), ft, 10, C["text3"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            chip = d._rect(s, W - M - I(0.6), fy, I(0.6), I(0.3), fill=C["soft"] if not self.dk else P["d_card"], radius=I(0.15))
            d._text(s, W - M - I(0.6), fy, I(0.6), I(0.3), f"{n:02d}", 10, C["eb"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        elif cs == "c":
            d._logo(s, C["logo"], M, I(0.14), I(0.2))
            d._text(s, W - M - I(5), I(0.12), I(5), I(0.25), ft, 10, C["text3"], align=al, anchor=MSO_ANCHOR.MIDDLE)
            d._rect(s, M, I(0.4), CONTENT_W, 9525, fill=C["line"])
            d._text(s, M, fy, I(6), I(0.3), section, 10, C["eb"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
            d._text(s, W - M - I(4), fy, I(4), I(0.3), f"{cl}   ·   {n}" if cl else str(n), 10, C["text3"], align=al, anchor=MSO_ANCHOR.MIDDLE)
        else:
            d._rect(s, M, fy - I(0.12), CONTENT_W, 9525, fill=C["line"])
            d._logo(s, C["logo"], M, fy, I(0.26))
            d._text(s, W - M - I(4), fy, I(4), I(0.3), f"{n:02d}", 12, C["eb"], bold=True, align=al, anchor=MSO_ANCHOR.MIDDLE)
    def chip(self, s, name, x, y, size, on_dark=False):
        """Icon in a soft circle (icons carry meaning: one per item, same size and style)."""
        P, C = self.P, self.C
        fill = "#FFFFFF" if on_dark else (C["soft"] if not self.dk else P["d_card"]); col = P["ask"] if on_dark else C["acc"]
        self.d._rect(s, x, y, size, size, fill=fill, radius=size / 2)
        isz = size * 0.5; self.icon(s, name, x + (size - isz) / 2, y + (size - isz) / 2, isz, col)
    def gcard(self, s, x, y, w, h, line=None, radius=I(0.12), angle=315):
        """Card with a soft two-stop gradient (white -> brand tint in light, card -> lifted card in dark)."""
        P, C = self.P, self.C
        c1, c2 = (P["d_card"], blend(P["d_card"], P["d_line"], 0.6)) if self.dk else ("#FFFFFF", P["tint"])
        sh = self.d._rect(s, x, y, w, h, fill=c1, line=line, radius=radius)
        sh.fill.gradient(); sh.fill.gradient_angle = angle
        st = sh.fill.gradient_stops
        from di_deck import rgb
        st[0].color.rgb = rgb(c1); st[0].position = 0; st[1].color.rgb = rgb(c2); st[1].position = 1
        return sh
    def pattern(self, s):
        """Canvas pattern: staggered Alinma I tiles, top-end corner, fading toward the title. Drawn first (behind everything)."""
        P, C = self.P, self.C
        col, a = (P["d_line"], 0.55) if self.dk else (P["g1"], 0.55)
        x = M if self.rtl else W - I(5.2) - 0  # start-side mirrored for RTL
        ipat(s, (0 if self.rtl else W - I(5.2)), 0, I(5.2), I(1.55), col, a,
             fade=(lambda fx, fy: (1 - fx) * max(0, 1 - fy * 0.5)) if self.rtl else (lambda fx, fy: fx * max(0, 1 - fy * 0.5)))
    def card(self, s, x, y, w, h, fill=None, line=None, radius=I(0.12)):
        return self.d._rect(s, x, y, w, h, fill=fill, line=line, radius=radius)

# ============================================================ 1 · Executive summary
def exec_summary(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 0, T["title"], T["source"]); c.tag(s, "1 · Executive summary")
    d._rect(s, M, I(1.95), I(0.06), I(4.35), fill=C["acc"], radius=I(0.03))
    x0 = M + I(0.5); colw = I(7.3); npts = len(T["points"]); rowh = I(4.35) / npts
    for i, pt in enumerate(T["points"]):
        hd, body = pt[0], pt[1]; ic = pt[2] if len(pt) > 2 else None
        y = I(1.95) + i * rowh
        if ic: c.icon(s, ic, x0, y, I(0.36), C["acc"])
        else: title(d, s, x0, y - I(0.04), I(0.6), I(0.5), f"0{i+1}", 22, C["eb"])
        d._text(s, x0 + I(0.7), y, colw - I(0.7), I(0.4), hd, 15, C["text"], bold=True)
        d._text(s, x0 + I(0.7), y + I(0.36), colw - I(0.7), I(0.6), body, 12, C["text2"], line_spacing=1.25)
        if i < npts - 1: c.hr(s, x0 + I(0.7), y + rowh - I(0.12), colw - I(0.7), C["line"])
    cx = W - M - I(3.9); cw = I(3.9); cy = I(1.95); ch = I(4.35)
    c.card(s, cx, cy, cw, ch, fill=P["ask"] if not dk else P["d_card"])
    c.glyph(s, cx + cw - I(1.35), cy + I(1.05), I(2.4), fill="#FFFFFF", alpha=0.08)
    eyebrow(d, s, cx + I(0.35), cy + I(0.35), cw - I(0.7), T["ask_label"], "#FFFFFF" if not dk else (P["d_brand"] if P["name"] == "Retail" else "#BBBBF2"))
    title(d, s, cx + I(0.35), cy + I(0.75), cw - I(0.9), I(1.4), T["ask"], 22, "#FFFFFF", lines=1.1)
    for j, (k, v) in enumerate(T["facts"]):
        yy = cy + I(2.25) + j * I(0.46)
        d._text(s, cx + I(0.35), yy, I(1.0), I(0.3), k, 11, "#FFFFFF" if not dk else P["d_text2"])
        d._text(s, cx + I(1.3), yy, cw - I(1.6), I(0.3), v, 12, "#FFFFFF", bold=True)
    c.hr(s, cx + I(0.35), cy + ch - I(0.5), cw - I(0.7), blend(P["ask"], "#FFFFFF", 0.45) if not dk else P["rule_d"])
    d._text(s, cx + I(0.35), cy + ch - I(0.42), cw - I(0.7), I(0.3), T["detail"], 10, "#FFFFFF" if not dk else P["d_text2"])

# ============================================================ 2 · Options comparison
def options(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 2, T["title"], T["source"]); c.tag(s, "2 · Options comparison")
    gx = M; gy = I(1.95); labw = I(1.55); colw = (CONTENT_W - labw - 2 * I(0.2)) / 3; hdrh = I(1.25); rowh = I(0.5)
    for r, crit in enumerate(T["criteria"]):
        d._text(s, gx, gy + hdrh + I(0.15) + r * rowh, labw, rowh, crit, 12, C["text2"], anchor=MSO_ANCHOR.MIDDLE)
    for k, (letter, name, desc, levels, cost, rec) in enumerate(T["opts"]):
        x = gx + labw + k * (colw + I(0.2)); n = len(levels)
        cardh = hdrh + I(0.15) + n * rowh + I(0.55)
        if rec:
            c.card(s, x, gy - I(0.08), colw, cardh + I(0.16), fill=C["soft"] if not dk else P["d_card"])
            d._rect(s, x, gy - I(0.08), colw, I(0.06), fill=C["acc"])
        else:
            c.gcard(s, x, gy, colw, cardh, line=C["line"])
        c.glyph(s, x + I(0.25), gy + I(0.18), I(0.7), fill=C["acc"] if rec else C["line"])
        d._text(s, x + I(0.24), gy + I(0.3), I(0.3), I(0.45), letter, 14, "#FFFFFF" if (rec or dk) else C["text"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, x + I(0.75), gy + I(0.2), colw - I(0.95), I(0.35), name, 14, C["text"], bold=True)
        d._text(s, x + I(0.75), gy + I(0.55), colw - I(0.95), I(0.6), desc, 11, C["text2"], line_spacing=1.2)
        c.hr(s, x + I(0.25), gy + hdrh, colw - I(0.5), C["line"])
        for r, lvl in enumerate(levels):
            c.harvey(s, x + I(0.25), gy + hdrh + I(0.31) + r * rowh, I(0.16), lvl, C["acc"] if rec else C["text2"], C["line"])
        c.hr(s, x + I(0.25), gy + hdrh + I(0.15) + n * rowh, colw - I(0.5), C["line"])
        d._text(s, x + I(0.25), gy + hdrh + I(0.22) + n * rowh, colw - I(0.5), I(0.3), cost, 14, C["text"], bold=True)
        if rec:
            d._rect(s, x + colw - I(1.45), gy + hdrh + I(0.22) + n * rowh, I(1.2), I(0.26), fill=C["acc"], radius=I(0.13))
            d._text(s, x + colw - I(1.45), gy + hdrh + I(0.24) + n * rowh, I(1.2), I(0.22), T["rec"], 8, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# ============================================================ 3 · RAG status
def rag(c, s):
    d, P, C, dk, ST, T = c.d, c.P, c.C, c.dk, c.ST, c.T
    c.chrome(s, T["section"], 3, T["title"], T["source"]); c.tag(s, "3 · RAG status")
    cx = M
    for key, lab, n in T["chips"]:
        d._rect(s, cx, I(1.9), I(1.55), I(0.36), fill=ST[key + "_bg"], radius=I(0.18))
        c.dot(s, cx + I(0.14), I(2.0), I(0.16), ST[key])
        d._text(s, cx + I(0.38), I(1.93), I(1.2), I(0.3), f"{n}  {lab}", 11, ST[key], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        cx += I(1.7)
    ty = I(2.5); cols = [I(0.55), I(0.5), I(2.3), I(1.2), I(5.1), I(2.3)]
    xs = [M]; [xs.append(xs[-1] + cc) for cc in cols]
    for j, hd in enumerate(T["cols"]):
        d._text(s, xs[j], ty, cols[j], I(0.3), hd if c.rtl else hd.upper(), 9, C["text3"], bold=True)
    c.hr(s, M, ty + I(0.32), CONTENT_W, C["text2"] if not dk else C["line"])
    rh = I(0.6)
    for r, (st, tr, ws, own, cm, nm) in enumerate(T["rows"]):
        y = ty + I(0.42) + r * rh
        c.dot(s, xs[0] + I(0.08), y + I(0.17), I(0.2), ST[st])
        c.icon(s, {"up": "arrow-up", "down": "arrow-down", "flat": "arrow-right"}[tr], xs[1] + I(0.05), y + I(0.15), I(0.22),
               ST["green"] if tr == "up" else (ST["red"] if tr == "down" else C["text3"]))
        d._text(s, xs[2], y + I(0.1), cols[2], I(0.4), ws, 14, C["text"], bold=True)
        d._text(s, xs[3], y + I(0.12), cols[3], I(0.4), own, 11, C["text2"])
        d._text(s, xs[4], y + I(0.12), cols[4] - I(0.2), I(0.45), cm, 11, C["text"] if st != "green" else C["text2"], line_spacing=1.2)
        d._text(s, xs[5], y + I(0.12), cols[5], I(0.4), nm, 11, C["text2"])
        c.hr(s, M, y + rh - I(0.03), CONTENT_W, C["line"])
    sy = ty + I(0.42) + len(T["rows"]) * rh + I(0.15)
    c.glyph(s, M, sy, I(0.42), fill=ST["amber"])
    d._text(s, M + I(0.3), sy + I(0.02), CONTENT_W - I(0.3), I(0.4), T["decision"], 12, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE)

# ============================================================ 4 · Tracker / agenda divider
def tracker_slide(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    s_bg = C["bg"]
    c.tag(s, "4 · Tracker divider")
    eyebrow(d, s, M, I(0.9), I(6), T["eyebrow"], C["eb"])
    title(d, s, M, I(1.25), I(8), I(1.0), T["title"], 34, C["text"])
    n = len(T["sections"]); gw = CONTENT_W / n
    for i, (num, name, desc) in enumerate(T["sections"]):
        x = M + i * gw; cur = i == T["current"]
        c.glyph(s, x, I(2.9), I(1.1), fill=C["acc"] if cur else (C["line"] if not dk else P["d_card"]))
        d._text(s, x + I(0.55), I(3.05), I(1.2), I(0.8), num, 26, C["text"] if cur else C["text3"], bold=True)
        d._text(s, x, I(4.2), gw - I(0.3), I(0.4), name, 15, C["text"] if cur else C["text3"], bold=True)
        d._text(s, x, I(4.6), gw - I(0.3), I(0.8), desc, 11, C["text2"] if cur else C["text3"], line_spacing=1.25)
        if cur: d._rect(s, x, I(5.55), gw - I(0.3), I(0.04), fill=C["acc"])
    d._logo(s, C["logo"], M, H - I(0.55), I(0.26))

# ============================================================ 5 · Three pillars
def pillars(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"]); c.tag(s, "5 · Three pillars")
    n = 3; gap = I(0.3); cw = (CONTENT_W - 2 * gap) / n; y = I(1.95); h = I(4.2)
    for i, (name, lead, bullets) in enumerate(T["pillars"]):
        x = M + i * (cw + gap)
        c.gcard(s, x, y, cw, h, line=C["line"] if not dk else None)
        d._rect(s, x, y, cw, I(0.06), fill=C["acc"])
        c.glyph(s, x + I(0.3), y + I(0.35), I(0.6), fill=C["acc"])
        d._text(s, x + I(0.28), y + I(0.44), I(0.3), I(0.4), str(i + 1), 12, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, x + I(0.7), y + I(0.36), cw - I(1.0), I(0.6), name, 16, C["text"], bold=True)
        d._text(s, x + I(0.3), y + I(1.15), cw - I(0.6), I(0.9), lead, 12, C["text2"], line_spacing=1.3)
        c.hr(s, x + I(0.3), y + I(2.05), cw - I(0.6), C["line"])
        d._text(s, x + I(0.3), y + I(2.2), cw - I(0.6), I(1.9), bullets, 12, C["text"], bullets=True, line_spacing=1.25, space_after=8)

# ============================================================ 6 · Problem → Solution → Impact
def psi(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"]); c.tag(s, "6 · Problem → Solution → Impact")
    gap = I(0.55); cw = (CONTENT_W - 2 * gap) / 3; y = I(1.95); h = I(4.2)
    for i, (lab, head, body, stat, stat_cap) in enumerate(T["panels"]):
        x = M + i * (cw + gap); last = i == 2
        if last: c.card(s, x, y, cw, h, fill=P["ask"] if not dk else P["acc"])
        else: c.gcard(s, x, y, cw, h)
        tcol, t2col, ecol = ("#FFFFFF", "#FFFFFF", "#FFFFFF" if not dk else (P["d_brand"] if P["name"] == "Retail" else "#BBBBF2")) if last else (C["text"], C["text2"], C["eb"])
        eyebrow(d, s, x + I(0.35), y + I(0.35), cw - I(0.7), lab, ecol)
        title(d, s, x + I(0.35), y + I(0.7), cw - I(0.7), I(1.1), head, 18, tcol, lines=1.15)
        d._text(s, x + I(0.35), y + I(1.85), cw - I(0.7), I(1.2), body, 12, t2col, line_spacing=1.3)
        title(d, s, x + I(0.35), y + h - I(1.25), cw - I(0.7), I(0.6), stat, 30, tcol)
        d._text(s, x + I(0.35), y + h - I(0.6), cw - I(0.7), I(0.35), stat_cap, 11, t2col)
        if i < 2:
            c.icon(s, "arrow-right", x + cw + I(0.14), y + h / 2 - I(0.14), I(0.28), C["acc"])

# ============================================================ 7 · Numbered steps
def steps(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 2, T["title"], T["source"]); c.tag(s, "7 · Numbered steps")
    n = len(T["steps"]); gap = I(0.25); cw = (CONTENT_W - (n - 1) * gap) / n; y = I(2.1)
    d._rect(s, M + I(0.3), y + I(0.42), CONTENT_W - I(0.6), I(0.03), fill=C["line"])
    for i, (name, body, meta) in enumerate(T["steps"]):
        x = M + i * (cw + gap)
        c.glyph(s, x, y, I(0.9), fill=C["acc"] if i == T["current"] else (C["line"] if not dk else P["d_card"]))
        d._text(s, x, y + I(0.1), I(0.38), I(0.7), str(i + 1), 18, "#FFFFFF" if (i == T["current"] or dk) else C["text"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, x, y + I(1.15), cw - I(0.1), I(0.45), name, 15, C["text"], bold=True)
        d._text(s, x, y + I(1.6), cw - I(0.1), I(1.6), body, 12, C["text2"], line_spacing=1.3)
        d._rect(s, x, y + I(3.3), I(1.4), I(0.26), fill=C["soft"] if not dk else P["d_card"], radius=I(0.13))
        d._text(s, x + I(0.1), y + I(3.32), I(1.3), I(0.22), meta, 9, C["eb"], bold=True, anchor=MSO_ANCHOR.MIDDLE)

# ============================================================ 8 · KPI grid
def kpi_grid(c, s):
    d, P, C, dk, ST, T = c.d, c.P, c.C, c.dk, c.ST, c.T
    c.chrome(s, T["section"], 3, T["title"], T["source"]); c.tag(s, "8 · KPI grid")
    cols, rows = 3, 2; gap = I(0.25); cw = (CONTENT_W - (cols - 1) * gap) / cols; ch = I(2.0); y0 = I(1.95)
    for i, (label, value, delta, up, target) in enumerate(T["tiles"]):
        x = M + (i % cols) * (cw + gap); y = y0 + (i // cols) * (ch + gap); hero = i == 0
        if hero: c.card(s, x, y, cw, ch, fill=P["ask"] if not dk else P["acc"])
        else: c.gcard(s, x, y, cw, ch, line=None if dk else C["line"])
        tcol, t2 = ("#FFFFFF", "#FFFFFF") if hero else (C["text"], C["text2"])
        d._text(s, x + I(0.3), y + I(0.28), cw - I(0.6), I(0.3), label, 11, t2)
        title(d, s, x + I(0.3), y + I(0.6), cw - I(0.6), I(0.75), value, 32, tcol)
        col = ST["green"] if up else ST["red"]
        if hero: col = "#FFFFFF"
        c.icon(s, "arrow-up" if up else "arrow-down", x + I(0.3), y + I(1.42), I(0.2), col)
        d._text(s, x + I(0.55), y + I(1.38), cw - I(0.9), I(0.3), delta, 11, col, bold=True)
        d._text(s, x + I(0.3), y + I(1.65), cw - I(0.6), I(0.3), target, 10, t2)

# ============================================================ 9 · Feature matrix
def matrix(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 2, T["title"], T["source"]); c.tag(s, "9 · Feature matrix")
    labw = I(4.2); n = len(T["cols"]); cw = (CONTENT_W - labw) / n; ty = I(1.95); rh = I(0.52)
    rows = T["rows"]
    rec = T["rec"]
    c.card(s, M + labw + rec * cw - I(0.1), ty - I(0.1), cw + I(0.2), I(0.45) + len(rows) * rh + I(0.2), fill=C["soft"] if not dk else P["d_card"])
    for j, hd in enumerate(T["cols"]):
        d._text(s, M + labw + j * cw, ty, cw, I(0.35), hd, 12, C["text"] if j == rec else C["text2"], bold=True, align=PP_ALIGN.CENTER)
    c.hr(s, M, ty + I(0.42), CONTENT_W, C["text2"] if not dk else C["line"])
    for r, (feat, vals) in enumerate(rows):
        y = ty + I(0.5) + r * rh
        d._text(s, M, y + I(0.1), labw - I(0.2), I(0.35), feat, 12, C["text"])
        for j, v in enumerate(vals):
            cxm = M + labw + j * cw + cw / 2 - I(0.11)
            if v == 1: c.icon(s, "circle-check", cxm, y + I(0.11), I(0.22), C["acc"] if j == rec else C["text2"])
            elif v == 2: c.dot(s, cxm + I(0.04), y + I(0.15), I(0.14), C["line"] if not dk else C["text3"])
            else: c.icon(s, "x", cxm, y + I(0.11), I(0.22), C["text3"])
        c.hr(s, M, y + rh - I(0.02), CONTENT_W, C["line"])
    ly = ty + I(0.5) + len(rows) * rh + I(0.15)
    d._text(s, M, ly, CONTENT_W, I(0.3), T["legend"], 10, C["text3"])

# ============================================================ 10 · 2×2 matrix
def two_by_two(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 2, T["title"], T["source"]); c.tag(s, "10 · 2×2 matrix")
    gx = M + I(0.5); gy = I(1.95); gw = I(7.4); gh = I(4.1); qw, qh = gw / 2, gh / 2
    quads = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for k, (qx, qy) in enumerate(quads):
        hot = k == T["hot"]
        c.card(s, gx + qx * qw, gy + qy * qh, qw - I(0.06), qh - I(0.06), fill=(C["soft"] if not dk else P["d_card"]) if hot else (C["card"] if not dk else C["bg"]), line=None if hot else C["line"], radius=I(0.08))
        eyebrow(d, s, gx + qx * qw + I(0.2), gy + qy * qh + I(0.15), qw - I(0.4), T["quads"][k], C["eb"] if hot else C["text3"])
    # axes labels
    d._text(s, gx, gy + gh + I(0.08), gw, I(0.3), T["x_axis"], 11, C["text2"], align=PP_ALIGN.CENTER)
    d._text(s, M - I(0.1), gy, I(0.5), gh, T["y_axis"], 11, C["text2"], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER) if False else None
    d._text(s, M - I(0.55), gy + gh / 2 - I(0.15), I(1.0), I(0.3), T["y_axis"], 11, C["text2"], align=PP_ALIGN.LEFT)
    # items
    for num, name, px, py, hot in T["items"]:
        x = gx + px * gw; y = gy + (1 - py) * gh
        c.dot(s, x - I(0.14), y - I(0.14), I(0.28), C["acc"] if hot else (C["text3"] if not dk else C["line"]))
        d._text(s, x - I(0.14), y - I(0.13), I(0.28), I(0.26), str(num), 9, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # legend on the side
    lx = gx + gw + I(0.5); lw = W - M - lx
    eyebrow(d, s, lx, gy, lw, T["legend_title"], C["eb"])
    for i, (num, name, px, py, hot) in enumerate(T["items"]):
        y = gy + I(0.45) + i * I(0.5)
        c.dot(s, lx, y + I(0.04), I(0.24), C["acc"] if hot else (C["text3"] if not dk else C["line"]))
        d._text(s, lx, y + I(0.05), I(0.24), I(0.22), str(num), 8, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, lx + I(0.35), y, lw - I(0.35), I(0.4), name, 11, C["text"] if hot else C["text2"], bold=hot)

# ============================================================ 11 · Roadmap
def roadmap(c, s):
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 3, T["title"], T["source"]); c.tag(s, "11 · Roadmap")
    labw = I(1.9); n = len(T["phases"]); pw = (CONTENT_W - labw) / n; ty = I(1.95)
    for j, (ph, when) in enumerate(T["phases"]):
        x = M + labw + j * pw
        d._rect(s, x, ty, pw - I(0.08), I(0.5), fill=C["soft"] if not dk else P["d_card"], radius=I(0.06))
        d._text(s, x + I(0.15), ty + I(0.05), pw - I(0.4), I(0.25), ph, 12, C["text"], bold=True)
        d._text(s, x + I(0.15), ty + I(0.27), pw - I(0.4), I(0.22), when, 9, C["text3"])
    lanes = T["lanes"]; rh = I(0.95); y0 = ty + I(0.7)
    for r, (lane, bars) in enumerate(lanes):
        y = y0 + r * rh
        d._text(s, M, y + I(0.25), labw - I(0.2), I(0.4), lane, 12, C["text"], bold=True)
        c.hr(s, M, y + rh - I(0.05), CONTENT_W, C["line"])
        for (start, length, text, strong) in bars:
            bx = M + labw + start * pw + I(0.04); bw = length * pw - I(0.16)
            d._rect(s, bx, y + I(0.18), bw, I(0.5), fill=C["acc"] if strong else (C["soft"] if not dk else P["d_card"]), radius=I(0.08), line=None if (strong or dk) else C["line"])
            d._text(s, bx + I(0.15), y + I(0.23), bw - I(0.3), I(0.4), text, 11, "#FFFFFF" if strong else C["text"], bold=strong, anchor=MSO_ANCHOR.MIDDLE)
    my = y0 + len(lanes) * rh + I(0.1)
    for (pos, text) in T["milestones"]:
        mx = M + labw + pos * pw
        c.glyph(s, mx - I(0.07), my, I(0.3), fill=C["eb"])
        d._text(s, mx + I(0.2), my + I(0.02), I(2.6), I(0.3), text, 10, C["text2"], anchor=MSO_ANCHOR.MIDDLE)

# ============================================================ 12 · Risks & mitigations
def risks(c, s):
    d, P, C, dk, ST, T = c.d, c.P, c.C, c.dk, c.ST, c.T
    c.chrome(s, T["section"], 4, T["title"], T["source"]); c.tag(s, "12 · Risks & mitigations")
    tw = I(8.3); ty = I(1.95); cols = [I(0.4), I(2.6), I(1.0), I(1.0), I(3.3)]
    xs = [M]; [xs.append(xs[-1] + cc) for cc in cols]
    for j, hd in enumerate(T["cols"]):
        d._text(s, xs[j], ty, cols[j], I(0.3), hd if c.rtl else hd.upper(), 9, C["text3"], bold=True)
    c.hr(s, M, ty + I(0.32), tw, C["text2"] if not dk else C["line"])
    rh = I(0.72)
    for r, (risk, lik, imp, mit) in enumerate(T["rows"]):
        y = ty + I(0.42) + r * rh; sev = lik * imp
        col = ST["red"] if sev >= 6 else (ST["amber"] if sev >= 3 else ST["green"])
        c.dot(s, xs[0] + I(0.02), y + I(0.1), I(0.26), col)
        d._text(s, xs[0] + I(0.02), y + I(0.11), I(0.26), I(0.24), str(r + 1), 9, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, xs[1], y + I(0.08), cols[1] - I(0.2), I(0.6), risk, 12, C["text"], bold=True, line_spacing=1.2)
        for j, v in ((2, lik), (3, imp)):
            for i in range(3):
                c.dot(s, xs[j] + i * I(0.2), y + I(0.15), I(0.14), col if i < v else C["line"])
        d._text(s, xs[4], y + I(0.08), cols[4] - I(0.2), I(0.6), mit, 11, C["text2"], line_spacing=1.2)
        c.hr(s, M, y + rh - I(0.04), tw, C["line"])
    # heat map 3×3 on the right
    hx = M + tw + I(0.5); hy = ty + I(0.35); cell = I(0.95); hw = 3 * cell
    eyebrow(d, s, hx, ty, hw + I(0.6), T["heat_title"], C["eb"])
    for yi in range(3):
        for xi in range(3):
            sev = (xi + 1) * (3 - yi)
            fill = ST["red_bg"] if sev >= 6 else (ST["amber_bg"] if sev >= 3 else ST["green_bg"])
            d._rect(s, hx + xi * cell, hy + yi * cell, cell - I(0.05), cell - I(0.05), fill=fill, radius=I(0.06))
    for r, (risk, lik, imp, mit) in enumerate(T["rows"]):
        xi, yi = imp - 1, 3 - lik; sev = lik * imp
        col = ST["red"] if sev >= 6 else (ST["amber"] if sev >= 3 else ST["green"])
        jitter = (r % 2) * I(0.3)
        c.dot(s, hx + xi * cell + I(0.12) + jitter, hy + yi * cell + I(0.12) + (r % 3) * I(0.22), I(0.24), col)
        d._text(s, hx + xi * cell + I(0.12) + jitter, hy + yi * cell + I(0.13) + (r % 3) * I(0.22), I(0.24), I(0.22), str(r + 1), 8, "#FFFFFF", bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    d._text(s, hx, hy + hw + I(0.05), hw + I(0.6), I(0.3), f'{T["heat_x"]}   ·   {T["heat_y"]}', 9, C["text3"])

# ============================================================ 13 · Before / after (today vs with X)
def before_after(c, s):
    """rows: [(audience, [today bullets], [after bullets])]. Left muted 'today' panel, arrow, right accent 'after' panel; rows fill the height."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"]); c.tag(s, "13 · Before / after")
    y0 = I(2.4); H_ = I(4.35); n = len(T["rows"]); gap = I(0.2); rh = (H_ - (n - 1) * gap) / n
    lw = I(1.7); aw = I(0.55); pw = (CONTENT_W - lw - 2 * aw) / 2
    xl = M + lw + aw / 2; xr = xl + pw + aw
    d._text(s, xl, y0 - I(0.36), pw, I(0.3), T["today_label"], 12, C["text3"], bold=True)
    d._text(s, xr, y0 - I(0.36), pw, I(0.3), T["after_label"], 12, C["eb"], bold=True)
    for i, row in enumerate(T["rows"]):
        who, today, after = row[:3]; ic = row[3] if len(row) > 3 else None
        y = y0 + i * (rh + gap)
        if ic: c.chip(s, ic, M, y + rh / 2 - I(0.9), I(0.75))
        d._text(s, M, y + rh / 2 + I(-0.1), lw - I(0.1), I(0.8), who, 15, C["text"], bold=True)
        c.gcard(s, xl, y, pw, rh)
        d._text(s, xl + I(0.3), y + I(0.2), pw - I(0.6), rh - I(0.4), today, 14, C["text2"], bullets=True, line_spacing=1.25, space_after=8, anchor=MSO_ANCHOR.MIDDLE)
        c.icon(s, "arrow-right", xl + pw + aw / 2 - I(0.17), y + rh / 2 - I(0.17), I(0.34), C["acc"])
        c.card(s, xr, y, pw, rh, fill=P["ask"] if not dk else P["acc"])
        d._text(s, xr + I(0.3), y + I(0.2), pw - I(0.6), rh - I(0.4), after, 14, "#FFFFFF", bullets=True, line_spacing=1.25, space_after=8, anchor=MSO_ANCHOR.MIDDLE)

# ============================================================ 14 · Flow with detail (one stage row + 'inside each step' band + side panels)
def flow_detail(c, s):
    """stages: [(name, caption)], last stage highlighted; inner_title + inner: [(actor, name, caption)]; panels: [(title, [rows])] on the right; banner: bottom statement."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 2, T["title"], T["source"]); c.tag(s, "14 · Flow with detail")
    y0 = I(2.15); lw = I(8.1); gap = I(0.35); rx = M + lw + gap; rw = CONTENT_W - lw - gap   # y0 clears a 2-line title
    d._text(s, M, y0, lw, I(0.3), T["stage_title"], 12, C["text3"], bold=True)
    n = len(T["stages"]); sg = I(0.12); sw = (lw - (n - 1) * sg) / n
    d._rect(s, M + sw / 2, y0 + I(0.65), lw - sw, I(0.02), fill=C["line"])          # connector behind the icon chips
    for i, st in enumerate(T["stages"]):
        name, cap = st[:2]; ic = st[2] if len(st) > 2 else None
        x = M + i * (sw + sg)
        if ic: c.chip(s, ic, x + sw / 2 - I(0.3), y0 + I(0.35), I(0.6), on_dark=False)
        d._text(s, x, y0 + I(1.02), sw, I(0.3), f"{i+1}  {name}", 12, C["eb"], bold=True, align=PP_ALIGN.CENTER)
        d._text(s, x, y0 + I(1.32), sw, I(0.5), cap, 11, C["text2"], align=PP_ALIGN.CENTER, line_spacing=1.1)
    iy = y0 + I(1.95); ih = I(1.5)
    c.gcard(s, M, iy, lw, ih, line=C["line"] if not dk else None)
    d._text(s, M + I(0.25), iy + I(0.1), lw - I(0.5), I(0.3), T["inner_title"], 12, C["text"], bold=True)
    m = len(T["inner"]); iw = (lw - I(0.5)) / m
    for i, (who, name, cap) in enumerate(T["inner"]):
        x = M + I(0.25) + i * iw
        eyebrow(d, s, x, iy + I(0.44), iw - I(0.1), who, C["eb"])
        d._text(s, x, iy + I(0.7), iw - I(0.1), I(0.3), name, 14, C["text"], bold=True)
        d._text(s, x, iy + I(0.98), iw - I(0.12), I(0.5), cap, 11, C["text2"], line_spacing=1.1)
    by = iy + ih + I(0.12)
    c.card(s, M, by, lw, I(0.52), fill=P["ask"] if not dk else P["acc"])
    d._text(s, M + I(0.3), by, lw - I(0.6), I(0.52), T["banner"], 12, "#FFFFFF", bold=True, anchor=MSO_ANCHOR.MIDDLE)
    pgap = I(0.2); total = by + I(0.52) - y0; ph = (total - pgap * (len(T["panels"]) - 1)) / len(T["panels"])
    for k, pn in enumerate(T["panels"]):
        ttl, rows = pn[:2]; ic = pn[2] if len(pn) > 2 else None
        y = y0 + k * (ph + pgap)
        c.gcard(s, rx, y, rw, ph, line=C["line"] if not dk else None)
        if ic: c.chip(s, ic, rx + I(0.25), y + I(0.2), I(0.5))
        d._text(s, rx + I(0.9), y + I(0.2), rw - I(1.15), I(0.5), ttl, 14, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, rx + I(0.25), y + I(0.9), rw - I(0.5), ph - I(1.0), rows, 12, C["text2"], bullets=True, line_spacing=1.1, space_after=4)

# ============================================================ 15 · Screenshot rows (label | screenshot | explanation)
def shot_rows(c, s):
    """rows: [(tag, label, image_path, explanation_lead, explanation)] 2-4 rows. Screenshots keep their aspect ratio, framed by a hairline."""
    from PIL import Image
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 3, T["title"], T["source"]); c.tag(s, "15 · Screenshot rows")
    n = len(T["rows"]); y0 = I(2.0); gap = I(0.18); total = I(4.3); rh = (total - (n - 1) * gap) / n
    lw = I(2.6); sw = I(5.4); ew = CONTENT_W - lw - sw - 2 * I(0.3)
    for i, (tag, label, img, lead, body) in enumerate(T["rows"]):
        y = y0 + i * (rh + gap)
        c.card(s, M, y, lw, rh, fill=P["ask"] if not dk else P["acc"])
        d._text(s, M + I(0.25), y + I(0.2), lw - I(0.5), I(0.25), tag.upper(), 10, "#FFFFFF", bold=True)
        d._text(s, M + I(0.25), y + I(0.5), lw - I(0.5), rh - I(0.6), label, 15, "#FFFFFF", bold=True, line_spacing=1.15)
        iw, ih = Image.open(img).size; h_ = rh - I(0.1); w_ = h_ * iw / ih
        if w_ > sw: w_ = sw; h_ = w_ * ih / iw
        px = M + lw + I(0.3)
        d._rect(s, px, y + (rh - h_) / 2 - I(0.02), sw, h_ + I(0.04), fill=C["soft"] if not dk else P["d_card"], radius=I(0.08)) if w_ < sw else None
        pic = s.shapes.add_picture(img, int(d._x(px + (sw - w_) / 2, w_)), int(y + (rh - h_) / 2), width=int(w_))
        ex = M + lw + sw + I(0.6)
        d._text(s, ex, y + I(0.1), ew, rh - I(0.2), [lead, body], 14, C["text2"], line_spacing=1.25, space_after=4, anchor=MSO_ANCHOR.MIDDLE)

# ============================================================ 16 · Screenshot with callouts
def shot_callouts(c, s):
    """image_path (left, large), callouts: [(y_frac, lead, text)] to its right; right_panel: (label, [(k, v)], quote_label, quote); banner."""
    from PIL import Image
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 3, T["title"], T["source"]); c.tag(s, "16 · Screenshot + callouts")
    y0 = I(2.45); iw, ih = Image.open(T["image"]).size; w_ = I(4.3); h_ = w_ * ih / iw
    if h_ > I(3.3): h_ = I(3.3); w_ = h_ * iw / ih
    d._text(s, M, y0 - I(0.38), I(4.3), I(0.3), T["left_label"], 12, C["text3"], bold=True)
    d._rect(s, M, y0 - I(0.04), w_ + I(0.08), h_ + I(0.08), fill=C["line"], radius=I(0.06))
    s.shapes.add_picture(T["image"], int(d._x(M + I(0.04), w_)), int(y0), width=int(w_))
    cx = M + w_ + I(0.5); cw = I(2.7)
    for k, (yf, lead, txt) in enumerate(T["callouts"]):
        yy = y0 + h_ * yf
        c.dot(s, cx - I(0.22), yy + I(0.08), I(0.12), C["acc"]); d._rect(s, M + w_ + I(0.04), yy + I(0.13), cx - I(0.22) - (M + w_ + I(0.04)), I(0.012), fill=C["acc"])
        d._text(s, cx, yy - I(0.06), cw, I(0.7), [lead, txt], 12, C["text2"], line_spacing=1.15)
    rx = cx + cw + I(0.4); rw = W - M - rx
    lab, facts, ql, quote, tl, ptxt = T["right"]
    d._text(s, rx, y0 - I(0.38), rw, I(0.3), lab, 12, C["eb"], bold=True)
    c.gcard(s, rx, y0 - I(0.04), rw, I(1.15), line=C["line"] if not dk else None)
    d._text(s, rx + I(0.2), y0 + I(0.04), rw - I(0.4), I(0.3), tl, 10, C["text3"], bold=True)
    d._text(s, rx + I(0.2), y0 + I(0.34), rw - I(0.4), I(0.7), ptxt, 11, C["text2"], line_spacing=1.15)
    for j, (k, v, ic) in enumerate(facts):
        yy = y0 + I(1.3) + j * I(0.62)
        c.gcard(s, rx, yy, rw, I(0.52))
        c.icon(s, ic, rx + I(0.15), yy + I(0.14), I(0.24), C["acc"])
        d._text(s, rx + I(0.55), yy, rw - I(1.6), I(0.52), k, 12, C["text2"], anchor=MSO_ANCHOR.MIDDLE)
        d._text(s, rx + rw - I(1.1), yy, I(0.95), I(0.52), v, 12, C["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
    eyebrow(d, s, rx, y0 + I(3.1), rw, ql, C["eb"])
    d._text(s, rx, y0 + I(3.35), rw, I(0.7), quote, 12, C["text"], bold=True, line_spacing=1.2)
    by = H - I(1.15)
    c.card(s, M, by, CONTENT_W, I(0.52), fill=P["ask"] if not dk else P["acc"])
    d._text(s, M + I(0.3), by, CONTENT_W - I(0.6), I(0.52), T["banner"], 12, "#FFFFFF", bold=True, anchor=MSO_ANCHOR.MIDDLE)
def quote_txt(T): return T["right"][5] if len(T["right"]) > 5 else ""


# ============================================================ 17 · Idea cards (portfolio bento)
def idea_cards(c, s):
    """Portfolio of ideas: one large card + two stacked cards. content: section, title, source,
    big=(tag, name, body, stat, stat_caption, illustration, icon), small=[(tag, name, body, stat, stat_caption, illustration, icon)] x2."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 0, T["title"], T["source"]); c.tag(s, "17 · Idea cards")
    top, bot = I(1.95), H - I(1.25); big_w = I(6.3); col_w = CONTENT_W - big_w - I(0.25); hh = (bot - top - I(0.25)) / 2
    tag, name, body, stat, cap, il, ic = T["big"]
    c.gcard(s, M, top, big_w, bot - top, radius=I(0.17))
    c.chip(s, ic, M + I(0.4), top + I(0.35), I(0.5))
    eyebrow(d, s, M + I(1.1), top + I(0.5), I(3), tag, C["eb"])
    title(d, s, M + I(0.4), top + I(1.05), I(3.8), I(0.6), name, 28, C["text"])
    d._text(s, M + I(0.4), top + I(1.75), I(3.1), I(1.2), body, 14, C["text2"], line_spacing=1.25)
    title(d, s, M + I(0.4), bot - I(1.45), I(3.4), I(0.8), stat, 44, C["eb"])
    d._text(s, M + I(0.4), bot - I(0.65), I(3.4), I(0.4), cap, 14, C["text2"])
    d._illu(s, il, M + big_w - I(2.55), bot - I(2.6), I(2.2), dark=dk)
    for i, (tag, name, body, stat, cap, il, ic) in enumerate(T["small"]):
        x = M + big_w + I(0.25); y = top + i * (hh + I(0.25))
        c.gcard(s, x, y, col_w, hh, line=C["line"] if not dk else None, radius=I(0.17))
        c.chip(s, ic, x + I(0.3), y + I(0.28), I(0.42))
        eyebrow(d, s, x + I(0.9), y + I(0.38), I(2.4), tag, C["eb"])
        title(d, s, x + I(0.3), y + I(0.78), I(3.6), I(0.4), name, 18, C["text"])
        d._text(s, x + I(0.3), y + I(1.12), I(3.3), I(0.3), body, 11, C["text2"])
        title(d, s, x + I(0.3), y + hh - I(0.55), I(2.0), I(0.45), stat, 20, C["eb"])
        d._text(s, x + I(2.2), y + hh - I(0.5), I(1.6), I(0.4), cap, 11, C["text2"], anchor=MSO_ANCHOR.MIDDLE)
        d._illu(s, il, x + col_w - I(1.5), y + I(0.3), I(1.2), dark=dk)

# ============================================================ 18 · Idea page (one idea, one page)
def idea_page(c, s):
    """One idea on one page. content: section, title, source, hero=(name, body, illustration),
    blocks=[(label, body, icon)] x2 (problem, idea), impact=(label, stat, caption, icon), ask=(label, head, caption, icon)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 0, T["title"], T["source"]); c.tag(s, "18 · Idea page")
    top, bot = I(1.95), H - I(1.25); pw = I(3.9); gw = (CONTENT_W - pw - I(0.5)) / 2; gh = (bot - top - I(0.25)) / 2
    name, body, il = T["hero"]
    c.gcard(s, M, top, pw, bot - top, radius=I(0.17))
    ipat(s, M, top, pw, I(2.9), P["g1"] if not dk else P["d_line"], 0.4, fade=lambda fx, fy: max(0, 1 - fy * 1.1))
    d._illu(s, il, M + I(0.75), top + I(0.4), I(2.2), dark=dk)
    title(d, s, M + I(0.4), top + I(2.95), pw - I(0.8), I(0.5), name, 22, C["text"])
    d._text(s, M + I(0.4), top + I(3.45), pw - I(0.8), I(0.9), body, 14, C["text2"], line_spacing=1.2)
    gx = M + pw + I(0.25)
    cells = [(T["blocks"][0], 0, 0), (T["blocks"][1], 1, 0)]
    for (lab, txt, ic), cx_, cy_ in [(T["blocks"][0], 0, 0), (T["blocks"][1], 1, 0)]:
        x = gx + cx_ * (gw + I(0.25)); y = top
        c.gcard(s, x, y, gw, gh, line=C["line"] if not dk else None, radius=I(0.17))
        c.chip(s, ic, x + gw - I(0.85), y + I(0.25), I(0.5)); eyebrow(d, s, x + I(0.35), y + I(0.38), gw - I(1.4), lab, C["eb"])
        d._text(s, x + I(0.35), y + I(0.9), gw - I(0.7), gh - I(1.1), txt, 14, C["text"], line_spacing=1.25)
    lab, stat, cap, ic = T["impact"]; x = gx; y = top + gh + I(0.25)
    c.gcard(s, x, y, gw, gh, line=C["line"] if not dk else None, radius=I(0.17))
    c.chip(s, ic, x + gw - I(0.85), y + I(0.25), I(0.5)); eyebrow(d, s, x + I(0.35), y + I(0.38), gw - I(1.4), lab, C["eb"])
    title(d, s, x + I(0.35), y + I(0.75), gw - I(0.7), I(0.6), stat, 28, C["text"])
    d._text(s, x + I(0.35), y + I(1.35), gw - I(0.7), I(0.55), cap, 11, C["text2"])
    lab, head, cap, ic = T["ask"]; x = gx + gw + I(0.25)
    fillc = P["acc"] if not dk else P["acc"]
    c.card(s, x, y, gw, gh, fill=fillc, radius=I(0.17))
    ipat(s, x + gw * 0.55, y, gw * 0.45, gh, "#FFFFFF", 0.16, th=I(0.4), fade=lambda fx, fy: fx)
    c.chip(s, ic, x + gw - I(0.85), y + I(0.25), I(0.5), on_dark=True); eyebrow(d, s, x + I(0.35), y + I(0.38), gw - I(1.4), lab, "#FFFFFF")
    title(d, s, x + I(0.35), y + I(0.9), gw - I(0.7), I(0.9), head, 22, "#FFFFFF")
    d._text(s, x + I(0.35), y + gh - I(0.75), gw - I(0.7), I(0.6), cap, 12, "#FFFFFF")

# ============================================================ 19 · Stat columns (I-slanted columns)
def stat_columns(c, s):
    """Three slanted columns of rising height (the last one is the hero). content: section, title, source,
    cols=[(value, caption, height_in_inches)] x3, hero_index (default last)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 3, T["title"], T["source"]); c.tag(s, "19 · Stat columns")
    cols = T["cols"]; n = len(cols); hero = T.get("hero_index", n - 1)
    base = H - I(1.45); iw = I(2.3); gap = (CONTENT_W - n * iw) / (n + 0.5)
    for i, (num, cap, hgt) in enumerate(cols):
        x = M + I(0.1) + i * (iw + gap); hgt = I(hgt)
        xs = W - x - iw if c.rtl else x   # shape x (shapes do not mirror themselves; text boxes do)
        hot = i == hero
        fill = dict(grad=(P["grad"][0], P["grad"][1], 90)) if hot else dict(fill=(P["d_card"] if dk else C["soft"]))
        I_shape(s, xs, base - hgt, iw, hgt, **fill)
        tcol = "#FFFFFF" if (hot or dk) else C["text"]; ccol = "#E4E3FD" if hot else C["text2"]
        title(d, s, x + I(0.25), base - hgt + I(0.75), iw - I(0.4), I(0.8), num, 26, tcol)
        d._text(s, x + I(0.25), base - hgt + I(1.45), iw - I(0.7), I(0.7), cap, 12, ccol, line_spacing=1.2)

# ============================================================ 20 · I bar chart (column chart with I-slanted bars)
def i_bars(c, s):
    """Column chart whose bars use the Alinma I slant (same angle as the logo, never mirrored in RTL).
    content: section, title, source, categories, values, unit (shown on the first label), highlight (index, default last),
    style 'full' (parallelogram, default) | 'cut' (flat base, slanted top; recommended when exact reading matters)."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 3, T["title"], T["source"]); c.tag(s, "20 · I bar chart")
    cats, vals = T["categories"], T["values"]; n = len(vals); hi = T.get("highlight", n - 1); style = T.get("style", "full")
    top, base = I(2.15), H - I(1.9); plot_h = base - top - I(0.6); vmax = max(vals)
    slot = CONTENT_W / n; bw = I(1.1); off = bw * SL
    d._rect(s, M, base, CONTENT_W, I(0.012), fill=C["line"])
    for i, v in enumerate(vals):
        t = max(plot_h * v / vmax, I(0.12)); x = M + i * slot + (slot - bw) / 2
        xs = W - x - bw if c.rtl else x   # shape x; text boxes mirror themselves
        col = P["brand"] if i == hi else (P["g1"] if not dk else P["d_line"])
        if style == "cut":
            ff = s.shapes.build_freeform(int(xs), int(base), scale=1.0)
            ff.add_line_segments([(int(xs + bw), int(base)), (int(xs + bw), int(base - t - off)), (int(xs), int(base - t))], close=True)
            sh = ff.convert_to_shape(); top_y = base - t - off
        else:
            sh = I_shape(s, xs, base - t - off, bw, t + off, fill=col); top_y = base - t - off
        if style == "cut":
            from di_deck import rgb
            st_ = sh._element.find(qn("p:style"))
            if st_ is not None: sh._element.remove(st_)
            sh.fill.solid(); sh.fill.fore_color.rgb = rgb(col); sh.line.fill.background()
        lab = f"{v:g}" + (f" {T['unit']}" if T.get("unit") and i == 0 else "")
        d._text(s, x - I(0.4), top_y - I(0.5), bw + I(0.8), I(0.4), lab, 18, C["text"], bold=True, align=PP_ALIGN.CENTER)
        d._text(s, x - I(0.4), base + I(0.12), bw + I(0.8), I(0.4), cats[i], 14, C["text2"], align=PP_ALIGN.CENTER)

# ============================================================ 21 · Full screenshot
def screen_full(c, s):
    """A product screenshot framed at near full size. content: section, title, source, image, caption (optional line under it),
    chips=[(icon, text)] (optional, up to 3, shown under the image)."""
    from PIL import Image
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 3, T["title"], T["source"]); c.tag(s, "21 · Full screenshot")
    chips = T.get("chips", []); y0 = I(1.95); avail = H - I(1.25) - y0 - (I(0.75) if chips else 0)
    iw, ih = Image.open(T["image"]).size; h_ = avail; w_ = h_ * iw / ih
    if w_ > CONTENT_W - I(0.2): w_ = CONTENT_W - I(0.2); h_ = w_ * ih / iw
    x = M + (CONTENT_W - w_) / 2
    c.gcard(s, x - I(0.08), y0 - I(0.08), w_ + I(0.16), h_ + I(0.16), line=C["line"] if not dk else None, radius=I(0.1))
    s.shapes.add_picture(T["image"], int(d._x(x, w_)), int(y0), width=int(w_))
    if chips:
        cw = CONTENT_W / len(chips); yy = y0 + h_ + I(0.2)
        for i, (ic, txt) in enumerate(chips):
            xx = M + i * cw; c.chip(s, ic, xx, yy, I(0.45))
            d._text(s, xx + I(0.6), yy, cw - I(0.8), I(0.45), txt, 12, C["text2"], anchor=MSO_ANCHOR.MIDDLE)

# ============================================================ 19 · Compare with results (Today -> With AI, reported results panel)
def compare_results(c, s):
    """today_label / after_label; today [str] steps; after [str] steps (same count); who: [str] companies; domain chip text;
    results: [(value, caption, source)] x3 in a solid panel on the end side; results_title."""
    d, P, C, dk, T = c.d, c.P, c.C, c.dk, c.T
    c.chrome(s, T["section"], 1, T["title"], T["source"]); c.tag(s, "19 · Compare with results")
    top = I(2.0); bot = H - I(1.25); rw = I(3.6); gap = I(0.3); lw = CONTENT_W - rw - gap
    aw = I(0.5); pw = (lw - aw) / 2
    n = len(T["today"]); rh_ = I(0.2)
    # headers
    d._text(s, M, top, pw, I(0.3), T["today_label"], 12, C["text3"], bold=True)
    d._text(s, M + pw + aw, top, pw, I(0.3), T["after_label"], 12, C["eb"], bold=True)
    y0 = top + I(0.4); ah = I(3.1) if T.get("who") else bot - y0
    c.gcard(s, M, y0, pw, ah, line=C["line"] if not dk else None, radius=I(0.17))
    d._text(s, M + I(0.3), y0 + I(0.25), pw - I(0.6), ah - I(0.5), T["today"], 14, C["text2"], bullets=True, line_spacing=1.25, space_after=12, anchor=MSO_ANCHOR.MIDDLE)
    c.icon(s, "arrow-right", M + pw + (aw - I(0.34)) / 2, y0 + ah / 2 - I(0.17), I(0.34), C["acc"])
    c.card(s, M + pw + aw, y0, pw, ah, fill=P["ask"] if not dk else P["acc"], radius=I(0.17))
    d._text(s, M + pw + aw + I(0.3), y0 + I(0.25), pw - I(0.6), ah - I(0.5), T["after"], 14, "#FFFFFF", bullets=True, line_spacing=1.25, space_after=12, anchor=MSO_ANCHOR.MIDDLE)
    if T.get("who"):
        wy = y0 + ah + I(0.25)
        d._text(s, M, wy, lw, I(0.3), T["who_label"], 12, C["text3"], bold=True)
        x = M; cy = wy + I(0.4)
        for w_ in T["who"]:
            cw_ = I(0.28) + len(w_) * I(0.085)
            if x + cw_ > M + lw: x = M; cy += I(0.5)
            d._rect(s, x, cy, cw_, I(0.38), fill=C["soft"] if not dk else P["d_card"], radius=I(0.19))
            d._text(s, x, cy, cw_, I(0.38), w_, 11, C["text"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            x += cw_ + I(0.12)
    # results panel
    rx = M + lw + gap
    c.card(s, rx, top, rw, bot - top, fill=P["ask"] if not dk else P["acc"], radius=I(0.17))
    c.pattern_on = None
    ipat(s, rx + rw * 0.45, top, rw * 0.55, bot - top, "#FFFFFF", 0.12, th=I(0.4), fade=lambda fx, fy: fx)
    d._text(s, rx + I(0.35), top + I(0.25), rw - I(0.7), I(0.3), T["results_title"], 14, "#FFFFFF", bold=True)
    k = len(T["results"]); sy = top + I(0.8); sh_ = (bot - sy - I(0.1)) / k
    for i, (val, cap, src) in enumerate(T["results"]):
        y = sy + i * sh_
        if i: d._rect(s, rx + I(0.35), y - I(0.02), rw - I(0.7), I(0.012), fill="#FFFFFF")
        d._text(s, rx + I(0.35), y, rw - I(0.7), I(0.6), val, 24, "#FFFFFF", bold=True)
        d._text(s, rx + I(0.35), y + I(0.52), rw - I(0.7), I(0.3), cap, 12, "#FFFFFF", line_spacing=1.1)
        d._text(s, rx + I(0.35), y + I(0.78), rw - I(0.7), I(0.25), src, 10, "#FFFFFF", bold=False)

LAYOUTS = {"exec_summary": exec_summary, "options": options, "rag": rag, "tracker": tracker_slide, "pillars": pillars,
           "problem_solution_impact": psi, "steps": steps, "kpi_grid": kpi_grid, "feature_matrix": matrix, "two_by_two": two_by_two,
           "roadmap": roadmap, "risks": risks, "before_after": before_after, "flow_detail": flow_detail, "shot_rows": shot_rows, "shot_callouts": shot_callouts,
           "idea_cards": idea_cards, "idea_page": idea_page, "stat_columns": stat_columns, "i_bars": i_bars, "screen_full": screen_full, "compare_results": compare_results, "use_case": use_case}

try:
    from layouts_extra import LAYOUTS as _EXTRA
    LAYOUTS.update(_EXTRA)
except ImportError:
    pass

def add(d, name, content, sections=5, current=None, notes=None, tag=False):
    """Add one content slide to Deck d. name: key of LAYOUTS. content: dict (see references/layouts.md).
    sections/current: tracker length and the current section index (0-based); current defaults to content.get('current_section', 0)."""
    if name not in LAYOUTS:
        raise ValueError(f"unknown layout '{name}' — options: {', '.join(LAYOUTS)}")
    global SECTIONS
    SECTIONS = sections
    c = Ctx(d, content, tag=tag)
    if current is not None: c.current = current
    s = d._slide(c.C["bg"])
    LAYOUTS[name](c, s)
    if notes: d.notes(s, notes)
    return s
