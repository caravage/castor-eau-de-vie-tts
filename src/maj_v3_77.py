# v3.77 (23 déc. 2026) : paquet Manigances, 18 cartes au lieu de 15 (voir src/manigances_v77.py), textes réécrits.
import copy, json, os, re, sys
sys.path.insert(0, 'src')
from manigances_v77 import MAN
F = 'Castor_et_eau-de-vie.json'; s = open(F, encoding='utf-8').read()
def r(a, b, n):
    global s; assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
r('Castor et eau-de-vie v3.76', 'Castor et eau-de-vie v3.77', 1)
r('deck_man_v75.png', 'deck_man_v77.png', 16)
d = json.loads(s)
D = next(o for o in d['ObjectStates'] if o['Nickname'] == 'Manigances' and o['Name'] == 'Deck')
anc = {c['Nickname']: c for c in D['ContainedObjects']}; C = []
for i, (t, _, _) in enumerate(MAN):
    c = copy.deepcopy(anc.get(t) or D['ContainedObjects'][0]); c['Nickname'] = t; c['CardID'] = 5900 + i
    if t not in anc: c['GUID'] = 'a77e%02x' % i; assert '"%s"' % c['GUID'] not in s
    C.append(c)
D['ContainedObjects'] = C; D['DeckIDs'] = [c['CardID'] for c in C]
assert len(C) == 18 and len({c['GUID'] for c in C}) == 18
t = json.dumps(d, ensure_ascii=False, indent=2)
for n in ('Commandant complaisant', 'Corruption d’un commis', '"Brigue"', 'deck_man_v75'): assert n not in t, n
for u in set(re.findall(r'caravage/castor-eau-de-vie-tts/main/([^"?\\]+)', t)): assert os.path.exists(u), u
open(F, 'w', encoding='utf-8').write(t)
