# v3.60 (5 déc. 2026) : paquet de la Rivière posé sur sa case de pioche du plateau (x −30,5 ; z 19,628) ;
# aide de jeu « Événements du mois » à l'ancienne place du paquet, collée à gauche de l'aide recto.
import json, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P)); O = d['ObjectStates']
def get(name, nick):
    o = [q for q in O if q['Name'] == name and q.get('Nickname') == nick]; assert len(o) == 1, nick; return o[0]
def place(o, x, z):
    o['Transform']['posX'] = x; o['Transform']['posZ'] = z
    n = json.loads(o['GMNotes']); n.update(x=x, z=z); o['GMNotes'] = json.dumps(n, ensure_ascii=False, separators=(', ', ': '))
place(get('Deck', 'Rivière de recrutement'), -30.5, 19.628)
place(get('Custom_Tile', 'Aide de jeu (Événements du mois)'), -23.35, 36.32)
d['SaveName'] = 'Castor et eau-de-vie v3.60'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2); print('ok')
