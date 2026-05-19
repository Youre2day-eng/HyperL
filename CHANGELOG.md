# Changelog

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
