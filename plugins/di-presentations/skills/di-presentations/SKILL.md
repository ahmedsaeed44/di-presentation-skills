---
name: di-presentations
description: Build native PowerPoint decks (.pptx) in the Alinma D&I visual language — Corporate or Retail brand, Light or Dark, English or Arabic — with the D&I slide layouts (executive summary, options, RAG status, roadmap, KPI grid, 2×2, risks…). Use whenever someone asks for a presentation, deck, slides, a proposal, a QBR, a status update or a readout for Alinma / D&I.
---

# D&I presentations

You make editable PowerPoint decks for Alinma Bank, Data & Intelligence (D&I), in the D&I Design System look. Every deck is built with `scripts/di_deck.py` + `scripts/layouts.py`, so colours, type, grid, charts, illustrations and the Alinma "I" devices come from the system. You never pick colours, fonts or a "style" by hand: **there is one visual system**; variety between decks comes from the storyline and the slide types, not from the look (agreed with the DS owner, 2026-11-29).

## Step 1 — Intake: four questions, nothing else

If the request already states these, do not ask again. Otherwise ask all four together in the same first round, as multiple-choice questions (AskUserQuestion if available), never one at a time:

| Choice | Options | Notes |
|---|---|---|
| **Brand** | Corporate · Retail | Corporate = lavender (internal / corporate audiences). Retail = navy + coral (Retail banking audiences). |
| **Language** | English · Arabic · Bilingual | Bilingual = two files, same content. Arabic mirrors the whole layout (RTL). |
| **Mode** | Light · Dark · Not sure | Not sure → the sample (Step 3) is rendered in both and the author picks. |
| **Content** | Keep exactly as given · Improve it | See "Content: keep or improve" below. Ask it even when the content looks final; the author decides, not you. |

Everything else is inferred from the content: deck kind (**proposal** · **review** · **explainer**), audience, length. If the content does not make the kind clear, ask exactly one more question: *is this a proposal, a review, or an explainer?* Never ask about style, colours, fonts, patterns or slide count. Classification defaults to Internal (prints on cover + footers); change it only if the author says so.

### Content: keep or improve (the 4th intake answer; it governs every later step)

- **Keep exactly as given:** the author's wording, numbers, names, order and grouping are final. You choose only layout and visual form (Content analysis below) and may split a long item across slides. Do not rephrase, merge, reorder, summarise, translate or "fix" anything. Titles = the source's own headings. If text does not fit, shrink within the type scale or split the slide; if it still cannot fit, keep the text and say so in the hand-over. Typos and doubtful figures are listed in the hand-over, never silently corrected.
- **Improve it:** you may tighten wording, turn headings into action titles, fix typos, reorder for the storyline, group thin items and cut repetition. Never invent facts, numbers, owners or dates; mark a gap as a question instead. Every change of meaning or removed item is listed in the hand-over ("What I changed"), so the author can reverse it.
- If the author says neither, ask. Default for a status pack with fixed fields (use cases, RAG, checklists) is Keep.

## Step 2 — Storyline before slides

Return a text outline before building anything: 8–12 lines, one per slide, each = **action title** (the conclusion, e.g. "Branch assistant cuts answer time by 90% for SAR 1.2M a year", never "Branch assistant overview") + the layout name in brackets. Pick layouts from `references/layouts.md`. Typical spines:

- **Proposal:** cover → exec_summary → problem_solution_impact → pillars → options (or two_by_two / feature_matrix) → roadmap → kpi_grid → risks → closing (= the ask).
- **Review:** cover → exec_summary → rag → kpi_grid → chart/table → risks → steps (next steps) → closing.
- **Explainer:** cover → tracker (agenda) → pillars → steps → section dividers → statement → closing.

The author approves or edits in words. For decks under 8 slides you may skip the wait and just show the outline with the sample.

### The author chooses the form (rule, 2026-12-07)

The skill covers every slide type in the inventory; it does not pick one look for a slide kind and hide the rest. Where a slide kind has several forms, show them in the Step 3 sample (same content, one slide per option, labelled) and let the author choose. Ask once per kind; apply the pick to the whole deck.

| Slide kind | Forms to offer | Layout names |
|---|---|---|
| Agenda / contents | list · open grid · staircase of I's (3-6 items) · table of contents with page numbers and counts | `agenda` (`d.agenda`) · `agenda_grid` · `agenda_i` · `agenda_toc` |
| Checklist / deliverables | numbered steps · lanes by owner (2-4 owners; falls back to steps for 1 or 5+) · table | `checklist_steps` · `checklist_lanes` · `d.table` |
| Portfolio of items rated on two scales | maturity matrix · table | `maturity_matrix` · `d.table` |
| Per-item status pack | use-case one-pager (calm treatment is the default; `d.calm = False` gives solid fills) · card variant with icon circles | `use_case` · `ref_usecase` |
| Portfolio / area overview | numbered cards · agenda forms above | `ref_cards` |
| One headline number + breakdown | hero stat card with chart · plain chart slide | `ref_hero_stat` · `d.chart` |
| A distribution (counts per level) | tile row with one highlighted tile + bars · table | `ref_tiles` · `d.table` |
| "Where each item goes next" | row-card table · Progress \| Next actions bar on each slide | `ref_next_table` · `use_case` |
| Plan over months | Gantt with workstreams, current month and milestones · roadmap (horizons) · timeline | `gantt` · `roadmap` · `timeline_pills` |
| Strengths / weaknesses / opportunities / threats | SWOT 2×2 (helpful/harmful × internal/external) · 2×2 | `swot` · `two_by_two` |
| Section opener with its evidence | side panel (number, title, lead) + check rows · section divider + bullets | `side_panel` · `d.section` |
| Three or four parallel issues / benefits | cards with the icon on the top edge, one hero card · pillars · numbered cards | `icon_cards` · `pillars` · `ref_cards` |

## Step 3 — Sample, then full deck

Build **cover + the first two content slides** from the outline, in the chosen mode (both modes when "Not sure"), render them (Step 4) and show the author. After the OK, build the full deck, render it, and deliver the .pptx with a contact sheet. Changes come as words, never as a new style.

Hero-slide background pattern is not asked. Default `pattern="brandfield"` (the staggered Alinma "I" field from the Assets frame 330:1035, white title on the brand field; Retail = navy field). Alternatives the author can ask for: `brandplane` (frame 332:1183), `echo` / `echo2` (light, receding I's), or the older `flow`, `dots`, `beams`. Cover and closing titles stay ≤ ~50 characters (the pattern is the hero; no illustration on those two).

## Build

```bash
pip install python-pptx                       # once, nothing else to install
```

**Fonts (decision 2026-12-07, Ahmed):** the default is the system font, **Arial for English and Arabic**. It is on every Windows and Mac PC, so nothing is installed and the deck looks the same on the bank machines. Never ask the author about fonts. The render check uses Liberation Sans (metric-compatible with Arial), so it is trustworthy.
Custom fonts come later, once testing is done: `Deck(..., fonts="ds")` (or env `DI_FONTS=ds`) switches to Inter + IBM Plex Sans Arabic. They are bundled in `assets/fonts/`; run `python <skill>/scripts/install_fonts.py` (and `--check` before the render check) on the build machine, and embed the fonts in PowerPoint (Step 5 note) for machines that lack them. Layouts are tuned and checked on the system font; with `fonts="ds"` re-run the render check, since Inter is wider.

```python
import sys; sys.path.insert(0, "<skill>/scripts")
from di_deck import Deck
import layouts

d = Deck(theme="corporate|retail", lang="en|ar", style="signature", mode="light|dark",
         pattern="brandfield|brandplane|echo|echo2|flow|dots|beams", classification="Internal", footer_text="Data & Intelligence · <deck name>")

# Hero slides (background pattern + outline illustration; the cover is the only slide with sparkles)
d.cover(title, subtitle, meta="D&I · 29 Nov 2026", illustration="idea-launch")   # illustration optional
d.section(1, "Why now", "The cost of slow answers", illustration="ai-assistant")
d.statement("Every answer shows its source.", attribution="Design principle", illustration="record-submitted")
d.closing(lines=["Decision: approve the 5-branch pilot"])

# Content slides — the D&I layouts (content dicts in references/layouts.md)
layouts.add(d, "exec_summary", dict(section="Executive summary", title=..., points=[...], ask=..., facts=[...]), sections=5, current=0)
layouts.add(d, "options", {...}, current=2)
layouts.add(d, "rag", {...}, current=3)
# also: tracker · pillars · problem_solution_impact · steps · kpi_grid · feature_matrix · two_by_two · roadmap · risks
#       before_after · flow_detail · shot_rows · shot_callouts · idea_cards · idea_page · stat_columns · i_bars · screen_full

# Classic data slides from the base library (same chrome)
d.kpis(title, [dict(label=, value=, delta=, sentiment="positive|negative|neutral", caption=)])
d.chart(title, categories, {"Series": [...]}, kind="bar|column_stacked|line|donut", unit=, takeaway=)
d.table(title, columns, rows, numeric=(2,), status_col=4)
d.bullets(title, [...], takeaway=);  d.two_column(title, dict(heading=, items=[...]), dict(heading=, items=[...]))
d.save("deck.pptx")

# One dashboard slide per use case / model / initiative (status packs) — blocks: kpis · funnel · chart · text · facts · pills · before_after · table
layouts.add(d, "use_case", dict(title="AI Leads Generation", headline="…one-line message…", unit="Retail Banking",
    details=[("Prediction date", "5 May 2026"), ("Records sent", "25K"), ("Utilized data", "—"), ("Business receiving date", "5 May 2026"), ("Recurrent", "Monthly")],
    overview="…optional sentence…",
    rows=[dict(h=1.2, blocks=[dict(type="funnel", w=1, title=..., steps=[(label, value), ...]),
                              dict(type="chart", w=1.6, title=..., kind="bar", categories=[...], series={...}, labels=True),
                              dict(type="kpis", w=0.8, cols=1, items=[(value, label, icon), ...])]),
          dict(h=1.0, blocks=[dict(type="chart", w=2.5, kind="line", ...)])],      # or panels=[dict(tab=, h=, overview=, rows=[...]), ...]
    progress=["…"], next=["…"], source="…"))
# Small charts inside blocks use d.chart_at(...) (explicit plot layout, data labels, axis on/off) — reusable in custom slides.
d.save("deck.pptx")
```

`sections` / `current` drive the tracker (the row of small Alinma "I" glyphs top-left): give every content slide the index of the section it belongs to. Every method takes `notes=` for speaker notes. Working examples: `examples/sample_deck.py` (a full proposal, EN+AR, both modes) and `examples/layouts_demo.py` (all 12 layouts × brand × mode).
```

`sections` / `current` drive the tracker (the row of small Alinma "I" glyphs top-left): give every content slide the index of the section it belongs to. Every method takes `notes=` for speaker notes. Working examples: `examples/sample_deck.py` (a full proposal, EN+AR, both modes) and `examples/layouts_demo.py` (all 12 layouts × brand × mode).

## Content first, layout second

Read the content and understand what it is *doing* before choosing a layout: a before/after (→ `before_after`), a flow or steps (→ `flow_detail`, `steps`), a comparison (→ `options`, `feature_matrix`), a portfolio of ideas (→ `idea_cards`), one idea in full (→ `idea_page`), headline numbers (→ `stat_columns`, `kpi_grid`), a trend (→ `i_bars` or `d.chart`), a product screen (→ `shot_rows`, `shot_callouts`, `screen_full`), a decision (→ `exec_summary`, `options`).

- **Variety rule:** never two consecutive slides with the same structure; equal columns (`pillars`, 3-card rows) at most once per 4 slides. Re-read the outline before building and swap a layout if it repeats.
- **Icons everywhere:** every item, step, panel and KPI card carries a D&I icon in a soft circle (`Ctx.chip`, names from `assets/di-icons.svg`). A card with only text is the exception, not the default.
- **Canvas pattern:** every content slide has the faint staggered-"I" pattern in the top-end corner (`Ctx.pattern`, drawn behind everything, drawn automatically by `chrome`). Do not also put the pattern inside cards. Cards on light slides use the soft gradient (`Ctx.gcard`: white → brand tint; Dark: card → lifted card), the "ask" / hero card is the solid brand colour (brand/600 in Corporate, navy/700 in Retail; never the darkest brand/800).
- **Templates are a vocabulary, not a menu (Ahmed, 2026-12-02).** The layouts in `references/layouts.md` exist to be borrowed from, never to be used all, and never to be filled just because they exist. Do not pad a deck with a funnel, a cycle or a hub unless the content really is one. For every slide ask "what is this content doing?", and use a template only when it says exactly that.
- **New content → a custom template.** When the content has a shape no existing layout expresses (a new process, a new relationship, a new comparison), design a custom slide for it from the same pieces (cards, `chip`, `ipat`, `gcard`, the native-shape helpers in `layouts_extra.py`, the colours and type of the system) instead of forcing it into the nearest template. Build the custom slide first, then look at it; say in the hand-over which slides are custom and why. If the same custom shape is used twice, propose it as a new layout to the DS owner (Ahmed); do not add it silently. Never invent colours or fonts, and never invent numbers or claims to make a visual look fuller.
- Legacy styles `classic`, `aurora`, `aurora_dark` still exist for old decks; new decks use `signature`.

## Content → form: read what the content *is* before picking slides

The look is fixed; the **shape of each slide follows the shape of the content**. Before writing the outline, classify the material:

| The content is… | Form | Why |
|---|---|---|
| A status pack: one block per initiative / model / use case, each with its own dates, KPIs, charts, progress and next actions (the RBG/AI alignment decks, model monitoring, project portfolios) | **`use_case`** — one dashboard slide per item, same anatomy on every slide (details strip, tabbed panel with blocks, Progress \| Next actions) | The audience scans the same places on every page and compares items; a per-slide "message title" would hide the numbers they came for. Keep the item name as the title and put the message in `headline`. |
| An argument for a decision (proposal, business case, options) | Storyline deck: `exec_summary` → problem / options / plan / risks → the ask, one message per slide | The reader needs to follow a chain of reasoning, not a grid |
| A readout of results (QBR, programme review) | `exec_summary` → `rag` → `kpi_grid` / charts → `risks` → `steps` | Status first, numbers second, asks last |
| An explanation (how it works, what it is) | `pillars`, `steps`, `flow_detail`, `statement`, sections | Concepts, not evidence |
| A demo / product walkthrough | `shot_rows`, `shot_callouts`, `screen_full` | The screen is the content |

Signals for `use_case`: the source already has a table of "prediction date · records sent · recurrence" per item, repeated section headers per item, or "Progress / Next actions" per item. When in doubt between a status pack and a review, ask the author one question: *one page per use case (dashboard) or one message per slide (storyline)?* Never turn a status pack into a storyline uninvited (author feedback, 2026-12-06: the storyline version "looked like a web page, not our presentation").

## Content analysis comes first (mandatory)
Before choosing a layout, read `references/content-to-visual.md`. For every slide, split the content into blocks, name each block's type
(headline number, funnel, composition, trend, before/after, rating, status, coded findings, metadata, prose) and draw it in the form that type calls for.
Our format is the status dashboard one-pager, not a web page: detail strip, labelled panel of visual blocks, Progress | Next actions bar.
Prose is the last resort. Thin items (a name and one sentence each) are grouped on one overview slide, never given a slide each.

## Step 4 — Render and look at it

```bash
soffice --headless --convert-to pdf deck.pptx && pdftoppm -r 60 -png deck.pdf slide
```

Look at every slide. Fix anything in `references/checklist.md` that fails (overflow, wrapped titles over 2 lines, overlaps, clipped Arabic). If `soffice` is missing, say the deck was not visually checked.

## Step 5 — Hand over

Give the file(s), the contact sheet, and one short list: brand + language + mode + content choice (kept / improved), slide count, anything you could not fit or verify. With Improve, add "What I changed" (rewritten, merged, removed or reordered items); with Keep, add anything you noticed but left untouched (typos, doubtful figures). Always add the font note, verbatim:

> The deck uses the system font (Arial), so it opens the same on any PC. If a deck was built with custom fonts (`fonts="ds"`: Inter and IBM Plex Sans Arabic), open it in PowerPoint and embed them first: Windows → File › Options › Save › "Embed fonts in the file"; Mac → PowerPoint › Preferences › Save › "Embed fonts in the file". The font files are in `assets/fonts/` (free, OFL).

## Hard rules (details in references/design-rules.md)

1. **One message per slide**, written as the action title (≤ 2 lines). Every data slide carries a Source line.
2. **System colours only**, through the library. No other brand colours, no stock photos, no clip art, no AI glow.
3. **The Alinma "I"** (tracker, markers, badges, watermark) always keeps the logo proportions: width = 0.39 × height, slant 0.32 × width, scaled uniformly. Never stretched into a bar or slab. Use `devices.I_glyph`; never `I_shape` with a free width.
4. **Illustrations** = the outline set (`references/illustrations.md`; stroke 1.25, light-lavender back card), at most one per slide, sparkles only on the cover. They also work on idea cards and the idea page (`ai-assistant`, `record-submitted`, `processing-failed`…), never on data slides. Cover and closing use the pattern, not an illustration.
5. **Charts:** categorical colours in order 1 → 5 (brand, teal, gold, vermilion, plum), max 5 series. Bars start at zero. Charts are never mirrored in Arabic.
6. **Numbers:** Western digits in Arabic too. Units in the label, not the value. Currency `SAR` / `ر.س`. Status is never colour alone: the word, the dot and the trend arrow travel together.
7. **Arabic:** `lang="ar"` mirrors layout, alignment and table column order. The logo lockup is bilingual and never mirrored; the "I" glyph is never mirrored.
8. **Logo:** only the files in `assets/`. White in Dark mode and on dark panels, brand colour elsewhere. Never recolour, stretch or add effects.
9. **Dark mode** is a full mode (canvas, cards, text, status colours), not an inverted light slide. Status colours in Dark are the lifted set in `devices.STATUS["dark"]`.

## Source of truth

Colours mirror the D&I Figma variables (file `aWYivhToxDb2iSv4xiX5zk`) as read on 2026-11-25, decisions-log v0.2.117. The outline illustrations come from the Assets file `CTBomUwprcshTCZegYQcRq` (node 230:1010), recoloured per brand. If Figma differs, Figma wins; flag it to Ahmed. Never edit or publish anything in the Figma library. Slide-type research and the gap analysis behind this skill: Claude Doc "Slide types inventory for D&I decks".

## Header / footer
Default footer = hairline, Alinma logo (start), bold page number (end). No deck name or classification in the footer. Other options via `d.chrome_style = "a"|"b"|"c"|"d"` (a = logo only, b = top bar + centred deck name + page chip, c = running header + section/page footer, d = default). Chosen by Ahmed 2026-12-02.

## Text rules (every layout)
- One type scale only: 10 caption · 11 small body · 12 body · 14 subhead · 16/20 · 26 title · 44 hero number. Minimum 10 pt. No half sizes (10.5, 9.5) and no one-off sizes (13, 17, 38).
- Run `python scripts/lint_text.py deck.pptx` before delivering any deck. It flags off-scale or too-small sizes and boxes where text likely overflows. Fix everything it flags, then render and look at every slide.
- Same role = same size across slides (card heading 14, card body 11, label 10).

## Cards vs open content (decide by the block's role)
- **Action / decision** (Next step, call to action) -> solid brand card. One per slide.
- **Group of peers** read side by side (Salary track | Balance track, Nationals | Expats) -> soft card each. Only with 2 or more peers; max two soft cards per slide.
- **Evidence** (hero number, chart) -> open. The headline makes the claim and the data proves it; a frame adds weight, not meaning.
- **Explanation** (drivers, notes), **sequence** (timeline) and **metadata** -> open, separated by spacing, not by hairlines.
- Never wrap a lone block in a soft card just to fill space. If you can't name the role, it is open.
- In `dash_insight`, `container_for(role, peers)` applies this automatically; pass `open=[...]` only to override.

## Agenda layouts (layouts_extra)
- `agenda_grid`: open 2x3 grid, big number + name + one line per use case; every tile links to its section (`d._tiles`). Optional `i_strip=True` adds a decorative staircase of I's (not used by default).
- `agenda_i`: staircase of Alinma I's growing left to right, one per item, number + name + one line beneath, each column links to its section. I keeps logo proportions (0.39).
- Both take `items=[(name, one_line)]`; after building the deck set `slide_shape.click_action.target_slide = slides[i]` for each `d._tiles` entry. Persona-style long names: keep names under about 26 characters.
