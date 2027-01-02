# Jetons marchandise et eau-de-vie : images des états 2, 3 et 5 cargaisons, même silhouette que l'état 1, couleur du joueur dans l'image.
import os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); css = open(R + '/src/plateau_hd/fonts.css').read().replace('url(node_modules', 'url(file://' + R + '/src/plateau_hd/node_modules')
COUL = {'rouge': (168, 50, 42), 'bleu': (47, 94, 142), 'vert': (78, 122, 44)}
def svg(k, c, n):   # dessin de l'état 1 teinté, sans étiquette ni diagonale, et un chiffre blanc, écriture des titres du plateau (IM Fell English)
    m = lambda g: 'rgb(%d,%d,%d)' % tuple(round(v * g / 255) for v in c); f, t = m(0xF4), m(0x3A)
    a, x, y, h = (f"<rect x='18' y='26' width='164' height='148' rx='10' fill='{f}' stroke='{t}' stroke-width='8'/><path d='M18 76H182M18 126H182' stroke='{t}' stroke-width='6'/>", 100, 100, 112) if k == 'caisse' else (
        f"<path d='M84 14 L116 14 L116 56 Q150 74 150 112 L150 176 Q150 188 138 188 L62 188 Q50 188 50 176 L50 112 Q50 74 84 56 Z' fill='{f}' stroke='{t}' stroke-width='8'/><rect x='80' y='8' width='40' height='22' rx='4' fill='{m(0xBB)}' stroke='{t}' stroke-width='5'/>", 100, 126, 112)
    tx = lambda e: f"<text x='{x}' y='{y}' text-anchor='middle' font-family='IM Fell English' stroke-linejoin='round' font-size='{h}' {e}>{n}</text>"
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200' width='600' height='600'>{a}{tx(f"fill='{f}' stroke='{f}' stroke-width='18'") if k == 'caisse' else ''}{tx("fill='#fff' stroke='#fff' stroke-width='2'")}</svg>"
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g = b.new_page(viewport={'width': 600, 'height': 600})
    for k in ('caisse', 'bouteille'):
        for c, rgb in COUL.items():
            for n in (2, 3, 5):
                open('/tmp/jeton.html', 'w').write(f"<meta charset='utf-8'><style>{css} *{{margin:0}} svg{{display:block}}</style>" + svg(k, rgb, n)); g.goto('file:///tmp/jeton.html'); g.evaluate('document.fonts.ready'); assert g.evaluate("document.fonts.check('20px \"IM Fell English\"')")
                g.evaluate('''() => { const t = [...document.querySelectorAll('text')], c = document.createElement('canvas').getContext('2d'), z = t[0].getAttribute('font-size');   // centre le dessin du chiffre
                    c.font = z + 'px "IM Fell English"'; const m = c.measureText(t[0].textContent);
                    for (const e of t) { e.setAttribute('y', +e.getAttribute('y') + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2); e.setAttribute('x', 100 + (m.width - m.actualBoundingBoxRight + m.actualBoundingBoxLeft) / 2) } }''')
                g.screenshot(path=f'{R}/img/v18/tok_{k}_{c}_{n}_v85.png', omit_background=True)
    b.close()
