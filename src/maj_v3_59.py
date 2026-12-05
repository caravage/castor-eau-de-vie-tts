# v3.59 (5 déc. 2026) : plateaux de joueur avec le nombre de Manigances piochées sous le Soupçon (src/pmat_v59_manig.py) ;
# paquet Manigances 15 cartes, textes du doc « Cartes et tuiles », style des cartes Rivière sans marge blanche (src/manigances_v59.py).
import json, sys, copy, random
R = sys.argv[1] if len(sys.argv) > 1 else './'
P = R + 'Castor_et_eau-de-vie.json'; d = json.load(open(P))
GH = 'https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
random.seed(359)
s = json.dumps(d, ensure_ascii=False)
for k in range(3):
    a = f'pmat_v53_{k}.png'; assert a in s, a; s = s.replace(a, f'pmat_v59_{k}.png')
d = json.loads(s); O = d['ObjectStates']
deck = [o for o in O if o.get('Name') == 'Deck' and o.get('Nickname') == 'Manigances']; assert len(deck) == 1; deck = deck[0]
exec(open(R + 'src/manigances_v59.py').read().split("CSS +=")[0].split("exec(src)")[1])  # MAN
did = 59; tpl = copy.deepcopy(deck['ContainedObjects'][0])
cd = {'FaceURL': GH + 'deck_man_v59.png', 'BackURL': GH + 'deck_man_v59_back.png', 'NumWidth': 10, 'NumHeight': 2, 'BackIsHidden': True, 'UniqueBack': False, 'Type': 0}
cards = []
for i, (t, w, fx) in enumerate(MAN):
    c = copy.deepcopy(tpl); c.update(GUID='%06x' % random.randrange(16 ** 6), Nickname=t, Description='', CardID=did * 100 + i, CustomDeck={str(did): dict(cd)}); cards.append(c)
deck.update(ContainedObjects=cards, DeckIDs=[c['CardID'] for c in cards], CustomDeck={str(did): dict(cd)})
d['SaveName'] = 'Castor et eau-de-vie v3.59'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
print('ok', len(cards))
