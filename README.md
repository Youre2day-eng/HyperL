# HyperL ⚡

> A premium link-in-bio page builder with 26 ready-made looks, 43 card styles, 20 base palettes, 5 link layouts, audio reactivity, background media, and NFC export — all in a single HTML file.

![Version](https://img.shields.io/badge/version-v22-blueviolet?style=flat-square)
![Built with](https://img.shields.io/badge/built%20with-vanilla%20HTML%2FCSS%2FJS-00ffff?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-ff00aa?style=flat-square)

---

## Features

### 🎨 Themes
10 fully-tuned visual presets, each with a unique background, card style, font, entrance animation, and avatar idle:

| Theme | Vibe | Card Style |
|-------|------|------------|
| **Cyberpunk** | Neon cyan on deep space | Circuit (octagon notch) |
| **Blueprint** | Technical grid on navy | Tensor (parallelogram) |
| **Paper** | Warm aged parchment | Stencil (spray-paint stamp) |
| **Notebook** | Lined paper with red margin | Minimal (underline list) |
| **Vaporwave** | Purple retro gradient | Velvet (deep sheen) |
| **Terminal** | Green phosphor on black | Ticker (scanline prompt) |
| **Luxury** | Deep gold on near-black | Ingot (hammered gold bar) |
| **Arctic** | Ice blue frosted glass | Frost (frosted glass) |
| **Holo** | Dark iridescent spectrum | Sigil (octagon shimmer) |
| **Dark** | Pure black void | Carbon (crosshatch weave) |
| **Standard** | Clean dot-grid on off-white | Clean (hairline card) |
| **Premium** | Deep platinum radial | Plaque (brushed metal) |
| **Hi-Fi** | Amber on deck black | Meter (live VU bar) |
| **Construction** | Caution stripes on tar | Hazard (stripe edge) |
| **Sand** | Warm clay, ruled tooth | Soft |
| **Forest** | Deep pine, lit from above | Soft |
| **Oxblood** | Burgundy glow | Velvet |
| **Steel** | Brushed industrial grey | Wire |
| **Cream** | Editorial off-white, dot grid | Ghost |
| **Ink** | Navy + gold, fine rule | Warrant |

### 🎯 Ready-Made Looks (26)
One click sets palette, cards, layout, fonts, motion and FX — then tune anything. Built around the jobs people actually make these for:

| Category | Looks |
|---|---|
| Trades | Contractor · Auto/Detail · Cleaning Co · Landscaping |
| Food | Food Truck · Coffee Shop · Restaurant · Bar/Venue |
| Beauty | Barber Shop · Salon/Spa · Tattoo Artist · Personal Trainer |
| Creative | Photographer · DJ/Producer · Podcast · Artist/Gallery · Streamer |
| Pro | Real Estate · Consultant · Engineer/Dev · Staff/Event ID |
| Life | Wedding · Church/Nonprofit · Boutique · Streetwear · Shop/Market |

### 🃏 Card Styles (43 total)
Glass · Pill · Neon · Minimal · Holo · Retro · Brutal · Paper · Liquid · Obsidian · Slash · Haze · Chip · Circuit · Warrant · Carbon · Velvet · Tensor · Sigil · Stencil · Frost · Ticker · Ingot · Warp · Cryo · Clean · Plaque · Meter · Hazard · Ghost · Soft · Elevated · Tape · Mesh · Wire · Receipt · Menu · Badge · Marquee · Polaroid · Stamp · Denim · Chalk

### 📐 Link Layouts
List · Grid (2-col) · Compact · Tiles (3-col icon grid) · Feature (hero first link)

### 🎚 Surface FX
Slider-driven dither, grain, pixel grid, breathing, frost veil, background blur/dim and chroma shift. Dither + pixel opacity pulse with the music.

### 🎬 Background Media
- **Photo Slideshow** — upload a folder of photos, they loop behind your content
- **Video Loop** — upload any video, plays muted on repeat
- **Transition Types** — Fade / Zoom / Slide between slides
- **Transition Speed** — 0.2s → 3s control
- **Slide Duration** — 1s → 12s per photo
- **Position & Zoom** — X/Y crop + 1×–2.5× zoom for precise framing

### ✨ Entrance Animations (10 total)
Fade Up · Glitch · Matrix · Fade · Zoom · Slide · Beam Scan · Magnetic Snap · Static Dissolve · Liquid Pour

### 🔊 Audio Reactivity
Upload any audio track. Bass frequencies drive:
- Avatar ring glow bloom
- Frame pulse on beat
- Per-link color breathing

### 🔤 Font System
Per-theme display fonts + body font selector. 20+ curated typefaces including Orbitron, Space Mono, Cinzel, Monoton, Bebas Neue, Major Mono Display.

### 📤 Export
- **HTML Export** — single self-contained file. Preview and export share one stylesheet, one markup builder and one audio reactor, so what you see is literally what ships.
- **NFC** — write tags from the builder (Android Chrome), or from the exported page itself via `?nfc`. No app needed on Android; iPhone taps read tags fine but can't write them.

### 🎛 Builder Controls
- Profile: name, bio, avatar (upload, circle/square/hex shape), glow, ring
- Links: add/remove/reorder, per-link icon, color, ghost tooltip
- Contact card with vCard save-to-contacts
- FX: word effects (glow, glitch, holo, typewriter), scanlines, vignette
- Animations: entrance, button press, card hover, avatar idle, link idle, global speed
- Corner decorations, border styles, border radius

---

## File Structure

```
HyperL/
├── index.html              # Main builder app (self-contained)
├── src/
│   └── previews/
│       └── card-styles.html  # Card style reference sheet
├── docs/
│   ├── FEATURES.md           # Detailed feature documentation
│   ├── THEMES.md             # Theme preset specifications
│   └── CARD-STYLES.md        # Card style visual guide
├── exports/                  # Your exported pages go here (gitignored)
└── CHANGELOG.md              # Version history
```

---

## Usage

1. Open `index.html` in any modern browser
2. Customize your profile, links, theme, and animations in the builder panel
3. Click **Export** to download your standalone page
4. Host it anywhere — it's a single HTML file with zero dependencies

---

## Tech Stack

- **Pure vanilla HTML/CSS/JS** — no frameworks, no build step
- **Google Fonts** CDN for typography
- **Web Audio API** for audio reactivity
- **FileReader API** for media uploads
- **localStorage** for state persistence
- Compatible with `file://` and any static host

---

## Roadmap

- [ ] Custom domain preview mode
- [ ] Theme import/export (JSON)
- [ ] Preset thumbnail gallery
- [ ] Mobile builder layout
- [ ] Additional card styles (ongoing)
- [ ] Animation timeline editor
- [ ] Background blur/overlay opacity control
- [ ] Multi-page support

---

## License

MIT — use it, fork it, build on it.
