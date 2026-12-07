# Deck colours vs the D&I design system (audit 2026-12-07, registry v0.1.137)

Source of truth: `token-registry-v0.1.137.md` (§3 primitives, §5 semantics, §5bi Retail). Status: ✓ matches · ✗ differs · ? deck-level choice, needs owner decision.

## Primary (the colour of solid fills, tabs, header bars)
| Role | DS token | Corporate | Retail | Deck key | Deck value (C / R) | Status |
|---|---|---|---|---|---|---|
| Primary fill, Light | `color/background/brand/bold` | brand/600 `#6460B5` | navy/900 `#002134` | `ask` | `#6460B5` / `#23597C` | C ✓ · R ? (deck uses navy/700; Ahmed's rule: hero/ask card = Retail navy/700) |
| Primary fill, Dark | `color/background/brand/bold` | brand/400 `#9E9CE1` | navy/300 `#A4C6E0` (RETAIL-DARK-01) | `acc_d` | `#9E9CE1` / `#7EABCC` | C ✓ · R ✗ (navy/400, should be navy/300) |
| Brand text, Light | `color/text/brand` | brand/700 `#4D4893` | navy/700 `#23597C` | `brand` | `#4D4893` / `#23597C` | ✓ |
| Brand text, Dark | `color/text/brand` | brand/200 `#D7D7FB` | navy/200 `#C8DFF0` | `d_brand` | `#BBBBF2` / `#FFA08C` | C ✗ (brand/300) · R ✗ (coral: retired by RETAIL-DARK-01/02) |
| Text on primary fill | `color/text/on-bold` | neutral/0 (Light) · neutral/900 (Dark) | same | hard-coded `#FFFFFF` | white in both modes | Dark ✗ (white on pale fill fails AA) |
| Logo | `color/logo/brand` | brand/500 `#827ECC` | navy/900 `#002134` | `logo` | files | ✓ |

## Surfaces and text
| Role | DS token | Light | Dark | Deck | Status |
|---|---|---|---|---|---|
| Canvas | `color/background/canvas` | neutral/25 `#FAFAFD` | neutral/950 `#141517` | white / purple-tinted `#1C1B33` (C), `#00182A` (R) | Light ? · Dark ✗ |
| Card | `color/background/default` | neutral/0 | neutral/800 | white / `#2A2850` (C), `#0B2C44` (R) | Dark ✗ |
| Text primary | `color/text/primary` | neutral/900 | neutral/50 `#F6F7F8` | neutral · `#FFFFFF` | Dark ~ |
| Text secondary | `color/text/secondary` | neutral/700 | neutral/200 `#D8DBDF` | neutral · `#D7D7FB` (C) / `#C8DFF0` (R) | Dark ✗ (brand-tinted) |
| Soft / hover tint | `color/background/hovered`, `selected` | Corporate brand/50, /100 · Retail **sand**/50, /100 | neutral/700, brand/700 | brand/navy tint `tint` | Retail Light ✗ (cool navy tint; DS uses warm sand) |
| Borders | `color/border/default` | neutral/200 | neutral/600 | `rule_l` / `d_line` | ~ |

## Open decisions for the owner (Ahmed)
1. **Dark surfaces**: switch the deck's tinted dark backgrounds (purple / navy) to DS neutrals (canvas neutral/950, cards neutral/800), or keep a brand-tinted dark as a presentation-only choice.
2. **Text on primary in Dark**: use `text/on-bold` (neutral/900 on the pale navy/300 or brand/400 fill). Today the deck puts white on those fills (about 2.4–2.6:1).
3. **Retail solid card**: keep navy/700 (current rule) or use the DS primary navy/900.
4. **Retail Light tint**: sand (DS hover/selected) or keep the cool navy/50 tint.

## Rule for new work
Name a colour by its DS token, not by hex. When a hex is needed, take it from the registry row above. Never use coral for Retail Dark brand text, borders or icons (RETAIL-DARK-01/02).
