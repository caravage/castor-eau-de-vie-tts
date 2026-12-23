# v3.73 (22 déc. 2026) : les tuiles rouges Épidémie et Lac épuisé vont dans un petit sac rouge à droite de la piste Ravages (tirage au hasard, la tuile sort face
# cachée) ; plus de « ? » au dos (HideWhenFaceDown retiré) ; cases pointillées, points d'accroche et échange au hasard de la v3.71 supprimés.
import json
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
def r(a, b):
    global s; assert a in s, a; s = s.replace(a, b)
r('Castor et eau-de-vie v3.72', 'Castor et eau-de-vie v3.73')
r('table_v3_71_hd.jpg', 'table_v3_73_hd.jpg'); r('aide_mep_carte_v71.png', 'aide_mep_carte_v73.png')
d = json.loads(s); O = d['ObjectStates']
def lua(a, b):
    assert d['LuaScript'].count(a) == 1, a; d['LuaScript'] = d['LuaScript'].replace(a, b)
lua('{-3.258,20.585},{-0.854,20.585},', '')
lua('''  local e1, e2 = getObjectFromGUID("bcafb8"), getObjectFromGUID("a83d86")   -- tuiles rouges du ravage : place tirée au hasard
  if e1 and e2 and math.random(2) == 1 then local a, b = e1.getPosition(), e2.getPosition(); e1.setPosition(b); e2.setPosition(a) end
''', '')
lua('"Événements du mois", "Associés de départ"', '"Événements du mois", "Tuiles rouges du ravage", "Associés de départ"')
T = [next(o for o in O if o['GUID'] == g) for g in ('bcafb8', 'a83d86')]
for t in T:
    O.remove(t); t['HideWhenFaceDown'] = False; t['Tooltip'] = False
    t['GMNotes'] = json.dumps({'w': 2.0, 'd': 2.0, 'face': 'down'}); t['Transform'].update(posX=0, posY=0, posZ=0, rotX=0, rotY=180, rotZ=180)
E_ = next(i for i, o in enumerate(O) if o['Nickname'] == 'Événements du mois')
b = {k: json.loads(json.dumps(v)) for k, v in O[E_].items() if k != 'ContainedObjects'}
b.update(GUID='7e4d02', Nickname='Tuiles rouges du ravage', ContainedObjects=T, Bag={'Order': 2}, ColorDiffuse={'r': 0.557, 'g': 0.184, 'b': 0.145},
         Description='Épidémie et Lac épuisé. Piochez une tuile sans la regarder et mettez-la dans le sac Événements du mois : une la première fois que le ravage atteint 2, l’autre la première fois qu’il atteint 4.',
         GMNotes=json.dumps({'w': 1.2, 'x': -3.258, 'z': 20.585, 'h': 0.8, 'y3': True, 'rnd': True, 'lock': True, 'drop': True}))
b['Transform'].update(posX=-3.258, posZ=20.585, scaleX=0.6, scaleY=0.86, scaleZ=0.6)
O.insert(E_ + 1, b)
assert '7e4d02' not in s
open(F, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2))
