# v3.78 : case Capital des plateaux de joueur, formule du livret (livres + charges + parts − dette, sans les fourrures). Recollée sur pmat_v59.
import os, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = R + '/img/v18/'
FELL = R + '/src/plateau_hd/node_modules/@fontsource/im-fell-english/files/im-fell-english-latin-400-italic.woff2'
Z = (1432, 866, 1792, 994)
L = [('', 'livres', '(15 max)'), ('+', 'charges', '(10 max)'), ('+', 'parts', ''), ('−', 'dette', '')]
h = '/tmp/cap78.html'; o = '/tmp/cap78.png'
open(h, 'w').write(f"<meta charset='utf-8'><style>@font-face{{font-family:F;font-style:italic;src:url(file://{FELL})}}</style><body style='margin:0;background:#F6EFDC;color:#2A2418'>"
    "<div style='font:italic 25px/32px F;display:grid;grid-template-columns:24px 1fr;padding:0 6px'>" + ''.join(f"<span>{a}</span><span>{b} <span style='font-size:20px'>{c}</span></span>" for a, b, c in L) + '</div>')
subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--window-size={Z[2]-Z[0]},{Z[3]-Z[1]}', f'--screenshot={o}', 'file://' + h], check=True, capture_output=True)
n = Image.open(o).convert('RGBA'); assert n.size == (Z[2]-Z[0], Z[3]-Z[1]), n.size
for k in range(3):
    a = Image.open(f'{V}pmat_v59_{k}.png').convert('RGBA'); a.paste(n, Z[:2]); a.save(f'{V}pmat_v78_{k}.png')
