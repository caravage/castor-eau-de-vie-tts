# v3.68 (20 déc. 2026) : Associés modifiés (audit du 16 déc.) — Lestage : 2 marchandises gratuites par expédition ;
# Hazeur : image de personne (Jan Luyken, « De Brouwer », Het menselyk bedryf, 1694, archive.org hetmenselykbedry00luikuoft).
# Patron : congés à 2 ₶ de moins. Seul le paquet Associés est refait (deck_pers_v68.jpg), même ordre de cartes.
# Textes : src/cartes_v68.json (copie de cartes_v56.json). Lancer depuis la racine du dépôt.
import json
src = open('src/cartes_v57.py').read().split("D = json.load")[0]
exec(src)
CSS = CSS + """.img{height:var(--ih);background-size:var(--bs);background-position:var(--ix) var(--iy);border-bottom:3px solid var(--k);filter:sepia(.15)}
.t{padding-top:12px;font-size:38px}.st{font-size:24px;padding-top:2px}.rule{margin:8px 26px 2px}.fx{padding-top:6px}"""
I = R + 'src/assets/cartes_img/'
M = json.load(open(R + 'src/cartes_img_v68.json'))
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
D = json.load(open(R + 'src/cartes_v68.json'))
pc = [card_img('Associé', KCOL['Associé'], c, reglage('pers', c)) for c in D['pers']]
print('pers', faces('deck_pers_v68', pc))
from PIL import Image
for n in ('deck_pers_v68',):   # JPEG pour alléger (PNG ~7 Mo)
    Image.open(f'{R}img/v18/{n}.png').convert('RGB').save(f'{R}img/v18/{n}.jpg', quality=90); os.remove(f'{R}img/v18/{n}.png')
