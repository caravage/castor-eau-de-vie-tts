# v3.56 : paquets Rivière (31) et Associés (19), textes du doc « Cartes et tuiles » (src/cartes_v56.json),
# avec symbole de raid (bas droite) et graphique du prix du castor (bas gauche) → img/v18/deck_riv_v56.png, deck_pers_v56.png (+ dos).
import json, os, html, math, subprocess
R = os.path.abspath('.') + '/'; A = R + 'src/assets/'
F = R + 'src/plateau_hd/node_modules/@fontsource/'
E = html.escape
INK = '#2A2418'; MUTED = '#6B5F45'; EDGE = '#B7A675'; PAPER = '#F6EFDC'
KCOL = {'Recrue': '#6B4A2A', 'Alliance': '#2F5E4A', 'Avantage': '#3E5A7A', 'Affaire': '#7A2E3A', 'Nouvelle': '#3F6D78', 'Associé': '#8A5A14'}
CW, CH = 500, 700
FONTS = ''.join(f"@font-face{{font-family:'{n}';{st}src:url(file://{F}{p})}}" for n, st, p in [
    ('SC', '', 'im-fell-english-sc/files/im-fell-english-sc-latin-400-normal.woff2'),
    ('EN', '', 'im-fell-english/files/im-fell-english-latin-400-normal.woff2'),
    ('EN', 'font-style:italic;', 'im-fell-english/files/im-fell-english-latin-400-italic.woff2'),
    ('AS', 'font-weight:400;', 'alegreya-sans/files/alegreya-sans-latin-400-normal.woff2'),
    ('AS', 'font-weight:700;', 'alegreya-sans/files/alegreya-sans-latin-700-normal.woff2')])
CSS = FONTS + f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{background:#000;font-family:AS;color:{INK}}}
.grid{{display:grid;grid-template-columns:repeat(var(--n),{CW}px);grid-auto-rows:{CH}px}}
.c{{width:{CW}px;height:{CH}px;padding:14px;background:#000}}
.in{{height:100%;border-radius:26px;background:{PAPER};border:3px solid {EDGE};overflow:hidden;display:flex;flex-direction:column;position:relative}}
.band{{background:var(--k);color:#F6EFDC;font-size:22px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;padding:16px 26px 14px}}
.t{{font-family:SC;font-size:42px;line-height:1.05;padding:22px 26px 0}}
.st{{font-family:EN;font-style:italic;font-size:26px;color:{MUTED};padding:6px 26px 0}}
.rule{{height:3px;margin:12px 26px 4px;background:linear-gradient(90deg,var(--k),transparent)}}
.fx{{font-size:var(--fs);line-height:1.3;padding:10px 26px}}
.sym{{position:absolute;left:0;right:0;bottom:24px;height:66px}}
.back .in{{background:var(--k);align-items:center;justify-content:center;text-align:center;color:#F6EFDC;border-color:var(--k)}}
.back .frame{{position:absolute;inset:18px;border:2px solid rgba(246,239,220,.55);border-radius:18px}}
.back .bt{{font-family:SC;font-size:60px;line-height:1.05;padding:0 40px}} .back .bs{{font-size:22px;letter-spacing:.14em;text-transform:uppercase;margin-top:18px;opacity:.85}}
.back .game{{position:absolute;bottom:46px;font-family:EN;font-style:italic;font-size:24px;opacity:.85;width:100%;text-align:center}}"""

def fleche(sens):
    pts, tip = (("10,50 22,40 32,44 46,24", "M40 20 L54 16 L49 30 Z") if sens == '▲' else ("10,18 22,30 32,26 46,44", "M38 48 L54 54 L48 39 Z"))
    return (f"<svg style='position:absolute;left:24px;top:0' width='66' height='66' viewBox='0 0 66 66'>"
            f"<path d='M5 4 V61 H62' fill='none' stroke='#000' stroke-width='3.5' stroke-linecap='square'/>"
            f"<polyline points='{pts}' fill='none' stroke='#000' stroke-width='4.5' stroke-linejoin='round' stroke-linecap='round'/>"
            f"<path d='{tip}' fill='#000'/></svg>")

def raid(s):
    if s in ('Tortue', 'Oniare'):
        return f"<img src='file://{A}region_{s.lower()}.png' style='position:absolute;right:26px;top:0;width:66px;height:66px'>"
    ini = {'Saint-Laurent': 'S-L', 'Outaouais': 'RdO'}[s]
    return (f"<img src='file://{A}rapide_portage.png' style='position:absolute;right:26px;top:0;width:66px;height:66px'>"
            f"<div style='position:absolute;right:104px;top:0;height:66px;display:flex;align-items:center;font:400 40px EN;color:{INK}'>{ini}</div>")

def card(band, kcol, title, fx, r, p):
    name, _, sub = title.rpartition(', ') if ', ' in title else (title, '', '')
    fs = 36 if len(fx) < 120 else 33
    sym = (fleche(p) if p in '▲▼' else '') + raid(r)
    return (f"<div class='c'><div class='in' style='--k:{kcol}'><div class='band'>{E(band)}</div><div class='t'>{E(name)}</div>"
            f"{f'<div class=st>{E(sub)}</div>' if sub else ''}<div class='rule'></div><div class='fx' style='--fs:{fs}px'>{E(fx)}</div>"
            f"<div class='sym'>{sym}</div></div></div>")

def shot(name, w, h, body):
    p = f'/tmp/{name}.html'
    open(p, 'w').write(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body style='width:{w}px;height:{h}px'>{body}</body>")
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--window-size={w},{h}',
                    '--virtual-time-budget=3000', f'--screenshot={R}img/v18/{name}.png', 'file://' + p], capture_output=True)

def sheet(name, cards, kcol, bt, bs):
    cols = 10; rows = math.ceil(len(cards) / cols)
    shot(name, cols * CW, rows * CH, f"<div class='grid' style='--n:{cols}'>{''.join(cards)}</div>")
    shot(name + '_back', CW, CH, f"<div class='c back'><div class='in' style='--k:{kcol}'><div class='frame'></div><div class='bt'>{E(bt)}</div><div class='bs'>{E(bs)}</div><div class='game'>Castor et eau-de-vie</div></div></div>")
    return cols, rows

D = json.load(open(R + 'src/cartes_v56.json'))
rc = []
for c in D['riv']:
    sub = c['cat'].split(' · ')[-1]
    band = c['cat'].replace(' · ', ' · ') if '·' in c['cat'] else c['cat']
    rc.append(card(band, KCOL[sub], c['title'], c['fx'], c['raid'], c['prix']))
print('riv', sheet('deck_riv_v56', rc, '#6B4A2A', 'Rivière', 'recrutement'))
pc = [card('Associé', KCOL['Associé'], c['title'], c['fx'], c['raid'], c['prix']) for c in D['pers']]
print('pers', sheet('deck_pers_v56', pc, KCOL['Associé'], 'Associés', 'piochez 3 · gardez-en 1'))
