# v3.64 (6 déc. 2026) : plateau, piste Crédit — ligne « capital » (dette), charges par case (caisse/bouteille ×2/×4/×6),
# remboursement (→ 2/4/6 ₶), encart « Intérêts par case ». Image : img/v18/table_v3_64_hd.jpg (bande du bas de src/plateau_hd/board_hd.png collée sur table_v3_57_hd.jpg).
import json, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
s = json.dumps(d, ensure_ascii=False)
assert 'table_v3_57_hd.jpg' in s; s = s.replace('table_v3_57_hd.jpg', 'table_v3_64_hd.jpg')
d = json.loads(s)
d['SaveName'] = 'Castor et eau-de-vie v3.64'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
print('ok')
