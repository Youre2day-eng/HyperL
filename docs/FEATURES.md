# HyperL Feature Reference

## Builder Tabs

### Profile
- Name with `{(word)}` syntax for per-word FX
- Bio text
- Avatar upload (image file)
- Avatar shape: Circle / Square / Hex
- Avatar Glow toggle (drop-shadow bloom)
- Spinning Ring toggle (static edge ring with breath pulse + audio reactive bloom)

### Links
- Add unlimited links
- Per-link: label, URL, emoji icon, accent color, ghost tooltip text
- Drag to reorder
- Per-link card style override
- Per-link image upload (thumbnail, overrides the emoji icon)
- Quick Add chips — 14 common destinations (Instagram, TikTok, Venmo, Calendly...)

### Theme
- 10 preset themes (see THEMES.md)
- Accent color + grid color (14 swatches + custom picker)
- 35 card styles (see CARD-STYLES.md)
- Link layout: List / Grid / Compact / Tiles / Feature
- Corner decoration: None / Dollar / Royal / Blueprint
- Border style: None / Dotted / Solid / Neon
- Border radius slider (0–40px)
- **Background Media** (new in v21)

### Anim
- Entrance animation (10 styles) + speed + stagger toggle
- Button press effect: Ripple / Bounce / Shake / Glow
- Card hover: Lift / Zoom / Tilt / Glow
- Avatar idle: Pulse / Float / Spin / None
- Link idle: None / Float / Pulse
- Global speed multiplier

### FX
- Word effect: Glow / Glitch / Hologram / Typewriter / Matrix / Pixel / CRT / Void
- Audio file upload with autoplay/loop/reactive toggles
- Visualizer style
- Scanlines overlay toggle
- Vignette overlay toggle
- Button divider toggle

### Fonts
- Display font selector (20+ options)
- Body font selector

## Export System

### HTML Export
Generates a single self-contained HTML file with:
- All CSS inlined (no external stylesheets)
- Google Fonts link tag
- Avatar/logo images as base64 data URIs
- Audio file as base64 data URI
- Background photos/video as base64 data URIs
- Entrance animation playback on load
- Audio reactivity preserved
- Zero JavaScript framework dependencies

### Surface FX
Eleven slider-driven CSS-variable knobs, all carried into the export: Dither (+size), Grain, Pixel Grid (+size), Breathe (+speed), Frost Veil, BG Blur, BG Dim, Chroma Shift. Dither and Pixel opacity pulse with the audio bass via `--sfx-pulse`.

### NFC
Three write paths, no app required on Android:

1. **From the builder** (Android Chrome) — write your hosted page URL, or write your vCard so a tap opens "Add Contact".
2. **From the exported page** — every export ships a self-writer. Open the hosted page on Android Chrome with `?nfc` appended, tap WRITE.
3. **Fallback** — copy the URL into any NFC writer app (required on iPhone; iOS has no Web NFC).

Reading is universal — any modern iPhone or Android opens a URL tag on tap with no app.

**Tag capacity**: URLs fit any tag. A vCard needs an NTAG215/216 — NTAG213 holds only ~137 bytes and the builder warns when the card is too big.
