# Content → visual: choose the form from what the content IS

Rule zero (Ahmed, 2026-12-07): a slide is not a UI screen or a web page. Our house format is the **status dashboard one-pager**
(`use_case` layout): title + detail strip, a tab-labelled panel of visual blocks, then a Progress | Next actions bar.
Do not fill cards with paragraphs. Text is the last resort, not the default.

## Step 1 — Read the source and split it into blocks
For every slide, list each piece of content and name its TYPE before choosing any layout or visual.

| Content type (what it is) | Typical signal in the source | Visual form |
|---|---|---|
| One headline number | "18.9K predicted customers" | Hero KPI tile (big number + caption), never a sentence |
| A number that narrows in stages | predicted → pushed → utilized → converted | Funnel (`funnel`) |
| Parts of a whole (≤ 6 parts) | split by product, gender, segment | Pie/donut with every slice labelled; > 6 parts → bar |
| Compare categories | per product, per team | Column/bar chart with data labels |
| Trend over time | monthly values | Line chart, axis only if values are not labelled |
| Before → after | "6h–2d → 2h", "–67%" | `before_after` (two values + arrow + result) |
| Ordinal rating | High/Mid/Low, maturity 1–5, adoption level | `scale` (segmented bar, "3 of 5"). Never prose |
| Status of an item | Completed / In progress / Not started / Scheduled | Status pill (green, amber, grey) with the date beside it |
| Coded findings | gaps G1…G5, risks, issues | `gaps` (code badge + one line each), most important first |
| Same attributes across many items | 23 use cases × adoption × maturity | Table, or a ranked bar when one measure matters |
| Stages of a lifecycle | Ideation → Design → … → BAU | Stage chevrons with the count in each; mark where we are |
| Sequence with dates | milestones, batches | Timeline with date chips |
| People and dates (owner, tech lead, timeline) | metadata | The detail strip at the top, never body text |
| Named things in one group (6 ideas, 6 personas) | thin content: one sentence each | ONE overview slide of equal cards, not six near-empty slides |
| Qualitative explanation | summary, rationale | A short text card (≤ 3 lines big, ≤ 5 lines small); the only place prose belongs |

## Step 2 — Pick the slide anatomy
- **Status pack** (one block per use case / model / initiative, with dates, KPIs, charts, gaps, next actions) → `use_case` one-pager, same anatomy on every slide.
- **Thin items** (only a name, owner and one sentence) → group them on one overview slide.
- **Many rows of the same attributes** → table slides, split at ≈ 8 rows.
- **A decision or proposal** → storyline slides (see SKILL.md, Content → form).

## Step 3 — Check before building
1. Every block has a named type from the table above. If a block has no type, it is prose: shorten it.
2. No slide is mostly text. If more than half of the panel is sentences, find the numbers, ratings, statuses and codes inside them and draw those.
3. Metadata (owner, dates) lives in the strip; progress and next actions live in the bottom bar; nothing is repeated.
4. Source fields that are placeholders ("XXX") or unreadable (unticked checkboxes) are left off and listed in the hand-over.
5. Never invent a number, a rating or a status. If the source only says "High/Mid/Low" with no marked value, do not draw a scale.

## Blocks available in `use_case` (scripts/usecase.py)
kpis · funnel · chart (bar, column_stacked, line, donut) · text (optional icon) · facts · pills · before_after · **scale** (ordinal ratings) · **gaps** (coded findings) · table.
