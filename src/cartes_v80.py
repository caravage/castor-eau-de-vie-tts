# v3.80 (1er janv. 2027) : 3 cartes Rivière remplacées (Tutelle d'un orphelin, Pension du roi, Jumeaux), « charge » -> « cargaison » sur les cartes
# Rivière, Associés, Manigances et 2 tuiles secrètes. Textes : TEXTES et CARGO ci-dessous. Les autres cartes sont recollées telles quelles.
# Images : Jan de Bray, orphelinat de Haarlem, 1663 ; Abraham Bosse, La Bénédiction de la table, v. 1635 (Met 390180) ; The Cholmondeley Ladies, v. 1600-1610 (Tate).
# Lancer depuis la racine du dépôt -> deck_riv_v80.jpg, deck_pers_v80.jpg, deck_man_v80.png.
import json, os, sys
sys.path.insert(0, 'src')
from orange_v70 import genere, recolle, V
TEXTES = {  # ancienne carte : (catégorie, titre, effet, début du titre, image) ; symboles de raid et de prix inchangés
 'Vente après décès': ('Affaire', 'Tutelle d’un orphelin', 'Piochez un enfant.', 'Tutelle', 'riv_orphelin.jpg'),
 'Atermoiement': ('Affaire', 'Pension du roi', 'Recevez 3 ₶ par enfant.', 'Pension', 'riv_pension.jpg'),
 'Prêt à la grosse aventure': ('Société de traite · Avantage', 'Jumeaux', 'À votre prochaine naissance, piochez 2 enfants au lieu d’un, puis défaussez cette carte.', 'Jumeaux', 'riv_jumeaux.jpg'),
}
def cargo(t): return t.replace('chaque charge ', 'chaque cargaison ').replace('1 charge', '1 cargaison').replace('2 charges', '2 cargaisons').replace('3 charges', '3 cargaisons').replace('une charge', 'une cargaison')
if __name__ == '__main__':
    D = json.load(open('src/cartes_v68.json')); M = json.load(open('src/cartes_img_v68.json')); ch = {'riv': [], 'pers': []}
    for p in ('riv', 'pers'):
        for i, c in enumerate(D[p]):
            if c['title'] in TEXTES:
                c['cat'], c['title'], c['fx'], deb, img = TEXTES[c['title']]; M.append({'deck': 'riv', 'card': deb, 'img': img, 'iy': '50%'}); ch[p].append(i)
            elif cargo(c['fx']) != c['fx']: c['fx'] = cargo(c['fx']); ch[p].append(i)
            assert 'charge' not in c['fx'], c
    print(ch); assert ch == {'riv': [1, 10, 13, 21, 25, 27], 'pers': [12, 16]}
    json.dump(D, open('src/cartes_v80.json', 'w'), ensure_ascii=False, indent=1); json.dump(M, open('src/cartes_img_v80.json', 'w'), ensure_ascii=False, indent=1)
    genere('cartes_v61.py', [('cartes_v56.json', 'cartes_v80.json'), ('cartes_img_v61.json', 'cartes_img_v80.json'), ("'deck_riv_v61'", "'tmp_riv'"), ("'deck_pers_v61'", "'tmp_pers'")])
    recolle('deck_riv_v70.jpg', V + 'tmp_riv.jpg', ch['riv'], 500, 700, 'deck_riv_v80.jpg'); recolle('deck_pers_v70.jpg', V + 'tmp_pers.jpg', ch['pers'], 500, 700, 'deck_pers_v80.jpg')
    s = open('src/manigances_v77.py').read().replace('S’il porte une charge', 'S’il porte une cargaison').replace("'deck_man_v78'", "'tmp_man'").replace('deck_man_v78_back', 'tmp_man_back')
    exec(compile(s, 'manigances', 'exec'), {'__name__': '__main__'})
    recolle('deck_man_v78.png', V + 'tmp_man.png', [12], 500, 700, 'deck_man_v80.png')
    for f in os.listdir(V):
        if f.startswith('tmp_'): os.remove(V + f)
