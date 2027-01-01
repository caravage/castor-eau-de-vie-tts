# Aide de mise en place au format carte de jeu (500 × 700, style des cartes Rivière v57), rendu ×2.
import os, subprocess
exec(open('src/cartes_v57.py').read().split("def fleche")[0])
K = '#22332E'
STEPS = [('Associé', 'Piochez 3 Associés de départ ; gardez-en 1, face visible.'),
         ('Matériel de départ', '3 petites cartes chacun : donnez-en 1 à gauche, prenez ce que donnent vos 3 cartes, défaussez-les.'),
         ('Ordre du tour', 'Pions sur les ovales de Montréal, du plus fort capital circulant au plus faible (égalité : le moins de&nbsp;₶ devant).'),
         ('Achat express', 'Chacun peut prendre du crédit pour acheter des cargaisons (marchandise 1&nbsp;₶, baril 1&nbsp;₶), livrées à Québec. Le reste est perdu.'),
         ('Enfants', 'Mélangez les cartes Enfants ; 1 au hasard chacun, face visible.'),
         ('Raid iroquois', '1 tuile du sac Raids iroquois, au hasard et sans la regarder, dans le sac Événements du mois.'),
         ('Ravage', 'Mettez les tuiles Épidémie et Lac épuisé dans le petit sac, à droite de la piste Ravages.'),
         ('Rivière calme', 'Mélangez les 5 tuiles et posez-en 4 face cachée sur la piste ; la 5e reste au sac, sans la regarder.'),
         ('Enchère des partis', 'Misez des&nbsp;₶ en main fermée (caisse du parti) et annoncez votre parti. Pions par mise décroissante, case 1 en tête ; égalité : ordre du tour.')]
CSS2 = CSS + """.t{font-size:38px;padding-top:14px}.rule{margin:8px 26px 4px}.st2{display:flex;gap:12px;padding:2px 20px 2px 18px}.st2 i{flex:none;width:30px;height:30px;border-radius:50%;background:#22332E;color:#F6EFDC;font-style:normal;font-weight:700;font-size:18px;line-height:30px;text-align:center;margin-top:3px}
.st2 b{display:block;font-family:SC;font-weight:400;font-size:21px;line-height:1.02}.st2 p{font-size:16.4px;line-height:1.12}"""
body = (f"<div class='c'><div class='in' style='--k:{K}'><div class='band'>Aide de jeu</div><div class='t'>Mise en place</div><div class='rule'></div>"
        + ''.join(f"<div class='st2'><i>{n}</i><div><b>{t}</b><p>{x}</p></div></div>" for n, (t, x) in enumerate(STEPS, 1)) + "</div></div>")
p = '/tmp/carte_mep.html'
open(p, 'w').write(f"<!doctype html><meta charset=utf-8><style>{CSS2}</style><body style='width:{CW}px;height:{CH}px'>{body}</body>")
out = os.path.abspath('img/v18/aide_mep_carte_v80.png')
subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox', '--hide-scrollbars', '--allow-file-access-from-files', f'--window-size={CW},{CH}',
                '--force-device-scale-factor=2', '--virtual-time-budget=3000', f'--screenshot={out}', 'file://' + p], capture_output=True)
print(out)
