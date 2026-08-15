#!/usr/bin/env python3
"""Regenerate src/previews/gallery.html from index.html.

Pulls the shared #page-css stylesheet and the PRESETS / CARD_STYLES / THEMES
arrays straight out of the app, so the gallery can never drift from what the
builder actually renders. Run after adding any style, preset or palette:

    python3 tools/build-gallery.py
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "index.html").read_text()

page_css = re.search(r'<style id="page-css">(.*?)</style>', src, re.S).group(1)
font_link = re.search(r'<link href="(https://fonts\.googleapis[^"]+)" rel="stylesheet">', src).group(1)

themes = {}
tblock = re.search(r'const THEMES=\[(.*?)\n\];', src, re.S).group(1)
for m in re.finditer(r"\{id:'(\w+)',\s*name:'([^']+)',(.*?)\},\n", tblock + "\n", re.S):
    d = {'id': m.group(1), 'name': m.group(2)}
    for k, v in re.findall(r"(\w+):\s*'([^']*)'", m.group(3)):
        d[k] = v
    themes[d['id']] = d

cards = re.findall(r"\{id:'([\w]+)',n:'([^']+)'\}",
                   re.search(r'const CARD_STYLES=\[(.*?)\];', src, re.S).group(1))
named = dict(cards)

presets = [dict(zip(['id','n','d','cat','base','card','lay','f','bf','ac'], m.groups()))
           for m in re.finditer(
               r"\{id:'(\w+)',n:'([^']+)',d:'([^']+)',cat:'(\w+)',base:'(\w+)',"
               r"card:'(\w+)',lay:'(\w+)',f:'([^']+)',bf:'([^']+)',ac:'(#\w+)'", src)]


def vars_for(t, accent=None, br=14):
    T = themes[t]
    return (f"--accent:{accent or T['accent']};--text:{T['text']};--sub:{T['sub']};"
            f"--card-bg:{T['cardBg']};--card-border:{T['cardBorder']};--card-text:{T['cardText']};"
            f"--sec-bg:{T['secBg']};--sec-border:{T['secBorder']};--page-bg:{T['bgColor']};"
            f"--ghost-bg:{T['ghostBg']};--ghost-border:{T['ghostBorder']};--audio-bg:{T['audioBg']};"
            f"--save-grad:{T['saveGrad']};--save-txt:{T['saveTxt']};--grid:#4499ff;--br:{br}px;")


def link(cs, ac, ico, lbl):
    bloom = '<div class="haze-bloom"></div>' if cs == 'haze' else ''
    return (f'<div class="lt-a cs-{cs}" style="--lc:{ac}">{bloom}'
            f'<div class="lt-inner"><span class="lt-ico">{ico}</span>'
            f'<span class="lt-lbl">{lbl}</span><span class="lt-arr">›</span></div></div>')


BANDS = {
    'Quiet':     ['minimal', 'ghost', 'soft', 'clean', 'menu', 'pill'],
    'Standard':  ['glass', 'elevated', 'paper', 'haze', 'frost', 'liquid', 'cryo'],
    'Craft':     ['stencil', 'tape', 'brutal', 'retro', 'chalk', 'denim', 'receipt', 'polaroid', 'stamp'],
    'Technical': ['circuit', 'chip', 'tensor', 'wire', 'meter', 'ticker', 'badge', 'carbon', 'slash', 'obsidian'],
    'Rich':      ['ingot', 'plaque', 'velvet', 'mesh', 'sigil', 'marquee', 'warrant', 'neon', 'holo', 'warp'],
}
placed = {c for v in BANDS.values() for c in v}
BANDS['Other'] = [c for c, _ in cards if c not in placed]

# card styles that need a light ground to read
LIGHT = {'menu', 'clean', 'elevated', 'soft', 'ghost', 'paper', 'minimal'}

card_html = ''
for band, ids in BANDS.items():
    if not ids:
        continue
    card_html += f'<h3 class="band">{band}</h3><div class="sheet">'
    for cid in ids:
        ground = 'cream' if cid in LIGHT else 'dark'
        card_html += (f'<figure class="cell bg-{ground}" style="{vars_for(ground)}">'
                      f'{link(cid, themes[ground]["accent"], "🔗", named.get(cid, cid))}'
                      f'<figcaption>{named.get(cid, cid)}</figcaption></figure>')
    card_html += '</div>'

DEMO = [('📅', 'Book Now'), ('📸', 'Instagram'), ('📍', 'Find Us')]
pre_html, cat = '', ''
for p in presets:
    if p['cat'] != cat:
        if cat:
            pre_html += '</div>'
        pre_html += f'<h3 class="band">{p["cat"]}</h3><div class="psheet">'
        cat = p['cat']
    links = ''.join(link(p['card'], p['ac'], i, l) for i, l in DEMO)
    pre_html += (f'<figure class="pcell">'
                 f'<div class="pv bg-{p["base"]} lay-{p["lay"]}" style="{vars_for(p["base"], p["ac"])}'
                 f'font-family:\'{p["bf"]}\',sans-serif;">'
                 f'<div class="pv-name" style="font-family:\'{p["f"]}\',sans-serif;color:{p["ac"]}">{p["n"]}</div>'
                 f'<div class="lt-links">{links}</div></div>'
                 f'<figcaption><b>{p["n"]}</b><span>{p["d"]}</span>'
                 f'<em>{named.get(p["card"], p["card"])} · {p["lay"]}</em></figcaption></figure>')
pre_html += '</div>'

theme_html = '<div class="tsheet">' + ''.join(
    f'<figure class="tcell bg-{t["id"]}" style="{vars_for(t["id"])}">'
    f'<div class="tname" style="color:{t["accent"]}">{t["name"]}</div>'
    f'<figcaption class="tcap">{t["bgColor"]}</figcaption></figure>'
    for t in themes.values()) + '</div>'

out = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>HyperL — Style Gallery</title>
<link href="{font_link}" rel="stylesheet">
<style>{page_css}</style>
<style>
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#0a0a10;color:#e8e8f0;font-family:'Rajdhani',sans-serif;padding:28px 22px 80px;}}
header{{max-width:1200px;margin:0 auto 26px;}}
h1{{font-family:'Orbitron',monospace;font-size:26px;letter-spacing:3px;
  background:linear-gradient(135deg,#00ffff,#ff00ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}}
.sub{{color:rgba(255,255,255,.45);font-size:14px;margin-top:6px;}}
.stat{{display:flex;gap:22px;margin-top:14px;flex-wrap:wrap;}}
.stat div{{font-size:12px;color:rgba(255,255,255,.4);}}
.stat b{{display:block;font-family:'Orbitron',monospace;font-size:20px;color:#00ffff;}}
h2{{font-family:'Orbitron',monospace;font-size:14px;letter-spacing:2px;color:#00ffff;
  max-width:1200px;margin:44px auto 4px;padding-bottom:8px;border-bottom:1px solid rgba(255,255,255,.1);}}
.band{{font-family:'Orbitron',monospace;font-size:10px;letter-spacing:2px;color:rgba(255,255,255,.35);
  text-transform:uppercase;max-width:1200px;margin:22px auto 10px;}}
.sheet{{max-width:1200px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;}}
.cell{{padding:16px 14px 10px;border-radius:12px;border:1px solid rgba(255,255,255,.08);}}
.cell figcaption{{font-size:10px;color:var(--sub);margin-top:10px;text-align:center;
  font-family:'Space Mono',monospace;letter-spacing:.5px;}}
.psheet{{max-width:1200px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(215px,1fr));gap:14px;}}
.pcell{{border-radius:12px;overflow:hidden;border:1px solid rgba(255,255,255,.1);background:#101018;}}
.pv{{padding:16px 14px 20px;min-height:190px;position:relative;}}
.pv-name{{font-size:15px;font-weight:900;text-align:center;margin-bottom:12px;letter-spacing:.5px;}}
.pcell figcaption{{padding:9px 11px 11px;font-size:11px;line-height:1.45;}}
.pcell figcaption b{{display:block;color:#fff;font-size:12.5px;}}
.pcell figcaption span{{display:block;color:rgba(255,255,255,.4);}}
.pcell figcaption em{{display:block;color:rgba(0,255,255,.55);font-style:normal;
  font-family:'Space Mono',monospace;font-size:9px;margin-top:3px;}}
.tsheet{{max-width:1200px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;}}
.tcell{{height:96px;border-radius:10px;border:1px solid rgba(255,255,255,.1);display:flex;
  flex-direction:column;align-items:center;justify-content:center;gap:4px;}}
.tname{{font-family:'Orbitron',monospace;font-size:12px;letter-spacing:1px;font-weight:700;}}
.tcap{{font-size:9px;font-family:'Space Mono',monospace;opacity:.45;color:var(--text);}}
.lt-links{{gap:7px;}}
.pv .lt-inner{{padding:9px 12px;}} .pv .lt-lbl{{font-size:11.5px;}} .pv .lt-ico{{font-size:13px;}}
.pv.lay-tiles .lt-inner{{min-height:60px;padding:9px 4px;}} .pv.lay-tiles .lt-lbl{{font-size:8.5px;}}
</style></head><body>
<header>
  <h1>HYPERL STYLE GALLERY</h1>
  <div class="sub">Everything the builder can make, rendered with the exact stylesheet the app and exports use.</div>
  <div class="stat">
    <div><b>{len(presets)}</b>ready-made looks</div>
    <div><b>{len(cards)}</b>card styles</div>
    <div><b>{len(themes)}</b>base palettes</div>
    <div><b>5</b>layouts</div>
  </div>
</header>
<h2>READY-MADE LOOKS</h2>{pre_html}
<h2>CARD STYLES</h2>{card_html}
<h2>BASE PALETTES</h2>{theme_html}
</body></html>'''

(ROOT / "src/previews/gallery.html").write_text(out)
print(f"gallery: {len(presets)} presets, {len(cards)} cards, {len(themes)} palettes, {len(out)//1024}KB")
