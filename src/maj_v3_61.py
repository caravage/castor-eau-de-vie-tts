# v3.61 (6 déc. 2026) : cartes Rivière et Associés illustrées (image d'époque sous le bandeau), src/cartes_v61.py.
# Faces deck_riv_v61.jpg / deck_pers_v61.jpg ; dos inchangés (deck_*_v57_back.png).
import json, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
s = json.dumps(d, ensure_ascii=False)
for a, b in (('img/v18/deck_riv_v57.png', 'img/v18/deck_riv_v61.jpg'), ('img/v18/deck_pers_v57.png', 'img/v18/deck_pers_v61.jpg')):
    assert a in s, a; s = s.replace(a, b)
d = json.loads(s)
d['SaveName'] = 'Castor et eau-de-vie v3.61'; d['Date'] = '12/6/2026 1:30:00 AM'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2); print('v3.61 ok')
