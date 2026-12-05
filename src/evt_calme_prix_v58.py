# Tuiles « Rivière calme » ①②③ avec indicateur de prix (5 déc. 2026) : on lit le triangle de la carte de la Rivière
# sur la case du même chiffre : ▲ Prix FR +1, ▼ Prix FR −1. Gabarit des Événements du mois (evenements_v2.py) → img/v18/evt58_calme_prix{1,2,3}.png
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
def rond(n):
    return (f"<svg width='54' height='54' viewBox='0 0 54 54'><circle cx='27' cy='27' r='24' fill='none' stroke='{K}' stroke-width='3.5'/>"
            f"<text x='27' y='37' text-anchor='middle' font-family='Fell' font-size='32' fill='{K}'>{n}</text></svg>")
TRI = ("<svg width='32' height='54' viewBox='0 0 30 50'><polygon points='15,2 28,22 2,22' fill='#000'/>"
       "<polygon points='2,28 28,28 15,48' fill='#000'/></svg>")
for n in (1, 2, 3):
    h = (f"<!doctype html><meta charset=utf-8><style>{CSS}</style><div class='e'><div class='h'>Événement du mois</div>"
         f"<div class='b'><div class='t'>Rivière<br>calme</div></div><div class='ic'>{rond(n)}{TRI}</div></div>")
    open(f'/tmp/calme{n}.html', 'w').write(h)
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=300,300',
                    '--default-background-color=00000000', '--virtual-time-budget=2000', f'--screenshot={R}img/v18/evt58_calme_prix{n}.png', f'file:///tmp/calme{n}.html'], capture_output=True)
print('ok')
