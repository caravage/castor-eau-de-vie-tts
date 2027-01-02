# v3.86 (2 janv. 2027) : cartes Rivière et Associés sans triangle de prix (T, question 91) ; le symbole de raid reste. Pilote du Saint-Laurent sans faux fret (question 80).
# Autres textes de la v3.85 inchangés ; seules ces cartes sont recollées. Lancer depuis la racine du dépôt -> deck_riv_v86.jpg, deck_pers_v86.jpg.
import json, os, sys
sys.path.insert(0, 'src')
from orange_v70 import genere, recolle, V
D = json.load(open('src/cartes_v85.json')); ch = {p: [i for i, c in enumerate(D[p]) if c['prix'] in '▲▼'] for p in ('riv', 'pers')}
for p in D:
    for i, c in enumerate(D[p]):
        c['prix'] = '—'
        if c['title'] == 'Pilote du Saint-Laurent':   # plus de faux fret (T, question 80)
            c['fx'] = 'Vos navires ignorent la tempête et ont +1 à leurs jets de dé.'; ch[p].append(i); vu = 1
assert vu
json.dump(D, open('src/cartes_v86.json', 'w'), ensure_ascii=False, indent=1)
genere('cartes_v61.py', [('cartes_v56.json', 'cartes_v86.json'), ('cartes_img_v61.json', 'cartes_img_v80.json'), ("'deck_riv_v61'", "'tmp_riv'"), ("'deck_pers_v61'", "'tmp_pers'")])
for p in ch: recolle(f'deck_{p}_v85.jpg', f'{V}tmp_{p}.jpg', ch[p], 500, 700, f'deck_{p}_v86.jpg'); print(p, len(ch[p]))
for f in os.listdir(V):
    if f.startswith('tmp_'): os.remove(V + f)
