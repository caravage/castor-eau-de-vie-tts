# v3.80 (1er janv. 2027) : cartes Enfants (1 paquet de 24) et nouveau Prestige (70 cartes, 35 par parti) avec accroche autour de l'enfant (src/familles_v80.lua) ;
# zone « familles » au sud des plateaux de joueur (6 enfants et 8 possessions par joueur, tapis agrandi, mains reculées) ; 3 cartes Rivière ; « cargaison ».
import json
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
def r(a, b, n):
    global s; assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
r('Castor et eau-de-vie v3.79', 'Castor et eau-de-vie v3.80', 1)
def rr(a, b): global s; assert a in s, a; s = s.replace(a, b)
for a, b in (('deck_riv_v70.jpg', 'deck_riv_v80.jpg'), ('deck_pers_v70.jpg', 'deck_pers_v80.jpg'), ('deck_man_v78.png', 'deck_man_v80.png'), ('hid_present.png?v38', 'hid80_present.png'),
             ('hid_gatees.png?v38', 'hid80_gatees.png'), ('aide_a_v74.png', 'aide_a_v80.png'), ('aide_b_v79.png', 'aide_b_v80.png'), ('aide_evt_v79.png', 'aide_evt_v80.png'),
             ('aide_mep_carte_v79.png', 'aide_mep_carte_v80.png'), ('pmat_v78_', 'pmat_v80_'), ('+ charges (10 au plus)', '+ cargaisons (10 au plus)')): rr(a, b)
d = json.loads(s); O = d['ObjectStates']; G = {o['GUID']: o for o in O}
U = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
J = lambda x: json.dumps(x, ensure_ascii=False)
# Rivière
riv = next(o for o in O if o.get('Nickname') == 'Rivière de recrutement')
for cid, a, b in ((7021, 'Vente après décès', 'Tutelle d’un orphelin'), (7025, 'Atermoiement', 'Pension du roi'), (7027, 'Prêt à la grosse aventure', 'Jumeaux')):
    c = next(c for c in riv['ContainedObjects'] if c['CardID'] == cid); assert c['Nickname'] == a; c['Nickname'] = b
# Paquets
pris = set(s2 for s2 in __import__('re').findall(r'"GUID": "(\w{6})"', s))
def paquet(base, num, face, dos, nw, nh, cartes, **kw):
    b = json.loads(json.dumps(base)); m = b['ContainedObjects'][0]; n = json.loads(b['GMNotes']); n['d'] = 4.9
    cd = {str(num): {'FaceURL': U + face, 'BackURL': U + dos, 'NumWidth': nw, 'NumHeight': nh, 'BackIsHidden': True, 'UniqueBack': False, 'Type': 0}}
    L = []
    for i, (nom, notes, tags) in enumerate(cartes):
        c = json.loads(json.dumps(m)); g = '%02x%04x' % (num, 0xe800 + i); assert g not in pris, g; pris.add(g)
        c.update(GUID=g, Nickname=nom, GMNotes=J({'w': 3.5, 'fz': 180, 'd': 4.9, **notes}), CardID=num * 100 + i, CustomDeck=json.loads(json.dumps(cd)), Tags=tags, Sticky=False); L.append(c)
    b.update(DeckIDs=[c['CardID'] for c in L], CustomDeck=cd, ContainedObjects=L, GMNotes=J(n), **kw); return b
PR = {'Éducation': ('gauche', 'gauche'), 'Charge': ('charge', 'haut'), 'Titre de noblesse': ('titre', 'haut'), 'Mariage ou vœux': ('droite', 'droite'), 'Faits d’éclat': ('bas', 'bas')}
P = json.load(open('src/cartes_prestige_v80.json', encoding='utf-8')); TAGS = {'enfant', 'possession'}
def carte(c):
    if c['groupe'] not in PR: assert c['groupe'].startswith('Possession') and not c['enfant']; return c['titre'], {'pr': 'possession', 'parti': c['parti']}, ['possession']
    pr, cote = PR[c['groupe']]; sx = {'neutre': 'deux'}.get(c['enfant'], c['enfant']); assert sx in ('fils', 'fille', 'deux') and cote == c['cote'], c
    t = [f'{cote} {x}' for x in (('fils', 'fille') if sx == 'deux' else (sx,))]; TAGS.update(t)
    return c['titre'], {'pr': pr, 'sexe': sx, 'parti': c['parti']}, t
for g, parti, num, f in (('de4983', 'gouverneur', 74, 'gouv'), ('3c3c87', 'intendant', 75, 'int')):
    L = [carte(c) for c in P if c['parti'] == parti]; assert len(L) == 35
    O[O.index(G[g])] = b = paquet(G[g], num, f'deck_prestige_{f}_v80.jpg', f'deck_prestige_{f}_v80_back.jpg', 7, 6, L); G[g] = b
ENF = [(f'Enfant · {x} {i}', {'pr': 'enfant', 'sexe': x}, ['enfant']) for x in ('fille', 'fils') for i in range(1, 13)]
e = paquet(G['3c3c87'], 76, 'deck_enfants_v80.jpg', 'deck_enfants_v80_back.jpg', 6, 4, ENF, GUID='e80e24', Nickname='Enfants'); assert 'e80e24' not in pris
n = json.loads(e['GMNotes']); n['x'] = 33.6; e['GMNotes'] = J(n); e['Transform']['posX'] = 33.6; O.insert(O.index(G['3c3c87']) + 1, e)
d['ComponentTags'] = {'labels': [{'displayed': t, 'normalized': t} for t in sorted(TAGS)]}
# Table : familles au sud des plateaux de joueur
CX = (-20.86, 0.629, 22.12); ZE = (-38.2, -47.75); DXE = (-7.83, -2.08, 3.67); LH = 4.9 * 190 / 840
def place(g, **kv):
    o = G[g]; n = json.loads(o['GMNotes']); n.update(kv); o['GMNotes'] = J(n); o['Transform']['posZ'] = n['z']; return o
place('d4396d', d=99.8, z=-7.71)['Transform']['scaleZ'] *= 99.8 / 81.795
for g in ('69e19a', 'f23721', 'e6d6ac'): place(g, z=-55.3)
# Lua
L = d['LuaScript']
def lua(a, b):
    global L; assert L.count(a) == 1, (a, L.count(a)); L = L.replace(a, b)
E_ = ','.join('{%s,%s}' % (round(c + x, 3), z) for c in CX for z in ZE for x in DXE); PO = ','.join('{%s,%s}' % (round(c + 8.44, 3), round(-49.95 + i * LH, 3)) for c in CX for i in range(8))
lua('local DONE = false\n', 'local DONE = false\nlocal LIEN, NK = {}, 0           -- cartes Prestige rattachées à un enfant (voir Familles)\n')
lua('local function snaps(top)\n', 'local ENF = {%s}   -- places des cartes Enfants, 6 par joueur\nlocal POSS = {%s}   -- possessions de la famille, 8 par joueur, de bas en haut\n\nlocal function snaps(top)\n' % (E_, PO))
lua('  pcall(function() Global.setSnapPoints(pts) end)\n', '''  for t, L in pairs({enfant = ENF, possession = POSS}) do
    for _, p in ipairs(L) do table.insert(pts, {position = {p[1] * F, top + 0.2, p[2] * F}, rotation = {0, 180, 0}, rotation_snap = true, tags = {t}}) end
  end
  pcall(function() Global.setSnapPoints(pts) end)
''')
lua('DONE = true; F = d.F or 1;', 'DONE = true; F = d.F or 1; LIEN = d.lien or {}; NK = d.nk or 0;')
lua('JSON.encode({done = DONE, F = F})', 'JSON.encode({done = DONE, F = F, lien = LIEN, nk = NK})')
lua('-- Mise en place du plateau (bouton', open('src/familles_v80.lua', encoding='utf-8').read() + '-- Mise en place du plateau (bouton')
lua('"Prestige · Parti de l’Intendant", "Matériel', '"Prestige · Parti de l’Intendant", "Enfants", "Matériel')
lua('  local asso = objNom("Associés de départ")\n', '''  local enf = objNom("Enfants")   -- 1 enfant au hasard par joueur, face visible
  if enf then for _, p in ipairs({ENF[1], ENF[7], ENF[13]}) do enf.takeObject({position = {p[1] * F, 3, p[2] * F}, rotation = {0, 180, 0}, smooth = false}) end end
  local asso = objNom("Associés de départ")
''')
lua('3 associés dans chaque main.', '1 enfant chacun, 3 associés dans chaque main.')
lua('piste Livres + charges (10 au plus)', 'piste Livres + cargaisons (10 au plus)') if 'piste Livres + charges (10 au plus)' in L else None
lua('local transit = 0   -- charges du joueur', 'local transit = 0   -- cargaisons du joueur')
d['LuaScript'] = L
s = json.dumps(d, ensure_ascii=False, indent=2)
for x in ('v3.79', 'prestige_gouv_v56', 'prestige_int_v75', 'riv_v70', 'pers_v70', 'man_v78.', 'hid_present', 'hid_gatees', 'aide_a_v74', '_v79.png"', 'pmat_v78', 'Vente après décès', 'Atermoiement', 'grosse aventure', 'charges (10'):
    if x == '_v79.png"': continue   # tuiles evt79 : inchangées
    assert x not in s, x
json.loads(s); open(F, 'w', encoding='utf-8').write(s); print(len(O), 'objets ; enfants', E_)
