# v3.68 (20 déc. 2026) : lissage de la Ferme et décisions de l'audit (T, 16 et 20 déc.).
# - Plaquette Ferme : recto ferme_recto_v68 (case « Castor en France »), verso ferme_verso_v68 « Compagnie de la Colonie »
#   (src/ferme_v68.py). Pistes au même endroit : les marqueurs restent justes.
# - Politique d'achat raccourcie ; case pour la tuile Domaine du Roi (bail de Tadoussac), tuile posée dessus.
# - Mise en place : marqueur Prix en France sur 5 (prix du castor déjà sur 3).
# - Capital circulant = ₶ (barème Livres) + charges (10 au plus) + parts − valeur sous la case Crédit
#   (fourrures et soupçon retirés) : calcul Lua et infobulles.
# - Lettres de change : 3 sacs infinis 1, 2 et 5 ₶ à droite de la Ferme (src/lettres_v68.py, mesh sac_carre.obj).
# - Associés : Hazeur passe des Associés de départ à la Rivière de recrutement ; Patron (congés −2 ₶, min 1)
#   et Lestage (2 marchandises) réécrits : deck_pers_v68 (src/cartes_v68.py).
import json, copy
F = 'Castor_et_eau-de-vie.json'
GH = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
d = json.load(open(F, encoding='utf-8'))
O = d['ObjectStates']
by = {o['GUID']: o for o in O}
def gm(o, **k):
    g = json.loads(o['GMNotes']); g.update(k); o['GMNotes'] = json.dumps(g, ensure_ascii=False)

# 1. Plaquette Ferme
fe = by['d159dd']
fe['CustomImage']['ImageURL'] = GH + 'ferme_recto_v68.png'
fe['CustomImage']['ImageSecondaryURL'] = GH + 'ferme_verso_v68.png'
fe['Description'] = ('Recto Ferme : Prix en France 2-10 (départ 5) · Politique d’achat · Dette 0-2 · Prospérité 0-4 (départ 1) · '
                     'Caisse · Entrepôt de Québec · Castor en France. Verso Compagnie de la Colonie (après faillite de la Ferme).')

# 2. Prix en France sur 5 (pas de 146 px sur une tuile de 1500 px pour 10 unités)
pf = by['276bf3']; X5 = round(35.473 - 2 * 146 / 150, 3)
pf['Transform']['posX'] = X5; gm(pf, x=X5)

# 2b. Politique d'achat raccourcie (cases tous les 280 px depuis 214 px) ; tuile « Domaine du Roi » (bail de Tadoussac)
#     posée dans la case pointillée à droite (centre 1339, 504 px).
po = by['3f3ee9']; k = round((750 + (po['Transform']['posX'] - 34.5) * 150 - 244) / 337)
XP = round(34.5 + (214 + 280 * k - 750) / 150, 3); po['Transform']['posX'] = XP; gm(po, x=XP)
dr = by['925976']; XD, ZD = round(34.5 + (1339 - 750) / 150, 3), round(-13.5 + (600 - 504) / 150, 3)
dr['Transform'].update(posX=XD, posZ=ZD); gm(dr, x=XD, z=ZD)

# 3. Capital circulant
L = d['LuaScript']
for a, b in (
    ('local total = tostring(math.max(0, charges + (q["castor"] or 0) * p + np + palier(nl) - ns - nd))',
     'local total = tostring(math.max(0, charges + np + palier(nl) - nd))'),
    ('-- Capital circulant (livret) : charges (10 au plus) + tuiles de fourrure x prix du castor + parts + valeur « capital » de la piste Livres − dette (valeur sous la piste Crédit) − soupçon.',
     '-- Capital circulant (livret) : valeur « capital » de la piste Livres + charges (10 au plus) + parts − valeur sous la case du marqueur Crédit.')):
    assert L.count(a) == 1, a[:50]
    L = L.replace(a, b)
d['LuaScript'] = L
CAP = ('Capital circulant : valeur « capital » de la piste Livres + charges (10 au plus) + parts − valeur sous la case du marqueur Crédit. '
       'Bouton « Calculer le capital » (haut droite) ou clic droit > Recalculer le capital.')
for g in ('4c1c2a', 'f2a9f6', 'c6303f'): by[g]['Description'] = CAP

# 4. Lettres de change (sacs infinis, même gabarit que Jetons Abîmé, mesh carré)
tpl = by['a22721']
for i, v in enumerate((1, 2, 5)):
    s = copy.deepcopy(tpl); z = round(-11.0 - 1.4 * i, 2)
    s['GUID'] = f'let{v}68'; s['Nickname'] = f'Lettres de change {v} ₶'
    s['Description'] = 'Lettres de change en nombre illimité. Lettre = peaux × prix du castor, quart déjà retenu ; changées en ₶ à l’hiver.'
    s['Transform'].update(posX=41.2, posZ=z, scaleX=1.0, scaleZ=1.0)
    s['GMNotes'] = json.dumps({'w': 1.2, 'x': 41.2, 'z': z, 'h': 0.6, 'y3': True, 'd': 1.2, 'lock': True, 'drop': True}, ensure_ascii=False)
    s['CustomMesh'].update(MeshURL=GH + 'sac_carre.obj', DiffuseURL=GH + f'lettre_{v}_v68.png')
    t = s['ContainedObjects'][0]; t['GUID'] = f'lt{v}t68'; t['Nickname'] = f'Lettre de change {v} ₶'
    t['GMNotes'] = json.dumps({'w': 1.0, 'd': 1.0, 'face': 'up'}, ensure_ascii=False)
    t['CustomImage']['ImageURL'] = GH + f'lettre_{v}_v68.png'
    O.append(s)

# 5. Hazeur : Associés de départ -> Rivière de recrutement
dep = next(o for o in O if o.get('Nickname') == 'Associés de départ')
riv = next(o for o in O if o.get('Nickname') == 'Rivière de recrutement')
hz = next(c for c in dep['ContainedObjects'] if c['Nickname'].startswith('François Hazeur'))
dep['ContainedObjects'].remove(hz); dep['DeckIDs'].remove(hz['CardID'])
riv['ContainedObjects'].append(hz); riv['DeckIDs'].append(hz['CardID'])

# 6. Associés re-rendus (Patron, Lestage)
s = json.dumps(d, ensure_ascii=False, indent=2).replace('deck_pers_v61.jpg', 'deck_pers_v68.jpg')
d = json.loads(s)
d['SaveName'] = 'Castor et eau-de-vie v3.68'
s = json.dumps(d, ensure_ascii=False, indent=2)
assert 'deck_pers_v61' not in s and 'ferme_recto_v53' not in s
assert 'tuiles de fourrure x prix' not in s
assert len(dep['ContainedObjects']) == 11 and len(riv['ContainedObjects']) == 39
open(F, 'w', encoding='utf-8').write(s)
print('ok', X5)
