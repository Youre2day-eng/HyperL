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

### Theme
- 10 preset themes (see THEMES.md)
- Accent color + grid color (14 swatches + custom picker)
- 25 card styles (see CARD-STYLES.md)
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

### NFC Export
Generates a `data:text/html` URI suitable for writing to NFC tags via any NFC writer app. The entire page encodes into the tag — tap the tag, the browser opens the page.
