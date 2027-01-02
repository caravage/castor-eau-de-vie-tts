# v3.85 (1er janv. 2027), à lancer sur le JSON de v3.84 : castor à Québec de 1 à 4 (départ 2), Prix FR de 2 à 8 (départ 5), officiers et missionnaires à 3 ₶,
# Orange (1 dé par autre membre de l'Intendant, +1 soupçon) : plateau, plaquette Ferme et aides v85 ; sac « Tuiles cachées » (12, dos calumet) à la place des 32 tuiles
# secrètes : 1 par campement et par Pays à la mise en place, plus aucune avec les forts ; congés 29 -> 26 (4 images sans personnage) ; carte « Légende des zones » ;
# cartes Prestige sans nom de parti, 8 Possessions à prix ou VP nouveaux.
# Images : src/plateau_v85.py, src/plaque_ferme/ferme_v15.py, src/visuels_v85.py.
import json, re
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read(); U = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
def r(a, b, n):
    global s; assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
r('Castor et eau-de-vie v3.84', 'Castor et eau-de-vie v3.85', 1)
for a, b, n in (('table_v3_79_hd.jpg', 'table_v3_85_hd.jpg', 2), ('aide_a_v80.png', 'aide_a_v85.png', 2), ('aide_b_v80.png', 'aide_b_v85.png', 2),
                ('aide_evt_v80.png', 'aide_evt_v85.png', 2), ('deck_prix_v70.jpg', 'deck_prix_v85.jpg', 11), ('ferme_recto_v68.png', 'ferme_recto_v85.jpg', 1), ('ferme_verso_v68.png', 'ferme_verso_v85.jpg', 1)): r(a, b, n)
for n in ('riv', 'pers'):   # 9 cartes aux effets revus (src/cartes_v85.py)
    assert s.count(f'deck_{n}_v80.jpg') > 0; s = s.replace(f'deck_{n}_v80.jpg', f'deck_{n}_v85.jpg')
for n in ('gouv', 'int'):   # cartes Prestige : planches v85
    assert s.count(f'deck_prestige_{n}_v80') > 0; s = s.replace(f'deck_prestige_{n}_v80', f'deck_prestige_{n}_v85')
d = json.loads(s); O = d['ObjectStates']; G = {o['GUID']: o for o in O}
cp = lambda o: json.loads(json.dumps(o))
def notes(o, **k): n = json.loads(o['GMNotes']); n.update(k); o['GMNotes'] = json.dumps(n, ensure_ascii=False)
def lua(a, b, n=1):
    assert d['LuaScript'].count(a) == n, (a, d['LuaScript'].count(a)); d['LuaScript'] = d['LuaScript'].replace(a, b)
# piste Prix du castor : 4 cases centrées (repère 5600 du plateau -> table)
X = lambda px: round((px - 1833) / 94.027 - 13.212, 3)
P = [X(731 + 482.6 * 8 + (482.6 + 464) / 2 + (i - 1.5) * 108.6) for i in range(4)]
lua('{17.12,20.319},{18.275,20.319},{19.43,20.319},{20.585,20.319},{21.74,20.319},{22.895,20.319},{24.05,20.319},{25.205,20.319}', ','.join('{%s,20.319}' % x for x in P))
lua('PRIX4, PAS = -21.073, 20.585,', 'PRIX4, PAS = -21.073, %s,' % P[3]); lua('math.min(8, 4 + arrondi', 'math.min(4, 4 + arrondi')
notes(G['b0e276'], x=P[1]); G['b0e276']['Transform']['posX'] = P[1]
# paquets Prestige : 4 cartes changent de parti (Compagnie du Nord, Rivière-du-Loup <-> riche héritière, Lettre de marque) ; ordre des planches = src/cartes_prestige_v85.json
PR85 = json.load(open('src/cartes_prestige_v85.json', encoding='utf-8')); PQ = (('de4983', 'gouverneur', 74), ('3c3c87', 'intendant', 75)); pool = {}
for g, parti, num in PQ:
    for c in G[g]['ContainedObjects']: pool.setdefault(c['Nickname'], []).append(c)
for g, parti, num in PQ:
    L = []
    for i, t in enumerate(c['titre'] for c in PR85 if c['parti'] == parti):
        q = pool[t]; c = q.pop(next((k for k, x in enumerate(q) if json.loads(x['GMNotes'])['parti'] == parti), 0))
        notes(c, parti=parti); c['CardID'] = num * 100 + i; c['CustomDeck'] = cp(G[g]['CustomDeck']); L.append(c)
    assert len(L) == 35; G[g]['ContainedObjects'] = L; G[g]['DeckIDs'] = [c['CardID'] for c in L]
assert not any(pool.values())
# tuiles cachées
sac = G['c52d62']; T = []; M = sac['ContainedObjects'][0]
for nom, n in (('cache1', 2), ('cache2', 1), ('cache3', 1), ('festin', 2), ('mariage', 2), ('scorbut', 2), ('affront', 2)):
    for _ in range(n):
        t = cp(M); t.update(GUID='cac8%02x' % len(T), Snap=True, Nickname='', Description='')
        t['CustomImage'].update(ImageURL=f'{U}cach85_{nom}.png', ImageSecondaryURL=f'{U}cach85_calumet.png'); T.append(t)
sac.update(Nickname='Tuiles cachées', ContainedObjects=T,
           Description='12 tuiles : Cache ×4, Festin, Mariage, Scorbut et Affront ×2. Au printemps, 1 face cachée dans chaque campement vide et chaque Pays, 1 au plus par endroit.')
lua('"Tuiles secrètes"', '"Tuiles cachées"', 2)
lua('''    local vis, cach, i = math.min(4, 1 + m + 2 * f), math.min(2, f), 1
    if f + m == 0 then vis = 0 end   -- campement : aucune tuile
''', '''    local vis, cach, i = 1 + m + 2 * f, 0, 1
    if f + m == 0 then vis, cach = 0, 1 end   -- campement ou Pays : 1 tuile cachée, aucune visible
''')
fin = '{6.296, -2.437}}}}'
lua(fin, fin[:-1] + ''',
  {nom = "Témiscamingue", sac = "sec", fm = {5.594, 10.555, 5.9, 4.9}, slots = {{5.112, 11.241}}},
  {nom = "Mer de l’Ouest", sac = "sec", slots = {{-22.9, 15.4}}},
  {nom = "Pays des Illinois", sac = "sec", slots = {{-23.5, -7.82}}},
  {nom = "Belle Rivière", sac = "sec", slots = {{2.7, -8.38}}}}''')
lua('lacs garnis', 'zones garnies')
# congés : 26
b = G['cf2b19']; C = b['ContainedObjects']; img = lambda o: o['CustomImage']['ImageURL'].split('/')[-1].split('?')[0]
assert len(C) == 29, len(C)
for a in ('cg52_fabrique', 'cg52_sup_mis', 'cg52_bas_off'): C.remove(next(o for o in C if img(o).startswith(a + '.')))
for a, n in (('cg52_ord_m_off', 'cg85_ord_m2'), ('cg52_sup_off', 'cg85_sup2'), ('cg52_haut_off', 'cg85_haut2'), ('cg52_bas_mis', 'cg85_bas2')):
    L = [o for o in C if img(o).startswith(a + '.')]; assert len(L) == 1, (a, len(L)); L[0]['CustomImage']['ImageURL'] = U + n + '.png'
assert b['Description'].startswith('33 congés'); b['Description'] = '26' + b['Description'][2:].replace(' Joueur le plus pauvre : −1 ₶ (minimum 1).', '')
# infobulles devenues fausses
def desc(g, a, n): assert G[g]['Description'].count(a) == 1, G[g]['Description']; G[g]['Description'] = G[g]['Description'].replace(a, n)
par = {o['Nickname']: o['GUID'] for o in O}
desc(par['Castor sec'], '18 × 1, 12 × 2, 2 × 3', '22 × 1, 9 × 2, 1 × 3'); desc(par['Castor gras'], '5 × 1, 8 × 2, 1 × 3', '7 × 1, 6 × 2, 1 × 3')
desc(par['Castor gras'], ' Face neutre (?) au lac Supérieur tant qu’il n’y a ni mission ni fort.', '')
desc('d159dd', 'Prix en France 2-10 (départ 5)', 'Prix en France 2-8 (départ 5)')
# bloc Ferme (T, 2 janv. 2027) : plus de quart, de Prospérité ni de politique qualitative ; Dette 0 à 3
desc('d159dd', 'Dette 0-2 · Prospérité 0-4 (départ 1)', 'Dette 0-3')
for g in ('let168', 'let268', 'let568'): desc(g, ', quart déjà retenu', '')
O.remove(G['c37bce'])   # marqueur Prospérité
# nouvelle plaquette Ferme / Compagnie, 12,32 × 15,54 (validée par T, 2 janv. 2027) ; positions relevées sur l'image, points d'accroche posés sur la table (ils servent aux deux faces)
PF = json.load(open('src/plaque_ferme/positions_v15.json')); CX, CZ = 38.2, -17.27
ici = lambda p: (round(CX + p[0], 3), round(CZ + p[1], 3))
def pose(g, p, **k): x, z = p; notes(G[g], x=x, z=z, **k); G[g]['Transform'].update(posX=x, posZ=z)
pose('d159dd', (CX, CZ), w=PF['plaque'][0], d=PF['plaque'][1])
G['d159dd']['Transform'].update(scaleX=PF['plaque'][0] / 2, scaleZ=PF['plaque'][0] / 2)
pose('276bf3', ici(PF['prix_en_france_recto_et_verso']['5'])); pose('3f3ee9', ici(PF['politiques_recto']['prix_fixe'])); pose('940bc7', ici(PF['dette_recto']['0']))
pose('925976', ici(PF['domaine_du_roi_recto']['centre'])); pose('np7000', (46.9, -12.4))
for g, z in (('let168', -16.2), ('let268', -17.6), ('let568', -19.0)): pose(g, (46.9, z))
ACC = [ici(p) for k in ('prix_en_france_recto_et_verso', 'politiques_recto', 'dette_recto', 'compteur_recto_et_verso') for p in PF[k].values()] + [ici(PF[k]['centre']) for k in ('domaine_du_roi_recto', 'carte_nouvelles_recto_et_verso')]
assert len(ACC) == 7 + 3 + 4 + 25 + 2
lua('local SNAP = {{', 'local SNAP = {' + ','.join('{%s,%s}' % p for p in ACC) + ',{')
def tous(L):
    for o in L: yield o; yield from tous(o.get('ContainedObjects') or [])
for nom, a, n, k in (('Épidémie', 'On retire une peau dans chaque zone de traite de la région', 'On retire une tuile dans chaque zone de traite (non campement) de la région', 2),
                     ('Lac épuisé', 'Ravage dans la zone de traite avec le moins de peaux de la région', 'Ravage dans la zone de traite (non campement) avec le moins de tuiles de la région', 1),
                     ('Baie d’Hudson', 'on retire une peau de chaque zone', 'on retire une tuile visible de chaque zone', 1)):
    L = [o for o in tous(O) if o.get('Nickname') == nom]; assert len(L) == k, (nom, len(L))
    for o in L: assert o['Description'].count(a) == 1; o['Description'] = o['Description'].replace(a, n)
# légende des zones : au nord-est, près des jetons
l = cp(G['a3e65c']); W, D, XL, ZL = 8.2, round(8.2 * 2320 / 1744, 3), 34.0, 29.2
l.update(GUID='1e9e85', Nickname='Légende des zones', Description=''); l['CustomImage'].update(ImageURL=U + 'legende_zones_v85.png', ImageSecondaryURL=U + 'legende_zones_v85.png')
notes(l, x=XL, z=ZL, w=W, d=D); l['Transform'].update(posX=XL, posZ=ZL, scaleX=W / 2, scaleZ=W / 2); O.insert(O.index(G['a3e65c']) + 1, l)
# jetons marchandise et eau-de-vie : états 2, 3 et 5 cargaisons (touches 2, 3, 4) ; "val" = cargaisons comptées par l'entrepôt et le capital
pris = set()
def guids(L):
    for o in L: pris.add(o['GUID']); guids(o.get('ContainedObjects') or []); guids((o.get('States') or {}).values())
guids(O); num = 0xe50000; NJ = 0
for sac in O:
    if sac['Name'] != 'Custom_Model_Infinite_Bag' or not sac['Nickname'].startswith(('Marchandises ', 'Eau-de-vie ')): continue
    coul = sac['Nickname'].split()[-1]; j, = sac['ContainedObjects']
    n = json.loads(j['GMNotes']); del n['d']; n['w'] = 0.84 if sac['Nickname'][0] == 'M' else 0.44; j['GMNotes'] = json.dumps(n)   # sans "d" : proportions de l'image gardées (la bouteille sortait écrasée en carré), bouteille aussi haute que la caisse
    base = cp(j); j['States'] = {}; NJ += 1
    for i, v in enumerate((2, 3, 5), 2):
        e = cp(base); num += 1
        while '%06x' % num in pris: num += 1
        e['GUID'] = '%06x' % num; e['ColorDiffuse'] = {'r': 1.0, 'g': 1.0, 'b': 1.0}; notes(e, val=v)
        e['CustomImage']['ImageURL'] = U + 'tok_%s_%s_%d_v85.png' % ('caisse' if sac['Nickname'][0] == 'M' else 'bouteille', coul, v)
        j['States'][str(i)] = e
assert NJ == 6
lua("local function afficheSac(b, n)\n  local q = b.getQuantity()\n", """local function valJeton(g) return tonumber((g or ""):match('"val": *(%d+)')) or 1 end   -- cargaisons d'un jeton : 1, 2, 3 ou 5
local function afficheSac(b, n)
  local q = b.getQuantity()
  if n.k == "marchandises" or n.k == "eau-de-vie" then q = 0 for _, e in ipairs(b.getObjects()) do q = q + valJeton(e.gm_notes) end end
""")
lua('and o.getQuantity() == -1 then table.insert(jch, o)', 'and o.type ~= "Infinite" and o.type ~= "Bag" then table.insert(jch, o)')
lua('if not dedans then transit = transit + 1 end', 'if not dedans then transit = transit + valJeton(j.getGMNotes()) * math.max(1, j.getQuantity()) end')
lua('-- Une pièce qui sort d\'un sac', """-- Un jeton dont on change l'état reprend sa taille.
function onObjectStateChange(o, _)
  local n = notes(o)
  if not (n and n.val or o.getName():find("^Marchandise ") or o.getName():find("^Eau%-de%-vie ")) then return end
  Wait.condition(function() if not o.isDestroyed() then fit(o, n) end end,
    function() return o.isDestroyed() or (not o.spawning and not o.loading_custom) end, 10)
end

-- Une pièce qui sort d'un sac""")
# compteur de la Caisse de la Ferme : objet Compteur standard de TTS (T, 2 janv. 2027).
(XC, ZC), WC = ici(PF['caisse_recto_et_verso']['centre']), 2.0
O.append({'GUID': 'ca1585', 'Name': 'Counter', 'Transform': {'posX': XC, 'posY': 2.0, 'posZ': ZC, 'rotX': 0, 'rotY': 180, 'rotZ': 0, 'scaleX': 1.0, 'scaleY': 1.0, 'scaleZ': 1.0},
          'Nickname': 'Caisse de la Ferme', 'Description': '', 'GMNotes': json.dumps({'w': WC, 'x': XC, 'z': ZC, 'h': 0.6, 'y3': True, 'lock': True, 'drop': True}), 'ColorDiffuse': {'r': 1.0, 'g': 1.0, 'b': 1.0},
          'Locked': True, 'Grid': False, 'Snap': False, 'Tooltip': True, 'Hands': False, 'HideWhenFaceDown': False, 'Counter': {'value': 0}, 'LuaScript': '', 'LuaScriptState': '', 'XmlUI': ''})
s = json.dumps(d, ensure_ascii=False, indent=2)
for x in ('v3_79', 'deck_prestige_gouv_v80', 'deck_prestige_int_v80', 'aide_a_v80', 'aide_b_v80', 'aide_evt_v80', 'deck_riv_v80', 'deck_prix_v70.jpg', 'deck_pers_v80', 'ferme_recto_v68', 'ecrètes', 'hid_', 'hid80', 'hid53', 'cg52_ord_m_off', 'cg52_sup_off', 'cg52_haut_off', 'cg52_bas_mis', 'cg52_sup_mis', 'cg52_bas_off', '33 congés'): assert x not in s, x
assert len(T) == 12 and len(C) == 26
json.loads(s); open(F, 'w', encoding='utf-8').write(s); print(P, sorted(map(img, C)))
