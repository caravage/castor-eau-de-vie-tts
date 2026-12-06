# v3.62 (6 déc. 2026) : paquet « Associés de départ » (12 cartes, 3 par joueur à la mise en place) ;
# les 7 autres associés vont dans le paquet de la Rivière ; nombre de cartes affiché sur chaque paquet
# (pastille, script global, sans infobulle) ; description des Grands événements à jour ;
# aide de jeu verso corrigée (aide_b_v62 : Crédit, prestige de la dernière année, distillerie complète, année I).
import json, sys
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
O = d['ObjectStates']
DEPART = ('Pierre Lestage', 'Bouchard, Coton et Bigras', 'Jean-Jérôme Patron', 'Engagés de Lachine', 'Daniel Greysolon Dulhut',
          'Madame Montour', 'Interprète wendat', 'Pierre You', 'Pierre Le Sueur', "Madeleine de Roybon", 'Jacques de Noyon', 'François Hazeur')
deck = lambda n: next(o for o in O if o['Name'] == 'Deck' and o['Nickname'] == n)
asso, riv = deck('Associés'), deck('Rivière de recrutement')
assert len(asso['ContainedObjects']) == 19 and len(riv['ContainedObjects']) == 31
dep = [c for c in asso['ContainedObjects'] if c['Nickname'].startswith(DEPART)]
aut = [c for c in asso['ContainedObjects'] if not c['Nickname'].startswith(DEPART)]
assert len(dep) == 12 and len(aut) == 7, (len(dep), len(aut))
asso['Nickname'] = 'Associés de départ'
asso['ContainedObjects'] = dep; asso['DeckIDs'] = [c['CardID'] for c in dep]
riv['ContainedObjects'] += aut; riv['DeckIDs'] += [c['CardID'] for c in aut]
riv['CustomDeck'].update(asso['CustomDeck'])
for o in O:
    if o['Name'] == 'Deck':
        if o['Nickname'] == 'Grands événements':
            o['Description'] = "Au printemps, dès l'année II : piochez 1 carte, qui s'applique."
s = d['LuaScript']
for a, b in (('"Événements du mois", "Associés",', '"Événements du mois", "Associés de départ",'),
             ('objNom("Associés")', 'objNom("Associés de départ")')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
s += """

-- v3.62 : nombre de cartes affiché sur chaque paquet (pastille dans un coin, mise à jour chaque seconde)
function compteRien() end
local function compteDecks()
  for _, o in ipairs(getObjects()) do
    if o.type == "Deck" and not o.held_by_color then
      local ok = pcall(function()
        local bd = o.getBounds()
        local w = Vector(bd.center.x + bd.size.x / 2 - 0.45, bd.center.y + bd.size.y / 2 + 0.03, bd.center.z + bd.size.z / 2 - 0.45)
        local p = o.positionToLocal(w)
        local r = o.is_face_down and {0, 0, 180} or {0, 0, 0}
        local q = tostring(o.getQuantity())
        local b = o.getButtons()
        if b and #b > 0 then
          o.editButton({index = 0, label = q, position = p, rotation = r})
        else
          o.createButton({click_function = "compteRien", function_owner = Global, label = q, position = p, rotation = r,
            scale = {0.5, 0.5, 0.5}, width = 520, height = 420, font_size = 340,
            color = {0.165, 0.141, 0.094, 0.9}, font_color = {0.94, 0.9, 0.8}, hover_color = {0.165, 0.141, 0.094, 0.9}, press_color = {0.165, 0.141, 0.094, 0.9}})
        end
      end)
    end
  end
end
Wait.time(compteDecks, 1, -1)
"""
d['LuaScript'] = s
for o in O:
    ci = o.get('CustomImage', {})
    for k in ('ImageURL', 'ImageSecondaryURL'):
        if 'aide_b_v56.png' in ci.get(k, ''): ci[k] = ci[k].replace('aide_b_v56.png', 'aide_b_v62.png')
d['SaveName'] = 'Castor et eau-de-vie v3.62'; d['Date'] = '12/6/2026 4:00:00 AM'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2); print('v3.62 ok')
