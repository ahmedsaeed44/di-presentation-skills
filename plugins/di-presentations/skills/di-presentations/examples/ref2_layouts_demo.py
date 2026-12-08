"""Synthetic demo of reference set 2 (gantt, swot, side_panel, icon_cards). No real data.
Run: python3 ref2_layouts_demo.py corporate|retail light|dark out.pptx"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from di_deck import Deck
import layouts
brand, mode, out = sys.argv[1:4]
d = Deck(theme=brand, lang="en", style="signature", mode=mode, pattern="brandfield", classification="Internal", footer_text="Data & Intelligence · Demo")
SRC = "Source: illustrative example, not real data."
layouts.add(d, "gantt", dict(section="Plan", title="The pilot goes live in month 7 and scales by month 12", source=SRC,
    months=["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], now=4,
    rows=[("Discovery", [(0, 1, "Interviews")]), ("Design", [(1, 3, "Flows and prototype")]),
          ("Build", [(3, 6, "Pilot build and integration")]), ("Pilot", [(6, 8, "Two branches")]), ("Scale", [(9, 11, "Roll-out to all regions")])],
    milestones=[(1, "Scope signed"), (3, "Design OK"), (6, "Go-live"), (11, "Full roll-out")]))
layouts.add(d, "swot", dict(section="Position", title="Our data is the strength; legacy integration is the risk", source=SRC,
    quads=[("Strengths", ["Single customer view already exists", "Strong analytics team", "Executive sponsor in place"]),
           ("Weaknesses", ["Manual steps in onboarding", "Two systems hold the same data"]),
           ("Opportunities", ["Open banking APIs from 2027", "Branch staff ask for better tools", "Peers have not moved yet"]),
           ("Threats", ["Vendor lock-in on the core", "Talent market is tight"])]))
layouts.add(d, "side_panel", dict(number="02", title="Five conditions the users told us about",
    lead="We spoke to 24 branch and call-centre staff. Every condition below came up in at least half of the interviews.",
    rows=[("Check 1", "Speed", "A decision in under ten minutes, without a second login."), ("Check 2", "One view", "All customer products on one screen."),
          ("Check 3", "Clear status", "Know where a request is without calling another team."), ("Check 4", "Arabic first", "Full Arabic flows, not translated labels."),
          ("Check 5", "Audit trail", "Every change recorded for compliance.")],
    note="All five are covered by the proposed solution."))
layouts.add(d, "icon_cards", dict(section="Problem", title="Three issues slow every request down", source=SRC, hi=1,
    cards=[("users", "Manual hand-offs", "Each request passes four teams by email."), ("clock", "Long waiting time", "Three days on average to reach a decision."),
           ("triangle-alert", "Repeated errors", "One in eight requests needs to be redone.")],
    callout=("So what", "Fixing the hand-offs removes most of the delay.")))
d.save(out)
