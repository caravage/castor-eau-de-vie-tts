# v3.70 (22 déc. 2026) : « Albany » devient « Orange », le nom français d'époque, partout dans le module.
# Plateau table_v3_70_hd.jpg (src/plateau_orange_v70.py), paquets Rivière, Associés, Manigances, Prestige Intendant,
# Grands événements et aide recto *_v70 (src/orange_v70.py). Mêmes formats : aucune GMNotes à changer.
import json
F = 'Castor_et_eau-de-vie.json'
s = json.dumps(json.load(open(F, encoding='utf-8')), ensure_ascii=False, indent=2)
IMG = {'table_v3_64d_hd.jpg': 'table_v3_70_hd.jpg', 'deck_riv_v61.jpg': 'deck_riv_v70.jpg', 'deck_pers_v68.jpg': 'deck_pers_v70.jpg',
       'deck_man_v63.png': 'deck_man_v70.png', 'deck_prestige_int_v56.jpg': 'deck_prestige_int_v70.jpg',
       'deck_grand_v3.jpg': 'deck_grand_v70.jpg', 'aide_a_v66.png': 'aide_a_v70.png'}
for a, b in IMG.items():
    assert a in s, a; s = s.replace(a, b)
s = s.replace('Albany', 'Orange')
d = json.loads(s); d['SaveName'] = 'Castor et eau-de-vie v3.70'
s = json.dumps(d, ensure_ascii=False, indent=2)
assert 'Albany' not in s and not any(a in s for a in IMG)
open(F, 'w', encoding='utf-8').write(s); print('ok')
