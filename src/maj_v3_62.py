# v3.62 (6 déc. 2026) : paquet « Associés de départ » (12 cartes, 3 par joueur à la mise en place) ;
# les 7 autres associés vont dans le paquet de la Rivière ; infobulle active sur les paquets
# (nombre de cartes au survol ; les cartes restent sans infobulle) ; description des Grands événements à jour.
import json, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
O = d['ObjectStates']
DEPART = ('Pierre Lestage', 'Bouchard, Coton et Bigras', 'Jean-Jérôme Patron', 'Engagés de Lachine', 'Daniel Greysolon Dulhut',
          'Madame Montour', 'Interprète wendat', 'Pierre You', 'Pierre Le Sueur', "Madeleine de Roybon", 'Jacques de Noyon', 'François Hazeur')
deck = lambda n: next(o for o in O if o['Name'] == 'Deck' and o['Nickname'] == n)
asso, riv = deck('Associés'), deck('Rivière de recrutement')
assert len(asso['ContainedObjects']) == 19 and len(riv['ContainedObjects']) == 31
dep = [c for c in asso['ContainedObjects'] if c['Nickname'].startswith(DEPART)]
aut = [c for c in asso['ContainedObjects'] if not c['Nickname'].startswith(DEPART)]
assert len(dep) == 12 and len(aut) == 7, (len(dep), len(aut))
asso['Nickname'] = 'Associés de départ'
asso['ContainedObjects'] = dep; asso['DeckIDs'] = [c['CardID'] for c in dep]
riv['ContainedObjects'] += aut; riv['DeckIDs'] += [c['CardID'] for c in aut]
riv['CustomDeck'].update(asso['CustomDeck'])
for o in O:
    if o['Name'] == 'Deck':
        o['Tooltip'] = True
        if o['Nickname'] == 'Grands événements':
            o['Description'] = "Au printemps, dès l'année II : piochez 1 carte, qui s'applique."
s = d['LuaScript']
for a, b in (('"Événements du mois", "Associés",', '"Événements du mois", "Associés de départ",'),
             ('objNom("Associés")', 'objNom("Associés de départ")')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
d['LuaScript'] = s
d['SaveName'] = 'Castor et eau-de-vie v3.62'; d['Date'] = '12/6/2026 4:00:00 AM'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2); print('v3.62 ok')
