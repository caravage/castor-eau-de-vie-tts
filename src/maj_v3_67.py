# v3.67 (12 déc. 2026) : voyageurs simplifiés (livret du 8 déc.) — 3 sortes, toutes à 2 ₶.
# Guide (+1 raccourci et traversées, rapides sans jet), Milicien (×2 au combat, répare 1 canot une fois),
# Interprète (+1 dé au troc). Jetons voy67_* (src/voyageurs_v67.py). Sacs Pilotes et Forgerons retirés ;
# les 3 sacs restants sont recalés à droite (x 20 / 21,5 / 23) contre Coureurs des bois.
import json
F = 'Castor_et_eau-de-vie.json'
d = json.load(open(F, encoding='utf-8'))
O = d['ObjectStates']
d['ObjectStates'] = O = [o for o in O if o.get('Nickname') not in ('Pilotes', 'Forgerons')]
POS = {'Guides': 20.0, 'Miliciens': 21.5, 'Interprètes': 23.0}
for o in O:
    n = o.get('Nickname')
    if n in POS:
        g = json.loads(o['GMNotes']); g['x'] = POS[n]
        o['GMNotes'] = json.dumps(g, ensure_ascii=False)
        o['Transform']['posX'] = POS[n]
s = json.dumps(d, ensure_ascii=False, indent=2)
for k in ('guide', 'milicien', 'interprete'):
    s = s.replace(f'voy53_{k}_used.png', f'voy67_{k}_used.png').replace(f'voy53_{k}.png', f'voy67_{k}.png')
d = json.loads(s)
d['SaveName'] = 'Castor et eau-de-vie v3.67'
s = json.dumps(d, ensure_ascii=False, indent=2)
assert 'voy53_' not in s, 'reste voy53'
assert '"Pilotes"' not in s and '"Forgerons"' not in s
open(F, 'w', encoding='utf-8').write(s)
print('ok')
# Infobulles des jetons et sacs mises à jour à la main ensuite (Guide 2 ₶ + rapides sans jet ; Milicien 2 ₶ + réparation).
