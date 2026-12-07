# D&I deck design rules

## Canvas and grid
- 16:9, 13.333 × 7.5 in. Outer margin 0.67 in (48 pt). Gutter 0.33 in (24 pt).
- Title block at the top (accent bar + title + optional subtitle). Content starts at 1.75 in. Footer at the bottom: logo at the start, footer text, classification · slide number at the end.
- In Arabic everything mirrors: logo, title, alignment, takeaway panel, table columns. Charts do not.

## Color roles

| Role | Corporate | Retail | Use |
|---|---|---|---|
| hero | #35316C brand/800 | #002134 navy/900 | Cover and closing background |
| hero accent | #9E9CE1 brand/400 | #FFA08C coral/300 | Short accent line on the cover |
| bold | #6460B5 brand/600 | #002134 navy/900 | Title accent bar, bullets, takeaway edge |
| text brand | #4D4893 brand/700 | #23597C navy/700 | Agenda numbers, highlighted headings |
| tint | #EAEBFF brand/100 | #F7EAE2 sand/100 | Section slide, takeaway panel |
| tint soft | #F6F6FF brand/50 | #FCF6F2 sand/50 | Statement slide, agenda rows |
| chart 1 | #6460B5 | #3C7398 navy/600 | First series |

Shared: text #22222A / #52525F / #6D6D7A, canvas #FAFAFD, borders #ECECF3 / #DADAE3. Status text: success #006537, warning #6E4D00, error #922929.

Chart categorical 2–5 (both themes): teal #0EA5A2 · gold #D9A131 · vermilion #C04637 · plum #6C3270. Other: #A3A3B0.

## Type
- Inter (English), IBM Plex Sans Arabic (Arabic). Bold for titles and KPI values only, regular elsewhere.
- Sizes: 40 / 28 / 20 / 18 / 14 / 12 pt. KPI value 40 (2–3 cards) or 28 (4 cards). Statement 32.
- Sentence case for titles. No all caps, no underline, no italics in Arabic.

## Shapes
- Cards and panels: radius ≈ 12 px (KPI, takeaway, two-column), flat, 1 px subtle border where needed, no shadows.
- No gradients, glows, 3D, or decorative icons.

## Slide types and when to use them
| Type | Use for | Limits |
|---|---|---|
| cover | First slide | Title ≤ 2 lines |
| agenda | Decks with 4+ sections | 3–6 items |
| section | Divider in long decks (15+) | — |
| kpis | Headline numbers | 2–4 cards, value ≤ 6 characters |
| chart | Trend, comparison, share | ≤ 5 series / slices |
| table | Records that need reading | ≤ 7 rows, ≤ 6 columns; more goes to appendix |
| bullets | Findings, decisions | ≤ 5 bullets |
| two_column | Today vs target, risks vs mitigations | ≤ 5 items per side |
| statement | One key message | ≤ 2 lines |
| closing | Last slide | — |

## Styles (cover, section, closing)
| Style | Cover / closing | Section | Aurora |
|---|---|---|---|
| classic | hero color, no illustration unless asked | tint | none |
| aurora | canvas + Aurora Strong (35%) + illustration | canvas + Aurora Soft (25%) | `color/background/aurora/start → end` = brand/500 #827ECC → blush/200 #FED0D0, blur 200, one centered top wash, mirrored in Arabic |
| aurora_dark | hero color + Aurora Strong dark (20%) + illustration | hero + Aurora Soft dark (14%) | same tokens, Dark opacities |

Content slides (agenda, KPI, chart, table, bullets, two-column) never get Aurora.

## Signature style (2026-11-29, the default for new decks)

- **Modes:** Light (canvas #FFFFFF, cards white with 1 px #E3E3EE / #E6E3DF rules) and Dark (Corporate canvas #1C1B33, card #2A2850, line #3D3A6E, text white / #D7D7FB; Retail canvas #00182A, card #0B2C44, line #1E4663, text white / #C8DFF0). Dark is a full mode: hero backgrounds, illustrations, charts and status colours all switch.
- **Hero backgrounds:** pre-rendered pattern JPGs in `assets/backgrounds/` (`bg-<pattern>-<brand>-<mode>.jpg`, patterns flow · dots · beams), flipped horizontally in RTL. Content slides never carry a background image.
- **Content chrome:** tracker (Alinma "I" glyphs, 0.22 in, current = brand, others = line colour) + section label 11 pt · action title 26 pt bold, −2% tracking (none in Arabic) · Source 10 pt · logo 0.26 in bottom-start.
- **Alinma "I" rule:** w = 0.39 × h, slant = 0.32 × w, uniform scaling only (DS owner, 2026-11-29). Used for: tracker, option letters, step numbers, decision markers, roadmap gates, a 8% white watermark on the decision card. Never a stretched column, spine or slab; never mirrored.
- **Status colours:** Light = semantic tokens (success #006537, warning #8A6100, error #922929, backgrounds #EEFBF2 / #FDF6EA / #FFF4F3). Dark = lifted set (#3DBE7A, #E9B452, #EF806F, backgrounds #143526 / #3B2F12 / #3F2220) — proposed by the skill, not registry tokens yet.
- **Highlight:** one highlighted element per slide (recommended option, hot quadrant, hero KPI tile, Impact panel) in the brand accent or the ask colour (Corporate #35316C, Retail #002134); everything else neutral.
- **Ratings:** 0–4 dots (not pie Harvey balls); ✓ / ○ / ✗ in matrices as icons from `assets/di-icons.svg`.
