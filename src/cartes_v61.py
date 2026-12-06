# v3.61 (6 déc. 2026) : cartes Rivière (31) et Associés (19) avec une bande d'image d'époque sous le bandeau
# (design validé par T, prototype src/cartes_img_proto.py). Images : src/assets/cartes_img/ ; cadrage par carte :
# src/cartes_img_v61.json (ix, iy = background-position ; bs = background-size). Sources : src/assets/cartes_img/sources.csv.
# → img/v18/deck_riv_v61.png, deck_pers_v61.png (dos inchangés : *_v57_back.png). Lancer depuis la racine du dépôt.
import json
src = open('src/cartes_v57.py').read().split("D = json.load")[0]
exec(src)
CSS = CSS + """.img{height:var(--ih);background-size:var(--bs);background-position:var(--ix) var(--iy);border-bottom:3px solid var(--k);filter:sepia(.15)}
.t{padding-top:12px;font-size:38px}.st{font-size:24px;padding-top:2px}.rule{margin:8px 26px 2px}.fx{padding-top:6px}"""
I = R + 'src/assets/cartes_img/'
M = json.load(open(R + 'src/cartes_img_v61.json'))
def card_img(band, kcol, c, m, ih=235):
    title, fx = c['title'], c['fx']
    name, _, sub = title.rpartition(', ') if ', ' in title else (title, '', '')
    fs = 31 if len(fx) < 110 else 28
    sym = (fleche(c['prix']) if c['prix'] in '▲▼' else '') + raid(c['raid'])
    st = f"--ih:{ih}px;--ix:{m.get('ix','50%')};--iy:{m.get('iy','30%')};--bs:{m.get('bs','cover')};background-image:url(file://{I}{m['img']})"
    return (f"<div class='c'><div class='in' style='--k:{kcol}'><div class='band'>{E(band)}</div>"
            f"<div class='img' style='{st}'></div><div class='t'>{E(name)}</div>"
            f"{f'<div class=st>{E(sub)}</div>' if sub else ''}<div class='rule'></div><div class='fx' style='--fs:{fs}px'>{E(fx)}</div>"
            f"<div class='sym'>{sym}</div></div></div>")
def reglage(deck, c):
    h = [x for x in M if x['deck'] == deck and c['title'].startswith(x['card'])]
    assert len(h) == 1, (deck, c['title'], len(h)); return h[0]
def faces(name, cards):
    cols = 10; rows = math.ceil(len(cards) / cols)
    shot(name, cols * CW, rows * CH, f"<div class='grid' style='--n:{cols}'>{''.join(cards)}</div>"); return cols, rows
D = json.load(open(R + 'src/cartes_v56.json'))
rc = [card_img(c['cat'], KCOL[c['cat'].split(' · ')[-1]], c, reglage('riv', c)) for c in D['riv']]
print('riv', faces('deck_riv_v61', rc))
pc = [card_img('Associé', KCOL['Associé'], c, reglage('pers', c)) for c in D['pers']]
print('pers', faces('deck_pers_v61', pc))
from PIL import Image
for n in ('deck_riv_v61', 'deck_pers_v61'):   # JPEG pour alléger (PNG ~7 Mo)
    Image.open(f'{R}img/v18/{n}.png').convert('RGB').save(f'{R}img/v18/{n}.jpg', quality=90); os.remove(f'{R}img/v18/{n}.png')
