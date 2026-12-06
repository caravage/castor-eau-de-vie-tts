# v3.63 (6 déc. 2026) : aide verso aide_b_v63 (baril à 1 ₶) ; paquet Manigances, 6 textes mis à jour d'après le doc « Cartes et tuiles » (src/manigances_v63.py → img/v18/deck_man_v63.png ; dos inchangé).
import json, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
s = json.dumps(d, ensure_ascii=False)
assert 'deck_man_v59.png' in s; s = s.replace('deck_man_v59.png', 'deck_man_v63.png')
assert 'aide_b_v62.png' in s; s = s.replace('aide_b_v62.png', 'aide_b_v63.png')
d = json.loads(s)
deck = [o for o in d['ObjectStates'] if o.get('Name') == 'Deck' and o.get('Nickname') == 'Manigances']; assert len(deck) == 1
n = 0
for c in deck[0]['ContainedObjects']:
    if c.get('Nickname') == 'Fermier du quart': c['Nickname'] = 'Corruption d’un commis de la Ferme'; n += 1
assert n == 1
d['SaveName'] = 'Castor et eau-de-vie v3.63'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
print('ok')
