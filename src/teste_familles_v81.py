# Essai hors TTS du Lua des familles (lupa : pip install lupa) : objets simulés, minuteries exécutées à la main. python3 src/teste_familles_v81.py
import json, math, sys
from lupa import LuaRuntime
D = json.load(open('Castor_et_eau-de-vie.json')); lua = LuaRuntime(unpack_returned_tuples=True); G = lua.globals()
def tab(x):
    if isinstance(x, dict): return lua.table_from({k: tab(v) for k, v in x.items()})
    if isinstance(x, list): return lua.table_from([tab(v) for v in x])
    return x
def py(t):
    if not hasattr(t, 'items') or isinstance(t, dict): return t
    k = list(t.keys()); return [py(t[i]) for i in range(1, len(k) + 1)] if k and all(isinstance(i, int) for i in k) else {a: py(b) for a, b in t.items()}
G.pydec = lambda s: tab(json.loads(s)) if s else None; G.pyenc = lambda t: json.dumps(py(t))
lua.execute('''
OBJ, Q, MSG, SNG = {}, {}, {}, nil
JSON = {decode = function(s) if s == "" then error("vide") end return pydec(s) end, encode = pyenc}
Wait = {time = function(f, t) table.insert(Q, {t, f}) end, frames = function(f, n) table.insert(Q, {0.01, f}) end, condition = function(f, c, t, e) table.insert(Q, {0.02, f}) end}
function avance() while #Q > 0 do local q = Q; Q = {}; table.sort(q, function(a, b) return a[1] < b[1] end); for _, x in ipairs(q) do x[2]() end end end
function broadcastToAll(m) table.insert(MSG, m) end
Global = {setSnapPoints = function(p) SNG = p end}; UI = {setAttribute = function() end}; Hands = {getHands = function() return {} end}; Tables = {getTableObject = function() end}
Physics = {cast = function(a) return {{hit_object = {type = "Tile"}, point = {y = 0.9}}} end}
function getObjects() local t = {} for _, o in ipairs(OBJ) do if not o.mort then table.insert(t, o) end end return t end
function getObjectFromGUID(g) for _, o in ipairs(getObjects()) do if o.guid == g then return o end end end
function V(a) return {x = a.x or a[1], y = a.y or a[2], z = a.z or a[3]} end
function obj(guid, ty, nom, notes, pos, rot, cont, w, d)
  local o = {guid = guid, type = ty, nom = nom, notes = notes, p = V(pos), r = V(rot), s = {x = 1, y = 1, z = 1}, w = w, d = d, cont = cont}
  o.getGMNotes = function() return o.notes end; o.getName = function() return o.nom end; o.setName = function(n) o.nom = n end
  o.getPosition = function() return V(o.p) end; o.setPosition = function(a) o.p = V(a) end
  o.getRotation = function() return o.r end; o.setRotation = function(a) o.r = V(a); o.is_face_down = o.r.z > 90 and o.r.z < 270 end
  o.is_face_down = o.r.z > 90 and o.r.z < 270
  o.getScale = function() return o.s end; o.setScale = function(a) o.s = V(a) end
  local function b() return {center = V(o.p), size = {x = o.w * o.s.x, y = 0.02, z = o.d * o.s.z}} end
  o.getBounds = b; o.getBoundsNormalized = b; o.isDestroyed = function() return o.mort or false end; o.setLock = function(v) o.lock = v end
  o.positionToLocal = function(a) a = V(a); return {x = -(a.x - o.p.x) / o.s.x, y = 0, z = -(a.z - o.p.z) / o.s.z} end
  o.setSnapPoints = function(p) o.snap = p end; o.getSnapPoints = function() return o.snap end; o.shuffle = function() o.melange = true end; o.deal = function() end
  o.getQuantity = function() return o.cont and #o.cont or -1 end; o.getButtons = function() return {} end; o.createButton = function() end; o.editButton = function() end; o.addContextMenuItem = function() end
  o.getObjects = function() local t = {} for i, c in ipairs(o.cont) do t[i] = {guid = c.guid, gm_notes = c.notes, name = c.nom} end return t end
  o.takeObject = function(a) local c = table.remove(o.cont, 1); c.mort = false; table.insert(OBJ, c); c.setPosition(a.position); c.setRotation(a.rotation or o.r)
    if o.type == "Deck" and #o.cont == 1 then local z = o.cont[1]; z.mort = false; z.p = V(o.p); z.r = V(o.r); table.insert(OBJ, z); o.remainder = z; o.mort = true end
    onObjectLeaveContainer(o, c); return c end
  return o
end''')
def ajoute(o):
    t = o['Transform']; n = json.loads(o['GMNotes']) if o.get('GMNotes', '').startswith('{') else {}
    f = lambda c, liste: G.obj(c['GUID'], {'Deck': 'Deck', 'Card': 'Card'}.get(c['Name'], 'Bag' if 'Bag' in c['Name'] else 'Tile'), c.get('Nickname', ''), c.get('GMNotes', ''), tab([t['posX'], t['posY'], t['posZ']]), tab([t['rotX'], t['rotY'], t['rotZ']]), liste, 2.0, 2.8)
    return f(o, lua.table_from([f(c, None) for c in o['ContainedObjects']]) if 'ContainedObjects' in o else None)
for o in D['ObjectStates']:
    if o['Name'] != 'HandTrigger': lua.eval('function(o) table.insert(OBJ, o) end')(ajoute(o))
lua.execute(D['LuaScript']); G.onLoad(''); G.avance(); G.setupPlateau(); G.avance()
O = lambda: list(G.getObjects().values()); nt = lambda o: json.loads(o.notes) if o.notes.startswith('{') else {}
assert not [o for o in O() if nt(o).get('pr') == 'enfant'], 'aucun enfant distribué'
for x in (-28.69, -7.201, 14.29): next(o for o in O() if o.nom == 'Enfants').takeObject(tab({'position': [x, 2, -38.2], 'rotation': [0, 180, 0]})); G.avance()
enf = [o for o in O() if nt(o).get('pr') == 'enfant']; assert len(enf) == 3, len(enf); print('enfants posés', [(o.nom, o.p.x, o.p.z) for o in enf])
assert all(len(list(e.snap.values())) == 10 for e in enf)
E = enf[0]; sx = nt(E)['sexe']; LV, LH = 3.5 * 170 / 600, 4.9 * 190 / 840
Dk = {n: next(o for o in O() if o.nom == n) for n in ('Prestige · Parti du Gouverneur', 'Prestige · Parti de l’Intendant', 'Enfants')}
def sort(f):
    for k in list(Dk)[:2]:
        v = list(Dk[k].cont.values())
        for i, c in enumerate(v):
            if f(nt(c)):
                lua.eval('function(d, i) table.insert(d.cont, 1, table.remove(d.cont, i)) end')(Dk[k], i + 1); x = Dk[k].takeObject(tab({'position': [0, 3, -60], 'rotation': [0, 180, 0]})); G.avance(); return x
def pose(c, dx, dz, e=None):
    e = e or E; c.setPosition(tab([e.p.x + dx, 2, e.p.z + dz])); G.onObjectDrop('Red', c); G.avance()
def rel(c, e=None): e = e or E; return round((c.p.x - e.p.x), 3), round((c.p.z - e.p.z), 3)
ok = lambda pr: (lambda n: n['pr'] == pr and n.get('sexe') in (sx, 'deux'))
def eq(a, b): assert max(abs(a[0] - b[0]), abs(a[1] - b[1])) < .002, (a, b)
ti = sort(ok('titre')); pose(ti, .3, 1.5); eq(rel(ti), (0, LH))
ch = sort(ok('charge')); pose(ch, .1, .4); eq(rel(ch), (0, LH)); eq(rel(ti), (0, 2 * LH)); assert ti.p.y < ch.p.y < E.p.y
ga = sort(ok('gauche')); pose(ga, -1.3, .2); eq(rel(ga), (-LV, 0)); dr = sort(ok('droite')); pose(dr, 1.2, 0); eq(rel(dr), (LV, 0))
b = [sort(ok('bas')) for _ in range(3)]
for i, c in enumerate(b): pose(c, .2, -1 - i * LH); eq(rel(c), (0, -(i + 1) * LH))
assert b[2].p.y < b[1].p.y < b[0].p.y < E.p.y and not E.lock
faux = sort(lambda n: n['pr'] == 'bas' and n['sexe'] == {'fils': 'fille', 'fille': 'fils'}[sx]); pose(faux, 0, -1); eq(rel(faux), (0, -1)); faux.setPosition(tab([0, 2, 60]))
g2 = sort(ok('gauche')); pose(g2, -1, 0); eq(rel(g2), (-1, 0)); g2.setPosition(tab([0, 2, 60]))                     # 2e éducation : non rattachée
E.setPosition(tab([5, 2, -47])); G.onObjectDrop('Red', E); G.avance()                                              # l'enfant se déplace, la famille suit
for c, p in ((ti, (0, 2 * LH)), (ch, (0, LH)), (ga, (-LV, 0)), (dr, (LV, 0)), (b[2], (0, -3 * LH))): eq(rel(c), p)
c2 = sort(ok('charge')); pose(c2, 0, 1); eq(rel(c2), (0, 1)); eq(rel(ch), (0, LH))                   # l'ancienne Charge ne bouge pas, la nouvelle attend
ch.setPosition(tab([0, 2, 60])); G.onObjectDrop('Red', ch); G.avance(); eq(rel(c2), (0, LH)); eq(rel(ti), (0, 2 * LH)); eq(rel(ch), (0 - E.p.x, 60 - E.p.z))   # ancienne retirée à la main : la nouvelle prend sa place
pose(ch, 0, 1); eq(rel(ch), (0, 1)); c2.mort = True; G.onObjectEnterContainer(Dk['Prestige · Parti du Gouverneur'], c2); G.avance(); eq(rel(ch), (0, LH)); c2.mort = False; c2, ch = ch, c2; ch.setPosition(tab([0, 2, 60]))   # idem si elle est remise dans un paquet
b[0].setRotation(tab([0, 180, 180])); b[0].setPosition(tab([30, 2, -60])); G.onObjectDrop('Red', b[0]); G.avance(); eq(rel(b[1]), (0, -LH)); eq(rel(b[2]), (0, -2 * LH))    # retirée : les autres remontent
pose(b[0], 0, -3); eq(rel(b[0]), (0, -3 * LH)); assert b[0].is_face_down and b[0].p.y < b[2].p.y                    # carte cachée
T = G.tryObjectEnterContainer
assert not T(c2, b[1]) and not T(E, c2) and not T(enf[1], enf[2]) and T(Dk['Enfants'], E) and T(Dk['Prestige · Parti du Gouverneur'], c2)
n0 = sum(1 for _ in O()); pk = G.obj('zzzzzz', 'Deck', '', '', tab([E.p.x, 1, E.p.z - LH]), tab([0, 180, 0]), lua.table_from([b[1], b[2]]), 2., 2.8); b[1].mort = b[2].mort = True
lua.eval('function(o) table.insert(OBJ, o) end')(pk); G.onObjectEnterContainer(pk, b[2]); G.avance(); assert pk.mort; eq(rel(b[1]), (0, -LH)); eq(rel(b[2]), (0, -2 * LH))   # paquet accidentel : séparé
etat = G.onSave(); assert len(json.loads(etat)['lien']) == 7, etat; G.onLoad(etat); E.setPosition(tab([-10, 2, -47])); G.onObjectDrop('Red', E); G.avance(); eq(rel(ti), (0, 2 * LH)); eq(rel(c2), (0, LH))   # après rechargement
sn = list(G.SNG.values()); assert sum(1 for p in sn if p.tags and p.tags[1] == 'enfant') == 18 and sum(1 for p in sn if p.tags and p.tags[1] == 'possession') == 24
print('tout passe ;', len(sn), 'points d’accroche')
