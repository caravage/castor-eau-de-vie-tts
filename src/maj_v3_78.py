# v3.78 (23 déc. 2026) : Eau-de-vie coupée (« Un 0 compte comme un 1 ») ; plateau : case 1 des partis sans l'effet de la case 2, Intendant « Pioche 1 Manigance » ;
# plateaux de joueur : case Capital sans les fourrures (formule du livret).
import json, os, re
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
def r(a, b, n):
    global s; assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
r('Castor et eau-de-vie v3.77', 'Castor et eau-de-vie v3.78', 1)
r('deck_man_v77.png', 'deck_man_v78.png', 19); r('table_v3_75_hd.jpg', 'table_v3_78_hd.jpg', 2)
for k in range(3): r(f'pmat_v59_{k}.png', f'pmat_v78_{k}.png', 2)
json.loads(s)
for u in set(re.findall(r'caravage/castor-eau-de-vie-tts/main/([^"?\\]+)', s)): assert os.path.exists(u), u
open(F, 'w', encoding='utf-8').write(s)
