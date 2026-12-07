# Illustrations

## Outline set (default, `style="signature"`)

From the D&I Assets file (`CTBomUwprcshTCZegYQcRq`, node 230:1010): ink outline, 1.25 px border, ~6° lean, a light-lavender back card (Corporate) instead of grey, and one accent badge with a smaller, thinner white glyph. Drawn as native editable shapes from `assets/outline/vectors.json` by `scripts/outline_illus.py`, recoloured per brand and mode (`OUTLINE_COLORS` in di_deck.py). Sparkles are drawn on the cover only.

| Name | Use for |
|---|---|
| idea-launch | new initiative, proposal (default cover) |
| ai-assistant | AI, assistants, automation |
| record-submitted | done, approved, decision taken (default closing) |
| empty-state-first-use | getting started, onboarding |
| no-results-found | gaps, missing data, investigation |
| processing-failed | issues, exceptions, failures |
| access-denied | access, permissions, security |
| service-unavailable | incidents, outages, alerts |
| connection-lost | connectivity, integration issues |
| page-not-found | open questions, unknowns |

Rules: max one per slide; cover / section / statement / closing only; never on data slides; never recolour by hand, crop or stretch; not mirrored in Arabic (the library moves it to the other side). The Alinma "I" is a separate device (tracker, markers, badges), see design-rules.md.

## Glass set (legacy styles `aurora`, `aurora_dark`)

Pre-rendered PNGs in `assets/illustrations/` (`<theme>-<name>.png`, `-ondark-` for dark heroes): growth, report, security, calendar, discussion, payments + the 8 Assets-file names above. Kept for decks built before 2026-11-29; new decks use the outline set.
