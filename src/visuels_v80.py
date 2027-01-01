# v3.80 (1er janv. 2027) : « charge » -> « cargaison » sur 2 tuiles secrètes, les plateaux de joueur et les aides ; naissances et entretien des Charges à l'hiver,
# carte Enfant à la mise en place ; planches Prestige (70), Enfants (24) et leurs dos copiées dans img/v18. Lancer depuis la racine : python3 src/visuels_v80.py [dossier cartes]
import os, re, subprocess, sys
from PIL import Image
V = 'img/v18/'; FD = 'src/plateau_hd/fonts.css'
def chrome(url, out, w, h, k):
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox', '--hide-scrollbars', '--allow-file-access-from-files', f'--window-size={w},{h}', f'--force-device-scale-factor={k}',
                    '--default-background-color=00000000', '--virtual-time-budget=4000', '--screenshot=' + os.path.abspath(out), 'file://' + os.path.abspath(url)], check=True, capture_output=True)
def remplace(s, paires):
    for a, b, n in paires: assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
    return s
def edite(f, paires, deja):
    s = open(f, encoding='utf-8').read()
    if deja not in s: open(f, 'w', encoding='utf-8').write(remplace(s, paires))

def tuiles():   # seule la ligne du bas est redessinée
    for n, t, fam, y in (('present', 'cargaison rendue', 'Alegreya Sans', 89), ('gatees', 'cargaison perdue', 'IM Fell English', 87)):
        open('/tmp/t80.html', 'w').write(f"<link rel=stylesheet href='file://{os.path.abspath(FD)}'><body style='margin:0'><svg width=400 height=400 style='display:block'><g transform='scale({400/96})'>"
            f"<rect x='15' y='{y-9}' width='66' height='{101.4-y}' fill='#F6EFDC'/><text x='48' y='{y}' font-family='{fam}' font-size='10' text-anchor='middle' fill='#2A2418'>{t}</text></g></svg>")
        chrome('/tmp/t80.html', '/tmp/t80.png', 400, 400, 1)
        a = Image.open(f'{V}hid_{n}.png').convert('RGBA'); a.alpha_composite(Image.open('/tmp/t80.png').convert('RGBA')); a.save(f'{V}hid80_{n}.png')

def plateaux():   # titre de la case et ligne du capital
    css = f"<link rel=stylesheet href='file://{os.path.abspath(FD)}'><body style='margin:0;background:#F6EFDC;color:#2A2418'>"
    open('/tmp/p1.html', 'w').write(css + "<div style=\"font:italic 30px 'IM Fell English';text-align:center;padding-top:8px;line-height:normal\">Cargaisons</div>")
    chrome('/tmp/p1.html', '/tmp/p1.png', 380, 50, 1)
    L = [('', 'livres', '(15 max)'), ('+', 'cargaisons', '(10 max)'), ('+', 'parts', ''), ('−', 'dette', '')]
    open('/tmp/p2.html', 'w').write(css + "<div style=\"font:italic 25px/32px 'IM Fell English';display:grid;grid-template-columns:24px 1fr;padding:0 6px\">"
        + ''.join(f"<span>{a}</span><span>{b} <span style='font-size:20px'>{c}</span></span>" for a, b, c in L) + '</div>')
    chrome('/tmp/p2.html', '/tmp/p2.png', 360, 128, 1)
    for k in range(3):
        a = Image.open(f'{V}pmat_v78_{k}.png').convert('RGBA')
        a.paste(Image.open('/tmp/p1.png').convert('RGBA'), (62, 808)); a.paste(Image.open('/tmp/p2.png').convert('RGBA'), (1432, 866)); a.save(f'{V}pmat_v80_{k}.png')

def etape(n, t, x): return (f'<div style="background: #FBF7EA; padding: 10px 14px 10px 56px; position: relative; flex: 1 1 auto"><i style="position: absolute; left: 13px; top: 13px; width: 32px; height: 32px; border-radius: 50%; background: #22332E; color: #F1E7C9; font-style: normal; font-weight: 700; font-size: 20px; line-height: 32px; text-align: center">{n}</i>'
    f'<b style="display: block; font-family: \'IM Fell English SC\',serif; font-weight: 400; font-size: 31px; line-height: 35px; color: #34302A; margin-bottom: 2px">{t}</b><p style="font-size: 26px; line-height: 30px">{x}</p></div>\n')
def verso(s):   # s'applique aussi au canevas modifiable de T
    s = remplace(s, [('Fort avec une charge : retirez la charge, il revient', 'Cartes Charge&nbsp;: payez l’entretien imprimé ou défaussez la carte (rien l’hiver de l’achat). Fort avec une cargaison&nbsp;: retirez-la, il revient', 1),
                     ('Fort sans charge :', 'Fort sans cargaison&nbsp;:', 1), ('+ charges à l’entrepôt', '+ cargaisons à l’entrepôt', 1)])
    tete, hiver = s.split('>Hiver</div>')
    for n in range(10, 3, -1):
        a = f'text-align: center">{n}</i>'; assert hiver.count(a) == 1, n; hiver = hiver.replace(a, f'text-align: center">{n + 1}</i>')
    i = lambda n: hiver.rindex('<div style="background', 0, hiver.index(f'text-align: center">{n}</i>'))
    rav = hiver[i(6):hiver.index('</div>', i(6)) + 6]; assert 'Ravage</b>' in rav
    hiver = hiver.replace(rav, '', 1); hiver = hiver[:i(7)] + rav + '\n' + hiver[i(7):]
    hiver = hiver[:i(5)] + etape(4, 'Naissances', 'Chaque joueur lance 1 dé&nbsp;: 1-2, rien&nbsp;; 3-6, piochez 1 carte Enfant.') + hiver[i(5):]
    return tete + '>Hiver</div>' + hiver
EVT = [('il perd ses charges et ses peaux', 'il perd ses cargaisons et ses peaux', 1)]
ACT = [('1 charge contre 1 tuile, au choix', '1 cargaison contre 1 tuile, au choix', 1), ('canot, charges et voyageurs', 'canot, cargaisons et voyageurs', 1), ('jusqu’à 5 charges ou peaux', 'jusqu’à 5 cargaisons ou peaux', 1)]
A = 'src/aide_actions/'
def aides():
    s = open(A + 'aide_verso.html', encoding='utf-8').read()
    if 'Naissances' not in s: open(A + 'aide_verso.html', 'w', encoding='utf-8').write(verso(s))
    edite(A + 'aide_evenements.html', EVT, 'ses cargaisons et ses peaux')
    if not os.path.exists(A + 'menu_actions_v80_rendu.html'):
        open(A + 'menu_actions_v80_rendu.html', 'w', encoding='utf-8').write(remplace(open(A + 'menu_actions_v74_rendu.html', encoding='utf-8').read(), ACT))
    edite(A + 'carte_mise_en_place.py', [('acheter des charges', 'acheter des cargaisons', 1), ("         ('Raid iroquois'", "         ('Enfants', 'Mélangez les cartes Enfants ; 1 au hasard chacun, face visible.'),\n         ('Raid iroquois'", 1), ('aide_mep_carte_v79', 'aide_mep_carte_v80', 1)], "('Enfants'")
    chrome(A + 'aide_verso.html', V + 'aide_b_v80.png', 1600, 1600, 2); chrome(A + 'aide_evenements.html', V + 'aide_evt_v80.png', 1600, 1600, 2)
    chrome(A + 'menu_actions_v80_rendu.html', V + 'aide_a_v80.png', 1500, 1471, 2)
    subprocess.run([sys.executable, A + 'carte_mise_en_place.py'], check=True)
    for n in ('aide_b_v80', 'aide_evt_v80', 'aide_a_v80'): Image.open(f'{V}{n}.png').convert('RGB').save(f'{V}{n}.png')

def paquets(C):
    for p, n in (('gouverneur', 'gouv'), ('intendant', 'int')):
        a = Image.open(f'{C}/deck_prestige_{p}_v1.jpg').convert('RGB'); assert a.size == (4200, 5040), a.size
        a.save(f'{V}deck_prestige_{n}_v80.jpg', quality=90); a.crop((0, 4200, 600, 5040)).save(f'{V}deck_prestige_{n}_v80_back.jpg', quality=92)
    a = Image.open(f'{C}/deck_enfants_v5.jpg').convert('RGB'); assert a.size == (3600, 3360), a.size
    a.save(f'{V}deck_enfants_v80.jpg', quality=90); Image.open(f'{C}/deck_enfants_dos_v1.jpg').convert('RGB').save(f'{V}deck_enfants_v80_back.jpg', quality=92)
if __name__ == '__main__':
    tuiles(); plateaux(); aides()
    if len(sys.argv) > 1: paquets(sys.argv[1])
