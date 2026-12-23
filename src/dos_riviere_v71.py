# v3.71 : dos des cartes de la Rivière avec le filigrane de la case Juillet (rivière en forêt), en hauteur → img/v18/deck_riv_v71_back.png. Lancer depuis la racine du dépôt.
import math, random, os
from PIL import Image, ImageDraw, ImageFilter
from playwright.sync_api import sync_playwright
W, H = 864, 1262; random.seed(7); Z = 2   # cadre intérieur, à l'échelle 2 de la carte 500 × 700
m = Image.new('L', (W * Z, H * Z), 0); d = ImageDraw.Draw(m)
def ctr(t): return W / 2 + (30 + 230 * t) * math.sin(9.2 * t ** .8 + .4), 70 + (H + 30) * t ** 1.12, 9 + 105 * t ** 1.25
P = [ctr(t / 300) for t in range(301)]
for g in (-1, 1):
    q = [((x + g * b) * Z, y * Z) for x, y, b in P]
    for n in range(300): d.line([q[n], q[n + 1]], fill=255, width=int(5 + 7 * n / 300))
for u in (-.8, -.55, -.25, .1, .4, .65, .85):
    n = 0
    while n < 295:
        l = random.randint(6, 24); q = [((x + b * u) * Z, y * Z) for x, y, b in P[n:n + l]]
        if len(q) > 1: d.line(q, fill=255, width=int(3 + 3 * n / 300))
        n += l + random.randint(5, 16)
def fir(x, y, s):
    x *= Z; y *= Z; s *= Z; d.polygon([(x - s * .36, y), (x + s * .36, y), (x, y - s * 1.05)], fill=0)
    d.line([(x, y + s * .1), (x, y - s * 1.05)], fill=255, width=max(3, int(s * .05)))
    for q in range(7):
        yy = y - s + q * s / 7; ww = s * (.07 + .33 * q / 7)
        for g in (-1, 1): d.line([(x, yy), (x + g * ww, yy + s * .15)], fill=255, width=max(3, int(s * .055)))
T = []
for _ in range(9000):
    x, y = random.uniform(-10, W + 10), random.uniform(60, H + 60); s = 30 + 85 * (y - 60) / H
    if any(abs(x - p[0]) < p[2] + s * .42 for p in P if y - s * 1.1 < p[1] < y + 12): continue
    if any(abs(x - q[0]) < (s + q[2]) * .4 and abs(y - q[1]) < s * .55 for q in T): continue
    T.append((x, y, s))
for t in sorted(T, key=lambda q: q[1]): fir(*t)
a = m.resize((W, H), Image.LANCZOS)
f = Image.new('L', (W, H), 255); ImageDraw.Draw(f).rounded_rectangle((170, 500, W - 170, 760), 120, fill=40); ImageDraw.Draw(f).rounded_rectangle((210, 1150, W - 210, 1215), 40, fill=40)
f = f.filter(ImageFilter.GaussianBlur(45)); a = Image.composite(a, Image.new('L', (W, H), 0), f)
im = Image.new('RGBA', (W, H), (242, 234, 211, 255)); im.putalpha(a); im.save('/tmp/riv_dos.png')
HT = """<!doctype html><meta charset=utf-8><link rel=stylesheet href='file://%s/src/plateau_hd/fonts.css'><style>*{margin:0;box-sizing:border-box}body{width:500px;height:700px;background:#6B4A2A;position:relative;overflow:hidden}
.f{position:absolute;inset:34px;border:2px solid rgba(242,234,211,.6);border-radius:18px;overflow:hidden}.f img{position:absolute;inset:0;width:100%%;height:100%%;opacity:.3}
div.t{position:absolute;left:0;right:0;text-align:center;color:#F8EED6}</style><div class=f><img src='file:///tmp/riv_dos.png'></div>
<div class=t style="top:287px;font:400 68px/76px 'IM Fell English SC'">Rivière</div><div class=t style="top:378px;font:500 21px/26px 'Alegreya Sans';letter-spacing:3px;color:#E4D6B8">RECRUTEMENT</div>
<div class=t style="top:613px;font:italic 25px/32px 'IM Fell English';color:#E4D6B8">Castor et eau-de-vie</div>""" % os.getcwd()
open('/tmp/dos.html', 'w').write(HT)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--allow-file-access-from-files']); g = b.new_page(viewport={'width': 500, 'height': 700}, device_scale_factor=2)
    g.goto('file:///tmp/dos.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(400); g.screenshot(path='img/v18/deck_riv_v71_back.png'); b.close()
