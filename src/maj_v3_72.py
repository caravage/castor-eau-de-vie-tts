# v3.72 : aide des actions réagencée (première colonne sous le titre, navire en gravure), jetons voyageurs recadrés, Guide = carte et « +1 aux raccourcis, aux traversées et aux rapides ».
# Images : src/aide_actions/menu_actions_v72_rendu.html -> aide_a_v72.png ; src/voyageurs_v72.py -> voy72_*.png. Lancer depuis la racine du dépôt.
import json, re
from PIL import Image
F = 'Castor_et_eau-de-vie.json'
s = open(F, encoding='utf-8').read()
s = s.replace('aide_a_v70.png', 'aide_a_v72.png')
s = re.sub(r'voy67_(guide|milicien|interprete)', r'voy72_\1', s)
a = '+1 au jet de raccourci et aux traversées ; rapides sans jet.'
assert a in s
s = s.replace(a, '+1 aux raccourcis, aux traversées et aux rapides.')
s, n = re.subn(r'("SaveName": "Castor et eau-de-vie v)3\.71', r'\g<1>3.72', s); assert n == 1, n
d = json.loads(s)
w, h = Image.open('img/v18/aide_a_v72.png').size
o = next(o for o in d['ObjectStates'] if o['Nickname'] == 'Aide de jeu (recto)')
g = json.loads(o['GMNotes']); bas = g['z'] - g['d'] / 2                     # le bord du bas ne bouge pas
g['d'] = round(g['w'] * h / w, 4); g['z'] = round(bas + g['d'] / 2, 4)
s = s.replace(json.dumps(o['GMNotes'], ensure_ascii=False), json.dumps(json.dumps(g), ensure_ascii=False))
vieux_z = json.dumps(o['Transform']['posZ']); i = s.index('"Aide de jeu (recto)"')
k = max(s.rfind('"posZ": ' + vieux_z, 0, i), 0) or s.index('"posZ": ' + vieux_z, i)
s = s[:k] + '"posZ": ' + json.dumps(g['z']) + s[k + len('"posZ": ' + vieux_z):]
d = json.loads(s); o = next(o for o in d['ObjectStates'] if o['Nickname'] == 'Aide de jeu (recto)')
assert json.loads(o['GMNotes']) == g and o['Transform']['posZ'] == g['z']
assert 'voy67_' not in s and 'aide_a_v70' not in s
open(F, 'w', encoding='utf-8').write(s); print(g)
