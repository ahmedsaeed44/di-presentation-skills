"""Direction B hero art: rich Aurora field + real frosted glass illustration, rendered to PNG via Chromium."""
import re, sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "di-presentations", "tools") if "dirB" in os.path.abspath(__file__) else os.path.dirname(os.path.abspath(__file__)))
from illu_src import ILLUS

PAL = {
  # base gradient (deep→mid), glow blobs, illustration accent, glass tint pair
  "corporate": dict(base=("#201F3A", "#4D4893"), blobs=["#827ECC", "#FED0D0", "#6560C4"], A="#F6F6FF", G1="#FFFFFF", G2="#D7D7FB", glyph="#4D4893"),
  "retail":    dict(base=("#002134", "#23597C"), blobs=["#3C7398", "#FFA08C", "#5B8FB3"], A="#FCF6F2", G1="#FFFFFF", G2="#C8DFF0", glyph="#002134"),
}
def circle_to_path(cx, cy, r):
    return f"M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"

def split(name, p):
    s = ILLUS[name].replace("{ID}", "g").replace("{G1}", p["G1"]).replace("{G2}", p["G2"])
    head = re.match(r"<svg[^>]*>", s).group(0)
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', head).groups())
    body = s[len(head):s.index("<defs>")]
    defs = s[s.index("<defs>"):s.index("</svg>")]
    m = re.search(r'<(path|circle)[^>]*fill="url\(#g\)"[^>]*/>', body)
    glass = m.group(0)
    if m.group(1) == "circle":
        cx, cy, r = (float(re.search(f'{k}="([\\d.]+)"', glass).group(1)) for k in ("cx", "cy", "r"))
        d = circle_to_path(cx, cy, r)
    else:
        d = re.search(r' d="([^"]+)"', glass).group(1)
    back = body[:m.start()].replace("{A}", p["A"]).replace('stroke="white"', 'stroke="%s"' % p["glyph"])  # details on the pale back shape: deep brand, not white (contrast)          # back shapes: pale on the dark field
    front = body[m.end():].replace("{A}", p["glyph"])       # glyph on glass: deep brand
    return w, h, d, back, front, defs

def html(theme, W, H, illu, ix, iy, scale, rtl=False, card=None):
    p = PAL[theme]
    if illu:
        w, h, d, back, front, defs = split(illu, p)
    else:
        w = h = 1; d = "M0 0Z"; back = front = ""
    b = p["blobs"]
    flip = "transform:scaleX(-1);" if rtl else ""
    card_html = ""
    if card:
        card_html = f'''<div class="card" style="left:{card['x']}px;top:{card['y']}px;width:{card['w']}px">
          <div class="cl">{card['label']}</div><div class="cv">{card['value']}</div><div class="cd">{card['delta']}</div></div>'''
    return f'''<html><head><style>
body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;font-family:Inter,'IBM Plex Sans Arabic',sans-serif}}
.field{{position:absolute;inset:0;background:linear-gradient(135deg,{p['base'][0]} 0%,{p['base'][1]} 100%);{flip}}}
.blob{{position:absolute;border-radius:50%;filter:blur({int(W*0.09)}px)}}
.illu{{position:absolute;left:{ix}px;top:{iy}px;width:{w}px;height:{h}px;transform:scale({scale});transform-origin:0 0}}
.illu svg{{position:absolute;left:0;top:0;overflow:visible}}
.glass{{position:absolute;left:0;top:0;width:{w}px;height:{h}px;clip-path:path('{d}');
  backdrop-filter:blur(7px) saturate(1.3);-webkit-backdrop-filter:blur(7px) saturate(1.3);
  background:linear-gradient(135deg,rgba(255,255,255,.55),rgba(255,255,255,.18))}}
.card{{position:absolute;padding:28px 32px;border-radius:24px;backdrop-filter:blur(24px) saturate(1.3);
  background:linear-gradient(135deg,rgba(255,255,255,.28),rgba(255,255,255,.10));border:1.5px solid rgba(255,255,255,.45);color:#fff}}
.cl{{font-size:22px;opacity:.85}} .cv{{font-size:64px;font-weight:700;margin-top:6px;font-variant-numeric:tabular-nums}} .cd{{font-size:22px;font-weight:600;margin-top:4px}}
</style></head><body>
<div class="field">
 <div class="blob" style="left:{W*0.45}px;top:{-H*0.25}px;width:{W*0.7}px;height:{H*0.8}px;background:{b[0]};opacity:.75"></div>
 <div class="blob" style="left:{W*0.55}px;top:{H*0.45}px;width:{W*0.55}px;height:{H*0.7}px;background:{b[1]};opacity:.55"></div>
 <div class="blob" style="left:{-W*0.15}px;top:{H*0.55}px;width:{W*0.6}px;height:{H*0.6}px;background:{b[2]};opacity:.45"></div>
</div>
<div class="illu" style="display:{'block' if illu else 'none'}">
 <svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">{back}</svg>
 <div class="glass"></div>
 <svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">
   <path d="{d}" stroke="white" stroke-opacity=".9" stroke-width="0.8" fill="none"/>{front}</svg>
</div>{card_html}
</body></html>'''

if __name__ == "__main__":
    jobs = json.load(open(sys.argv[1]))
    for j in jobs:
        open(j["out"].replace(".png", ".html"), "w").write(html(**j["args"]))
