# v3.74 (22 déc. 2026) : aides de jeu à angles droits (tuiles de type 0 au lieu de 3, coins droits dans l'image) ; aides « Printemps / Hiver » et
# « Événements du mois » carrées, sans marge ni cadre. Images : src/aide_actions/{menu_actions_v74_rendu,aide_verso,aide_evenements}.html
import json
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
def r(a, b):
    global s; assert a in s, a; s = s.replace(a, b)
r('Castor et eau-de-vie v3.73', 'Castor et eau-de-vie v3.74')
r('aide_a_v72.png', 'aide_a_v74.png'); r('aide_b_v71.png', 'aide_b_v74.png'); r('aide_evt_v71.png', 'aide_evt_v74.png')
d = json.loads(s); BAS = 29.5302; COTE = 15.05   # bord bas commun des trois grandes aides
A = [o for o in d['ObjectStates'] if o['Nickname'].startswith('Aide de jeu')]; assert len(A) == 4
for o in A:
    o['CustomImage']['CustomTile']['Type'] = 0
    if o['Nickname'] in ('Aide de jeu (verso)', 'Aide de jeu (Événements du mois)'):
        g = json.loads(o['GMNotes']); g['d'] = COTE; g['z'] = round(BAS + COTE / 2, 4)
        o['GMNotes'] = json.dumps(g); o['Transform']['posZ'] = g['z']
open(F, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2))
