# Changelog

## v22.2

### Fixed
- **Stamp was still broken** — the perforation `mask` tiled across the *entire* card, punching dot-holes through the label itself. The card rendered as a field of black dots with no readable text. Perforation is now an edge-only decoration painted in the page colour; the label is never masked.

### Added
- **Text alignment** — Left / Center / Right. There was no way to centre a label before; every card was locked to icon-left, label-left, arrow-right.
- **Emoji browser** — 160 curated icons in 10 groups (Contact, Social, Money, Food, Beauty, Trades, Creative, Body, Nature, Symbols). Click to set a link icon instead of hunting for a keyboard.
- **Motion personalities** — Still / Calm / Lively / Cinematic. One choice sets entrance speed, stagger, idle and global tempo together, with a plain-English hint under the control. Presets carry their own.
- **Loading sweep** — an accent scan-line and glow that plays once on open, in the builder preview and in every export.
- **14 more base palettes** (34 total): Midnight, Rose, Olive, Copper, Slate, Volt, Plum, Teal, Mustard, Cobalt, Bone, Char, Coral, Moss.
- **10 more looks** (36 total): Nail Tech, Pet Groomer, Bakery, Brewery, Rapper/Label, Fitness Studio, Notary/Legal, Tour/Travel, Car Sales, Club Night.

Verified: 34 palettes x 36 presets render with no faint labels and no dangling table references.

## v22.1

### Fixed
- **Brutal cards had an invisible label** — the style used `--card-bg` (a *translucent* token) as a text colour, so labels resolved to `rgba(255,255,255,0.05)` on every dark palette. Rebuilt as a solid ink card with a hard accent offset shadow.
- **Stamp cards were effectively invisible** — a perforation mask over a 5%-opacity background. Now printed on solid stock with real ink.
- **Warrant** still carried the global corner-feather mask underneath its clip-path, fighting itself. Mask cleared.
- Long labels clipped inside Grid and Tiles layouts (`INSTAGR…`) — flex children lacked `min-width:0`.

### Changed
- **Cut the notched-corner look back to one style.** Sigil, Warrant and Circuit were all octagon/hex `clip-path` cards; they now use normal radii with etched rings, gold rims and square terminals. Chip keeps the notch as the single PCB style; Slash/Tensor stay parallelograms and Tape stays a torn strip.
- **Six new base palettes** — Sand, Forest, Oxblood, Steel, Cream, Ink — and the flat grounds (Cyberpunk, Terminal, Dark, Luxury) now have lit radial depth instead of one solid fill.
- **Reworked three weak presets**: Streamer (razor-edge Obsidian panels on a grid), Tattoo Artist (blackletter on cream with hard-ink Brutal cards), Streetwear (volt Wire drop-page grid). Landscaping, Auto/Detail, Gallery, Wedding and Barber moved onto the new palettes.
- `tools/build-gallery.py` regenerates the style gallery from index.html.

## v22

### Fixed
- **Export was completely broken** — `buildExportHTML` referenced an undefined `T`, throwing a ReferenceError on every export. Rebuilt on a single shared engine: preview and export now use the same `#page-css` stylesheet, the same `buildPageHTML()`, the same `varsMap()` tokens and the same `audioReactFX` reactor (embedded via `.toString()`). New card styles reach the export automatically.
- `THEME_FX` and `THEME_HOVER` mapped themes to effect ids that don't exist (`neon-sign`, `shatter`, `magnetic-pull`...), so picking a theme silently disabled its word effect and card hover. Remapped to real ids.
- Glow word-FX painted accent-colored text onto light metal/paper cards, making labels vanish. Now keeps the engraved color and applies glow only.
- Export pulled the font `<link>` from the preconnect tag, shipping a stylesheet URL with no families.
- LinkedIn was missing from the exported contact card; `@` prefixes double-printed when users typed their own.

### Added
- **26 ready-made looks** — full one-click configs (palette, cards, layout, fonts, motion, FX, surface) grouped by trade: Contractor, Food Truck, Coffee Shop, Barber, Tattoo, Photographer, DJ, Real Estate, Wedding, Streetwear and more. Everything stays editable after applying.
- 8 trade card styles: Receipt, Menu (dotted leader), Badge, Marquee, Polaroid, Stamp, Denim, Chalk.
- 4 themes: Standard, Premium, Hi-Fi, Construction.
- 10 card styles: Clean, Plaque, Meter (live VU bar), Hazard, Ghost, Soft, Elevated, Tape, Mesh, Wire — documented in fidelity bands.
- 5 link layouts: List, Grid, Compact, Tiles, Feature.
- Surface FX: 11 slider knobs (dither, grain, pixel grid, breathe, veil, bg blur/dim, chroma) driven by CSS vars, bass-reactive, carried into exports.
- Per-link image upload — thumbnail overrides the emoji icon.
- Quick Add chips for 14 common destinations.
- NFC: vCard-to-tag write from the builder, and a self-writer built into every export (`?nfc` on Android Chrome — no app).
- Export now emits description/OG/theme-color meta tags.

All notable changes to HyperL are documented here.

---

## [v21] — 2026-05-19

### Added
- **Background Media system** — photo slideshow + video loop as page background
  - Upload multiple photos, cycle on configurable duration (1–12s)
  - Video upload with muted autoplay loop
  - Transition types: Fade / Zoom / Slide
  - Transition speed control (0.2s–3s)
  - X/Y position crop sliders + zoom (1×–2.5×)
  - Per-photo thumbnail strip with individual remove buttons

### Fixed
- Arctic theme card text now uses `var(--card-text)` instead of hardcoded `#d8f0ff` — fully legible on light ice background
- Holo/Sigil octagon corner cuts bumped from 22px → 28px for a clearly pronounced shape
- Sigil export CSS now includes `mask:none!important` to prevent webkit-mask override

---

## [v20] — 2026-05-19

### Added
- 12 new card styles: Circuit, Warrant, Carbon, Velvet, Tensor, Sigil, Stencil, Frost, Ticker, Ingot, Warp, Cryo
- 4 new entrance animations: Beam Scan, Magnetic Snap, Static Dissolve, Liquid Pour
- `THEME_CARDS`, `THEME_BTN_FONT`, `THEME_ANIM`, `THEME_AVATAR_IDLE` constants for automated theme-to-style mapping

### Fixed
- Avatar ring redesigned: no longer rotates a filled shape. Now uses `::before` (solid accent, inset:-3px) + `::after` (solid bg, inset:0) to trace only the edge. `@keyframes ringBreath` pulses opacity only.
- `-webkit-mask` override fixed on all clip-path card styles (Circuit, Tensor, Sigil, Ticker, Stencil, Carbon, Ingot) — each now has `mask:none!important`

---

## [v17–v19] — 2026-05-18

### Added
- Initial 12 new card style implementations
- Per-theme card style, font, animation, and avatar idle assignment
- QC pass on all 10 theme presets via visual screenshot review

---

## [v1–v16] — Prior development

- Initial builder UI (Profile, Links, Theme, Anim, FX, Fonts tabs)
- 10 theme presets with full color/background systems
- Audio reactivity with Web Audio API
- 13 original card styles
- Export to self-contained HTML
- NFC export
- Contact vCard
- Corner decorations, border styles
- Word FX system (glow, glitch, holo, typewriter, matrix, pixel, crt)
- Avatar glow + ring system
- Logo lane
- Entrance animations (6 original)
