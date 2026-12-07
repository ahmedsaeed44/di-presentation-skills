"""Text lint for decks: python lint_text.py deck.pptx. Flags off-scale / too-small font sizes and text that likely overflows its box.
Scale (pt): 10 caption · 11 small body · 12 body · 14 subhead · 16 · 20 · 26 title · 44 hero numbers. Minimum 10."""
import sys
from pptx import Presentation
from pptx.util import Pt
SCALE = {10, 38, 11, 12, 14, 15, 16, 18, 20, 22, 24, 26, 28, 32, 36, 40, 44, 54}
prs = Presentation(sys.argv[1]); bad = 0
for n, sl in enumerate(prs.slides, 1):
    sizes = set()
    for sh in sl.shapes:
        if not sh.has_text_frame: continue
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if r.font.size is None: continue
                pt = r.font.size.pt; sizes.add(pt)
                if pt < 10 or pt not in SCALE:
                    bad += 1; print(f"slide {n}: {pt}pt off-scale/small: {r.text[:40]!r}")
        # rough overflow: chars * 0.55*size vs box width, lines vs height
        tf = sh.text_frame; w = sh.width / 12700; h = sh.height / 12700
        for p in tf.paragraphs:
            if not p.runs or p.runs[0].font.size is None: continue
            pt = p.runs[0].font.size.pt; txt = "".join(r.text for r in p.runs)
            lines = max(1, -(-int(len(txt) * pt * 0.52) // max(int(w), 1)))
            if len(tf.paragraphs) == 1 and lines * pt * 1.2 > h + 4 and w > 20:
                bad += 1; print(f"slide {n}: text may overflow its box ({lines} lines in {h/72:.2f} in): {txt[:40]!r}")
    print(f"slide {n}: sizes used {sorted(sizes)}")
print("OK" if not bad else f"{bad} issue(s)")
