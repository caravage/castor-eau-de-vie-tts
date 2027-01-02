# v3.85 (1er janv. 2027) : effets revus avec les nouvelles règles (tuiles cachées, campements). Textes tranchés par T, repris de « Cartes et tuiles ».
# Les autres cartes sont recollées telles quelles depuis la v3.80. Lancer depuis la racine du dépôt -> deck_riv_v85.jpg, deck_pers_v85.jpg.
import json, os, sys
sys.path.insert(0, 'src')
from orange_v70 import genere, recolle, V
FX = {  # début du titre : nouvel effet
 'Tonty': 'Quand vous retournez une tuile cachée, piochez-en une 2e et gardez celle de votre choix.',
 'Pierre Le Sueur': 'Chaque printemps, placez un marqueur de votre couleur sur une tuile visible : elle vous est réservée.',
 'Charles Juchereau': 'Dans un Pays, chaque cargaison échangée vous donne 1 ₶.',
 'Martin de Lino': 'À Orange, vous pouvez relancer une fois tous vos dés. Sans effet pendant les guerres avec l\'Angleterre.',
 'Jacques de Noyon': 'Vos expéditions de coureur des bois peuvent partir en grand canot.',
 'Hivernants': 'Au printemps, chacun de vos canots qui a hiverné dans une zone de traite y prend 1 tuile contre 1 cargaison, avant tout le monde, ou retourne la tuile cachée.',
 'Kinongé': 'Aux Lacs d’en haut, la Tortue compte toujours comme alliée pour vous. Défaussez la carte si vous y subissez un Affront au troc.',
 'Les Anishinaabeg': 'Au Lac Supérieur, le Lynx compte toujours comme allié pour vous. Défaussez la carte si vous y subissez un Affront au troc.',
 'Actions de la Compagnie': 'Chaque hiver, recevez autant de ₶ que de lignes entamées à Paris. Si la Ferme fait faillite : endettez-vous de 2 cases de crédit.',
 'Pension du roi': 'Recevez 2 ₶ par enfant.',
}
D = json.load(open('src/cartes_v80.json')); ch = {'riv': [], 'pers': []}; vus = set()
for p in ch:
    for i, c in enumerate(D[p]):
        for t, fx in FX.items():
            if c['title'].startswith(t): assert c['fx'] != fx; c['fx'] = fx; ch[p].append(i); vus.add(t)
assert vus == set(FX), set(FX) - vus; print(ch)
json.dump(D, open('src/cartes_v85.json', 'w'), ensure_ascii=False, indent=1)
genere('cartes_v61.py', [('cartes_v56.json', 'cartes_v85.json'), ('cartes_img_v61.json', 'cartes_img_v80.json'), ("'deck_riv_v61'", "'tmp_riv'"), ("'deck_pers_v61'", "'tmp_pers'")])
for p in ch: recolle(f'deck_{p}_v80.jpg', f'{V}tmp_{p}.jpg', ch[p], 500, 700, f'deck_{p}_v85.jpg')
json.dump(ch, open('/tmp/ch85.json', 'w'))
for f in os.listdir(V):
    if f.startswith('tmp_'): os.remove(V + f)
