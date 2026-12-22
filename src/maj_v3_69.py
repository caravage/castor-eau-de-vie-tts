# v3.69 (21 déc. 2026, préparée) : tapis de jeu élargi d'environ une plaquette Ferme (10 unités) de chaque côté
# (w 74,685 -> 94,685, centre inchangé) pour laisser de la place à droite de la Ferme et à gauche des sacs.
import json
F = 'Castor_et_eau-de-vie.json'
d = json.load(open(F, encoding='utf-8'))
t = next(o for o in d['ObjectStates'] if o.get('Nickname') == 'Tapis de jeu')
g = json.loads(t['GMNotes']); assert abs(g['w'] - 74.685) < 1e-6
W = 94.685; t['Transform']['scaleX'] *= W / g['w']; g['w'] = W
t['GMNotes'] = json.dumps(g, ensure_ascii=False)
d['SaveName'] = 'Castor et eau-de-vie v3.69'
open(F, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2))
print('ok', t['Transform']['scaleX'])
