# v3.63 (6 déc. 2026) : calcul du capital circulant — la dette retire la valeur « capital » imprimée sous la case du marqueur Crédit
# (case 0 à 8 : 0, −1, −2, −4, −6, −8, −11, −14, −17 ; 9 et 10 : −17). Piste Crédit : case 0 en x = −9,523, une case vers la gauche par crédit (pas 1,155).
import json, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P)); L = d['LuaScript']
rep = [
("-- Capital circulant (livret) : charges (10 au plus) + tuiles de fourrure x prix du castor + parts + valeur « capital » de la piste Livres − soupçon.",
 "-- Capital circulant (livret) : charges (10 au plus) + tuiles de fourrure x prix du castor + parts + valeur « capital » de la piste Livres − dette (valeur sous la piste Crédit) − soupçon."),
("local SOUP0, SOUPAS = 0.753, 0.910   -- piste Soupçon du plateau du joueur : case 0, pas",
 "local SOUP0, SOUPAS = 0.753, 0.910   -- piste Soupçon du plateau du joueur : case 0, pas\nlocal CRE0 = -9.523                  -- piste Crédit : x de la case 0 (les cases montent vers la gauche, pas PAS)\nlocal DETTE = {0, 1, 2, 4, 6, 8, 11, 14, 17, 17, 17}   -- valeur « capital » retirée, cases 0 à 10"),
("local sacs, cpt, parts, cartes, livres, prix, jch, exps, plat, soup = {}, {}, {}, {}, {}, nil, {}, {}, {}, {}",
 "local sacs, cpt, parts, cartes, livres, prix, jch, exps, plat, soup, cre = {}, {}, {}, {}, {}, nil, {}, {}, {}, {}, {}"),
("    elseif nm:find(\"^Soupçon \") then soup[nm:sub(10)] = o",
 "    elseif nm:find(\"^Soupçon \") then soup[nm:sub(10)] = o\n    elseif nm:find(\"^Crédit \") then cre[nm:sub(9)] = o"),
("    local total = tostring(math.max(0, charges + (q[\"castor\"] or 0) * p + np + palier(nl) - ns))",
 "    local nd = 0\n    if cre[c] then\n      local k = math.max(0, math.min(10, arrondi((CRE0 * F - cre[c].getPosition().x) / (PAS * F))))\n      nd = DETTE[k + 1]\n    end\n    local total = tostring(math.max(0, charges + (q[\"castor\"] or 0) * p + np + palier(nl) - ns - nd))"),
]
for a, b in rep:
    assert L.count(a) == 1, a[:60]; L = L.replace(a, b)
d['LuaScript'] = L
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
print('ok')
