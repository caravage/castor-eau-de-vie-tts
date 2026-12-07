# v3.64 (suite, 6 déc. 2026) : plateau agrandi de 84 px vers le bas (repère 5600 × 4217, image 8000 × 6024) pour empiler
# les pastilles charges / remboursement sous la piste Crédit comme sur la maquette. Le haut du plateau ne bouge pas :
# la tuile garde sa largeur (scale 29.7791) et son centre descend de 42 px (posZ 6.721 → 6.2743).
# Image : img/v18/table_v3_64d_hd.jpg (flèche ← dans la pastille des charges, pastilles de même largeur, ovale « Ier » dans l'encart ; accolade ×6 sur les cases 2, 1 et 0) (rendu src/plateau_hd/board_hd.png, haut repris de table_v3_64_hd.jpg avec la carte).
import json, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
s = json.dumps(d, ensure_ascii=False)
assert 'table_v3_64_hd.jpg' in s; d = json.loads(s.replace('table_v3_64_hd.jpg', 'table_v3_64d_hd.jpg'))
t = [o for o in d['ObjectStates'] if o.get('Nickname') == 'Table du castor'][0]['Transform']
t['posZ'] = round(6.721 - 42 * 2 * 29.7791 / 5600, 4)
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
print('ok')
# Correctif : la mise en place (Lua, layout) replace et redimensionne la tuile d'après ses GMNotes (x, z, w, d) :
# z = 6.2743 et d = 43.961 × 6024 / 5904 = 44.854, sinon l'image est écrasée dans l'ancienne profondeur et les points d'accroche ne tombent plus sur les cases.
o = [o for o in d['ObjectStates'] if o.get('Nickname') == 'Table du castor'][0]
n = json.loads(o['GMNotes']); n['z'] = 6.2743; n['d'] = round(43.961 * 6024 / 5904, 3); o['GMNotes'] = json.dumps(n)
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
# Crédit : la valeur d'une case se lit sur la case que quitte le marqueur (0-2 : 6 ₶ ; 3-5 : 4 ₶ ; 6-8 : 2 ₶) ; rembourser coûte exactement ce que la case a rapporté.
# Aide verso aide_b_v64 (src/aide_actions/aide_verso.html).
s = json.dumps(d, ensure_ascii=False); assert 'aide_b_v63.png' in s; d = json.loads(s.replace('aide_b_v63.png', 'aide_b_v64.png'))
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
