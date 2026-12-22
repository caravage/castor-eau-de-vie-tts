# v3.70 (22 déc. 2026) : la Rivière calme qui changeait le prix fait maintenant piocher une carte Nouvelles de Paris
# (icône : petite carte de prix et triangles). Gabarit de evt_calme_prix_v58.py → img/v18/evt70_calme_prix.png
import os, subprocess
R = os.path.abspath('.') + '/'; F = R + 'src/plateau_hd/node_modules/@fontsource/'
FONTS = ''.join(f"@font-face{{font-family:'{n}';{st}src:url(file://{F}{p})}}" for n, st, p in [
    ('IM Fell English SC', '', 'im-fell-english-sc/files/im-fell-english-sc-latin-400-normal.woff2'),
    ('IM Fell English', 'font-style:italic;', 'im-fell-english/files/im-fell-english-latin-400-italic.woff2'),
    ('Fell', '', 'im-fell-english/files/im-fell-english-latin-400-normal.woff2')])
K = '#6F8C99'
CSS = (FONTS + "*{box-sizing:border-box;margin:0}html,body{background:transparent;width:300px;height:300px;overflow:hidden}"
       f".e{{width:300px;height:300px;border-radius:22px;background:#F2EAD3;border:4px solid {K};display:flex;flex-direction:column;overflow:hidden;position:relative}}"
       f".h{{background:{K};color:#F6EFDC;font:400 20px 'IM Fell English SC',serif;letter-spacing:2px;text-align:center;padding:8px 0 6px}}"
       ".b{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 12px 52px}"
       f".t{{font:italic 62px/1.0 'IM Fell English',serif;color:{K}}}"
       ".ic{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);display:flex;gap:10px;align-items:center}")
TRI = ("<svg width='32' height='54' viewBox='0 0 30 50'><polygon points='15,2 28,22 2,22' fill='#000'/>"
       "<polygon points='2,28 28,28 15,48' fill='#000'/></svg>")
CARTE = ("<svg width='50' height='62' viewBox='0 0 50 62'><g fill='#F8F4E8' stroke='#1E1814' stroke-width='2.2'><rect x='9' y='2' width='38' height='53' rx='2'/>"
         "<rect x='3' y='7' width='38' height='53' rx='2'/></g><path d='M10 14H34' stroke='#1E1814' stroke-width='2.2'/><rect x='6.5' y='19' width='31' height='16' fill='#8b857a'/>"
         "<rect x='15' y='28' width='14' height='13' fill='#EFE2C3' stroke='#1E1814' stroke-width='1.8'/><path d='M8 47H36M8 53H36' stroke='#1E1814' stroke-width='1.6'/></svg>")
h = (f"<!doctype html><meta charset=utf-8><style>{CSS}</style><div class='e'><div class='h'>Événement du mois</div>"
     f"<div class='b'><div class='t'>Rivière<br>calme</div></div><div class='ic' style='bottom:12px'>{CARTE}{TRI}</div></div>")
open('/tmp/calme70.html', 'w').write(h)
subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=300,300',
                '--default-background-color=00000000', '--virtual-time-budget=2000', f'--screenshot={R}img/v18/evt70_calme_prix.png', 'file:///tmp/calme70.html'], capture_output=True)
