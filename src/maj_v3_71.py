# v3.71 (22 déc. 2026, attendre le « publie » de T) : calendrier en filigranes (navire, congés + dé, rivière), rappel des tuiles rouges à 2 et 4 sur la
# piste Ravages (table_v3_71_hd.jpg : board.html recollé sur table_v3_70_hd.jpg), aides aide_b_v71 et aide_evt_v71, un Raid de plus au sac à chaque Raid tiré,
# dos des cartes de la Rivière (dos_riviere_v71.py), 2 tuiles Rivière calme avec carte de prix au lieu de 3 (la 3e devient une Rivière calme simple).
import json
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
def r(a, b):
    global s; assert a in s, a; s = s.replace(a, b)
r('Castor et eau-de-vie v3.70', 'Castor et eau-de-vie v3.71')
r('table_v3_70_hd.jpg', 'table_v3_71_hd.jpg'); r('aide_b_v70.png', 'aide_b_v71.png'); r('aide_evt_v70.png', 'aide_evt_v71.png')
r('1 entre dans le sac Événements à la mise en place, la 2e quand la Force iroquoise atteint 3, la 3e quand elle atteint 5.', '1 entre dans le sac Événements à la mise en place, puis 1 à chaque Raid iroquois tiré.')
r('deck_riv_v57_back.png', 'deck_riv_v71_back.png')
r('aide_mep_carte.png', 'aide_mep_carte_v71.png')
r(' 2e Raid à 3, 3e Raid à 5.', '')
d = json.loads(s)
o = next(o for o in d['ObjectStates'] if o['Nickname'] == 'Aide de jeu (Événements du mois)'); g = json.loads(o['GMNotes']); g['d'] = round(g['w'] * 2124 / 3200, 3); o['GMNotes'] = json.dumps(g)
# tuiles rouges Épidémie et Lac épuisé : face cachée sur les 2 cases à droite de la piste Ravages, échangées au hasard à la mise en place
r2 = lambda a, b: d.__setitem__('LuaScript', d['LuaScript'].replace(a, b)) if d['LuaScript'].count(a) == 1 else (_ for _ in ()).throw(AssertionError(a))
for guid, x in (('bcafb8', -3.258), ('a83d86', -0.854)):
    t = next(o for o in d['ObjectStates'] if o['GUID'] == guid); t['HideWhenFaceDown'] = True
    t['GMNotes'] = json.dumps({'w': 2.0, 'd': 2.0, 'x': x, 'z': 20.585, 'h': 0.5, 'fz': 180}); t['Transform'].update(posX=x, posZ=20.585, rotZ=180)
r2('{14.665,20.319},', '{14.665,20.319},{-3.258,20.585},{-0.854,20.585},')
r2('  local sec, gras, secr = objNom("Castor sec")', '''  local e1, e2 = getObjectFromGUID("bcafb8"), getObjectFromGUID("a83d86")   -- tuiles rouges du ravage : place tirée au hasard
  if e1 and e2 and math.random(2) == 1 then local a, b = e1.getPosition(), e2.getPosition(); e1.setPosition(b); e2.setPosition(a) end
  local sec, gras, secr = objNom("Castor sec")''')
L = next(o for o in d['ObjectStates'] if o['Nickname'] == 'Événements du mois')['ContainedObjects']
P = [t for t in L if t['Nickname'] == 'Rivière calme (carte de prix)']; N = next(t for t in L if t['Nickname'] == 'Rivière calme'); assert len(P) == 3
P[2]['Nickname'] = 'Rivière calme'; P[2]['CustomImage'] = json.loads(json.dumps(N['CustomImage'])); P[2]['Description'] = N.get('Description', '')
open(F, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2)); print('ok')
