"""All 12 D&I layouts × Corporate/Retail × Light/Dark, one deck per language. Run: python layouts_demo.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts")); sys.path.insert(0, os.path.dirname(__file__))
from di_deck import Deck
import layouts
from sample_content import EN, AR
KEYS = {"exec_summary": "exec", "options": "options", "rag": "rag", "tracker": "tracker", "pillars": "pillars", "problem_solution_impact": "psi",
        "steps": "steps", "kpi_grid": "kpi", "feature_matrix": "matrix", "two_by_two": "two", "roadmap": "roadmap", "risks": "risks"}
out = sys.argv[1] if len(sys.argv) > 1 else "."
for lang, T in (("en", EN), ("ar", AR)):
    decks = []
    for brand in ("corporate", "retail"):
        for mode in ("light", "dark"):
            d = Deck(theme=brand, lang=lang, style="signature", mode=mode, footer_text="")
            for name, key in KEYS.items():
                layouts.add(d, name, T[key], tag=True)
            decks.append(d.save(os.path.join(out, f"layouts-{lang}-{brand}-{mode}.pptx")))
    print(decks)
