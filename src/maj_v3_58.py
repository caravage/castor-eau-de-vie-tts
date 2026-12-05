# v3.58 (5 déc. 2026) : 3 des 10 Rivière calme du sac Événements du mois remplacées par Rivière calme ①②③ (indicateur de prix,
# src/evt_calme_prix_v58.py) ; fiche d'aide « Événements du mois » (src/aide_actions/aide_evenements.html → aide_evt_v58.png) à gauche du plateau, près du sac.
import json, sys, copy, random
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P)); O = d['ObjectStates']
GH = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
random.seed(358)
get = lambda n: [o for o in O if o.get('Nickname') == n]
ev = get('Événements du mois')[0]
calmes = [c for c in ev['ContainedObjects'] if c.get('Nickname') == 'Rivière calme']; assert len(calmes) == 10
for n, c in zip((1, 2, 3), calmes[:3]):
    c['Nickname'] = f'Rivière calme {"①②③"[n - 1]}'; c['CustomImage']['ImageURL'] = GH + f'evt58_calme_prix{n}.png'
aide = copy.deepcopy(get('Aide de jeu (verso)')[0])
x, z, w = -41.4, 25.5, 15.05
aide.update(GUID='%06x' % random.randrange(16 ** 6), Nickname='Aide de jeu (Événements du mois)')
aide['Transform'].update(posX=x, posZ=z)
aide['CustomImage'].update(ImageURL=GH + 'aide_evt_v58.png', ImageSecondaryURL=GH + 'aide_evt_v58.png')
aide['GMNotes'] = json.dumps({'w': w, 'x': x, 'z': z, 'h': 0.5, 'd': round(w * 2102 / 3200, 4)})
O.append(aide)
d['SaveName'] = 'Castor et eau-de-vie v3.58'; d['Date'] = '12/5/2026 11:15:00 AM'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2); print('v3.58 ok')
