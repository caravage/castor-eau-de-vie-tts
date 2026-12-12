# v3.66 (12 déc. 2026) : nouvelle aide recto « Menu des actions » (img/v18/aide_a_v66.png, 3000 × 2760, portrait ;
# source : canevas claude.ai, copie src/aide_actions/menu_actions_v66.dc.html, rendu local menu_actions_v66_rendu.html + ic/) ;
# aide verso aide_b_v66 (Prix FR sans ▲▼ de la Rivière, « Ravage » au singulier).
# Les deux tuiles n'ont plus le même format : chaque tuile porte la même image des deux côtés (recto sur la tuile Recto, verso sur la tuile Verso).
import json, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
B = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
W = 15.05
for o in d['ObjectStates']:
    if o.get('Nickname') == 'Aide de jeu (recto)':
        g = json.loads(o['GMNotes']); bas = g['z'] - g['d'] / 2
        dd = round(W * 2760 / 3000, 4); z = round(bas + dd / 2, 4)
        g.update({'d': dd, 'z': z}); o['GMNotes'] = json.dumps(g); o['Transform']['posZ'] = z
        o['CustomImage']['ImageURL'] = o['CustomImage']['ImageSecondaryURL'] = B + 'aide_a_v66.png'
    elif o.get('Nickname') == 'Aide de jeu (verso)':
        o['CustomImage']['ImageURL'] = o['CustomImage']['ImageSecondaryURL'] = B + 'aide_b_v66.png'
s = json.dumps(d, ensure_ascii=False)
assert 'aide_a_v56.png' not in s and 'aide_b_v65.png' not in s
d['SaveName'] = 'Castor et eau-de-vie v3.66'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
print('ok')
