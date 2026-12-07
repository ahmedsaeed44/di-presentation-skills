"""Hero backgrounds v2: dots / flow / beams × dark / light, lower pattern opacity (Ahmed 2026-11-25)."""
import json
W, H = 1920, 1080
MODES = {
  "dark":  dict(base="linear-gradient(120deg,#1A1930 0%,#201F3A 35%,#35316C 100%)", ink="#FFFFFF", glow1=("#827ECC", .50), glow2=("#FED0D0", .24), grain=.16,
                dots=.32, flow=(.14, .22), beams=[.08, .13, .18, .11, .06]),
  "light": dict(base="linear-gradient(120deg,#FFFFFF 0%,#FAFAFD 45%,#F6F6FF 100%)", ink="#6460B5", glow1=("#BBBBF2", .55), glow2=("#FED0D0", .45), grain=.06,
                dots=.30, flow=(.18, .26), beams=[.10, .16, .22, .14, .08]),
}
FADE = "mask-image:radial-gradient(ellipse 70% 90% at 85% 40%,#000 20%,transparent 75%);-webkit-mask-image:radial-gradient(ellipse 70% 90% at 85% 40%,#000 20%,transparent 75%);"
def glow(m):
    (c1, o1), (c2, o2) = m["glow1"], m["glow2"]
    return (f'<div style="position:absolute;left:{W*.52}px;top:{-H*.35}px;width:{W*.75}px;height:{H*.9}px;border-radius:50%;background:{c1};opacity:{o1};filter:blur(160px)"></div>'
            f'<div style="position:absolute;left:{W*.70}px;top:{H*.55}px;width:{W*.45}px;height:{H*.6}px;border-radius:50%;background:{c2};opacity:{o2};filter:blur(160px)"></div>')
def grain(m):
    return f'<svg style="position:absolute;inset:0;opacity:{m["grain"]};mix-blend-mode:overlay" width="100%" height="100%"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>'
def dots(m):
    return f'''<svg style="position:absolute;inset:0;{FADE}" width="{W}" height="{H}"><defs><pattern id="d" width="28" height="28" patternUnits="userSpaceOnUse">
    <circle cx="14" cy="14" r="2" fill="{m['ink']}" fill-opacity="{m['dots']}"/></pattern></defs><rect width="100%" height="100%" fill="url(#d)"/></svg>'''
def flow(m):
    a, b = m["flow"]; tip = "#FED0D0" if m["ink"] == "#FFFFFF" else "#827ECC"
    paths = "".join(f'<path d="M-50 {1180-i*26} C {W*.30} {1180-i*26-(120+i*4)*1.6}, {W*.55} {1180-i*26+(120+i*4)*.4}, {W+50} {1180-i*26-(120+i*4)*2.2}" fill="none" stroke="url(#fg)" stroke-width="1.3"/>' for i in range(34))
    return f'''<svg style="position:absolute;inset:0" width="{W}" height="{H}"><defs><linearGradient id="fg" x1="0" x2="1">
    <stop offset="0" stop-color="{m['ink']}" stop-opacity="0"/><stop offset=".55" stop-color="{m['ink']}" stop-opacity="{a}"/><stop offset="1" stop-color="{tip}" stop-opacity="{b}"/></linearGradient></defs>{paths}</svg>'''
def beams(m):
    ink = "#FFFFFF" if m["ink"] == "#FFFFFF" else "#827ECC"
    out = ""
    for i, (x, o) in enumerate(zip([1080, 1240, 1400, 1560, 1720], m["beams"])):
        out += (f'<linearGradient id="b{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ink}" stop-opacity="{o}"/><stop offset=".7" stop-color="{ink}" stop-opacity="0"/></linearGradient>'
                f'<rect x="{x}" y="-200" width="120" height="1500" rx="60" fill="url(#b{i})" transform="rotate(18 {x} 540)"/>')
    return f'<svg style="position:absolute;inset:0" width="{W}" height="{H}">{out}</svg>'
names = []
for mode, m in MODES.items():
    for k, fn in (("dots", dots), ("flow", flow), ("beams", beams)):
        n = f"bg-{k}-{mode}"; names.append(n)
        open(n + ".html", "w").write(f'<html><body style="margin:0;width:{W}px;height:{H}px;overflow:hidden;position:relative;background:{m["base"]}">{glow(m)}{fn(m)}{grain(m)}</body></html>')
json.dump(names, open("jobs.json", "w"))
