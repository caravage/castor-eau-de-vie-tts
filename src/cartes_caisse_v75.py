# v3.75 : la caisse de la colonie n'existe plus : Banc à Notre-Dame et Pêche de Blanc-Sablon (caisse du Parti de l'Intendant), Corruption d'un commis (banque).
# Même méthode que src/orange_v70.py : générateurs relancés, seules les cartes concernées recollées. Lancer depuis la racine du dépôt.
import json, os, sys
sys.path.insert(0, 'src')
from orange_v70 import genere, recolle, V
s = open('src/prestige_v56.json', encoding='utf-8').read(); a = 'payé à la caisse de la colonie.'
if a in s: open('src/prestige_v56.json', 'w', encoding='utf-8').write(s.replace(a, 'payé à la caisse du Parti de l’Intendant.'))
I = [c['title'] for c in json.load(open('src/prestige_v56.json'))['intendant']]
genere('prestige_v56.py', [("'deck_prestige_gouv_v56'", "'tmp_gouv'"), ("'deck_prestige_int_v56'", "'tmp_int'")])
recolle('deck_prestige_int_v70.jpg', V + 'tmp_int.jpg', [I.index('Banc à Notre-Dame'), I.index('Pêche de Blanc-Sablon')], 600, 840, 'deck_prestige_int_v75.jpg')
m = open('src/manigances_v63.py', encoding='utf-8').read(); m2 = m.replace('au lieu de la colonie.', 'au lieu de la banque.')
if m2 != m: open('src/manigances_v63.py', 'w', encoding='utf-8').write(m2)
N = [l.split("'")[1] for l in m2.split('MAN = [')[1].split('\n]')[0].splitlines() if l.strip().startswith('(')]
i = next(k for k, t in enumerate(N) if t.startswith('Corruption')); print(i, N)
genere('manigances_v63.py', [("'deck_man_v63'", "'tmp_man'")])
recolle('deck_man_v70.png', V + 'tmp_man.png', [i], 500, 700, 'deck_man_v75.png')
for f in os.listdir(V):
    if f.startswith('tmp_'): os.remove(V + f)
