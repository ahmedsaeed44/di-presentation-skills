# D&I content layouts (`scripts/layouts.py`)

`layouts.add(deck, name, content, sections=5, current=0, notes=None)` adds one content slide. Every layout shares the signature chrome: tracker (row of Alinma "I" glyphs, `current` filled) + section label, action title (26 pt, ≤ 2 lines), Source line, logo. All keys below are strings unless noted. Arabic content goes in the same keys; the layout mirrors itself.

Common keys in every content dict: `section` (label next to the tracker), `title` (action title), `source` (footnote; omit if none), optional `current_section` (int, same as `current`).

| Layout | Use for | Content keys |
|---|---|---|
| `exec_summary` | 3–5 numbered takeaways + the decision card | `points` [(headline, support)] ×3–5 · `ask_label` · `ask` (≤ 2 lines) · `facts` [(key, value)] ×3–4 · `detail` |
| `options` | 2–4 options rated on criteria, one recommended | `criteria` [str] ×4–6 · `opts` [(letter, name, one-liner, [levels 0–4 per criterion], cost, recommended bool)] · `rec` (chip text) |
| `rag` | Programme / workstream status review | `chips` [(green\|amber\|red, label, count)] · `cols` [6 headers] · `rows` [(status, up\|down\|flat, workstream, owner, comment, next milestone)] ×4–6 · `decision` |
| `tracker` | Agenda / "where we are" divider | `eyebrow` · `title` · `sections` [(num, name, one-liner)] ×3–6 · `current` (int) |
| `pillars` | Three pillars / columns | `pillars` [(name, lead sentence, [3 bullets])] ×3 |
| `problem_solution_impact` | Problem → Solution → Impact in one view | `panels` [(label, headline, body, big stat, stat caption)] ×3 (3rd = highlighted) |
| `steps` | Numbered process / how it works / next steps | `steps` [(name, body, meta chip)] ×3–5 · `current` (int) |
| `kpi_grid` | 6 headline numbers with target and trend | `tiles` [(label, value, delta text, up bool, target text)] ×6 (1st = hero tile) |
| `feature_matrix` | Requirements vs options, ✓ / ○ / ✗ | `cols` [option names] ×2–4 · `rec` (int, recommended column) · `rows` [(requirement, [1 meets, 2 partly, 0 no] per col)] ×5–7 · `legend` |
| `two_by_two` | Impact × effort (or any 2 axes) with 4–8 items | `x_axis` · `y_axis` · `quads` [4 labels: top-left, top-right, bottom-left, bottom-right] · `hot` (int, highlighted quadrant) · `items` [(num, name, x 0–1, y 0–1, highlight bool)] · `legend_title` |
| `roadmap` | Phases × lanes with bars and decision gates | `phases` [(name, when)] ×2–4 · `lanes` [(lane, [(start, length, text, strong bool)])] ×2–4 (start/length in phase units) · `milestones` [(position, text)] |
| `use_case` | Status pack: one dashboard slide per use case / model / initiative | `title` (item name) · `headline` (one-line message, optional) · `unit` (chip, e.g. Retail Banking) · `details` [(label, value)] ×≤6 (top-end strip) · `overview` · `tab` (vertical tab text, default title) · `rows` [row] **or** `panels` [dict(tab, h, overview, rows)] · `progress` [str] · `next` [str] · `source`. A row = `[block, …]` or `dict(h=weight, blocks=[…])`; a block = `dict(type, w=weight, title, …)` with types: `kpis` (items [(value, label, icon?)], cols, hero) · `funnel` (steps [(label, value)]) · `chart` (kind bar\|column_stacked\|line\|donut, categories, series, unit, labels, legend, axis; a donut in a card is drawn as a pie with every slice named outside, no legend) · `text` (body str or [bullets]) · `facts` ([(label, value)]) · `pills` ([(text, green\|amber\|red\|neutral)]) · `before_after` (before, after, result = (value, label)) · `table` (cols, rows, widths, growth, strong_last). Give tables ≥ 0.26 in per row and KPI tiles ≥ 0.7 in; the render shows overflow, the author trims. |
| `before_after` | Rows of "today → after" per actor | `rows` [(who, [today bullets], [after bullets], icon)] · `today_label` · `after_label` |
| `flow_detail` | A flow with stages, an inner loop and detail panels | `stages` [(name, caption, icon)] · `inner` [(actor, name, caption)] · `panels` [(title, rows, icon)] · `banner` |
| `shot_rows` | 2–4 screenshots, each with a label and explanation | `rows` [(tag, label, image_path, lead, body)] |
| `shot_callouts` | One screenshot with numbered callouts and a facts panel | `image` · `callouts` [(y_fraction, lead, text)] · `right` (label, [(key, value, icon)], quote_label, quote, tag_label, problem_text) · `banner` |
| `idea_cards` | Portfolio of 3 ideas (one large card + two stacked) | `big`, `small` ×2 = (tag, name, body, stat, stat caption, illustration, icon) |
| `idea_page` | One idea on one page: problem · idea · impact · the ask | `hero` (name, body, illustration) · `blocks` [(label, body, icon)] ×2 · `impact` (label, stat, caption, icon) · `ask` (label, headline, caption, icon) |
| `stat_columns` | Three headline numbers as slanted columns of rising height | `cols` [(value, caption, height in inches)] ×3 · `hero_index` (default last) |
| `i_bars` | Column chart with bars cut at the Alinma "I" slant (never mirrored) | `categories` · `values` · `unit` · `highlight` (index) · `style` `full` (parallelogram) or `cut` (flat base, slanted top; recommended when exact reading matters; Ahmed has not chosen A/B in the Figma chart pilot yet) |
| `screen_full` | A product screenshot at near full size | `image` · `chips` [(icon, text)] ×≤3 (optional) |
| `risks` | Risk register + 3×3 heat map | `cols` [5 headers] · `rows` [(risk, likelihood 1–3, impact 1–3, mitigation)] ×3–6 · `heat_title` · `heat_x` · `heat_y` |

| `compare_results` | Today → With AI + a results panel with evidence tags | `today_label` · `after_label` · `today` [str] · `after` [str] · `who_label` · `who` [str] · `results_title` · `results` [(value, caption, source)] ×3 |
| `arrow_steps` | Staircase of 3–5 arrows (stages, phases) | `steps` [(name, body)] |
| `funnel_bars` | Narrowing stages with a value each | `stages` [(label, value, note)] ×3–5, widest first |
| `layer_stack` | Three stacked layers with a note each | `layers` [(name, body)] ×3, top first |
| `hub_cards` | One centre idea with four connected cards | `hub` · `spokes` [(name, body)] ×4 |
| `cycle4` | A four-stage loop with arrows | `centre` · `nodes` [(name, body)] ×4 |

(The last five are in `scripts/layouts_extra.py`, LTR only so far; RTL not verified. **Use a template only when the content has that shape; otherwise build a custom slide.**)

Status words and the Dark status colours live in `devices.STATUS`. Harvey-style ratings are drawn as 0–4 dots (survives every renderer). Severity = likelihood × impact: ≥ 6 red, ≥ 3 amber, else green.

## Choosing a layout (from the slide-type inventory)

- Decision at the top → `exec_summary`; decision among alternatives → `options` (ratings) or `feature_matrix` (requirements) or `two_by_two` (portfolio).
- Status for a steering committee → `rag` + `kpi_grid` + `risks`.
- Plan → `roadmap` (phases) or `steps` (process); progress on numbers → `kpi_grid`.
- Explaining the idea → `pillars`, `problem_solution_impact`, `statement`.
- Long deck → `tracker` as the agenda and at section changes.

Not in this set yet (P2, build on demand with the DS owner): waterfall, funnel, gauge, driver tree, maturity staircase, milestone timeline, team/RACI, device frame, before/after, why-now, combo chart.
- Status pack (one block of dates / KPIs / charts / next actions per use case or model) → `use_case`, one slide per item, same anatomy throughout (see SKILL.md, Content → form).


## Added 2026-12-07 (author chooses the form; see SKILL.md)
| Layout | Content keys | Use for |
|---|---|---|
| `agenda_grid` | `section, title, items=[(name, line)]` | open 2-column contents |
| `agenda_i` | same, 3-6 items | staircase of Alinma I's |
| `agenda_toc` | `section, title, items=[(name, line, pages, count_label)]` | contents with page numbers (compute `pages` from the slide order) |
| `checklist_steps` | `section, title, items=[(deliverable, owner, condition)]` | ordered deliverables; a shared condition moves under the title |
| `checklist_lanes` | same | who owns what; 2-4 owners, else falls back to steps |
| `maturity_matrix` | `section, title, cols, rows, cells={(row, col): [names]}, x_title, y_title, source` | items placed by two ordinal ratings |
| `use_case` blocks | `scale` items `(label, value, max)`, `gaps` items `(code, text)`; block key `tint=True` tints one card | status one-pager. Calm look default: `d.calm = True` |


## Reference-inspired options (2026-12-07): card family
White cards with hairlines (Dark: lifted cards), one dark highlighted card, eyebrow + action title + inline meta strip, every card title with its icon in a soft circle. Offered as alternatives next to the existing slides; the author picks.
| Layout | Content keys | Use for |
|---|---|---|
| `ref_cards` | `eyebrow, title, items=[(title, line, count_label)] (4-8), cols` | numbered portfolio / area overview (alternative to the agenda or an area table) |
| `ref_hero_stat` | `eyebrow, title, meta=[(k, v)], hero=(value, label, sub), rows=[(label, value)], chart=dict(title, categories, series, kind, takeaway)` | one headline number with its breakdown and chart |
| `ref_tiles` | `eyebrow, title, meta, tiles=[(value, label)], hi=index, bars=dict(title, items=[(label, value, share 0-1)]), note=dict(title, body=[...])` | a distribution: tile row with one highlighted tile, bars, reading note |
| `ref_usecase` | `eyebrow, title, meta=[(k, v)], summary, scale=[(label, value, max)], gaps=[(code, text)], done=[text], next=[(action, status, date)]` | per-item status page as cards (alternative to `use_case`; keep both available) |
| `ref_next_table` | `eyebrow, title, cols=[3 labels], rows=[(name, progress, next)]` | "where each item goes next", row cards |


## Reference set 2 (2026-12-08): four more forms
Additions only; offered next to the existing forms, the author picks.
| Layout | Content keys | Use for |
|---|---|---|
| `gantt` | `section, title, source, months=[12 labels], rows=[(workstream, [(start, end, label)])]` (0-based month index, end inclusive) · `milestones=[(month_pos, label)]` · `now` (month index, optional) | month-by-month plan; bars that contain `now` are highlighted; bar labels show only when they fit |
| `swot` | `section, title, source, quads=[(name, [points])]` ×4 in the order Strengths, Weaknesses, Opportunities, Threats | position summary; 2-4 short points per quadrant |
| `side_panel` | `number, title, lead, rows=[(tag, name, body)]` 3-6 · `note` (optional) | section opener that carries its own content (conditions, checks, findings); no top tracker |
| `icon_cards` | `section, title, source, cards=[(icon, name, body)]` 3-4 · `hi` (hero index, optional) · `callout=(label, text)` optional | parallel issues, benefits or principles; one icon per card, from the D&I sprite |
