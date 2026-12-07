"""New context illustrations drawn on the Assets 'outline' construction (node 230:1010):
ink outline 2.6, slight forward lean, white/grey/tint fills, one solid accent badge with a white glyph, 2 sparkles."""
K = 0.1   # lean: x shifts left as y grows (matches the ~6° lean of the set)
INK, ACC, TINT, GREY = "#1A1F2B", "#0A84F5", "#CFE7FA", "#F1F2F4"
SW = 'stroke="%s" stroke-width="3.25" stroke-linecap="round" stroke-linejoin="round"' % INK
def sk(x, y, y0=90): return (round(x - K * (y - y0), 2), round(y, 2))
def rr(x, y, w, h, r):
    c = 0.5523 * r
    P = [("M", [(x + r, y)]), ("L", [(x + w - r, y)]), ("C", [(x + w - r + c, y), (x + w, y + r - c), (x + w, y + r)]),
         ("L", [(x + w, y + h - r)]), ("C", [(x + w, y + h - r + c), (x + w - r + c, y + h), (x + w - r, y + h)]),
         ("L", [(x + r, y + h)]), ("C", [(x + r - c, y + h), (x, y + h - r + c), (x, y + h - r)]),
         ("L", [(x, y + r)]), ("C", [(x, y + r - c), (x + r - c, y), (x + r, y)])]
    return " ".join(cmd + " " + " ".join("%s %s" % sk(*p) for p in pts) for cmd, pts in P) + " Z"
def line(x1, y1, x2, y2, col=INK, w=3.25):
    (a, b), (c, d) = sk(x1, y1), sk(x2, y2)
    return f'<path d="M{a} {b}L{c} {d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def spark(cx, cy, r):
    q = r * 0.15
    return (f'<path d="M{cx} {cy-r}C{cx+q} {cy-q} {cx+q} {cy-q} {cx+r} {cy}C{cx+q} {cy+q} {cx+q} {cy+q} {cx} {cy+r}'
            f'C{cx-q} {cy+q} {cx-q} {cy+q} {cx-r} {cy}C{cx-q} {cy-q} {cx-q} {cy-q} {cx} {cy-r}Z" fill="#FFFFFF" {SW}/>')
def badge(cx, cy, r, glyph):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ACC}" {SW}/>' + glyph
def svg(body, w=224, h=180):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
WG = 'stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"'

# idea-launch: idea card with a lightbulb + launch badge (arrow up)
bulb_x, bulb_y = 92, 78
idea = svg(
    f'<path d="{rr(82, 4, 104, 128, 13)}" fill="{GREY}" {SW}/>'
    f'<path d="{rr(48, 24, 108, 136, 13)}" fill="#FFFFFF" {SW}/>'
    # bulb (tint) + base, leaning
    f'<path d="M{sk(bulb_x-20,bulb_y)[0]} {bulb_y}C{sk(bulb_x-20,bulb_y-14)[0]} {bulb_y-14} {sk(bulb_x-10,bulb_y-24)[0]} {bulb_y-24} {sk(bulb_x+2,bulb_y-24)[0]} {bulb_y-24}'
    f'C{sk(bulb_x+14,bulb_y-24)[0]} {bulb_y-24} {sk(bulb_x+24,bulb_y-14)[0]} {bulb_y-14} {sk(bulb_x+24,bulb_y)[0]} {bulb_y}'
    f'C{sk(bulb_x+24,bulb_y+10)[0]} {bulb_y+10} {sk(bulb_x+15,bulb_y+15)[0]} {bulb_y+15} {sk(bulb_x+12,bulb_y+24)[0]} {bulb_y+24}'
    f'L{sk(bulb_x-8,bulb_y+24)[0]} {bulb_y+24}C{sk(bulb_x-11,bulb_y+15)[0]} {bulb_y+15} {sk(bulb_x-20,bulb_y+10)[0]} {bulb_y+10} {sk(bulb_x-20,bulb_y)[0]} {bulb_y}Z" fill="{TINT}" {SW}/>'
    + line(bulb_x - 6, bulb_y + 32, bulb_x + 10, bulb_y + 32)
    + line(66, 128, 128, 128) + line(64, 142, 104, 142)
    + badge(160, 138, 32, f'<path d="M160 154V122M147 135L160 122L173 135" {WG}/>')
    + spark(206, 26, 15) + spark(20, 150, 9))

# ai-assistant: chat bubbles + sparkle badge
ai = svg(
    f'<path d="{rr(84, 6, 116, 74, 14)}" fill="{GREY}" {SW}/>'
    + line(102, 32, 172, 32) + line(100, 52, 146, 52)
    + f'<path d="{rr(30, 56, 132, 86, 14)}" fill="#FFFFFF" {SW}/>'
    + f'<path d="M{sk(58,142)[0]} 142L{sk(52,164)[0]} 164L{sk(82,142)[0]} 142" fill="#FFFFFF" {SW}/>'
    + f'<path d="M{sk(56,141)[0]+2} 140.5L{sk(84,141)[0]-2} 140.5" stroke="#FFFFFF" stroke-width="4"/>'
    + "".join(f'<circle cx="{sk(x,99)[0]}" cy="99" r="7" fill="{TINT}" {SW}/>' for x in (66, 94, 122))
    + badge(170, 136, 30, f'<path d="M170 119C171.6 131 175 134.4 187 136C175 137.6 171.6 141 170 153C168.4 141 165 137.6 153 136C165 134.4 168.4 131 170 119Z" fill="#FFFFFF"/>')
    + spark(208, 96, 12) + spark(16, 30, 10))
open("idea-launch.svg", "w").write(idea); open("ai-assistant.svg", "w").write(ai)
