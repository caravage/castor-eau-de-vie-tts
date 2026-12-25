# v3.79 : piste Rivière calme (24 déc. 2026). Plateau table_v3_79_hd.jpg : piste Rivière calme sous Printemps-Avril, Ravages (fond rouge des cases 6 à 8 du Crédit)
# sous Juillet-Août, Prix du castor sous Novembre-Hiver ; congés 3+ en avril, d'office en mai ; plus de Rivière en juillet. 5 tuiles evt79_piste_* dans un petit sac,
# 4 posées par le bouton de mise en place ; les 10 Rivière calme deviennent identiques ; sacs de voyageurs déplacés entre les pistes Ravages et Prix ; aides v79.
import json
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
def r(a, b, n):
    global s; assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
r('Castor et eau-de-vie v3.78', 'Castor et eau-de-vie v3.79', 1)
r('table_v3_78_hd.jpg', 'table_v3_79_hd.jpg', 2)
r('aide_b_v76.png', 'aide_b_v79.png', 2); r('aide_evt_v76.png', 'aide_evt_v79.png', 2); r('aide_mep_carte_v75.png', 'aide_mep_carte_v79.png', 2)
r('evt70_calme_prix.png', 'evt53_calme.png', 2); r('"Rivière calme (carte de prix)"', '"Rivière calme"', 2)
d = json.loads(s); O = d['ObjectStates']
def lua(a, b):
    assert d['LuaScript'].count(a) == 1, a; d['LuaScript'] = d['LuaScript'].replace(a, b)
X = lambda px: round((px - 1833) / 94.027 - 13.212, 3)          # repère 5600 du plateau -> table
M = lambda i: 731 + 482.6 * i; LP = 946.6
RAV = [X(M(4) + LP / 2 + (i - 3) * 108.7) for i in range(7)]; PRIX = [X(M(8) + LP / 2 + (i - 3.5) * 108.6) for i in range(8)]
PISTE = [X(M(0) + 30 + 98 + 228.2 * i) for i in range(4)]; ZP = 20.263
v = lambda L, z: ''.join('{%s,%s},' % (x, z) for x in L)
L = d['LuaScript']; a = L.index('{-13.212,20.319}'); b = L.index('{-17.796,27.515}')
d['LuaScript'] = L[:a] + v(RAV, 20.319) + v(PRIX, 20.319) + v(PISTE, ZP) + L[b:]
lua('pistes Ravages et Prix du castor,', 'pistes Ravages, Prix du castor et Rivière calme,')
lua('PRIX4, PAS = -21.073, 10.011, 1.155', 'PRIX4, PAS = -21.073, %s, 1.155' % PRIX[3])
lua('"Tuiles rouges du ravage", "Associés de départ"', '"Tuiles rouges du ravage", "Tuiles Rivière calme", "Associés de départ"')
lua('  local asso = objNom("Associés de départ")\n', '''  local calme = objNom("Tuiles Rivière calme")   -- 4 des 5 tuiles, face cachée, sur la piste
  if calme then for _, x in ipairs({%s}) do calme.takeObject({position = {x * F, 3, %s * F}, rotation = {0, 180, 180}, smooth = false}) end end
  local asso = objNom("Associés de départ")
''' % (', '.join(map(str, PISTE)), ZP))
G = {o['GUID']: o for o in O}
def place(g, x):
    o = G[g]; n = json.loads(o['GMNotes']); n['x'] = x; o['GMNotes'] = json.dumps(n, ensure_ascii=False); o['Transform']['posX'] = x
place('faec0a', RAV[0]); place('b0e276', PRIX[2])
place('7e4d02', 6.7)                                            # à droite de la piste Ravages
for g, x in (('0a0bdd', 9.4), ('ffb378', 10.9), ('57435c', 12.4), ('44c2d3', 13.9)): place(g, x)   # voyageurs : leur place est prise par la piste Prix
U = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/evt79_piste_%s.png'
T = []
for k, nom, g in (('prestige', 'Prestige à l’hiver', 'c79a01'), ('iroquois', 'Force iroquoise −1', 'c79a02'), ('nouvelles', 'Nouvelles de Paris (piste)', 'c79a03'),
                  ('riviere', 'La Rivière avance', 'c79a04'), ('calme', 'Calme plat', 'c79a05')):
    t = json.loads(json.dumps(G['7e4d02']['ContainedObjects'][0])); t.update(GUID=g, Nickname=nom, Description='')
    t['CustomImage'].update(ImageURL=U % k, ImageSecondaryURL=U % 'dos'); T.append(t)
b = json.loads(json.dumps(G['7e4d02'])); XS = -13.9
b.update(GUID='c79a00', Nickname='Tuiles Rivière calme', ContainedObjects=T, ColorDiffuse={'r': 0.435, 'g': 0.529, 'b': 0.588},
         Description='5 tuiles. Au printemps, remettez-les toutes dans le sac, mélangez et posez-en 4 face cachée sur la piste. Chaque Rivière calme retourne la suivante.')
n = json.loads(b['GMNotes']); n['x'] = XS; b['GMNotes'] = json.dumps(n, ensure_ascii=False); b['Transform']['posX'] = XS
for g in ('c79a0%d' % i for i in range(6)): assert g not in s
O.insert(O.index(G['7e4d02']) + 1, b)
s = json.dumps(d, ensure_ascii=False, indent=2)
for x in ('v3_78', 'calme_prix', 'aide_b_v76', 'aide_evt_v76', 'carte_v75'): assert x not in s, x
json.loads(s); open(F, 'w', encoding='utf-8').write(s)
print(RAV, PRIX, PISTE)
