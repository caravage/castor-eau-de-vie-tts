# Prototype : carte de la Rivière avec image d'époque (zone d'image sous le bandeau)
import json, subprocess
src = open('src/cartes_v57.py').read().split("D = json.load")[0]
exec(src)
CSS2 = CSS + f""".img{{height:var(--ih);background-size:cover;background-position:center var(--iy);border-bottom:3px solid var(--k);filter:sepia(.15)}}
.t{{padding-top:12px;font-size:38px}}.st{{font-size:24px;padding-top:2px}}.rule{{margin:8px 26px 2px}}.fx{{padding-top:6px}}"""
def card_img(band, kcol, title, fx, r, p, img, iy='30%', ih=235):
    name, _, sub = title.rpartition(', ') if ', ' in title else (title, '', '')
    fs = 31 if len(fx) < 110 else 28
    sym = (fleche(p) if p in '▲▼' else '') + raid(r)
    return (f"<div class='c'><div class='in' style='--k:{kcol}'><div class='band'>{E(band)}</div>"
            f"<div class='img' style='--ih:{ih}px;--iy:{iy};background-image:url(file://{img})'></div><div class='t'>{E(name)}</div>"
            f"{f'<div class=st>{E(sub)}</div>' if sub else ''}<div class='rule'></div><div class='fx' style='--fs:{fs}px'>{E(fx)}</div>"
            f"<div class='sym'>{sym}</div></div></div>")
D = json.load(open(R + 'src/cartes_v56.json'))
c = [x for x in D['riv'] if x['title'].startswith('Pierre Bisaillon')][0]
new = card_img('Société de traite · Recrue', KCOL['Recrue'], c['title'], c['fx'], c['raid'], c['prix'], R + 'src/grands_evenements/sources/amnistie.jpg', '28%')
old = card('Société de traite · Recrue', KCOL['Recrue'], c['title'], c['fx'], c['raid'], c['prix'])
lg = max(D['riv'], key=lambda x: len(x['fx']))
chk = card_img(lg['cat'], KCOL[lg['cat'].split(' · ')[-1]], lg['title'], lg['fx'], lg['raid'], lg['prix'], R + 'src/grands_evenements/sources/amnistie.jpg', '28%')
open('/tmp/chk.html','w').write(f"<!doctype html><meta charset=utf-8><style>{CSS2}</style><body style='width:500px;height:700px'>{chk}</body>")
body = f"<div style='display:flex;gap:40px;padding:30px;background:#fff'>{old}{new}</div>"
p = '/tmp/proto.html'; W, H = 2*500+40+60, 700+60
open(p, 'w').write(f"<!doctype html><meta charset=utf-8><style>{CSS2}</style><body style='width:{W}px;height:{H}px;background:#fff'>{body}</body>")
subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--window-size={W},{H}',
    '--force-device-scale-factor=2', '--virtual-time-budget=3000', '--screenshot=/tmp/proto.png', 'file://' + p], capture_output=True)
