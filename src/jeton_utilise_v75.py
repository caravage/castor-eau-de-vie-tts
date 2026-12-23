"""Jeton rond « Utilisé » (à poser sur une carte dont l'effet a servi) et maillage de son sac (disque), même lettre que les tuiles Événements du mois.
Usage : python3 src/jeton_utilise_v75.py"""
import base64, math, os, subprocess, tempfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = R + '/img/v18/'
F = base64.b64encode(open(R + '/src/plateau_hd/node_modules/@fontsource/im-fell-english/files/im-fell-english-latin-400-italic.woff2', 'rb').read()).decode()
HTML = f"""<style>@font-face{{font-family:Fell;font-style:italic;src:url(data:font/woff2;base64,{F})}}
*{{margin:0;box-sizing:border-box}}body{{width:512px;height:512px;background:#2A2622;display:flex;align-items:center;justify-content:center}}
div{{width:476px;height:476px;border-radius:50%;background:#F2EAD3;color:#2A2622;font:italic 134px/1 Fell,serif;display:flex;align-items:center;justify-content:center;padding-bottom:8px}}</style><div>Utilisé</div>"""
def mesh(path, n=48, h=.10204):
    P = [(.5*math.sin(2*math.pi*i/n), .5*math.cos(2*math.pi*i/n)) for i in range(n)]
    o = [f'v {x:.5f} {h:.5f} {z:.5f}' for x, z in P] + [f'v {x:.5f} 0.00000 {z:.5f}' for x, z in P]
    o += [f'vt {.5+x*.99:.5f} {.5-z*.99:.5f}' for x, z in P] + ['vt 0.01000 0.01000', 'vn 0 1 0', 'vn 0 -1 0']   # tranche : fond sombre du coin
    o += [f'vn {2*x:.4f} 0 {2*z:.4f}' for x, z in P]
    for i in range(2, n):
        o += [f'f 1/1/1 {i}/{i}/1 {i+1}/{i+1}/1', f'f {n+1}/1/2 {n+i+1}/{i+1}/2 {n+i}/{i}/2']
    t = n + 1
    for i in range(n):
        a, b = i+1, (i+1) % n+1
        o += [f'f {a}/{t}/{a+2} {a+n}/{t}/{a+2} {b+n}/{t}/{b+2}', f'f {a}/{t}/{a+2} {b+n}/{t}/{b+2} {b}/{t}/{b+2}']
    open(path, 'w').write('\n'.join(o) + '\n')
if __name__ == '__main__':
    h = tempfile.mktemp('.html'); open(h, 'w', encoding='utf-8').write('<meta charset=utf-8>' + HTML)
    subprocess.check_call([os.environ.get('CHROME', '/opt/pw-browsers/chromium'), '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                           '--window-size=512,512', '--screenshot=' + V + 'utilise_v75.png', 'file://' + h], stderr=subprocess.DEVNULL)
    mesh(V + 'sac_rond_v75.obj')
