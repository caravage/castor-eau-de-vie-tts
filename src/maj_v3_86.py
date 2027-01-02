# v3.86 (2 janv. 2027), à lancer sur le JSON de v3.85 (questions 77, 78, 79, 80, 81, 82, 85, 87, 90, 91 de T) : Nouvelles de Paris en peaux « en France ou récoltées », Ventes en Russie au dé,
# cartes Rivière et Associés sans triangle, aide Actions sans « Jouer une carte » dans les actions gratuites, aide Printemps / Hiver, plaquette Ferme v16 (src/plaque_ferme/ferme_v16.py), 2 cartes Prestige sans effet (src/prestige_v86.py), infobulles.
import json
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
assert json.loads(s)['SaveName'].endswith('v3.85')
for a, n in (('deck_prix_v85.jpg', 11), ('deck_riv_v85.jpg', 32), ('deck_pers_v85.jpg', 21), ('aide_a_v85.png', 2), ('aide_b_v85.png', 2), ('ferme_recto_v85.jpg', 1), ('ferme_verso_v85.jpg', 1), ('deck_prestige_int_v85.jpg', 36)):
    assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, a.replace('v85', 'v86'))
d = json.loads(s); d['SaveName'] = d['SaveName'].replace('v3.85', 'v3.86')
# infobulles (T, question 90)
def tous(L):
    for o in L: yield o; yield from tous(o.get('ContainedObjects') or [])
SEC = "En cas d'égalité, dé de région."
IB = {'b084af': ("faites-le partir de La Rochelle au prochain mois sans frasil. S'il est en jeu, retirez-le du plateau ainsi que la tuile événement.", "il part de La Rochelle si le prochain mois est sans frasil. S'il est en jeu, retirez-le du plateau ainsi que la tuile événement. Ses cargaisons sont rendues."),
      'bcafb8': (SEC, SEC + " S'il n'y a plus de tuile à retirer, la zone de traite est ravagée."), '7605c9': (SEC, SEC + " S'il n'y a plus de tuile à retirer, la zone de traite est ravagée."),
      '13ca69': ('au sac Ravage', 'au sac Événements du mois'), '3a8e69': ('posés sur la zone frappée par un raid iroquois', 'posés sur le portage bloqué par un raid iroquois'),
      'cf2b19': ('Tirés au printemps :', 'Tirés en avril ou en mai :')}
vus = set()
for o in tous(d['ObjectStates']):
    if o['GUID'] in IB and o.get('Description'):
        a, n = IB[o['GUID']]; assert o['Description'].count(a) == 1, o['GUID']; o['Description'] = o['Description'].replace(a, n); vus.add(o['GUID'])
assert vus == set(IB), set(IB) - vus
# plus de zone fermée (T, question 81) : sac retiré, les deux sacs suivants de la rangée se décalent
O = d['ObjectStates']; G = {o['GUID']: o for o in O}; assert G['71247a']['Nickname'] == 'Zones fermées'; O.remove(G['71247a'])
for g, x in (('90a674', 30.5), ('a7b75c', 31.9)):
    n = json.loads(G[g]['GMNotes']); n['x'] = x; G[g]['GMNotes'] = json.dumps(n); G[g]['Transform']['posX'] = x
s = json.dumps(d, ensure_ascii=False, indent=2)
for x in ('deck_prix_v85', 'deck_prestige_int_v85.jpg', 'deck_riv_v85', 'deck_pers_v85', 'aide_a_v85', 'aide_b_v85', 'ferme_recto_v85', 'ferme_verso_v85', '▲', '▼', 'one_fermee', 'ones fermées'): assert x not in s, x
open(F, 'w', encoding='utf-8').write(s); print(d['SaveName'])
