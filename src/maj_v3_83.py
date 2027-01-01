# v3.83 (1er janv. 2027, demande de T) : sous chaque plateau de joueur, 3 places d'enfant alignées et centrées (au lieu de 6, et 8 de possessions).
# Une famille (carte + bandeaux des deux côtés) fait 5,48 de large ; 0,7 d'espace entre deux familles. À lancer sur le JSON de v3.82.
import json, re
F = 'Castor_et_eau-de-vie.json'; d = json.load(open(F, encoding='utf-8')); L = d['LuaScript']
assert d['SaveName'].endswith('v3.82'); d['SaveName'] = d['SaveName'].replace('v3.82', 'v3.83')
LARG = 3.5 + 2 * 3.5 * 170 / 600; PAS = LARG + 0.7
ENF = ','.join('{%s,-38.2}' % round(c + k * PAS, 3) for c in (-20.86, 0.629, 22.12) for k in (-1, 0, 1))
L, n = re.subn(r'local ENF = .*\nlocal POSS = .*\n', 'local ENF = {%s}   -- places des cartes Enfants, 3 par joueur, sous son plateau\n' % ENF, L); assert n == 1
a = 'pairs({enfant = ENF, possession = POSS})'; assert L.count(a) == 1; L = L.replace(a, 'pairs({enfant = ENF})'); assert 'POSS' not in L
d['LuaScript'] = L; s = json.dumps(d, ensure_ascii=False, indent=2); json.loads(s); open(F, 'w', encoding='utf-8').write(s); print(ENF)
