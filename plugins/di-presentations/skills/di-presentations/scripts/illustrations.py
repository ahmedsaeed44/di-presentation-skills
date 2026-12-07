"""Glass illustrations as SVG, drawn as native PowerPoint shapes by svg2shapes (editable, no images).

Construction (D&I Assets file, Figma CTBomUwprcshTCZegYQcRq node 230:1163):
solid accent back shape · white details · frosted glass front (tint -> pale gradient, white 1.2 edge) · accent glyph.
    from illustrations import illu_svg, NAMES
    svg = illu_svg("idea-launch", acc="#6460B5", g1="#BBBBF2", g2="#F6F6FF")
To add one: draw it on the same construction in a ~70x70 viewBox and add it to NEW below.
"""


GLASS = 'fill="url(#{ID})" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke="white" stroke-opacity="0.8"'
GLYPH = 'stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke="{A}"'
WHITE = 'stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" stroke="white"'


def grad(x1, y1, x2, y2):
    return ('<defs><linearGradient id="{ID}" x1="%s" y1="%s" x2="%s" y2="%s" gradientUnits="userSpaceOnUse">' % (x1, y1, x2, y2) +
            '<stop stop-color="{G1}" stop-opacity="0.92"/><stop offset="1" stop-color="{G2}" stop-opacity="0.86"/>'
            '</linearGradient></defs>')


def svg(w, h, body, g):
    body = body.replace("[[GLASS]]", GLASS).replace("[[GLYPH]]", GLYPH).replace("[[WHITE]]", WHITE)
    return '<svg width="%s" height="%s" viewBox="0 0 %s %s" fill="none" xmlns="http://www.w3.org/2000/svg">' % (w, h, w, h) + body + g + '</svg>'


ILLUS = {
    # ---------------- Ahmed's set (geometry unchanged, recolored by theme)
    "record-submitted": svg(67, 71,
        '<path d="M34 0H8C3.58 0 0 3.58 0 8V46C0 50.42 3.58 54 8 54H34C38.42 54 42 50.42 42 46V8C42 3.58 38.42 0 34 0Z" fill="{A}"/>'
        '<path d="M10 14H32M10 24H24" [[WHITE]]/>'
        '<path d="M42 70C55.25 70 66 59.25 66 46C66 32.75 55.25 22 42 22C28.75 22 18 32.75 18 46C18 59.25 28.75 70 42 70Z" [[GLASS]]/>'
        '<path d="M32 46L39 53L53 38" [[GLYPH]]/>', grad(18, 22, 66, 70)),
    "empty-state-first-use": svg(77, 67,
        '<path d="M22 0H6C2.69 0 0 2.69 0 6V12C0 15.31 2.69 18 6 18H22C25.31 18 28 15.31 28 12V6C28 2.69 25.31 0 22 0Z" fill="{A}"/>'
        '<path d="M52 8H8C3.58 8 0 11.58 0 16V46C0 50.42 3.58 54 8 54H52C56.42 54 60 50.42 60 46V16C60 11.58 56.42 8 52 8Z" fill="{A}"/>'
        '<path d="M67 24H23C18.03 24 14 28.03 14 33V57C14 61.97 18.03 66 23 66H67C71.97 66 76 61.97 76 57V33C76 28.03 71.97 24 67 24Z" [[GLASS]]/>'
        '<path d="M45 37V53M37 45H53" [[GLYPH]]/>', grad(14, 24, 53, 81.6)),
    "no-results-found": svg(66, 72,
        '<path d="M57.6 0H35.6C31.18 0 27.6 3.58 27.6 8V42C27.6 46.42 31.18 50 35.6 50H57.6C62.02 50 65.6 46.42 65.6 42V8C65.6 3.58 62.02 0 57.6 0Z" fill="{A}"/>'
        '<path d="M37.6 12H55.6M45.6 22H55.6" [[WHITE]]/>'
        '<path d="M40.6 55L53.6 68" stroke-width="8" stroke-linecap="round" stroke="{A}"/>'
        '<path d="M23.6 61C36.3 61 46.6 50.7 46.6 38C46.6 25.3 36.3 15 23.6 15C10.9 15 0.6 25.3 0.6 38C0.6 50.7 10.9 61 23.6 61Z" [[GLASS]]/>'
        '<path d="M15.6 38H31.6" [[GLYPH]]/>', grad(0.6, 15, 46.6, 61)),
    "processing-failed": svg(72, 68,
        '<path d="M46 0H8C3.58 0 0 3.58 0 8V36C0 40.42 3.58 44 8 44H46C50.42 44 54 40.42 54 36V8C54 3.58 50.42 0 46 0Z" fill="{A}"/>'
        '<path d="M10 12H24" [[WHITE]]/>'
        '<path d="M48 67C60.7 67 71 56.7 71 44C71 31.3 60.7 21 48 21C35.3 21 25 31.3 25 44C25 56.7 35.3 67 48 67Z" [[GLASS]]/>'
        '<path d="M40 36L56 52M56 36L40 52" [[GLYPH]]/>', grad(25, 21, 71, 67)),
    "access-denied": svg(54, 71,
        '<path d="M12.6 30V18C12.6 14.29 14.08 10.73 16.7 8.1C19.33 5.48 22.89 4 26.6 4C30.31 4 33.88 5.48 36.5 8.1C39.13 10.73 40.6 14.29 40.6 18V30" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" stroke="{A}"/>'
        '<path d="M43.6 28H9.6C4.63 28 0.6 32.03 0.6 37V61C0.6 65.97 4.63 70 9.6 70H43.6C48.57 70 52.6 65.97 52.6 61V37C52.6 32.03 48.57 28 43.6 28Z" [[GLASS]]/>'
        '<circle cx="26.6" cy="45" r="5" fill="{A}"/><rect x="24.6" y="47" width="4" height="12" rx="2" fill="{A}"/>', grad(0.6, 28, 41.7, 78.8)),
    "service-unavailable": svg(78, 67,
        '<rect width="56" height="22" rx="7" fill="{A}"/><rect y="26" width="56" height="22" rx="7" fill="{A}"/>'
        '<circle cx="11" cy="11" r="3" fill="white"/><circle cx="11" cy="37" r="3" fill="white"/>'
        '<path d="M52.31 30.68C53.09 29.43 54.91 29.43 55.69 30.68L76.06 62.93C76.9 64.26 75.95 66 74.37 66H33.63C32.05 66 31.1 64.26 31.94 62.93L52.31 30.68Z" [[GLASS]]/>'
        '<path d="M54 43V54" [[GLYPH]]/><circle cx="54" cy="60.5" r="2.4" fill="{A}"/>', grad(30, 28, 67, 74.7)),
    "connection-lost": svg(75, 63,
        '<path d="M21 31.59C23.25 29.33 26.31 28.06 29.5 28.06C32.69 28.06 35.75 29.33 38 31.59M12.5 23.09C17.01 18.57 23.12 16.03 29.5 16.03C35.88 16.03 41.99 18.57 46.5 23.09M4 14.59C10.76 7.81 19.92 4 29.5 4C39.08 4 48.24 7.81 55 14.59" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" stroke="{A}"/>'
        '<circle cx="29.5" cy="42.09" r="5" fill="{A}"/>'
        '<circle cx="53.5" cy="42.09" r="20" [[GLASS]]/>'
        '<path d="M45.5 50.09L61.5 34.09" [[GLYPH]]/>', grad(33.5, 22.09, 73.5, 62.09)),
    "page-not-found": svg(74, 68,
        '<rect width="58" height="46" rx="8" fill="{A}"/>'
        '<circle cx="9" cy="9" r="2.2" fill="white"/><circle cx="16" cy="9" r="2.2" fill="white"/><circle cx="23" cy="9" r="2.2" fill="white"/>'
        '<circle cx="50" cy="44" r="23" [[GLASS]]/>'
        '<path d="M44 38C44 34.69 46.69 32 50 32C53.31 32 56 34.69 56 38C56 40.2 54.8 42.1 53 43.2C51 44.4 50 45.4 50 48" [[GLYPH]]/>'
        '<circle cx="50" cy="55.5" r="2.4" fill="{A}"/>', grad(27, 21, 73, 67)),

    # ---------------- New, deck topics (same construction; DRAFT — for owner review)
    "growth": svg(70, 70,
        '<rect x="0" y="30" width="12" height="26" rx="4" fill="{A}"/><rect x="16" y="16" width="12" height="40" rx="4" fill="{A}"/>'
        '<rect x="32" y="2" width="12" height="54" rx="4" fill="{A}"/>'
        '<circle cx="46" cy="46" r="23" [[GLASS]]/>'
        '<path d="M35 54L43 46L48 50L57 40M51 40H57V46" [[GLYPH]]/>', grad(23, 23, 69, 69)),
    "report": svg(67, 71,
        '<rect width="42" height="54" rx="8" fill="{A}"/>'
        '<path d="M10 14H32M10 24H24" [[WHITE]]/>'
        '<circle cx="42" cy="46" r="24" [[GLASS]]/>'
        '<path d="M33 55V47M42 55V37M51 55V43" [[GLYPH]]/>', grad(18, 22, 66, 70)),
    "security": svg(70, 71,
        '<path d="M24 0L46 8V26C46 39.5 37 49.5 24 56C11 49.5 2 39.5 2 26V8L24 0Z" fill="{A}"/>'
        '<path d="M14 22H34" [[WHITE]]/>'
        '<circle cx="46" cy="47" r="23" [[GLASS]]/>'
        '<path d="M37 47L43 53L55 41" [[GLYPH]]/>', grad(23, 24, 69, 70)),
    "calendar": svg(72, 70,
        '<rect y="6" width="54" height="46" rx="8" fill="{A}"/>'
        '<path d="M14 2V12M40 2V12" stroke-width="5" stroke-linecap="round" stroke="{A}"/>'
        '<circle cx="12" cy="24" r="3" fill="white"/><circle cx="22" cy="24" r="3" fill="white"/><circle cx="32" cy="24" r="3" fill="white"/>'
        '<circle cx="12" cy="36" r="3" fill="white"/><circle cx="22" cy="36" r="3" fill="white"/>'
        '<circle cx="48" cy="46" r="23" [[GLASS]]/>'
        '<path d="M48 35V46L55 51" [[GLYPH]]/>', grad(25, 23, 71, 69)),
    "discussion": svg(76, 72,
        '<path d="M8 0H44C48.42 0 52 3.58 52 8V30C52 34.42 48.42 38 44 38H20L10 47V38H8C3.58 38 0 34.42 0 30V8C0 3.58 3.58 0 8 0Z" fill="{A}"/>'
        '<path d="M11 13H40M11 24H28" [[WHITE]]/>'
        '<path d="M33 24H67C71.42 24 75 27.58 75 32V52C75 56.42 71.42 60 67 60H65V70L54 60H33C28.58 60 25 56.42 25 52V32C25 27.58 28.58 24 33 24Z" [[GLASS]]/>'
        '<circle cx="40" cy="42" r="3" fill="{A}"/><circle cx="50" cy="42" r="3" fill="{A}"/><circle cx="60" cy="42" r="3" fill="{A}"/>', grad(25, 24, 75, 70)),
    "payments": svg(72, 68,
        '<rect width="58" height="40" rx="7" fill="{A}"/>'
        '<rect y="9" width="58" height="7" fill="white" fill-opacity="0.9"/>'
        '<path d="M9 29H21" [[WHITE]]/>'
        '<circle cx="48" cy="44" r="23" [[GLASS]]/>'
        '<path d="M39 39H57M52 34L57 39L52 44M57 50H39M44 45L39 50L44 55" [[GLYPH]]/>', grad(25, 21, 71, 67)),
}

# Which ones to mirror in RTL: none — the composition is not directional (glyphs like the trend arrow
# are data metaphors and stay as is, like charts).


# ---------------- initiative / ideation set (context illustrations, 2026-11-25)
GLY = 'stroke="{A}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"'
WH = 'stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" fill="none"'
ILLU = {
  # new initiative / ideas: lightbulb + glass circle with arrow up
  "idea-launch": (72, 74,
     '<path d="M24 0C37.25 0 48 10.3 48 23C48 31.6 43.2 37.6 38.6 42.2C36.3 44.5 35 47.2 35 50V54H13V50C13 47.2 11.7 44.5 9.4 42.2C4.8 37.6 0 31.6 0 23C0 10.3 10.75 0 24 0Z" fill="{A}"/>'
     '<rect x="14" y="58" width="20" height="7" rx="3.5" fill="{A}"/>' f'<path d="M17 22C17 17.6 20 14 24 14" {WH}/>',
     '<circle cx="48" cy="50" r="23" GL/>', f'<path d="M48 61V40M39 48L48 39L57 48" {GLY}/>'),
  # AI branch assistant: bot head + glass speech bubble with check
  "ai-assistant": (76, 70,
     '<rect x="0" y="10" width="50" height="40" rx="12" fill="{A}"/><path d="M25 0V10" stroke="{A}" stroke-width="5" stroke-linecap="round"/>'
     '<circle cx="15" cy="28" r="4" fill="#FFFFFF"/><circle cx="35" cy="28" r="4" fill="#FFFFFF"/>',
     '<path d="M34 28H68C72.4 28 76 31.6 76 36V54C76 58.4 72.4 62 68 62H63V70L53 62H34C29.6 62 26 58.4 26 54V36C26 31.6 29.6 28 34 28Z" GL/>',
     f'<path d="M42 45L48 51L60 39" {GLY}/>'),
  # exception queue: stacked tray + glass clock
  "exception-queue": (74, 70,
     '<rect x="6" y="0" width="44" height="10" rx="5" fill="{A}" fill-opacity="0.55"/><rect x="3" y="14" width="50" height="10" rx="5" fill="{A}" fill-opacity="0.8"/>'
     '<path d="M0 34C0 30.7 2.7 28 6 28H50C53.3 28 56 30.7 56 34V50C56 53.3 53.3 56 50 56H6C2.7 56 0 53.3 0 50V34Z" fill="{A}"/>'
     f'<path d="M10 40H20L23 45H33" {WH}/>',
     '<circle cx="50" cy="46" r="23" GL/>', f'<path d="M50 34V46L58 51" {GLY}/>'),
  # self-service data: dashboard + glass circle with person
  "self-service-data": (76, 70,
     '<rect x="0" y="0" width="58" height="44" rx="8" fill="{A}"/>'
     '<rect x="10" y="22" width="7" height="12" rx="2" fill="#FFFFFF"/><rect x="21" y="14" width="7" height="20" rx="2" fill="#FFFFFF"/>'
     '<rect x="32" y="18" width="7" height="16" rx="2" fill="#FFFFFF"/>',
     '<circle cx="52" cy="46" r="23" GL/>', f'<circle cx="52" cy="40" r="5.5" {GLY}/><path d="M42 58C43.5 52.5 47.5 50 52 50C56.5 50 60.5 52.5 62 58" {GLY}/>'),
}

def _wrap(w, h, back, glass, glyph):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" fill="none">' % (w, h) +
            '<defs><linearGradient id="{ID}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{G1}" stop-opacity="0.92"/>'
            '<stop offset="1" stop-color="{G2}" stop-opacity="0.86"/></linearGradient></defs>' + back +
            glass.replace("GL", 'fill="url(#{ID})" stroke="#FFFFFF" stroke-opacity="0.8" stroke-width="1.2"') + glyph + '</svg>')
for _k, _v in ILLU.items():
    ILLUS[_k] = _wrap(*_v)
NAMES = sorted(ILLUS)

def illu_svg(name, acc, g1, g2):
    if name not in ILLUS:
        raise ValueError(f"unknown illustration '{name}' — options: {', '.join(NAMES)}")
    return ILLUS[name].replace("{A}", acc).replace("{G1}", g1).replace("{G2}", g2).replace("{ID}", "g" + name.replace("-", ""))
