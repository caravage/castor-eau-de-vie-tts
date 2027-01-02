# v3.87 (2 janv. 2027), à lancer sur le JSON de v3.86 (question 97 de T) : un seul marqueur à deux faces, Ravagé au recto, Zone détruite (tête de mort) au verso ;
# sac « Zones détruites » retiré, le sac Jetons Utilisé prend sa place. Aide Printemps / Hiver à jour (src/visuels_v87.py).
# Jetons Coureur des bois et Jetons Utilisé retirés avec leurs sacs (99, 100) ; cartes Expédition des coureurs sans la place du jeton (exp87_*) ;
# Raids iroquois : contenant à l'image de la tuile, comme la Réserve Épidémie et à côté d'elle (101), marqueurs Frasil décalés.
import json
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
assert json.loads(s)['SaveName'].endswith('v3.86')
assert s.count('aide_b_v86.png') == 2; s = s.replace('aide_b_v86.png', 'aide_b_v87.png')
d = json.loads(s); d['SaveName'] = d['SaveName'].replace('v3.86', 'v3.87'); O = d['ObjectStates']; G = {o['GUID']: o for o in O}
sac, det = G['690bbf'], G['90a674']; j, = sac['ContainedObjects']; k, = det['ContainedObjects']
assert j['Nickname'] == 'Ravagé' and k['Nickname'] == 'Zone détruite'
j['CustomImage']['ImageSecondaryURL'] = k['CustomImage']['ImageURL']
j['Nickname'] = 'Ravagé / Zone détruite'; j['Description'] = 'Face tête de mort : zone détruite, hors du jeu jusqu’à la fin de la partie.'
sac['Nickname'] = 'Ravagé / Zone détruite'; sac['Description'] = 'Marqueurs à deux faces en nombre illimité. Une zone ravagée qui rate son dé d’hiver est détruite : retournez le marqueur.'
for g in (det, G['44c2d3'], G['a7b75c']): O.remove(g)
def place(o, x):
    n = json.loads(o['GMNotes']); n['x'] = x; o['GMNotes'] = json.dumps(n); o['Transform']['posX'] = x
ep, r = G['13ca69'], G['0e8699']
r['Name'] = 'Custom_Model_Bag'; r['MaterialIndex'] = 3; r['ColorDiffuse'] = dict(ep['ColorDiffuse']); r['Transform'] = dict(ep['Transform'])
r['CustomMesh'] = dict(ep['CustomMesh'], TypeIndex=6, DiffuseURL=ep['CustomMesh']['DiffuseURL'].replace('evt53_epidemie', 'sac_raids_v87'))
r['GMNotes'] = json.dumps(dict(json.loads(ep['GMNotes']), rnd=True)); place(r, 19.7); assert r['Bag'] == {'Order': 2} and len(r['ContainedObjects']) == 3
place(G['d0f149'], 20.9); place(G['813265'], 22.05)
a = ', coureur = {{191.0, 424.0}}}'; assert a in d['LuaScript']
d['LuaScript'] = d['LuaScript'].replace(a, ', coureur = {}}').replace('du congé (ou du coureur) et', 'du congé et')
s = json.dumps(d, ensure_ascii=False, indent=2); assert 'exp53_rouge.png' in s; s = s.replace('/exp53_', '/exp87_'); assert 'tok_coureur' not in s and 'Jetons Utilisé' not in s; assert 'aide_b_v86' not in s and 'Zones détruites' not in s and 'sac_zone_detruite' not in s and s.count('zone_detruite_v47.png') == 1
open(F, 'w', encoding='utf-8').write(s); print(d['SaveName'])
