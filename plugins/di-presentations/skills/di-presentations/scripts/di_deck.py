"""
D&I presentation builder — Alinma Bank, Data & Intelligence.

Builds native, editable PowerPoint decks in the D&I visual language,
in the Corporate or Retail theme, English (LTR) or Arabic (RTL).

    from di_deck import Deck
    d = Deck(theme="corporate", lang="en", classification="Internal")
    d.cover("Q3 performance review", "Data & Intelligence", "25/11/2026")
    d.bullets("What we found", ["…", "…"])
    d.save("deck.pptx")

Requires: python-pptx (pip install python-pptx). Fonts: Inter + IBM Plex Sans Arabic
should be installed on the machines that open the deck.
Colors mirror the D&I tokens (Figma aWYivhToxDb2iSv4xiX5zk, decisions-log v0.2.109).
"""
from __future__ import annotations

import os
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")

# ---------------------------------------------------------------- tokens
NEUTRAL = {
    "canvas": "FAFAFD",      # background/canvas  (neutral/25)
    "surface": "FFFFFF",     # background/default
    "subtle": "ECECF3",      # background/subtle  (neutral/100)
    "border": "DADAE3",      # border/default     (neutral/200)
    "border_subtle": "ECECF3",
    "text": "22222A",        # text/primary       (neutral/900)
    "text2": "52525F",       # text/secondary     (neutral/700)
    "text3": "6D6D7A",       # text/tertiary      (neutral/600)
    "white": "FFFFFF",
    "success": "006537", "success_bg": "EEFBF2",
    "warning": "6E4D00", "warning_bg": "FDF6EA",
    "error": "922929", "error_bg": "FFF4F3",
    "info": "00588D", "info_bg": "F0F8FF",
}
# Chart categorical 2–5 + other are shared by both themes (CHARTCOL-01).
CHART_SHARED = ["0EA5A2", "D9A131", "C04637", "6C3270"]
CHART_OTHER = "A3A3B0"

THEMES = {
    "corporate": {
        "name": "Corporate",
        "hero": "35316C",        # brand/800 — cover / closing background
        "hero_accent": "9E9CE1", # brand/400 — accent line on dark
        "hero_text2": "D7D7FB",  # brand/200 — secondary text on dark (AA on brand/800)
        "bold": "6460B5",        # background/brand/bold (brand/600)
        "text_brand": "4D4893",  # text/brand (brand/700)
        "tint": "EAEBFF",        # background/selected (brand/100)
        "tint_soft": "F6F6FF",   # background/hovered (brand/50)
        "chart1": "6460B5",      # chart/categorical/1
        "seq": ["9E9CE1", "827ECC", "6460B5", "4D4893", "35316C"],
        "logo": "alinma-logo-corporate.png",
    },
    "retail": {
        "name": "Retail",
        "hero": "002134",        # navy/900
        "hero_accent": "FFA08C", # coral/300
        "hero_text2": "C8DFF0",  # navy/200
        "bold": "002134",        # navy/900
        "text_brand": "23597C",  # navy/700
        "tint": "F7EAE2",        # sand/100
        "tint_soft": "FCF6F2",   # sand/50
        "chart1": "3C7398",      # navy/600
        "seq": ["7EABCC", "5B8FB3", "3C7398", "23597C", "033957"],
        "logo": "alinma-logo-retail.png",
    },
}

# ---------------------------------------------------------------- signature style (v3, 2026-11-25)
# Dark mode content palette. Neutrals/brand roles follow the D&I Dark tokens where they exist; status colors on dark
# are lightened for AA on these backgrounds (proposal — confirm against Figma Dark status tokens).
DARK = {
    "corporate": dict(canvas="1C1B33", surface="1C1B33", subtle="2A2850", border="3D3A6E", border_subtle="2E2C58",
                      text="FFFFFF", text2="D7D7FB", text3="ADABDA", white="FFFFFF", card="2A2850",
                      success="6FD59E", warning="F2C46B", error="FF9A8F", info="7CC4F0"),
    "retail": dict(canvas="00182A", surface="00182A", subtle="0B2C44", border="1E4663", border_subtle="123650",
                   text="FFFFFF", text2="C8DFF0", text3="9DBBD2", white="FFFFFF", card="0B2C44",
                   success="6FD59E", warning="F2C46B", error="FF9A8F", info="7CC4F0"),
}
DARK_THEME = {
    "corporate": dict(bold="9E9CE1", text_brand="BBBBF2", tint="2A2850", tint_soft="24224A", chart1="9E9CE1",
                      logo="alinma-logo-white.png", ask="4D4893"),
    "retail": dict(bold="7EABCC", text_brand="A4C6E0", tint="0B2C44", tint_soft="082539", chart1="7EABCC",
                   logo="alinma-logo-white.png", ask="23597C"),
}
CHART_SHARED_DARK = ["3AACA9", "E9B452", "EF806F", "CE92D1"]   # CHARTCOL-01 Dark
# illustration colors: (accent, glass start, glass end); "ondark" = on dark backgrounds
ILLU_COLORS = {
    "corporate": {"light": ("#6460B5", "#BBBBF2", "#F6F6FF"), "dark": ("#9E9CE1", "#BBBBF2", "#F6F6FF")},
    "retail": {"light": ("#23597C", "#A4C6E0", "#F2F8FC"), "dark": ("#7EABCC", "#A4C6E0", "#F2F8FC")},
}
LIGHT_ASK = {"corporate": "6460B5", "retail": "23597C"}  # solid ask/hero card on light slides: brand/600, navy/700 (never the darkest shade; Ahmed 2026-12-01)
# Outline illustration colours (signature style): ink · accent · tint · grey, per brand and mode
OUTLINE_COLORS = {
    "corporate": {"light": dict(ink="#4D4893", acc="#6460B5", tint="#D7D7FB", grey="#E4E3F7"),
                  "dark":  dict(ink="#D7D7FB", acc="#9E9CE1", tint="#4D4893", grey="#2A2850")},
    "retail":    {"light": dict(ink="#23597C", acc="#3C7398", tint="#C8DFF0", grey="#F7EAE2"),
                  "dark":  dict(ink="#C8DFF0", acc="#7EABCC", tint="#23597C", grey="#0B2C44")},
}
SIG_DEFAULT_ILLU = {"cover": "idea-launch", "closing": "record-submitted"}
HERO_PATTERNS = ("stagger", "facets", "halftone", "echo", "echo2", "brandfield", "brandplane")   # the pattern is the hero of cover/closing: title stays 7in wide
PATTERNS = ("flow", "dots", "beams", "stagger", "facets", "halftone", "echo", "echo2", "brandfield", "brandplane")

FONT_LATIN = "Inter"
FONT_ARABIC = "IBM Plex Sans Arabic"
FONT_SYSTEM = "Arial"   # default: on every Windows and Mac PC, has Arabic glyphs; Liberation Sans (metric-compatible) renders the check
FONTS_DS = bool(os.environ.get("DI_FONTS", "").lower() in ("ds", "design-system", "custom"))

# ---------------------------------------------------------------- grid (16:9)
W, H = Inches(13.333), Inches(7.5)
M = Inches(0.67)                 # outer margin (48 pt)
GUT = Inches(0.33)               # gutter (24 pt)
CONTENT_TOP = Inches(1.75)       # below title block
CONTENT_BOTTOM = H - Inches(0.85)
CONTENT_W = W - 2 * M

# type scale (pt) — only these sizes
T_COVER, T_TITLE, T_H2, T_BODY, T_SMALL, T_CAPTION, T_KPI, T_STATEMENT = 40, 28, 20, 18, 14, 12, 40, 32


def rgb(h: str) -> RGBColor:
    return RGBColor.from_string(h.lstrip("#"))


class Deck:
    def __init__(self, theme: str = "corporate", lang: str = "en", classification: str | None = "Internal",
                 footer_text: str | None = None, style: str = "classic", mode: str = "light", pattern: str = "flow", fonts: str | None = None):
        """style: classic (flat hero colors) | aurora (light hero slides with Aurora + illustrations)
        | aurora_dark (dark hero slides with Aurora + illustrations). Content slides are the same in all styles:
        Aurora never goes behind data (AURORA-05)."""
        theme = theme.lower()
        if style not in ("signature", "classic", "aurora", "aurora_dark", "immersive"):
            raise ValueError("style must be 'signature', 'classic', 'aurora', 'aurora_dark' or 'immersive'")
        if mode not in ("light", "dark") or pattern not in PATTERNS:
            raise ValueError("mode must be 'light'|'dark'; pattern 'flow'|'dots'|'beams'")
        self.mode, self.pattern = mode, pattern
        self.sig = style == "signature"
        self.dark = self.sig and mode == "dark"
        self.style = style
        if theme not in THEMES:
            raise ValueError("theme must be 'corporate' or 'retail'")
        self.t = dict(THEMES[theme])
        self.theme = theme
        self.c = dict(NEUTRAL); self.chart_shared = CHART_SHARED
        self.t["ask"] = LIGHT_ASK[theme]
        if self.dark:   # dark content slides too (signature dark): swap neutral + brand roles
            self.c.update(DARK[theme]); self.t.update(DARK_THEME[theme]); self.chart_shared = CHART_SHARED_DARK
        self.rtl = lang.lower().startswith("ar")
        fonts = fonts or ("ds" if FONTS_DS else "system")   # "system" (default) = Arial on every PC; "ds" = Inter + IBM Plex Sans Arabic (needs the fonts installed or embedded)
        self.font = FONT_SYSTEM if fonts == "system" else (FONT_ARABIC if self.rtl else FONT_LATIN)
        self.classification = classification
        self.footer_text = footer_text or ("البيانات والذكاء · مصرف الإنماء" if self.rtl else "Data & Intelligence · Alinma Bank")
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = W, H
        self._blank = self.prs.slide_layouts[6]
        self.n = 0

    # ------------------------------------------------------------ primitives
    def _x(self, x, w):
        """Mirror an x position for RTL."""
        return W - x - w if self.rtl else x

    def _slide(self, bg: str):
        s = self.prs.slides.add_slide(self._blank)
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = rgb(bg)
        self.n += 1
        return s

    def _rect(self, s, x, y, w, h, fill=None, line=None, radius=None, mirror=True):
        shape = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                                   self._x(x, w) if mirror else x, y, w, h)
        if radius:
            shape.adjustments[0] = min(0.5, radius / min(w, h))
        if fill:
            shape.fill.solid(); shape.fill.fore_color.rgb = rgb(fill)
        else:
            shape.fill.background()
        if line:
            shape.line.color.rgb = rgb(line); shape.line.width = Pt(0.75)
        else:
            shape.line.fill.background()
        shape.shadow.inherit = False
        st = shape._element.find(qn("p:style"))  # drop theme style (LibreOffice/Keynote still draw its shadow)
        if st is not None: shape._element.remove(st)
        return shape

    def _text(self, s, x, y, w, h, text, size=T_BODY, color=None, bold=False, anchor=MSO_ANCHOR.TOP,
              align=None, line_spacing=1.15, mirror=True, bullets=False, space_after=6):
        tb = s.shapes.add_textbox(self._x(x, w) if mirror else x, y, w, h)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = anchor
        lines = text if isinstance(text, list) else [text]
        for i, line in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            self._para(p, line, size, color or self.c["text"], bold, align, line_spacing, bullets, space_after)
        return tb

    def _para(self, p, text, size, color, bold, align, line_spacing, bullets=False, space_after=6):
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        p.alignment = align if align is not None else (PP_ALIGN.RIGHT if self.rtl else PP_ALIGN.LEFT)
        pPr = p._p.get_or_add_pPr()
        if self.rtl:
            pPr.set("rtl", "1")
        if bullets:
            pPr.set("marL", str(Emu(Inches(0.3)))); pPr.set("indent", str(-Emu(Inches(0.3))))
            bu = pPr.makeelement(qn("a:buClr"), {}); clr = bu.makeelement(qn("a:srgbClr"), {"val": self.t["bold"]}); bu.append(clr); pPr.append(bu)
            pPr.append(pPr.makeelement(qn("a:buChar"), {"char": "•"}))
        r = p.add_run()
        r.text = text
        f = r.font
        f.size = Pt(size); f.bold = bold; f.color.rgb = rgb(color); f.name = self.font
        rPr = r._r.get_or_add_rPr()
        for tag in ("a:latin", "a:cs"):
            el = rPr.find(qn(tag))
            if el is None:
                el = rPr.makeelement(qn(tag), {}); rPr.append(el)
            el.set("typeface", self.font)
        if self.rtl:
            rPr.set("lang", "ar-SA")
        return r

    def _logo(self, s, which, x, y, h):
        path = os.path.join(ASSETS, which)
        pic = s.shapes.add_picture(path, 0, y, height=h)
        pic.left = int(self._x(x, pic.width))
        return pic

    def _aurora(self, s, strength="strong"):
        """Full-slide Aurora wash (pre-rendered from tokens). Call right after _slide so it sits behind everything."""
        mode = "dark" if self.style == "aurora_dark" else "light"
        path = os.path.join(ASSETS, "aurora", f"aurora-{mode}-{strength}-{'rtl' if self.rtl else 'ltr'}.png")
        return s.shapes.add_picture(path, 0, 0, W, H)

    def _illu(self, s, name, x, y, h, dark=False, sparkles=False):
        """Illustration at the given start-side x (mirrored for RTL).
        signature style: outline set (assets/outline, native editable shapes, border 2 px; sparkles only on the cover).
        other styles: pre-rendered glass PNGs. dark=True on hero backgrounds. See references/illustrations.md."""
        if self.sig:
            from svg2shapes import add_svg
            from outline_illus import outline_svg
            import re
            col = OUTLINE_COLORS[self.theme]["dark" if self.dark else "light"]
            svg = outline_svg(name, border=1.25, sparkles=sparkles, **col)
            vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
            w = int(h * vb[2] / vb[3])
            return add_svg(s, svg, int(self._x(x, w)), y, h=h)
        path = os.path.join(ASSETS, "illustrations", f"{self.theme}{'-ondark' if dark else ''}-{name}.png")
        if not os.path.exists(path):
            raise ValueError(f"unknown illustration '{name}' — see references/illustrations.md")
        pic = s.shapes.add_picture(path, 0, y, height=h)
        pic.left = int(self._x(x, pic.width))
        return pic

    def _lines(self, text, size, width):
        """Rough line count for a bold title (avg glyph ≈ 0.55 em Latin, 0.5 em Arabic)."""
        import math
        em = 0.5 if self.rtl else 0.55
        return max(1, math.ceil(len(text) * em * size / 72 / (width / 914400)))

    def _track(self, tb, spc):
        """Letter spacing in 1/100 pt. Arabic is never tracked (W3C alreq)."""
        if self.rtl: return tb
        for p in tb.text_frame.paragraphs:
            for r in p.runs: r._r.get_or_add_rPr().set("spc", str(spc))
        return tb

    def _eyebrow(self, s, x, y, w, text, color):
        """Small label above a title: 12 Bold, CAPS +10% in English; Arabic as written (no caps, no tracking)."""
        return self._track(self._text(s, x, y, w, Inches(0.3), text if self.rtl else text.upper(), T_CAPTION, color, bold=True), 120)

    def _title_block(self, s, title, subtitle, tw, c, base_y=Inches(3.25), size=None):
        """Title + subtitle that never overlap: a 2-line title grows upward, subtitle follows the title."""
        size = size or T_COVER
        n = min(self._lines(title, size, tw), 4)
        lh = Pt(size * 1.15)
        y = base_y - lh * (n - 1)
        self._text(s, M, y, tw, lh * n, title, size, c["title"], bold=True, line_spacing=1.05)
        if subtitle:
            self._text(s, M, base_y + lh + Inches(0.2), tw, Inches(0.6), subtitle, T_H2, c["sub"])
        return y

    def _hero(self, strength="strong", kind="cover"):
        """Background for cover/closing/section per style. Returns (slide, colors)."""
        if self.sig:
            s = self._slide(self.t["hero"] if self.dark else self.c["surface"])
            s.shapes.add_picture(os.path.join(ASSETS, "backgrounds", f"bg-{self.pattern}-{self.theme}-{self.mode}.jpg"), 0, 0, W, H)
            if self.rtl:   # pattern + glow sit at the end side
                pic = s.shapes[-1]; pic._element.spPr.find(qn("a:xfrm")).set("flipH", "1")
            if self.pattern in ("brandfield", "brandplane"):   # solid brand field: white text and logo in both modes
                return s, dict(title="#FFFFFF", sub="#E4E3FD", meta="#E4E3FD", accent="#FFFFFF", logo="alinma-logo-white.png", rule="#FFFFFF")
            if self.dark:
                return s, dict(title=NEUTRAL["white"], sub=self.c["text2"], meta=self.c["text2"], accent=self.t["text_brand"],
                               logo="alinma-logo-white.png", rule=self.c["border"])
            return s, dict(title=NEUTRAL["text"], sub=NEUTRAL["text2"], meta=NEUTRAL["text2"], accent=THEMES[self.theme]["text_brand"],
                           logo=self.t["logo"], rule=NEUTRAL["border"])
        if self.style == "immersive":
            s = self._slide(self.t["hero"])
            s.shapes.add_picture(os.path.join(ASSETS, "immersive", f"{self.theme}-{kind}.jpg"), 0, 0, W, H)
            return s, dict(title=self.c["white"], sub=self.t["hero_text2"], meta=self.t["hero_text2"], accent=self.t["hero_accent"],
                           logo="alinma-logo-white.png", baked=True)
        if self.style == "aurora":
            s = self._slide(self.c["canvas"]); self._aurora(s, strength)
            return s, dict(title=self.c["text"], sub=self.c["text2"], meta=self.c["text2"], accent=self.t["bold"],
                           logo=self.t["logo"])
        s = self._slide(self.t["hero"])
        if self.style == "aurora_dark":
            self._aurora(s, strength)
        return s, dict(title=self.c["white"], sub=self.t["hero_text2"], meta=self.t["hero_text2"], accent=self.t["hero_accent"],
                       logo="alinma-logo-white.png")

    def _chip(self, s, name, x, y, size, on_dark=False):
        """D&I icon in a circle. chip_style: 'tint' (soft circle, old) | 'ring' (white circle, brand ring, larger icon) | 'solid' (brand circle, white icon).
        on_dark: white circle + brand icon (on solid brand cards)."""
        from svg2shapes import add_svg, icon_svg
        st = getattr(self, "chip_style", "tint")
        brand = "#" + self.t["ask"].lstrip("#") if not self.dark else "#" + self.t["bold"].lstrip("#")
        if on_dark:
            fill, col, line, k, sw = "FFFFFF", brand, None, 0.52, 1.75
        elif st == "solid":
            fill, col, line, k, sw = brand.lstrip("#"), "#FFFFFF", None, 0.54, 2.0
        elif st == "ring":
            fill = "FFFFFF" if not self.dark else "2A2850"; col = "#" + self.t["text_brand"].lstrip("#"); line = brand; k, sw = 0.56, 2.0
        else:
            fill = self.t["tint"].lstrip("#") if not self.dark else "2A2850"; col = "#" + self.t["text_brand"].lstrip("#"); line = None; k, sw = 0.5, 1.75
        if st in ("bare", "bare_bar"):   # no container: the icon itself, larger, in brand colour (white on solid brand cards)
            col = "#FFFFFF" if on_dark else "#" + self.t["text_brand"].lstrip("#")
            isz = int(size * 0.72)
            add_svg(s, icon_svg(name, os.path.join(ASSETS, "di-icons.svg")), int(self._x(x + (size - isz) / 2, isz)), int(y + (size - isz) / 2), w=isz, color=col, stroke_width=1.75)
            if st == "bare_bar" and not on_dark:
                self._rect(s, x + size + Inches(0.08), y + size * 0.12, Emu(12700), size * 0.76, fill=self.t["bold"].lstrip("#"))
            return
        r = self._rect(s, x, y, size, size, fill=fill, line=line, radius=size / 2)
        if line:
            r.line.width = Pt(1.5)
        isz = int(size * k)
        add_svg(s, icon_svg(name, os.path.join(ASSETS, "di-icons.svg")), int(self._x(x + (size - isz) / 2, isz)), int(y + (size - isz) / 2), w=isz, color=col, stroke_width=sw)

    def _gcard(self, s, x, y, w, h, radius=None, line=True):
        """Card with a soft gradient (white -> brand tint; dark: card -> lifted card)."""
        from devices import blend
        from pptx.dml.color import RGBColor
        tint = self.t["tint"].lstrip("#")
        c1, c2 = ("2A2850", blend("#2A2850", "#3D3A6E", 0.6).lstrip("#")) if self.dark else ("FFFFFF", tint)
        sh = self._rect(s, x, y, w, h, fill=c1, line=self.c["border_subtle"] if (line and not self.dark) else None, radius=radius or Inches(0.17))
        sh.fill.gradient(); sh.fill.gradient_angle = 315
        st = sh.fill.gradient_stops
        st[0].color.rgb = rgb(c1); st[0].position = 0; st[1].color.rgb = rgb(c2); st[1].position = 1
        return sh

    def _pattern(self, s):
        """Canvas pattern: staggered Alinma I tiles in the top-end corner, fading toward the title (signature style)."""
        from devices import ipat
        col, a = ("3D3A6E", 0.55) if self.dark else (self.t["seq"][0].lstrip("#") if False else ("BBBBF2" if self.theme == "corporate" else "A4C6E0"), 0.55)
        if self.rtl:
            ipat(s, 0, 0, Inches(5.2), Inches(1.55), col, a, fade=lambda fx, fy: (1 - fx) * max(0, 1 - fy * 0.5))
        else:
            ipat(s, W - Inches(5.2), 0, Inches(5.2), Inches(1.55), col, a, fade=lambda fx, fy: fx * max(0, 1 - fy * 0.5))

    def _chrome(self, s, title, subtitle=None, eyebrow=None):
        """Title block + footer for content slides."""
        if self.sig:
            self._pattern(s)
            self._rect(s, M, Inches(0.5), Inches(0.5), Inches(0.06), fill=self.t["bold"])
            if eyebrow:
                self._eyebrow(s, M, Inches(0.68), CONTENT_W, eyebrow, self.t["text_brand"])
            ty = Inches(0.98) if eyebrow else Inches(0.72)
            self._track(self._text(s, M, ty, CONTENT_W, Inches(0.6), title, T_TITLE, self.c["text"], bold=True), -56)
            if subtitle:
                self._text(s, M, ty + Inches(0.58), CONTENT_W, Inches(0.4), subtitle, T_SMALL + 2, self.c["text2"])
            fy = H - Inches(0.55)
            cs = getattr(self, "chrome_style", "d")
            if cs != "a":
                self._hf_option(s, cs, eyebrow, fy); return
            self._rect(s, M, fy - Inches(0.12), CONTENT_W, Emu(9525), fill=self.c["border_subtle"])
            self._logo(s, self.t["logo"], M, fy, Inches(0.26))
            right = f"{self.classification}   ·   {self.n}" if self.classification else str(self.n)
            self._text(s, W - M - Inches(4), fy, Inches(4), Inches(0.3), right, T_CAPTION, self.c["text3"],
                       align=PP_ALIGN.LEFT if self.rtl else PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
            self._text(s, M + Inches(1.0), fy, Inches(5), Inches(0.3), self.footer_text, T_CAPTION, self.c["text3"], anchor=MSO_ANCHOR.MIDDLE)
            return
        band = self.style == "immersive"
        if band:   # header band: Aurora field above the content, never behind data
            s.shapes.add_picture(os.path.join(ASSETS, "immersive", f"{self.theme}-band.jpg"), 0, 0, W, Inches(1.45))
        self._rect(s, M, Inches(0.42 if band else 0.55), Inches(0.5), Inches(0.06), fill=self.t["hero_accent"] if band else self.t["bold"])
        self._text(s, M, Inches(0.55 if band else 0.72), CONTENT_W, Inches(0.6), title, T_TITLE, self.c["white"] if band else self.c["text"], bold=True)
        if subtitle:
            self._text(s, M, Inches(1.25), CONTENT_W, Inches(0.4), subtitle, T_SMALL + 2, self.c["text2"])
        # footer: logo at the start, classification + number at the end
        fy = H - Inches(0.55)
        self._rect(s, M, fy - Inches(0.12), CONTENT_W, Emu(9525), fill=self.c["border_subtle"])
        self._logo(s, self.t["logo"], M, fy, Inches(0.26))
        right = f"{self.classification}   ·   {self.n}" if self.classification else str(self.n)
        align = PP_ALIGN.LEFT if self.rtl else PP_ALIGN.RIGHT
        self._text(s, W - M - Inches(4), fy, Inches(4), Inches(0.3), right, T_CAPTION, self.c["text3"], align=align, anchor=MSO_ANCHOR.MIDDLE)
        self._text(s, M + Inches(1.0), fy, Inches(5), Inches(0.3), self.footer_text, T_CAPTION, self.c["text3"], anchor=MSO_ANCHOR.MIDDLE)

    def _hf_option(self, s, cs, eyebrow, fy):
        """Header/footer options b, c, d (chrome_style). a = original."""
        from pptx.enum.shapes import MSO_SHAPE
        al = PP_ALIGN.LEFT if self.rtl else PP_ALIGN.RIGHT
        if cs == "b":   # full-width brand top bar + footer: logo | deck name centred | page chip
            self._rect(s, 0, 0, W, Inches(0.09), fill=self.t["bold"])
            self._logo(s, self.t["logo"], M, fy, Inches(0.26))
            self._text(s, M, fy, CONTENT_W, Inches(0.3), self.footer_text, T_CAPTION, self.c["text3"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            chip = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, int(W - M - Inches(0.6)), int(fy), int(Inches(0.6)), int(Inches(0.3)))
            chip.adjustments[0] = 0.5; chip.fill.solid(); chip.fill.fore_color.rgb = rgb(self.c["border_subtle"]); chip.line.fill.background(); chip.shadow.inherit = False
            st = chip._element.find(qn("p:style"))
            if st is not None: chip._element.remove(st)
            self._text(s, W - M - Inches(0.6), fy, Inches(0.6), Inches(0.3), f"{self.n:02d}", T_CAPTION, self.c["text"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            if self.classification:
                self._text(s, W - M - Inches(3.2), fy, Inches(2.4), Inches(0.3), self.classification, T_CAPTION, self.c["text3"], align=al, anchor=MSO_ANCHOR.MIDDLE)
        elif cs == "c":   # running header (logo start, deck name end, hairline) + footer: section start, page n end
            self._logo(s, self.t["logo"], M, Inches(0.2), Inches(0.22))
            self._text(s, W - M - Inches(5), Inches(0.2), Inches(5), Inches(0.25), self.footer_text, T_CAPTION, self.c["text3"], align=al, anchor=MSO_ANCHOR.MIDDLE)
            self._rect(s, M, Inches(0.5), CONTENT_W, Emu(9525), fill=self.c["border_subtle"])
            self._text(s, M, fy, Inches(6), Inches(0.3), eyebrow or "", T_CAPTION, self.t["text_brand"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
            right = f"{self.classification}   ·   {self.n}" if self.classification else str(self.n)
            self._text(s, W - M - Inches(4), fy, Inches(4), Inches(0.3), right, T_CAPTION, self.c["text3"], align=al, anchor=MSO_ANCHOR.MIDDLE)
        else:   # d (default): hairline, logo start, bold page number end
            self._rect(s, M, fy - Inches(0.12), CONTENT_W, Emu(9525), fill=self.c["border_subtle"])
            self._logo(s, self.t["logo"], M, fy, Inches(0.26))
            self._text(s, W - M - Inches(4), fy, Inches(4), Inches(0.3), f"{self.n:02d}", 12, self.t["text_brand"], bold=True, align=al, anchor=MSO_ANCHOR.MIDDLE)

    def notes(self, s, text):
        s.notes_slide.notes_text_frame.text = text

    # ------------------------------------------------------------ slide types
    def cover(self, title, subtitle=None, meta=None, illustration=None, notes=None):
        """illustration: name from references/illustrations.md (aurora styles: defaults to 'growth')."""
        s, c = self._hero("strong", "cover")
        if c.get("baked"):
            illustration = None; tw = Inches(6.6)   # art (aurora field + glass illustration) is baked into the background
        else:
            if self.style != "classic" and illustration is None:
                illustration = SIG_DEFAULT_ILLU["cover"] if self.sig else "growth"
            tw = Inches(6.1 if self.pattern in ("brandfield", "brandplane") else 7.0) if (illustration or self.pattern in HERO_PATTERNS) else Inches(10)
        self._logo(s, c["logo"], M, Inches(0.6), Inches(0.45))
        ty = self._title_block(s, title, subtitle, tw, c, size=44 if c.get("baked") else (38 if self.pattern in ("brandfield", "brandplane") else None))
        self._rect(s, M, ty - Inches(0.25), Inches(0.9), Inches(0.08), fill=c["accent"])
        if illustration:
            self._illu(s, illustration, W - M - Inches(3.9), Inches(1.9), Inches(3.6), dark=self.style != "aurora", sparkles=True)
        if meta:
            self._text(s, M, H - Inches(1.0), Inches(8), Inches(0.4), meta, T_SMALL, c["meta"])
        if self.classification:
            al = PP_ALIGN.LEFT if self.rtl else PP_ALIGN.RIGHT
            self._text(s, W - M - Inches(3), H - Inches(1.0), Inches(3), Inches(0.4), self.classification, T_SMALL, c["meta"], align=al)
        if notes: self.notes(s, notes)
        return s

    def agenda(self, items, title=None, notes=None):
        s = self._slide(self.c["surface"])
        self._chrome(s, title or ("جدول الأعمال" if self.rtl else "Agenda"))
        rows = len(items); gap = Inches(0.14)
        rh = min(Inches(0.85), int((CONTENT_BOTTOM - CONTENT_TOP - gap * (rows - 1)) / rows))
        y = CONTENT_TOP
        for i, it in enumerate(items, 1):
            self._rect(s, M, y, Inches(8.5), rh, fill=self.t["tint_soft"], radius=Inches(0.12))
            self._text(s, M + Inches(0.3), y, Inches(0.8), rh, f"{i:02d}", T_H2, self.t["text_brand"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
            self._text(s, M + Inches(1.2), y, Inches(7.0), rh, it, T_BODY, self.c["text"], anchor=MSO_ANCHOR.MIDDLE)
            y += rh + gap
        if notes: self.notes(s, notes)
        return s

    def section(self, number, title, subtitle=None, illustration=None, notes=None):
        if self.style == "classic":
            s = self._slide(self.t["tint"]); c = dict(num=self.t["bold"], title=self.c["text"], sub=self.c["text2"], logo=self.t["logo"])
        else:
            s, h = self._hero("soft", "section")
            c = dict(num=h["accent"] if self.style in ("aurora_dark", "immersive") else self.t["bold"], title=h["title"], sub=h["sub"], logo=h["logo"])
            if h.get("baked"): illustration = None
        tw = Inches(7.4) if (illustration or self.style == "immersive") else Inches(10)
        if self.sig and self.pattern in ("brandfield", "brandplane") and not illustration: tw = Inches(6.1)
        ty = self._title_block(s, title, subtitle, tw, c, base_y=Inches(3.75))
        self._text(s, M, ty - Inches(1.6), Inches(4), Inches(1.5), f"{number:02d}" if isinstance(number, int) else str(number),
                   96, c["num"], bold=True, anchor=MSO_ANCHOR.BOTTOM)
        if illustration:
            self._illu(s, illustration, W - M - Inches(3.6), Inches(2.0), Inches(3.3), dark=self.style == "aurora_dark")
        self._logo(s, c["logo"], M, H - Inches(0.85), Inches(0.32))
        if notes: self.notes(s, notes)
        return s

    def bullets(self, title, items, subtitle=None, takeaway=None, notes=None, flip=False, takeaway_label=None, eyebrow=None):
        """Max ~5 items. items: str | (text, icon) | (text, icon, detail). Signature style draws each as a gradient row card with an icon
        (or its number); the takeaway is a solid brand card at the end side. Other styles keep the plain list."""
        s = self._slide(self.c["surface"])
        self._chrome(s, title, subtitle, eyebrow=eyebrow)
        if not self.sig:
            bw = Inches(7.6) if takeaway else CONTENT_W
            self._text(s, M, CONTENT_TOP + Inches(0.1), bw, CONTENT_BOTTOM - CONTENT_TOP, items, T_BODY + 2, self.c["text"],
                       bullets=True, line_spacing=1.2, space_after=14)
            if takeaway: self._takeaway(s, takeaway)
            if notes: self.notes(s, notes)
            return s
        top = (Inches(2.25) if (eyebrow and subtitle) else CONTENT_TOP + Inches(0.15)); avail = CONTENT_BOTTOM - top - Inches(0.1)
        n = len(items); gap = Inches(0.2); rh = min(Inches(1.15), int((avail - gap * (n - 1)) / n))
        bw = Inches(7.6) if takeaway else CONTENT_W
        rx = (M + CONTENT_W - bw) if (flip and takeaway) else M   # flip: takeaway card at the start side, rows at the end side
        for i, it in enumerate(items):
            text, icon, detail = (it, None, None) if isinstance(it, str) else (tuple(it) + (None, None))[:3]
            y = top + i * (rh + gap)
            self._gcard(s, rx, y, bw, rh)
            csz = min(Inches(0.62), int(rh * 0.7))   # keep padding inside the row when many items shrink it
            if icon: self._chip(s, icon, rx + Inches(0.3), y + (rh - csz) / 2, csz)
            else:
                self._rect(s, rx + Inches(0.3), y + (rh - csz) / 2, csz, csz, fill=self.t["tint"].lstrip("#") if not self.dark else "2A2850", radius=csz / 2)
                self._text(s, rx + Inches(0.3), y + (rh - csz) / 2, csz, csz, str(i + 1), T_BODY, self.t["text_brand"], bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            tx = rx + Inches(1.15)
            if detail:
                self._text(s, tx, y + Inches(0.14), bw - Inches(1.5), Inches(0.45), text, T_BODY + 2, self.c["text"], bold=True)
                self._text(s, tx, y + Inches(0.6), bw - Inches(1.5), Inches(0.4), detail, T_SMALL, self.c["text2"])
            else:
                self._text(s, tx, y, bw - Inches(1.5), rh, text, T_BODY + 2, self.c["text"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        if takeaway:
            x = (M if flip else M + Inches(8.1)); w = CONTENT_W - Inches(8.1); h = n * rh + (n - 1) * gap
            self._rect(s, x, top, w, h, fill=self.t["ask"].lstrip("#") if not self.dark else self.t["bold"].lstrip("#"), radius=Inches(0.17))
            from devices import I_glyph, ipat
            ipat(s, x + w * 0.35, top, w * 0.65, h, "FFFFFF", 0.14, th=Inches(0.42), fade=lambda fx, fy: fx * fy)
            self._text(s, x + Inches(0.4), top + Inches(0.4), w - Inches(0.8), Inches(0.4),
                       takeaway_label or ("الخلاصة" if self.rtl else "KEY TAKEAWAY"), T_SMALL, "FFFFFF", bold=True)
            self._text(s, x + Inches(0.4), top + Inches(0.95), w - Inches(0.8), h - Inches(1.2), takeaway, T_BODY + 4, "FFFFFF", bold=True, line_spacing=1.2)
        if notes: self.notes(s, notes)
        return s

    def _takeaway(self, s, text, label=None):
        x = M + Inches(8.1); w = CONTENT_W - Inches(8.1)
        self._rect(s, x, CONTENT_TOP, w, Inches(3.2), fill=self.t["tint"], radius=Inches(0.16))
        self._rect(s, x, CONTENT_TOP, Inches(0.08), Inches(3.2), fill=self.t["bold"])
        self._text(s, x + Inches(0.4), CONTENT_TOP + Inches(0.35), w - Inches(0.7), Inches(0.4),
                   label or ("الخلاصة" if self.rtl else "Key takeaway"), T_SMALL, self.t["text_brand"], bold=True)
        self._text(s, x + Inches(0.4), CONTENT_TOP + Inches(0.85), w - Inches(0.7), Inches(2.2), text, T_BODY, self.c["text"], line_spacing=1.2)

    def kpis(self, title, items, subtitle=None, takeaway=None, notes=None):
        """items: list of dict(label, value, delta=None, sentiment='positive'|'negative'|'neutral', caption=None, icon=None). 2–4 items.
        takeaway: one sentence shown in a solid brand band under the cards."""
        s = self._slide(self.c["canvas"])
        self._chrome(s, title, subtitle)
        n = len(items); cw = int((CONTENT_W - GUT * (n - 1)) / n); ch = Inches(2.7)
        y = CONTENT_TOP + Inches(0.3)
        for i, k in enumerate(items):
            x = M + i * (cw + GUT)
            if self.sig: self._gcard(s, x, y, cw, ch)
            else: self._rect(s, x, y, cw, ch, fill=self.c["surface"], line=self.c["border_subtle"], radius=Inches(0.17))
            pad = Inches(0.3)
            if self.sig and k.get("icon"): self._chip(s, k["icon"], x + cw - pad - Inches(0.5), y + Inches(0.22), Inches(0.5))
            self._text(s, x + pad, y + pad, cw - 2 * pad - (Inches(0.6) if k.get("icon") else 0), Inches(0.35), k["label"], T_SMALL, self.c["text2"], bold=False)
            vsize = T_KPI if n <= 3 else T_KPI - 12  # 4 cards: 28 pt so "SAR 18.6B" stays on one line
            self._text(s, x + pad, y + pad + Inches(0.6), cw - 2 * pad, Inches(0.8), k["value"], vsize, self.c["text"], bold=True)
            if k.get("delta"):
                col = {"positive": self.c["success"], "negative": self.c["error"]}.get(k.get("sentiment", "neutral"), self.c["text2"])
                arrow = "▲" if k["delta"].strip().startswith("+") else ("▼" if k["delta"].strip().startswith(("-", "−")) else "•")
                dtext = f"{arrow} \u2066{k['delta']}\u2069" if self.rtl else f"{arrow} {k['delta']}"  # LTR isolate keeps "+0.06 pt" intact in Arabic
                self._text(s, x + pad, y + pad + Inches(1.45), cw - 2 * pad, Inches(0.35), dtext, T_SMALL, col, bold=True)
            if k.get("caption"):
                self._text(s, x + pad, y + pad + Inches(1.9), cw - 2 * pad, Inches(0.3), k["caption"], T_CAPTION, self.c["text2"])
        if takeaway:
            by = y + ch + Inches(0.3)
            self._rect(s, M, by, CONTENT_W, Inches(0.8), fill=self.t["ask"].lstrip("#") if not self.dark else self.t["bold"].lstrip("#"), radius=Inches(0.17))
            from devices import I_glyph
            I_glyph(s, self._x(M + Inches(0.35), Inches(0.46) * 0.39), by + Inches(0.17), Inches(0.46), fill="#FFFFFF", alpha=0.9)
            self._text(s, M + Inches(1.0), by, CONTENT_W - Inches(1.4), Inches(0.8), takeaway, T_BODY, "FFFFFF", bold=True, anchor=MSO_ANCHOR.MIDDLE)
        if notes: self.notes(s, notes)
        return s

    def chart(self, title, categories, series, kind="bar", subtitle=None, takeaway=None, unit=None, notes=None):
        """Full-width chart slide. series: dict name -> list of numbers (None = gap). kind: bar | column_stacked | line | donut | pie.
        Max 5 series; colors follow chart/categorical 1..5 (donut slices too)."""
        s = self._slide(self.c["surface"])
        self._chrome(s, title, subtitle)
        cw = Inches(7.6) if takeaway else CONTENT_W
        self.chart_at(s, M, CONTENT_TOP, cw, CONTENT_BOTTOM - CONTENT_TOP - Inches(0.1), categories, series, kind=kind, unit=unit)
        if takeaway:
            self._takeaway(s, takeaway)
        if notes: self.notes(s, notes)
        return s

    def chart_at(self, s, x, y, w, h, categories, series, kind="bar", unit=None, labels=None, legend=None, font=None, layout="auto", axis=True, bg=None):
        """Native chart at (x, y, w, h) with the D&I styling; used by chart() and by layouts that embed small charts.
        labels: data labels on points/bars (default: donut only). legend: default = more than one series or donut.
        font: base font size in pt (default T_CAPTION). layout: (x, y, w, h) fractions for the inner plot area, "auto" = set for
        charts under 3.2 in tall (small charts otherwise collapse to a sliver), None = renderer default. axis=False hides the
        value axis and gridlines (use when bars carry data labels). bg: colour behind the chart (slice separators), default the canvas."""
        x, y, w, h = int(x), int(y), int(w), int(h)
        cd = CategoryChartData(); cd.categories = categories
        for name, vals in series.items():
            cd.add_series(name, vals)
        compact = h < Inches(3.2)
        if kind == "donut" and compact: kind = "pie"   # small cards: pie with outside labels (a doughnut cannot place labels outside)
        is_pie = kind in ("donut", "pie")
        ct = {"bar": XL_CHART_TYPE.COLUMN_CLUSTERED, "column_stacked": XL_CHART_TYPE.COLUMN_STACKED,
              "line": XL_CHART_TYPE.LINE_MARKERS, "donut": XL_CHART_TYPE.DOUGHNUT, "pie": XL_CHART_TYPE.PIE}[kind]
        fs = font or T_CAPTION
        gf = s.shapes.add_chart(ct, self._x(x, w), y, w, h, cd)
        ch = gf.chart
        palette = [self.t["chart1"]] + self.chart_shared
        ch.font.size = Pt(fs); ch.font.name = self.font; ch.font.color.rgb = rgb(self.c["text2"])
        if legend is None: legend = len(series) > 1 or kind == "donut"   # a pie names its slices in its labels, so no legend
        if labels is None: labels = is_pie
        ch.has_legend = bool(legend)
        if ch.has_legend:
            ch.legend.position = XL_LEGEND_POSITION.TOP if not is_pie else (XL_LEGEND_POSITION.BOTTOM if compact else (XL_LEGEND_POSITION.LEFT if self.rtl else XL_LEGEND_POSITION.RIGHT))
            ch.legend.include_in_layout = False
            ch.legend.font.size = Pt(fs)
        ch.has_title = False
        if is_pie:
            from pptx.oxml import parse_xml
            plot = ch.plots[0]
            for i, pt in enumerate(plot.series[0].points):
                pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(palette[i] if i < 5 else CHART_OTHER)
                pt.format.line.color.rgb = rgb(bg or self.c["surface"]); pt.format.line.width = Pt(2)
            if kind == "pie" and labels:
                # every slice labelled outside: "Category · 63%" with a leader line, so thin slices never collide or get hidden
                plot.has_data_labels = True
                dl = plot.data_labels
                dl.show_category_name = True; dl.show_percentage = True; dl.show_value = False
                dl.number_format = "0%"; dl.number_format_is_linked = False
                dl.position = XL_LABEL_POSITION.BEST_FIT   # PowerPoint fans overlapping labels out; big slices keep theirs inside
                dl.font.size = Pt(fs); dl.font.name = self.font; dl.font.color.rgb = rgb(self.c["text2"])
                dls = dl._element
                for tag in ("c:separator", "c:showLeaderLines"):
                    for e in dls.findall(qn(tag)): dls.remove(e)
                C_NS = "http://schemas.openxmlformats.org/drawingml/2006/chart"
                dls.append(parse_xml(f'<c:separator xmlns:c="{C_NS}">\n</c:separator>'))   # name over percentage: narrow labels
                dls.append(parse_xml(f'<c:showLeaderLines xmlns:c="{C_NS}" val="1"/>'))
            elif labels:
                # doughnut: % inside slices >= 5%, none for smaller ones (the legend still names them)
                vals = list(series.values())[0]; tot = sum(v or 0 for v in vals) or 1
                for i, v in enumerate(vals):
                    tf = plot.series[0].points[i].data_label.text_frame
                    tf.text = f"{round((v or 0) / tot * 100)}%" if (v or 0) / tot >= 0.05 else ""
                    if tf.paragraphs[0].runs:
                        f = tf.paragraphs[0].runs[0].font
                        f.size = Pt(fs); f.bold = True; f.color.rgb = rgb(self.c["white"]); f.name = self.font
            hole = ch._chartSpace.find(".//" + qn("c:holeSize"))
            if hole is not None: hole.set("val", "62")
        else:
            for i, ser in enumerate(ch.plots[0].series):
                c = rgb(palette[i % 5])
                if kind == "line":
                    ser.format.line.color.rgb = c; ser.format.line.width = Pt(2.25); ser.smooth = False
                    ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = c; ser.marker.size = 6
                    ser.marker.format.line.color.rgb = c
                else:
                    ser.format.fill.solid(); ser.format.fill.fore_color.rgb = c
            if kind != "line":
                ch.plots[0].gap_width = 80
                if kind == "bar": ch.plots[0].overlap = -10
            if labels:
                plot = ch.plots[0]; plot.has_data_labels = True
                dl = plot.data_labels; dl.font.size = Pt(fs); dl.font.name = self.font; dl.font.color.rgb = rgb(self.c["text2"])
                dl.number_format = "#,##0"; dl.number_format_is_linked = False
                if kind != "column_stacked": dl.position = XL_LABEL_POSITION.OUTSIDE_END
            va, ca = ch.value_axis, ch.category_axis
            va.has_major_gridlines = axis
            if axis: va.major_gridlines.format.line.color.rgb = rgb(self.c["border_subtle"])
            else: va.visible = False
            va.format.line.fill.background()
            va.tick_labels.font.size = Pt(fs); va.tick_labels.font.color.rgb = rgb(self.c["text2"])
            ca.format.line.color.rgb = rgb(self.c["border"])
            ca.tick_labels.font.size = Pt(fs); ca.tick_labels.font.color.rgb = rgb(self.c["text2"])
            if unit:
                va.has_title = True; va.axis_title.text_frame.text = unit
                va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(fs)
                va.axis_title.text_frame.paragraphs[0].runs[0].font.color.rgb = rgb(self.c["text2"])
        if layout == "auto":
            if compact:
                if kind == "pie":   # pie in the middle third; PowerPoint draws the circle at min(w, h) of this rect, labels sit either side
                    pw = min(0.36, 0.84 * h / w); layout = (0.5 - pw / 2, 0.08, pw, 0.84)
                elif kind == "donut": layout = (0.2, 0.02, 0.6, 0.66) if ch.has_legend else (0.15, 0.04, 0.7, 0.92)
                else:
                    top = (0.26 if labels else 0.18) if ch.has_legend else (0.12 if labels else 0.06); left = (0.13 if unit else 0.09) if axis else 0.02
                    layout = (left, top, 0.98 - left, 0.8 - top)
            else: layout = None
        if layout:
            from pptx.oxml import parse_xml
            C_NS = "http://schemas.openxmlformats.org/drawingml/2006/chart"
            pa = ch._chartSpace.find(".//" + qn("c:plotArea")); lay = pa.find(qn("c:layout"))
            if lay is None:
                lay = parse_xml(f'<c:layout xmlns:c="{C_NS}"/>'); pa.insert(0, lay)
            for old in lay.findall(qn("c:manualLayout")): lay.remove(old)
            px, py, pw, ph = layout
            target = "outer" if kind == "pie" else "inner"   # pies: the rect is the pie itself; labels sit outside it
            lay.append(parse_xml(f'<c:manualLayout xmlns:c="{C_NS}"><c:layoutTarget val="{target}"/><c:xMode val="edge"/><c:yMode val="edge"/>'
                                 f'<c:x val="{px}"/><c:y val="{py}"/><c:w val="{pw}"/><c:h val="{ph}"/></c:manualLayout>'))
        return gf

    def table(self, title, columns, rows, numeric=(), status_col=None, subtitle=None, summary=None, notes=None):
        """rows: list of lists (strings). numeric: column indexes aligned to the end.
        status_col: index whose values are 'Completed'/'Pending'/'Failed' (or AR) → colored status text.
        summary: optional [(icon, value, label)] x2-4 shown as small cards above the table."""
        s = self._slide(self.c["surface"])
        self._chrome(s, title, subtitle)
        cols = list(reversed(columns)) if self.rtl else columns
        data = [list(reversed(r)) for r in rows] if self.rtl else rows
        nidx = {len(columns) - 1 - i for i in numeric} if self.rtl else set(numeric)
        sidx = (len(columns) - 1 - status_col) if (self.rtl and status_col is not None) else status_col
        rh = Inches(0.55 if summary else 0.5); ty0 = CONTENT_TOP + Inches(0.1)
        if summary and self.sig:
            m_ = len(summary); sw = int((CONTENT_W - GUT * (m_ - 1)) / m_); sh_ = Inches(0.95)
            for i, (ic, val, lab) in enumerate(summary):
                x = M + i * (sw + GUT)
                self._gcard(s, x, ty0, sw, sh_)
                self._chip(s, ic, x + Inches(0.25), ty0 + Inches(0.22), Inches(0.5))
                self._text(s, x + Inches(0.95), ty0 + Inches(0.1), sw - Inches(1.2), Inches(0.45), val, 20, self.c["text"], bold=True)
                self._text(s, x + Inches(0.95), ty0 + Inches(0.52), sw - Inches(1.2), Inches(0.3), lab, T_CAPTION, self.c["text2"])
            ty0 += sh_ + Inches(0.3)
        gt = s.shapes.add_table(len(rows) + 1, len(cols), M, ty0, CONTENT_W, rh * (len(rows) + 1))
        tbl = gt.table
        tblPr = tbl._tbl.tblPr
        for attr in ("bandRow", "firstRow"): tblPr.set(attr, "0")
        style = tblPr.find(qn("a:tableStyleId"))
        if style is not None: style.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # "No Style, Table Grid" → we paint ourselves
        status_colors = {"completed": "success", "مكتملة": "success", "pending": "warning", "قيد الانتظار": "warning",
                         "failed": "error", "فشلت": "error", "active": "success", "at risk": "warning"}
        for r in range(len(rows) + 1):
            tbl.rows[r].height = rh
            for c in range(len(cols)):
                cell = tbl.cell(r, c)
                head = r == 0
                val = cols[c] if head else data[r - 1][c]
                cell.fill.solid(); cell.fill.fore_color.rgb = rgb(self.c["subtle"] if head else self.c["surface"])
                cell.margin_left = cell.margin_right = Inches(0.16)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf = cell.text_frame; tf.word_wrap = True
                p = tf.paragraphs[0]
                al = PP_ALIGN.RIGHT if (c in nidx) != self.rtl else PP_ALIGN.LEFT
                if c in nidx and self.rtl: al = PP_ALIGN.LEFT
                color = self.c["text2"] if head else self.c["text"]
                if not head and c == sidx:
                    tone = status_colors.get(str(val).strip().lower())
                    if tone: color = self.c[tone]
                self._para(p, str(val), T_SMALL, color, head or (c == sidx and not head), al, 1.0, space_after=0)
                # bottom divider only
                tcPr = cell._tc.get_or_add_tcPr()
                for side in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                    ln = tcPr.makeelement(qn(side), {"w": "9525" if side == "a:lnB" else "0"})
                    if side == "a:lnB":
                        sf = ln.makeelement(qn("a:solidFill"), {}); sf.append(sf.makeelement(qn("a:srgbClr"), {"val": self.c["border_subtle"]})); ln.append(sf)
                    else:
                        ln.append(ln.makeelement(qn("a:noFill"), {}))
                    tcPr.append(ln)
        if notes: self.notes(s, notes)
        return s

    def two_column(self, title, left, right, subtitle=None, notes=None, eyebrow=None):
        """left/right: dict(heading, items[list], icon=None) — e.g. Today vs Proposed, Risks vs Mitigations.
        Signature style: gradient cards filling the content area, icon on the heading and on each item."""
        s = self._slide(self.c["surface"])
        self._chrome(s, title, subtitle, eyebrow=eyebrow)
        cw = int((CONTENT_W - GUT) / 2)
        if self.sig:
            top = (Inches(2.25) if (eyebrow and subtitle) else CONTENT_TOP + Inches(0.15)); bh = CONTENT_BOTTOM - top - Inches(0.1)
            for i, col in enumerate((left, right)):
                x = M + i * (cw + GUT)
                if i == 0: self._gcard(s, x, top, cw, bh)
                else: self._rect(s, x, top, cw, bh, fill=self.t["ask"].lstrip("#") if not self.dark else self.t["bold"].lstrip("#"), radius=Inches(0.17))
                on = i == 1; tc = "FFFFFF" if on else self.c["text"]
                self._chip(s, col.get("icon") or ("circle-check" if on else "history"), x + Inches(0.4), top + Inches(0.35), Inches(0.62), on_dark=on)
                self._text(s, x + Inches(1.25), top + Inches(0.35), cw - Inches(1.6), Inches(0.62), col["heading"], T_H2, tc, bold=True, anchor=MSO_ANCHOR.MIDDLE)
                m_ = len(col["items"]); y0 = top + Inches(1.3); step = min(Inches(0.75), int((bh - Inches(1.5)) / max(m_, 1)))
                for j, it in enumerate(col["items"]):
                    yy = y0 + j * step
                    self._chip(s, "check" if on else "circle-dot", x + Inches(0.45), yy + (step - Inches(0.4)) / 2, Inches(0.4), on_dark=on)
                    self._text(s, x + Inches(1.1), yy, cw - Inches(1.5), step, it, T_BODY, tc, anchor=MSO_ANCHOR.MIDDLE)
            if notes: self.notes(s, notes)
            return s
        nmax = max(len(left["items"]), len(right["items"]))
        bh = min(CONTENT_BOTTOM - CONTENT_TOP - Inches(0.1), max(Inches(2.6), Inches(1.05 + 0.5 * nmax + 0.45)))
        for i, col in enumerate((left, right)):
            x = M + i * (cw + GUT)
            fill = self.c["canvas"] if i == 0 else self.t["tint_soft"]
            self._rect(s, x, CONTENT_TOP, cw, bh, fill=fill, line=self.c["border_subtle"], radius=Inches(0.17))
            self._text(s, x + Inches(0.4), CONTENT_TOP + Inches(0.35), cw - Inches(0.8), Inches(0.5), col["heading"], T_H2,
                       self.c["text"] if i == 0 else self.t["text_brand"], bold=True)
            self._text(s, x + Inches(0.4), CONTENT_TOP + Inches(1.05), cw - Inches(0.8), Inches(3.6), col["items"], T_BODY - 2,
                       self.c["text"], bullets=True, space_after=10)
        if notes: self.notes(s, notes)
        return s

    def statement(self, text, attribution=None, illustration=None, notes=None):
        s = self._slide(self.t["tint_soft"])
        tw = Inches(8.0) if illustration else Inches(11)
        if self.sig and not illustration:
            from devices import ipat
            ipat(s, W - Inches(5.6), 0, Inches(5.6), H, self.t["tint"].lstrip("#") if not self.dark else "2A2850", 0.9, th=Inches(0.9), fade=lambda fx, fy: fx)
        self._rect(s, M, Inches(2.1), Inches(0.9), Inches(0.08), fill=self.t["bold"])
        self._text(s, M, Inches(2.4), tw, Inches(1.9), text, T_STATEMENT, self.c["text"], bold=True, line_spacing=1.15)
        if attribution:  # statement = max 2 lines, so the attribution sits right under it
            self._text(s, M, Inches(4.45), tw, Inches(0.5), attribution, T_SMALL + 2, self.c["text2"])
        if illustration:
            self._illu(s, illustration, W - M - Inches(3.2), Inches(1.9), Inches(3.0))
        self._logo(s, self.t["logo"], M, H - Inches(0.85), Inches(0.32))
        if notes: self.notes(s, notes)
        return s

    def closing(self, title=None, lines=None, illustration=None, notes=None):
        s, c = self._hero("strong", "closing")
        if c.get("baked"):
            illustration = None
        elif self.style != "classic" and illustration is None:
            illustration = SIG_DEFAULT_ILLU["closing"] if self.sig else "discussion"
        tw = Inches(6.1 if self.pattern in ("brandfield", "brandplane") else 7.0) if (illustration or c.get("baked") or self.pattern in HERO_PATTERNS) else Inches(10)
        self._logo(s, c["logo"], M, Inches(0.6), Inches(0.45))
        ty = self._title_block(s, title or ("شكرًا" if self.rtl else "Thank you"), None, tw, c)
        self._rect(s, M, ty - Inches(0.25), Inches(0.9), Inches(0.08), fill=c["accent"])
        if lines:
            self._text(s, M, Inches(3.25) + Pt(T_COVER * 1.15) + Inches(0.2), tw, Inches(1.5), lines, T_BODY, c["sub"], space_after=4)
        if illustration:
            self._illu(s, illustration, W - M - Inches(3.9), Inches(1.9), Inches(3.6), dark=self.style != "aurora")
        if notes: self.notes(s, notes)
        return s

    def save(self, path):
        self.prs.save(path)
        return path
