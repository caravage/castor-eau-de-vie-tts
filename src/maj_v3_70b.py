# v3.70, suite (22 déc. 2026) : paquet « Nouvelles de Paris » (10 cartes de prix, à droite des lettres de change), Grands événements
# à jour et « Fondation du Détroit » (7 cartes), les 3 tuiles Rivière calme ①②③ font piocher une carte de prix (evt70_calme_prix.png),
# aides verso (aide_b_v70) et Événements du mois (aide_evt_v70). Images : src/cartes_v70.py, src/evt_calme_prix_v70.py, src/aide_actions/.
# À lancer après maj_v3_70.py.
import json, copy, re, html
F = 'Castor_et_eau-de-vie.json'; B = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
d = json.load(open(F, encoding='utf-8')); O = d['ObjectStates']
src = open('src/cartes_v70.py').read(); ns = {}
exec(src[src.index('nb=lambda'):src.index('# --- Nouvelles')], {'re': re, 'haut': 0, 'gauche': 0, 'REPO': ''}, ns)
TXT = {c['titre']: c['fx'] for c in ns['EV']}
def clair(t): return html.unescape(re.sub(r'<[^>]+>', '', re.sub(r"<img[^>]*tortue[^>]*>", 'de la région Tortue', t).replace('</b><br>', ' : ').replace('<br><br>', '\n').replace('<br>', ' ')))
obj = lambda n: next(o for o in O if o['Nickname'] == n)
# 1. Grands événements
g = obj('Grands événements')
if not any(c['Nickname'] == 'Fondation du Détroit' for c in g['ContainedObjects']):
    c = copy.deepcopy(next(c for c in g['ContainedObjects'] if c['CardID'] == 605)); c.update(GUID='ge7001', Nickname='Fondation du Détroit', CardID=606)
    g['ContainedObjects'].insert(3, c); g['DeckIDs'].insert(3, 606)
for o in [g] + g['ContainedObjects']: o['CustomDeck']['6'].update(FaceURL=B + 'deck_grand_v70.jpg', NumWidth=4, NumHeight=2)
for c in g['ContainedObjects']: c['Description'] = clair(TXT[c['Nickname']])
# 2. Nouvelles de Paris
TIT = ['Chapeaux mêlés de laine', 'Castor de contrebande', 'Chapeaux de pur castor', 'Les chapeliers fixent leurs besoins', 'Ventes en Russie',
       'Le prix du castor au Conseil du roi', 'Nouvelle technique de feutrage', 'Inspection des chapeliers', 'Les chapeliers réclament du castor', 'Mode des petits chapeaux']
if not any(o['Nickname'] == 'Nouvelles de Paris' for o in O):
    CD = {'80': {'FaceURL': B + 'deck_prix_v70.jpg', 'BackURL': B + 'deck_prix_v70_back.jpg', 'NumWidth': 5, 'NumHeight': 2, 'BackIsHidden': True, 'UniqueBack': False, 'Type': 0}}
    assert '"80"' not in json.dumps([o.get('CustomDeck') for o in O])
    p = copy.deepcopy(g); p.update(GUID='np7000', Nickname='Nouvelles de Paris', DeckIDs=[8000 + k for k in range(10)], CustomDeck=CD,
                                   GMNotes=json.dumps({'w': 3.5, 'x': 44.3, 'z': -12.4, 'h': 0.5, 'fz': 180, 'd': 4.9}))
    p['Transform'].update(posX=44.3, posZ=-12.4); m = g['ContainedObjects'][0]; p['ContainedObjects'] = []
    for k, t in enumerate(TIT):
        c = copy.deepcopy(m); c.update(GUID=f'np70{k + 10}', Nickname=t, Description='', CardID=8000 + k, CustomDeck=copy.deepcopy(CD), GMNotes=json.dumps({'w': 3.5, 'fz': 180, 'd': 4.9})); p['ContainedObjects'].append(c)
    O.insert(O.index(g) + 1, p)
if '"Grands événements", "Nouvelles de Paris"' not in d['LuaScript']:
    assert d['LuaScript'].count('"Grands événements", ') == 1
    d['LuaScript'] = d['LuaScript'].replace('"Grands événements", ', '"Grands événements", "Nouvelles de Paris", ')
# 3. Tuiles Rivière calme
for t in obj('Événements du mois')['ContainedObjects']:
    if re.match('Rivière calme [①②③]', t['Nickname']): t['Nickname'] = 'Rivière calme (carte de prix)'; t['CustomImage']['ImageURL'] = B + 'evt70_calme_prix.png'
# 4. Aides
for n, i in (('Aide de jeu (verso)', 'aide_b_v70.png'), ('Aide de jeu (Événements du mois)', 'aide_evt_v70.png')):
    o = obj(n); o['CustomImage']['ImageURL'] = o['CustomImage']['ImageSecondaryURL'] = B + i
s = json.dumps(d, ensure_ascii=False, indent=2)
assert not any(k in s for k in ('evt58_calme_prix', 'aide_b_v66', 'aide_evt_v58', 'Albany')) and s.count('evt70_calme_prix.png') == 3
G = re.findall(r'"GUID": "([^"]+)"', s); assert sum(x.startswith(('np70', 'ge7001')) for x in G) == 12
open(F, 'w', encoding='utf-8').write(s); print('ok')
