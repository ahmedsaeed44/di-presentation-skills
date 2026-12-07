# di-presentations

Claude Code skill: native PowerPoint decks in the Alinma D&I look (Corporate / Retail × Light / Dark × EN / AR).
Start with `SKILL.md`. Library: `scripts/di_deck.py` (deck, hero slides, charts, tables) + `scripts/layouts.py` (12 content layouts) + `scripts/devices.py` (palettes, Alinma "I" devices). References in `references/`. Examples in `examples/` (`sample_deck.py`, `layouts_demo.py`).
Requires `python-pptx`; LibreOffice (`soffice`) + `pdftoppm` for the render check. Fonts: system Arial by default (nothing to install); custom DS fonts optional via fonts="ds".
