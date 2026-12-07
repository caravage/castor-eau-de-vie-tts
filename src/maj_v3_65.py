# v3.65 (7 déc. 2026) : aide verso aide_b_v65 (printemps réordonné : Ordre, Partis, Grand événement, Ferme, Lacs, Départ de La Rochelle, Soupçon ;
# navires posés sur la case Mai (4+) ou Juin) ; carte « Aide de jeu (mise en place) » (img/v18/aide_mep_carte.png, src/aide_actions/carte_mise_en_place.py),
# à droite du plateau, à côté du paquet Matériel de départ.
import json, sys, random
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
s = json.dumps(d, ensure_ascii=False)
assert 'aide_b_v64.png' in s; d = json.loads(s.replace('aide_b_v64.png', 'aide_b_v65.png'))
assert not any(o.get('Nickname') == 'Aide de jeu (mise en place)' for o in d['ObjectStates'])
guids = {o.get('GUID') for o in d['ObjectStates']}
random.seed(365); g = 'a3e65c'
while g in guids: g = '%06x' % random.randrange(16 ** 6)
U = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/aide_mep_carte.png'
x, z, w, dd = 34.0, -2.8, 3.5, 4.9
d['ObjectStates'].append({'GUID': g, 'Name': 'Custom_Tile',
  'Transform': {'posX': x, 'posY': 2.0, 'posZ': z, 'rotX': 0, 'rotY': 180, 'rotZ': 0, 'scaleX': w / 2, 'scaleY': 1.0, 'scaleZ': w / 2},
  'Nickname': 'Aide de jeu (mise en place)', 'Description': '', 'GMNotes': json.dumps({'w': w, 'x': x, 'z': z, 'h': 0.5, 'd': dd}),
  'ColorDiffuse': {'r': 1.0, 'g': 1.0, 'b': 1.0}, 'Locked': True, 'Grid': False, 'Snap': False, 'Tooltip': True, 'Hands': False, 'HideWhenFaceDown': False,
  'CustomImage': {'ImageURL': U, 'ImageSecondaryURL': U, 'ImageScalar': 1.0, 'WidthScale': 0.0,
                  'CustomTile': {'Type': 0, 'Thickness': 0.05, 'Stackable': False, 'Stretch': False}}})
d['SaveName'] = 'Castor et eau-de-vie v3.65'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
print('ok', g)
