# Aide de mise en place au format carte de jeu (500 × 700, style des cartes Rivière v57), rendu ×2.
import os, subprocess
exec(open('src/cartes_v57.py').read().split("def fleche")[0])
K = '#22332E'
STEPS = [('Associé', 'Piochez 3 cartes Associés de départ ; gardez-en 1, face visible.'),
         ('Matériel de départ', '9 petites cartes, 3 par joueur : donnez-en 1 à votre voisin de gauche, prenez ce que donnent vos 3 cartes, puis défaussez-les.'),
         ('Ordre du tour', 'Pions sur les ovales de Montréal, du plus fort capital circulant au plus faible. Égalité : le moins de&nbsp;₶ passe devant.'),
         ('Achat express', 'Chacun peut prendre du crédit pour acheter des charges (marchandise 1&nbsp;₶, baril 1&nbsp;₶), livrées aussitôt à Québec. Le reste est perdu.'),
         ('Raid iroquois', 'Piochez au hasard 1 tuile du sac Raids iroquois, sans la regarder, et mettez-la dans le sac Événements du mois.')]
CSS2 = CSS + """.st2{display:flex;gap:12px;padding:5px 22px 5px 20px}.st2 i{flex:none;width:30px;height:30px;border-radius:50%;background:#22332E;color:#F6EFDC;font-style:normal;font-weight:700;font-size:18px;line-height:30px;text-align:center;margin-top:3px}
.st2 b{display:block;font-family:SC;font-weight:400;font-size:27px;line-height:1.05}.st2 p{font-size:20.5px;line-height:1.2}"""
body = (f"<div class='c'><div class='in' style='--k:{K}'><div class='band'>Aide de jeu</div><div class='t'>Mise en place</div><div class='rule'></div>"
        + ''.join(f"<div class='st2'><i>{n}</i><div><b>{t}</b><p>{x}</p></div></div>" for n, (t, x) in enumerate(STEPS, 1)) + "</div></div>")
p = '/tmp/carte_mep.html'
open(p, 'w').write(f"<!doctype html><meta charset=utf-8><style>{CSS2}</style><body style='width:{CW}px;height:{CH}px'>{body}</body>")
out = os.path.abspath('img/v18/aide_mep_carte.png')
subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox', '--hide-scrollbars', '--allow-file-access-from-files', f'--window-size={CW},{CH}',
                '--force-device-scale-factor=2', '--virtual-time-budget=3000', f'--screenshot={out}', 'file://' + p], capture_output=True)
print(out)
