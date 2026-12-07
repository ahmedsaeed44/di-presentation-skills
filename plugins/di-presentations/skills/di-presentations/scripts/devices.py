"""Shared D&I deck devices: palettes per brand/mode, typography helpers, Alinma I-glyph freeforms, tracker, dots."""
import os
from pptx.oxml import parse_xml
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt
from di_deck import NEUTRAL, ASSETS, qn, rgb

I = Inches
NS = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
SL = 0.32  # I-glyph slant = 0.32 × width
I_RATIO = 0.39  # RULE (Ahmed 2026-11-29): the I keeps the logo proportions, w = 0.39 × h. Never stretch it into a bar.

PAL = {
 "corporate": dict(name="Corporate", acc="#6460B5", acc_d="#9E9CE1", g1="#BBBBF2", g2="#F6F6FF", brand="#4D4893", tint="#EAEBFF",
     logo="alinma-logo-corporate.png", hero="#35316C", d_bg="#1C1B33", d_card="#2A2850", d_line="#3D3A6E", d_text2="#D7D7FB", d_brand="#BBBBF2",
     ask="#6460B5", ask_chip="#4D4893", rule_d="#5A5690", rule_l="#E3E3EE", grad=("#827ECC", "#4D4893"), pattern="flow"),
 "retail": dict(name="Retail", acc="#23597C", acc_d="#7EABCC", g1="#A4C6E0", g2="#F2F8FC", brand="#23597C", tint="#F2F8FC",
     logo="alinma-logo-retail.png", hero="#002134", d_bg="#00182A", d_card="#0B2C44", d_line="#1E4663", d_text2="#C8DFF0", d_brand="#A4C6E0",
     ask="#23597C", ask_chip="#23597C", rule_d="#2A5675", rule_l="#E6E3DF", grad=("#3C7398", "#002134"), pattern="flow"),
}
# Status colours (RAG): Light = D&I semantic tokens, Dark = lifted for contrast on d_bg
STATUS = {   # D&I status tokens (token-registry v0.1.117): Light text = success|warning|error/700, bg = /50; Dark text = /300, bg = /900
 "light": dict(green="#006537", amber="#6E4D00", red="#922929", grey="#6D6D7A", green_bg="#EEFBF2", amber_bg="#FDF6EA", red_bg="#FFF4F3",
               green_icon="#00844A", amber_icon="#906600", red_icon="#BB3B3A"),
 "dark":  dict(green="#8DD4A6", amber="#E2BA77", red="#FFA59E", grey="#A3A3B0", green_bg="#012B15", amber_bg="#301F00", red_bg="#40100F",
               green_icon="#5CBB82", amber_icon="#CD9B3C", red_icon="#F47B74"),
}

def mode_colors(P, dark):
    """Text/surface colours for a brand in a mode."""
    if dark:
        return dict(bg=P["d_bg"], card=P["d_card"], line=P["d_line"], text="#FFFFFF", text2=P["d_text2"], text3=P["d_text2"],
                    eb=P["d_brand"], acc=P["acc_d"], logo="alinma-logo-white.png", soft=P["d_card"], fill_hi=P["acc"], on_hi="#FFFFFF")
    return dict(bg="#" + NEUTRAL["surface"], card="#" + NEUTRAL["surface"], line=P["rule_l"], text="#" + NEUTRAL["text"], text2="#" + NEUTRAL["text2"],
                text3="#" + NEUTRAL["text3"], eb=P["brand"], acc=P["acc"], logo=P["logo"], soft=P["tint"], fill_hi=P["acc"], on_hi="#FFFFFF")

# ---------- typography
def track(tb, spc):
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r._r.get_or_add_rPr().set("spc", str(spc))
    return tb
def eyebrow(d, s, x, y, w, text, color):
    return track(d._text(s, x, y, w, I(0.3), text.upper(), 11, color, bold=True), 120)
def title(d, s, x, y, w, h, text, size, color, lines=1.05):
    return track(d._text(s, x, y, w, h, text, size, color, bold=True, line_spacing=lines), -int(size * 2))

# ---------- I glyph
def I_shape(s, x, y, w, h, fill=None, grad=None, alpha=1.0, pic=None, line=None):
    o = w * SL
    ff = s.shapes.build_freeform(int(x), int(y + o), scale=1.0)
    ff.add_line_segments([(int(x + w), int(y)), (int(x + w), int(y + h - o)), (int(x), int(y + h))], close=True)
    sh = ff.convert_to_shape()
    st = sh._element.find(qn("p:style"))
    if st is not None: sh._element.remove(st)
    spPr = sh._element.spPr
    for tag in ("a:solidFill", "a:noFill", "a:gradFill", "a:blipFill"):
        for el in spPr.findall(qn(tag)): spPr.remove(el)
    a = int(alpha * 100000)
    if pic:
        _, rId = s.part.get_or_add_image_part(pic)
        xml = f'<a:blipFill {NS}><a:blip r:embed="{rId}"/><a:stretch><a:fillRect/></a:stretch></a:blipFill>'
    elif grad:
        c1, c2, ang = grad[:3]; a1, a2 = (int(grad[3] * 100000), int(grad[4] * 100000)) if len(grad) > 3 else (a, a)
        xml = (f'<a:gradFill {NS} rotWithShape="1"><a:gsLst><a:gs pos="0"><a:srgbClr val="{c1.lstrip("#")}"><a:alpha val="{a1}"/></a:srgbClr></a:gs>'
               f'<a:gs pos="100000"><a:srgbClr val="{c2.lstrip("#")}"><a:alpha val="{a2}"/></a:srgbClr></a:gs></a:gsLst><a:lin ang="{int(ang*60000)}" scaled="0"/></a:gradFill>')
    else:
        xml = f'<a:solidFill {NS}><a:srgbClr val="{fill.lstrip("#")}"><a:alpha val="{a}"/></a:srgbClr></a:solidFill>'
    geom = spPr.find(qn("a:custGeom")); geom.addnext(parse_xml(xml))
    ln = spPr.find(qn("a:ln"))
    if ln is not None: spPr.remove(ln)
    if line:
        spPr.append(parse_xml(f'<a:ln {NS} w="{int(line[1]*12700)}"><a:solidFill><a:srgbClr val="{line[0].lstrip("#")}"/></a:solidFill></a:ln>'))
    else:
        spPr.append(parse_xml(f'<a:ln {NS}><a:noFill/></a:ln>'))
    return sh

def I_glyph(s, x, y, h, **kw):
    """Alinma I at the logo's proportions. Pass fill / grad / alpha / pic / line as in I_shape."""
    return I_shape(s, x, y, h * I_RATIO, h, **kw)

def ipat(s, x, y, w, h, color, alpha, th=I(0.46), fade=lambda fx, fy: 1.0, mirror_w=None):
    """Tiled Alinma I (logo proportions, staggered rows), native shapes, kept inside the rect. fade(fx, fy) in 0..1 scales alpha."""
    tw = th * I_RATIO; px = th * 0.82; py = th * 1.3; r = 0; yy = y + th * 0.3
    while yy + th <= y + h:
        xx = x + (px / 2 if r % 2 else 0) + th * 0.3
        while xx + tw <= x + w:
            a = alpha * fade((xx - x) / w, (yy - y) / h)
            if a >= 0.02: I_glyph(s, xx, yy, th, fill=color, alpha=a)
            xx += px
        yy += py; r += 1

def blend(c1, c2, t):
    a = [int(c1.lstrip("#")[i:i+2], 16) for i in (0, 2, 4)]; b = [int(c2.lstrip("#")[i:i+2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))

def tracker(s, x, y, n, current, color, dim, size=I(0.22), step=I(0.2)):
    """Section tracker drawn with I glyphs: filled = current section."""
    for i in range(n):
        I_glyph(s, x + i * step, y, size, fill=color if i == current else dim)

def dot(s, x, y, dia, fill, line=None):
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, int(x), int(y), int(dia), int(dia))
    sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(1)
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    st = sh._element.find(qn("p:style"))
    if st is not None: sh._element.remove(st)
    return sh

def harvey(s, x, y, dia, level, on, off):
    """0–4 filled dots in a row (simple Harvey alternative that survives every renderer)."""
    for i in range(4):
        dot(s, x + i * (dia + I(0.05)), y, dia, on if i < level else off)

def chrome(d, s, P, C, dark, section, n_sections, current, headline, source=None, source_y=None):
    """Signature content chrome: tracker + section label, action title, footer (logo + source)."""
    from di_deck import W, H, M, CONTENT_W
    tracker(s, M, I(0.52), n_sections, current, C["eb"], C["line"])
    d._text(s, M + I(0.2) * n_sections + I(0.1), I(0.47), I(6), I(0.3), section, 11, C["text2"])
    title(d, s, M, I(0.88), CONTENT_W, I(0.9), headline, 26, C["text"], lines=1.1)
    d._logo(s, C["logo"], M, H - I(0.55), I(0.26))
    if source:
        d._text(s, M, source_y or (H - I(1.0)), CONTENT_W, I(0.3), source, 10, C["text3"])
