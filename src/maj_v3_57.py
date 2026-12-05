# v3.57 (5 déc. 2026) : plateau table_v3_57_hd (bandeaux des Régions à 38 %, liaisons 4,4 px avec liseré clair, noms des Pays à l'encre ;
# bloc v357 de src/plateau_hd/build_map_html.py) ; cartes Rivière et Associés sans bord noir, prix du castor en triangle (src/cartes_v57.py) ;
# points d'accroche sur les 5 cases de la colonne Rivière (pioche, 3 ₶, 2 ₶, 1 ₶, défausse).
import json, re, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
S = 8000 / 5600; BX, BZ, BW, BD = -2.96, 6.721, 59.558, 43.961
tab = lambda bx, by: (round(BX + (bx * S / 8000 - 0.5) * BW, 3), round(BZ + (0.5 - by * S / 5904) * BD, 3))
RIV = [tab(46 + 329 / 2, y + 456 / 2) for y in (625, 1208, 1780, 2353, 2925)]   # build_board_html.py, colonne Rivière
s = json.dumps(d, ensure_ascii=False)
for a, b in (('table_v3_56_hd.jpg', 'table_v3_57_hd.jpg'), ('deck_riv_v56', 'deck_riv_v57'), ('deck_pers_v56', 'deck_pers_v57')):
    assert a in s, a; s = s.replace(a, b)
d = json.loads(s)
L = d['LuaScript']; i = L.index('local SNAP = ') + len('local SNAP = '); j = L.index('}}', i) + 2
f = lambda v: ('%.3f' % v).rstrip('0').rstrip('.')
d['LuaScript'] = L[:j - 1] + ',' + ','.join('{%s,%s}' % (f(x), f(z)) for x, z in RIV) + '}' + L[j:]
d['SaveName'] = 'Castor et eau-de-vie v3.57'; d['Date'] = '12/5/2026 2:20:00 AM'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2); print('v3.57 :', RIV)
