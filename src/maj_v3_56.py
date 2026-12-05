# v3.56 (5 déc. 2026) — non publiée tant que T n'a pas confirmé.
# Plateau table_v3_56_hd (case 1 du Parti du Gouverneur : « Pioche 1 congé de plus et choisit en premier. ») ;
# Rivière 31 cartes (deck_riv_v56, src/cartes_v56.py) ; Associés 19 cartes (deck_pers_v56) ; Grands événements v3 (src/grands_evenements/gen_full3.py) ;
# paquets Prestige Gouverneur 22 et Intendant 25 (src/prestige_v56.py), mélangés à la mise en place ;
# mission de départ Nipigon → Chagouamigon ; congé « Domaine du Roi » à côté de la Ferme (src/conge_domaine_v56.py) ;
# sacs Marchandises (comptoir) et Eau-de-vie (comptoir) retirés ; aides de jeu recto et verso (src/aide_actions) ; carnet Règles = renvoi au livret.
import json, sys, copy, random, math
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P)); O = d['ObjectStates']
GH = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
random.seed(356)
def get(n):
    o = [q for q in O if q.get('Nickname') == n]; assert len(o) == 1, n; return o[0]
def guid():
    return '%06x' % random.randrange(16 ** 6)
def notes(o, **kw):
    n = json.loads(o['GMNotes']); n.update(kw); o['GMNotes'] = json.dumps(n, ensure_ascii=False, separators=(', ', ': '))

# plateau et aides
s = json.dumps(d, ensure_ascii=False)
for a, b in (('table_v3_54_hd.jpg', 'table_v3_56_hd.jpg'), ('aide_a_v43.png', 'aide_a_v56.png'), ('aide_b_v53.png', 'aide_b_v56.png'),
             ('deck_grand_v2.jpg', 'deck_grand_v3.jpg'), ('deck_grand_v2_back.jpg', 'deck_grand_v3_back.jpg')):
    assert a in s, a; s = s.replace(a, b)
d = json.loads(s); O = d['ObjectStates']

# paquets de cartes
def paquet(deck, did, face, back, cols, rows, noms):
    tpl = copy.deepcopy(deck['ContainedObjects'][0]); cd = {'FaceURL': GH + face, 'BackURL': GH + back, 'NumWidth': cols, 'NumHeight': rows,
                                                         'BackIsHidden': True, 'UniqueBack': False, 'Type': 0}
    cards = []
    for i, n in enumerate(noms):
        c = copy.deepcopy(tpl); c.update(GUID=guid(), Nickname=n, Description='', CardID=did * 100 + i, CustomDeck={str(did): dict(cd)}); cards.append(c)
    deck.update(ContainedObjects=cards, DeckIDs=[c['CardID'] for c in cards], CustomDeck={str(did): dict(cd)})
C = json.load(open(R + 'src/cartes_v56.json')); PR = json.load(open(R + 'src/prestige_v56.json'))
paquet(get('Rivière de recrutement'), 70, 'deck_riv_v56.png', 'deck_riv_v56_back.png', 10, 4, [c['title'] for c in C['riv']])
paquet(get('Associés'), 71, 'deck_pers_v56.png', 'deck_pers_v56_back.png', 10, 2, [c['title'] for c in C['pers']])
for k, nom, did, img, x in (('gouverneur', 'Prestige · Parti du Gouverneur', 72, 'deck_prestige_gouv_v56', 25.6),
                            ('intendant', 'Prestige · Parti de l’Intendant', 73, 'deck_prestige_int_v56', 29.6)):
    dk = copy.deepcopy(get('Rivière de recrutement')); dk.update(GUID=guid(), Nickname=nom)
    dk['Transform'].update(posX=x, posZ=38.195); notes(dk, x=x, z=38.195)
    paquet(dk, did, img + '.jpg', img + '_back.jpg', 10, 3, [c['title'] for c in PR[k]]); O.append(dk)
L = d['LuaScript']; a = '"Grands événements", "Matériel de départ"'; assert L.count(a) == 1
d['LuaScript'] = L.replace(a, '"Grands événements", "Prestige · Parti du Gouverneur", "Prestige · Parti de l’Intendant", "Matériel de départ"')

# mission de départ : Nipigon → Chagouamigon (même décalage que dans le cartouche de Nipigon : fm − (2,152 ; 1,67))
m = [q for q in O if q.get('Nickname') == 'Mission' and q.get('Description') == 'Mise en place : Nipigon.']; assert len(m) == 1; m = m[0]
x, z = round(-21.558 - 2.152, 3), round(7.694 - 1.67, 3)
m['Transform'].update(posX=x, posZ=z); m['Description'] = 'Mise en place : Chagouamigon.'; notes(m, x=x, z=z)

# congé Domaine du Roi, à droite de la Ferme du castor
cg = copy.deepcopy(get('Sac des congés')['ContainedObjects'][0])
cg.update(GUID=guid(), Nickname='Congé Domaine du Roi')
cg['CustomImage'].update(ImageURL=GH + 'cg56_domaine.png', ImageSecondaryURL=GH + 'cg56_domaine.png')
cg['Transform'].update(posX=41.2, posZ=-11.0); notes(cg, x=41.2, z=-11.0); O.append(cg)

# sacs du comptoir retirés
n0 = len(O); O[:] = [q for q in O if q.get('Nickname') not in ('Marchandises (comptoir)', 'Eau-de-vie (comptoir)')]; assert n0 - len(O) == 2

# carnet Règles
d['TabStates']['0']['body'] = 'Les règles à jour sont dans le livret de règles : https://claude.ai/artifact/3EsfzEj4z1J5ZFmj4ysfb5'

d['SaveName'] = 'Castor et eau-de-vie v3.56'; d['Date'] = '12/5/2026 2:00:00 AM'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2); print('v3.56 ok', len(O), 'objets')
