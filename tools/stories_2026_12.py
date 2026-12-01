"""Zusätzliche Stories Dezember 2026 (Altersvorsorgedepot).
Aufruf: python3 tools/stories_2026_12.py
Erzeugt tools/out/2026-12/story-avd-achtung.jpg und story-avd-ueberblick.jpg (1080 x 1920).
Oben und unten je ca. 250 px frei für die Instagram-Bedienelemente.
"""
import base64, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image

here = pathlib.Path(__file__).parent
out = here / "out" / "2026-12"; out.mkdir(parents=True, exist_ok=True)
logo = base64.b64encode((here / "logo.png").read_bytes()).decode()

CSS = """
@font-face{font-family:Lora;src:url(file:///usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf);font-weight:400 700}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:Inter,sans-serif;position:relative;overflow:hidden}
.dark{background:#1E3A5F;color:#F6F1E6}
.light{background:#F5F1E6;color:#2A3A52}
h1{font-family:Lora;font-weight:600}
em{font-style:normal}
.dark em{color:#DDBF85}
.light em{color:#7D5A1C}
.light h1{color:#1E3A5F}
.stag{display:inline-block;border:2px solid #B8924A;border-radius:40px;padding:16px 26px;font-size:28px;font-weight:600;letter-spacing:4px}
.dark .stag{color:#DDBF85}
.light .stag{color:#7D5A1C}
.slogo{position:absolute;left:0;right:0;text-align:center}
.slogo img{height:76px}

/* Story 1: Achtung */
.s1{position:absolute;top:270px;left:100px;right:90px}
.s1 h1{font-size:96px;line-height:1.06;margin-top:44px}
.s1 .rule{width:120px;height:6px;background:#B8924A;border-radius:3px;margin:48px 0 40px}
.s1 p{font-size:40px;line-height:1.45;color:#E4DED2}
.hint{position:absolute;top:1090px;left:0;right:0;text-align:center;font-size:32px;font-weight:600;color:#DDBF85;letter-spacing:1px}
.hint span{display:block;font-size:46px;margin-top:6px}

/* Story 2: Überblick */
.head{position:absolute;top:250px;left:80px;right:80px}
.head h1{font-size:72px;line-height:1.08;margin-top:30px}
.grid{position:absolute;top:560px;left:80px;right:80px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.tile{background:#fff;border:2px solid #E2D8C2;border-radius:26px;padding:28px 30px}
.tile .k{font-size:22px;font-weight:700;letter-spacing:3px;color:#7D5A1C;margin-bottom:12px}
.tile p{font-size:29px;line-height:1.35;color:#2A3A52}
.tile b{color:#1E3A5F}
.money{position:absolute;top:1095px;left:80px;right:80px;background:#1E3A5F;border-radius:28px;padding:30px 34px 34px}
.money .k{font-size:22px;font-weight:700;letter-spacing:3px;color:#DDBF85;margin-bottom:20px}
.nums{display:flex;justify-content:space-between;gap:16px}
.nums div{flex:1;text-align:center}
.nums strong{display:block;font-family:Lora;font-size:68px;font-weight:600;color:#F6F1E6;line-height:1}
.nums span{display:block;font-size:24px;line-height:1.3;color:#E4DED2;margin-top:12px}
.money .plus{margin-top:22px;padding-top:20px;border-top:2px solid #4E647B;text-align:center;font-size:27px;color:#E4DED2}
.money .plus b{color:#DDBF85}
.riester{position:absolute;top:1450px;left:80px;right:80px;border-left:6px solid #B8924A;padding:6px 0 6px 26px;font-size:29px;line-height:1.4}
.riester b{color:#1E3A5F}
.dis{position:absolute;top:1590px;left:80px;right:80px;font-size:20px;color:#6B7486;line-height:1.4}
"""

S1 = f"""<body class="dark">
<div class="s1">
  <span class="stag">WICHTIG FÜR DICH</span>
  <h1>Achtung: Ab <em>01.01.2027</em> ändert sich deine Altersvorsorge</h1>
  <div class="rule"></div>
  <p>Das Altersvorsorgedepot kommt. Neue Riester-Verträge gibt es dann nicht mehr.</p>
</div>
<p class="hint">Was das für dich bedeutet<span>↓</span></p>
<div class="slogo" style="top:1650px"><img src="data:image/png;base64,{logo}"></div>
</body>"""

S2 = f"""<body class="light">
<div class="head">
  <span class="stag">AUF EINEN BLICK</span>
  <h1>Das <em>Altersvorsorgedepot</em></h1>
</div>
<div class="grid">
  <div class="tile"><div class="k">WAS?</div><p>Staatlich gefördertes <b>Depot mit Fonds und ETFs</b> für deine Rente.</p></div>
  <div class="tile"><div class="k">AB WANN?</div><p><b>01.01.2027.</b> Neue Riester-Verträge gibt es dann nicht mehr.</p></div>
  <div class="tile"><div class="k">FÜR WEN?</div><p>Angestellte und Beamte. <b>Neu:</b> Selbstständige, Freiberufler, Ärzte im Versorgungswerk.</p></div>
  <div class="tile"><div class="k">WARUM?</div><p>Einfacher und günstiger als Riester, <b>mehr Renditechancen.</b></p></div>
</div>
<div class="money">
  <div class="k">SO VIEL LEGT DER STAAT DAZU</div>
  <div class="nums">
    <div><strong>540 €</strong><span>Grundzulage<br>pro Jahr</span></div>
    <div><strong>300 €</strong><span>je Kind<br>pro Jahr</span></div>
    <div><strong>200 €</strong><span>Startbonus<br>unter 25</span></div>
  </div>
  <p class="plus">plus <b>Steuervorteil</b>, je nach Einkommen</p>
</div>
<p class="riester"><b>Schon Riester?</b> Dein Vertrag läuft weiter. Bitte nicht vorschnell kündigen.</p>
<p class="dis">Allgemeine Information, ersetzt keine individuelle Beratung. Geldanlagen sind mit Risiken verbunden. Stand: 01.12.2026.</p>
</body>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for name, html in (("story-avd-achtung", S1), ("story-avd-ueberblick", S2)):
        pg.set_content(f"<html><head><meta charset=utf-8><style>{CSS}</style></head>{html}</html>")
        pg.wait_for_timeout(300)
        # Inhalt muss oberhalb von 1670 px enden (unten 250 px frei)
        bottom = pg.evaluate("Math.max(...[...document.body.children].map(e=>e.getBoundingClientRect().bottom))")
        print(name, "unterkante", round(bottom))
        png = out / f"{name}.png"
        pg.screenshot(path=str(png))
        Image.open(png).convert("RGB").save(out / f"{name}.jpg", quality=92)
        png.unlink()
    b.close()
