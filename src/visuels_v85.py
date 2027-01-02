# v3.85 : aides recto (Orange : 1 dé par autre membre, puis +1 soupçon) et verso (tuiles cachées au printemps, caisses vidées à l'hiver) ;
# images des tuiles cachées, de la légende des zones et de 4 congés copiées dans img/v18. Lancer depuis la racine : python3 src/visuels_v85.py
import shutil, sys
from PIL import Image
sys.path.insert(0, 'src')
from visuels_v80 import chrome, A, V
chrome(A + 'menu_actions_v85_rendu.html', V + 'aide_a_v85.png', 1500, 1471, 2); chrome(A + 'aide_verso.html', V + 'aide_b_v85.png', 1600, 1600, 2)
chrome(A + 'aide_evenements.html', V + 'aide_evt_v85.png', 1600, 1600, 2)   # Épidémie, Lac épuisé, Baie d'Hudson
for n in ('aide_a_v85', 'aide_b_v85', 'aide_evt_v85'): Image.open(f'{V}{n}.png').convert('RGB').save(f'{V}{n}.png')
P = '/mnt/project-files/'
for n in ('dos_calumet', 'tuile_cache1', 'tuile_cache2', 'tuile_cache3', 'tuile_festin', 'tuile_mariage', 'tuile_scorbut', 'tuile_affront'):
    shutil.copyfile(f'{P}tuiles_cachees/{n}_v2.png', f'{V}cach85_{n.split("_")[1]}.png')
shutil.copyfile(P + 'legende_zones/legende_zones_v4.png', V + 'legende_zones_v85.png')
for n in ('ord_m2', 'sup2', 'haut2', 'bas2'): shutil.copyfile(f'{P}conges_v2/cg85_{n}.png', f'{V}cg85_{n}.png')
# paquets Prestige (essai 2 : sans nom de parti, losange des VP or ou gris ; prix et VP des Possessions : src/cartes_prestige_v85.json), rendus par cartes_enfants/v15_paquet.py
for p, n in (('gouverneur', 'gouv'), ('intendant', 'int')):
    a = Image.open(f'{P}cartes_enfants/cartes/deck_prestige_{p}_v1.jpg').convert('RGB'); assert a.size == (4200, 5040), a.size
    a.save(f'{V}deck_prestige_{n}_v85.jpg', quality=90); a.crop((0, 4200, 600, 5040)).save(f'{V}deck_prestige_{n}_v85_back.jpg', quality=92)
