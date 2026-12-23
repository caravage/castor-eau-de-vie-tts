# v3.75 (suite, 23 déc. 2026) : tuiles Tempête (distilleries) et Occasion (dé des régions), dé des régions avec les rapides, plateau (partis : officier et
# missionnaire 2 ₶, une caisse par parti), aides verso / événements / mise en place ; sac « Milice » retiré (milices supprimées) ;
# cartes Banc à Notre-Dame, Pêche de Blanc-Sablon et Corruption d'un commis (plus de caisse de la colonie).
import json
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
def r(a, b, n):
    global s; assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
assert 'Castor et eau-de-vie v3.75' in s
r('cdice_zones.png?v61', 'cdice_regions_v75.png', 1); r('table_v3_73_hd.jpg', 'table_v3_75_hd.jpg', 2)
r('evt53_tempete.png', 'evt75_tempete.png', 1); r('evt53_occasion.png', 'evt75_occasion.png', 1)
r('aide_b_v74.png', 'aide_b_v75.png', 2); r('aide_evt_v74.png', 'aide_evt_v75.png', 2); r('aide_mep_carte_v73.png', 'aide_mep_carte_v75.png', 2)
r('deck_prestige_int_v70.jpg', 'deck_prestige_int_v75.jpg', 26); r('deck_man_v70.png', 'deck_man_v75.png', 16)
d = json.loads(s); O = d['ObjectStates']
sac = next(o for o in O if o['Nickname'] == 'Événements du mois' and 'ContainedObjects' in o); T = {o['GUID']: o for o in sac['ContainedObjects']}
T['0be9f3']['Description'] = ('Chaque navire ou bateau en traversée lance un dé : sur 1 ou 2, il coule. Chaque distillerie lance un dé : sur 1, elle est détruite. '
                              'Si une Rivière calme sort à la fin du mois suivant, la tempête continue. ↻ avec flocon : retour au sac à l’hiver.')
T['03f3cd']['Description'] = ('Lancez le dé des régions : chaque joueur défausse les cartes de sa Société de traite au symbole sorti (lac Supérieur : rapides). '
                              'Plus de cartes à la phase de prestige de l’hiver. À l’hiver, toute la défausse retourne dans le sac.')
m = next(o for o in O if o['GUID'] == '9c5cfd'); assert m['Nickname'] == 'Milice'; O.remove(m)
t = json.dumps(d, ensure_ascii=False, indent=2)
assert '9c5cfd' not in t and '"Milice"' not in t
import os, re
for u in set(re.findall(r'caravage/castor-eau-de-vie-tts/main/([^"?\\]+)', t)): assert os.path.exists(u), u
open(F, 'w', encoding='utf-8').write(t)
