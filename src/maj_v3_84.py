# v3.84 (1er janv. 2027) : les 5 tuiles de la piste Rivière calme s'accrochent aux 4 cases (les points existaient, mais « Snap » était désactivé sur les tuiles).
# À lancer sur le JSON de v3.83.
import json
F = 'Castor_et_eau-de-vie.json'; d = json.load(open(F, encoding='utf-8'))
assert d['SaveName'].endswith('v3.83'); d['SaveName'] = d['SaveName'].replace('v3.83', 'v3.84')
sac = next(o for o in d['ObjectStates'] if o['GUID'] == 'c79a00'); assert len(sac['ContainedObjects']) == 5
for t in sac['ContainedObjects']: assert t['Snap'] is False; t['Snap'] = True
for x in ('{-23.571,20.263}', '{-21.144,20.263}', '{-18.717,20.263}', '{-16.29,20.263}'): assert x in d['LuaScript']
s = json.dumps(d, ensure_ascii=False, indent=2); json.loads(s); open(F, 'w', encoding='utf-8').write(s)
