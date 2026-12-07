"""Synthetic demo of the card-family layouts (no real data). Run: python3 ref_layouts_demo.py corporate|retail light|dark out.pptx"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from di_deck import Deck
import layouts
brand, mode, out = sys.argv[1:4]
d = Deck(theme=brand, lang="en", style="signature", mode=mode, pattern="brandfield", classification="Internal", footer_text="Data & Intelligence · Demo")
layouts.add(d, "ref_cards", dict(eyebrow="Portfolio", title="Use cases by area", cols=3, items=[(f"Area {i}", "One line about the area", f"{i + 2} items") for i in range(1, 7)]))
layouts.add(d, "ref_hero_stat", dict(eyebrow="Status", title="18 of 24 items are live", meta=[("Items", "24")], hero=("18", "Items live", "of 24 in total"),
    rows=[("Live", "18"), ("In build", "4"), ("Planned", "2")], chart=dict(title="Items by stage", categories=["Plan", "Build", "Live"], series={"Items": [2, 4, 18]}, takeaway="Most items are live.")))
layouts.add(d, "ref_tiles", dict(eyebrow="Distribution", title="Most items rate 3 or higher", tiles=[(3, "Level 1"), (4, "Level 2"), (9, "Level 3"), (5, "Level 4"), (3, "Level 5")], hi=2,
    bars=dict(title="Adoption", items=[("High", 12, 0.5), ("Medium", 6, 0.25), ("Low", 6, 0.25)]), note=dict(title="Reading this", body=["Level describes completeness.", "Adoption describes use."])))
layouts.add(d, "ref_usecase", dict(eyebrow="01 · Area", title="Example item", meta=[("Owner", "Name"), ("Lead", "Name"), ("Timeline", "Jan – Jun")],
    summary="One or two sentences about what the item does and why it matters.", scale=[("Maturity", 3, 5), ("Adoption", 2, 3)], gaps=[("G1", "No business case or KPIs."), ("G2", "Manual step in the process.")],
    done=["First milestone delivered"], next=[("Second milestone", "In progress", "30 Jun"), ("Third milestone", "Not started", "TBD")]))
layouts.add(d, "ref_next_table", dict(eyebrow="Next actions", title="Where each item goes next", cols=["Item", "Progress", "Next action"], rows=[(f"Item {i}", "Milestone delivered", "Next milestone") for i in range(1, 5)]))
d.save(out)
