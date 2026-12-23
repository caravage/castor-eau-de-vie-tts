# v3.75 (suite) : jeton rond « Utilisé », en nombre illimité, dans un sac de même forme à droite du sac « Zones détruites ».
# Usage : python3 src/maj_v3_75b.py, après src/maj_v3_75.py (image et maillage : src/jeton_utilise_v75.py)
import copy, json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = R + '/Castor_et_eau-de-vie.json'
U = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
s = open(F, encoding='utf-8').read(); assert 'Castor et eau-de-vie v3.75' in s; d = json.loads(s); O = d['ObjectStates']
assert not [o for o in O if o.get('Nickname') == 'Jetons Utilisé'] and 'a7b75c' not in s and 'a7b75d' not in s
i = [k for k, o in enumerate(O) if o.get('Nickname') == 'Zones détruites'][0]; z = copy.deepcopy(O[i])
z.update(GUID='a7b75c', Nickname='Jetons Utilisé', Description='')
z['Transform'].update(posX=33.3); g = json.loads(z['GMNotes']); g['x'] = 33.3; z['GMNotes'] = json.dumps(g)
z['CustomMesh'].update(MeshURL=U + 'sac_rond_v75.obj', DiffuseURL=U + 'utilise_v75.png')
t = z['ContainedObjects'][0]; t.update(GUID='a7b75d', Nickname='Utilisé', Description='', Snap=False, GMNotes=json.dumps({'w': 1.05, 'd': 1.05, 'face': 'up'}))
t['CustomImage'].update(ImageURL=U + 'utilise_v75.png', ImageSecondaryURL=U + 'utilise_v75.png'); t['CustomImage']['CustomTile'].update(Type=2)
O.insert(i + 1, z)
open(F, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2))
