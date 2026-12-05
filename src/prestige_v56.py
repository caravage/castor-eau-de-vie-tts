# v3.56 : paquets Prestige (Gouverneur 22, Intendant 25) au design validé le 19 nov.
# Image + losange VP + prix/entretien : repris des planches du 19 nov. (src/assets/prestige/, cartes dans l'ordre du doc, 5 colonnes, pas de 300×420, image y0+36..y0+258).
# Textes : src/prestige_v56.json (tableau du doc « Cartes et tuiles »). Sortie 600×840 par carte → img/v18/deck_prestige_{gouv,int}_v56.jpg (+ dos).
import json, os, re, html, math, subprocess
from PIL import Image
R = os.path.abspath('.') + '/'; F = R + 'src/plateau_hd/node_modules/@fontsource/'; E = html.escape
P = {'gouverneur': ('Parti du Gouverneur', '#B8923A', '#8A6A1E', 'planche_prestige_gouverneur_2026-11-19.jpg', 'deck_prestige_gouv_v56'),
     'intendant': ('Parti de l’Intendant', '#8E959D', '#5E6670', 'planche_prestige_intendant_2026-11-19.jpg', 'deck_prestige_int_v56')}
CW, CH = 600, 840
FONTS = ''.join(f"@font-face{{font-family:'{n}';{st}src:url(file://{F}{p})}}" for n, st, p in [
    ('SC', '', 'im-fell-english-sc/files/im-fell-english-sc-latin-400-normal.woff2'),
    ('EN', '', 'im-fell-english/files/im-fell-english-latin-400-normal.woff2')])
CSS = FONTS + f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{background:#fff;color:#2A2418;font-family:EN}}
.grid{{display:grid;grid-template-columns:repeat(10,{CW}px);grid-auto-rows:{CH}px}}
.c{{width:{CW}px;height:{CH}px;background:#fff;position:relative;overflow:hidden}}
.band{{height:72px;background:var(--k);color:#F8F3E6;font-family:SC;font-size:24px;letter-spacing:.12em;display:flex;align-items:center;justify-content:center}}
.img{{display:block;width:600px;height:444px;border-bottom:4px solid var(--k)}}
.t{{font-family:SC;font-size:34px;line-height:1.05;padding:20px 30px 0}}
.cat{{font-family:SC;font-size:20px;letter-spacing:.1em;color:var(--d);text-align:center;margin:8px 30px 0;display:flex;align-items:center;gap:14px}}
.cat:before,.cat:after{{content:'';flex:1;height:2px;background:var(--k)}}
.rule{{height:3px;width:110px;margin:10px 30px 0;background:var(--k)}}
.fx{{font-size:24px;line-height:1.28;padding:12px 30px 0}} .fx p{{margin-bottom:8px}} .fx b{{font-family:SC;font-weight:400;color:var(--d)}}
.back{{background:var(--k);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#F8F3E6;text-align:center}}
.back .fr{{position:absolute;inset:26px;border:3px solid rgba(248,243,230,.6)}} .back .bt{{font-family:SC;font-size:72px;line-height:1.05}} .back .bs{{font-family:SC;font-size:30px;letter-spacing:.14em;margin-top:24px}}"""

def texte(t):
    if t in ('—', ''): return ''
    parts = re.split(r'(?:^|(?<=\. ))([A-ZÉ][a-zéèêûô]+) : ', t)
    out = ''
    if parts[0].strip(): out += f'<p>{E(parts[0].strip())}</p>'
    for i in range(1, len(parts), 2):
        out += f'<p><b>{E(parts[i])}</b> · {E(parts[i + 1].strip())}</p>'
    return out

def shot(name, w, h, body):
    p = f'/tmp/{name}.html'
    open(p, 'w').write(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body style='width:{w}px;height:{h}px'>{body}</body>")
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--window-size={w},{h}',
                    '--virtual-time-budget=3000', f'--screenshot=/tmp/{name}.png', 'file://' + p], capture_output=True)
    Image.open(f'/tmp/{name}.png').convert('RGB').save(f'{R}img/v18/{name}.jpg', quality=90)

D = json.load(open(R + 'src/prestige_v56.json'))
os.makedirs('/tmp/prest', exist_ok=True)
for k, cards in D.items():
    parti, col, dark, planche, out = P[k]
    pl = Image.open(R + 'src/assets/prestige/' + planche)
    body = ''
    for i, c in enumerate(cards):
        x, y0 = (i % 5) * 300, (i // 5) * 420 - 24
        f = f'/tmp/prest/{k}_{i}.png'
        pl.crop((x, y0 + 36, x + 300, y0 + 258)).resize((600, 444), Image.LANCZOS).save(f)
        cat = f"<div class='cat'>{E(c['cat'])}</div>" if c['cat'] else "<div class='rule'></div>"
        body += (f"<div class='c' style='--k:{col};--d:{dark}'><div class='band'>{E(parti)}</div><img class='img' src='file://{f}'>"
                 f"<div class='t'>{E(c['title'])}</div>{cat}<div class='fx'>{texte(c['texte'])}</div></div>")
    rows = math.ceil(len(cards) / 10)
    shot(out, 10 * CW, rows * CH, f"<div class='grid'>{body}</div>")
    shot(out + '_back', CW, CH, f"<div class='c back' style='--k:{col}'><div class='fr'></div><div class='bt'>Prestige</div><div class='bs'>{E(parti)}</div></div>")
    print(out, len(cards), rows)
