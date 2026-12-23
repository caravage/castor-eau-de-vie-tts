# v3.76 (23 déc. 2026) : aides Printemps/Hiver et Événements du mois (retouches de T : Soupçon en étape 1 du printemps, « Ordre du tour » et « Lacs » retirés,
# formule du capital, Occasion dans le bon ordre, Raid sur un lieu non ravagé) ; description de la tuile Occasion.
import json, os, re
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
def r(a, b, n):
    global s; assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
r('Castor et eau-de-vie v3.75', 'Castor et eau-de-vie v3.76', 1)
r('aide_b_v75.png', 'aide_b_v76.png', 2); r('aide_evt_v75.png', 'aide_evt_v76.png', 2)
d = json.loads(s)
sac = next(o for o in d['ObjectStates'] if o['Nickname'] == 'Événements du mois' and 'ContainedObjects' in o)
t = next(o for o in sac['ContainedObjects'] if o['GUID'] == '03f3cd'); assert t['Nickname'] == 'Occasion'
t['Description'] = ('À l’hiver, chaque parti piochera autant de cartes Prestige que de forts + missions. Lancez le dé des régions : chaque joueur défausse les cartes '
                    'de sa Société de traite au symbole sorti (lac Supérieur : rapides). À l’hiver, remélangez tous les événements du mois.')
t = json.dumps(d, ensure_ascii=False, indent=2)
assert 'aide_b_v75' not in t and 'aide_evt_v75' not in t
for u in set(re.findall(r'caravage/castor-eau-de-vie-tts/main/([^"?\\]+)', t)): assert os.path.exists(u), u
open(F, 'w', encoding='utf-8').write(t)
