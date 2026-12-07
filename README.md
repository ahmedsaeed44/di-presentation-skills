# D&I Claude skills

Claude Code plugins for the Alinma Bank Data & Intelligence team.

## di-presentations

Builds editable PowerPoint decks in the D&I design-system look. It asks four questions first
(brand, language, mode, content: keep as given or improve), shows the slide forms to choose from,
then builds the deck.

### Install (each teammate, once)

1. In Claude Code: `/plugin marketplace add ahmedsaeed44/di-presentation-skills` (the repo is private, so your GitHub account needs read access)
2. `/plugin install di-presentations@di-skills`
3. `pip install python-pptx`
4. Install the fonts (Inter, IBM Plex Sans Arabic) from the skill folder: `python3 scripts/install_fonts.py`
   Optional for the visual check: LibreOffice and poppler.

Update later with `/plugin marketplace update di-skills`.

### Use

Ask Claude for a presentation, e.g. "make a deck for this content". Answer the four opening questions.
Everything lives in `plugins/di-presentations/skills/di-presentations/` (see its `SKILL.md`).

No customer or employee data belongs in this repo. Examples use synthetic content only.
