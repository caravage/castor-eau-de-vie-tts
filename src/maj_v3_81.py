# v3.81 (1er janv. 2027, retour de T sur la v3.80) : le bouton de mise en place ne distribue plus les cartes Enfants (le paquet est seulement mélangé) ;
# une nouvelle Charge ne renvoie plus l'ancienne : le joueur la retire, la nouvelle prend alors sa place (src/familles_v81.lua). À lancer sur le JSON de v3.80.
import json
F = 'Castor_et_eau-de-vie.json'; d = json.load(open(F, encoding='utf-8')); L = d['LuaScript']
assert d['SaveName'].endswith('v3.80'); d['SaveName'] = d['SaveName'].replace('v3.80', 'v3.81')
def lua(a, b):
    global L; assert L.count(a) == 1, a; L = L.replace(a, b)
lua(open('src/familles_v80.lua', encoding='utf-8').read(), open('src/familles_v81.lua', encoding='utf-8').read())
i = L.index('  local enf = objNom("Enfants")'); j = L.index('  local asso = objNom("Associés de départ")\n'); L = L[:i] + L[j:]
lua('1 enfant chacun, 3 associés', '3 associés')
assert 'DEFAUSSE' not in L and 'enf.takeObject' not in L and '"Enfants", "Matériel' in L
d['LuaScript'] = L; s = json.dumps(d, ensure_ascii=False, indent=2).replace('eau-de-vie v3.80', 'eau-de-vie v3.81'); json.loads(s); open(F, 'w', encoding='utf-8').write(s)
