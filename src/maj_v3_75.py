# v3.75 : jetons Fort français / Fort anglais / Mission en vrai hexagone (même forme que leurs sacs) ; verso du fort français = en péril.
# Usage : python3 src/maj_v3_75.py [A|B]   (images : src/jetons_forts_v75.py)
import json, os, shutil, subprocess, sys
VER = sys.argv[1] if len(sys.argv) > 1 else 'B'
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = R + '/img/v18/'
subprocess.check_call([sys.executable, R + '/src/jetons_forts_v75.py', V])
shutil.move(V + f'jeton75_fort_fr_{VER}.png', V + 'jeton75_fort_fr.png')
for x in 'AB':
    if os.path.exists(V + f'jeton75_fort_fr_{x}.png'): os.remove(V + f'jeton75_fort_fr_{x}.png')
F = R + '/Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
assert 'Castor et eau-de-vie v3.74' in s; d = json.loads(s.replace('Castor et eau-de-vie v3.74', 'Castor et eau-de-vie v3.75'))
U = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
IMG = {'Fort français': 'jeton75_fort_fr.png', 'Fort anglais': 'jeton75_fort_uk.png', 'Mission': 'jeton75_mission.png'}; n = 0
def w(o):
    global n
    if o['Name'] == 'Custom_Tile' and o.get('Nickname') in IMG:
        o.pop('CustomImage'); o['Name'] = 'Custom_Model'; n += 1
        o['CustomMesh'] = {'MeshURL': U + 'jeton_hex_v75.obj', 'DiffuseURL': U + IMG[o['Nickname']], 'NormalURL': '', 'ColliderURL': '',
                           'Convex': True, 'MaterialIndex': 3, 'TypeIndex': 0, 'CastShadows': True}
        o['ColorDiffuse'] = {'r': 1.0, 'g': 1.0, 'b': 1.0}
        g = json.loads(o['GMNotes']); g['d'] = 1.051; g['y3'] = True; o['GMNotes'] = json.dumps(g)
    for x in o.get('ContainedObjects', []): w(x)
for o in d['ObjectStates']: w(o)
assert n == 8, n
open(F, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2))
