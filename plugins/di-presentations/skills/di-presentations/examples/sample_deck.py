"""A full proposal deck following the skill workflow. Run: python sample_deck.py corporate|retail en|ar light|dark out.pptx"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts")); sys.path.insert(0, os.path.dirname(__file__))
from di_deck import Deck
import layouts
from sample_content import EN, AR
brand, lang, mode, out = (sys.argv + ["corporate", "en", "light", "sample.pptx"])[1:5]
T = AR if lang == "ar" else EN; ar = lang == "ar"
d = Deck(theme=brand, lang=lang, style="signature", mode=mode, pattern="flow", classification="Internal",
         footer_text="البيانات والذكاء · مساعد الفرع" if ar else "Data & Intelligence · Branch assistant")
d.cover("مساعد الفرع: إجابات في 30 ثانية بدل 6 دقائق" if ar else "Branch assistant: answers in 30 seconds, not 6 minutes",
        "مقترح لقيادة قطاع الأفراد" if ar else "A proposal for the Retail Banking leadership team",
        meta="البيانات والذكاء · 29 نوفمبر 2026" if ar else "Data & Intelligence · 29 Nov 2026")
layouts.add(d, "exec_summary", T["exec"], current=0)
d.section(1, T["tracker"]["sections"][0][1], T["tracker"]["sections"][0][2], illustration="ai-assistant")
layouts.add(d, "problem_solution_impact", T["psi"], current=0)
layouts.add(d, "pillars", T["pillars"], current=1)
layouts.add(d, "options", T["options"], current=2)
layouts.add(d, "feature_matrix", T["matrix"], current=2)
layouts.add(d, "roadmap", T["roadmap"], current=3)
layouts.add(d, "kpi_grid", T["kpi"], current=3)
layouts.add(d, "risks", T["risks"], current=4)
d.statement("كل إجابة تعرض مصدرها." if ar else "Every answer shows its source.", attribution="مبدأ التصميم" if ar else "Design principle", illustration="record-submitted")
d.closing(lines=["القرار: اعتماد تجربة في 5 فروع، 12 أسبوعاً" if ar else "Decision: approve a 5-branch pilot, 12 weeks", "D&I · Ahmed"])
print(d.save(out))
