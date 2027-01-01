-- Familles (v3.81) : les cartes Prestige se glissent sous la carte Enfant, seul leur bandeau dépasse. Gauche : Éducation ; haut : Charge puis Titre de noblesse ;
-- droite : Mariage ou vœux ; bas : Faits d'éclat. LIEN[carte] = {e = enfant, k = ordre d'arrivée} ; les cartes suivent l'enfant quand on le déplace.
local LV, LH = 3.5 * 170 / 600, 4.9 * 190 / 840   -- largeur des bandeaux (côtés, haut et bas)
local function fam(o)
  if not o or o.isDestroyed() or o.type ~= "Card" then return end
  local n = notes(o)
  if n and n.pr then return n end
end
local function enfants()
  local t = {}
  for _, o in ipairs(getObjects()) do local n = fam(o) if n and n.pr == "enfant" and not o.is_face_down then table.insert(t, {o, n}) end end
  return t
end
local function sol(p)   -- hauteur de la table (ou du plateau) sous la famille, sans compter les cartes
  local y
  pcall(function()
    for _, h in ipairs(Physics.cast({origin = {p.x, 12, p.z}, direction = {0, -1, 0}, type = 1, max_distance = 14})) do
      local t = h.hit_object and h.hit_object.type
      if t ~= "Card" and t ~= "Deck" and t ~= "Hand" and (not y or h.point.y > y) then y = h.point.y end
    end
  end)
  return y or 1
end
local function membres(e, sauf)
  local m = {gauche = {}, droite = {}, charge = {}, titre = {}, bas = {}}
  for g, l in pairs(LIEN) do
    if l.e == e.guid and g ~= sauf then
      local c = getObjectFromGUID(g); local n = fam(c)
      if not n or not m[n.pr] then LIEN[g] = nil else table.insert(m[n.pr], {c, l.k}) end
    end
  end
  table.sort(m.bas, function(a, b) return a[2] < b[2] end)
  return m
end
local function range(e)   -- remet toute la famille en place, bien droite, l'enfant au-dessus
  if not fam(e) or e.held_by_color then return end
  local m, L, top = membres(e), {}, 0
  local function pose(c, dx, dz, niv)
    if c.held_by_color then return end
    table.insert(L, {c, dx, dz, niv}); top = math.max(top, niv + 1)
  end
  for i, v in ipairs(m.bas) do pose(v[1], 0, -i * LH, #m.bas - i) end
  for _, v in ipairs(m.titre) do pose(v[1], 0, (#m.charge > 0 and 2 or 1) * LH, 0) end
  for _, v in ipairs(m.charge) do pose(v[1], 0, LH, #m.titre) end
  for _, v in ipairs(m.gauche) do pose(v[1], -LV, 0, 0) end
  for _, v in ipairs(m.droite) do pose(v[1], LV, 0, 0) end
  if #L == 0 then return end
  table.insert(L, {e, 0, 0, top})
  local p = e.getPosition(); local y = sol(p)
  local ep = math.max(0.01, math.min(0.25, e.getBoundsNormalized().size.y)) + 0.003
  for _, v in ipairs(L) do
    v[1].setLock(true)
    v[1].setRotation({0, 180, v[1].is_face_down and 180 or 0})
    v[1].setPosition({p.x + v[2] * F, y + (v[4] + 0.5) * ep, p.z + v[3] * F})
  end
  Wait.time(function() for _, v in ipairs(L) do if not v[1].isDestroyed() then v[1].setLock(false) end end end, 0.3)
end
local function cible(c, n)   -- l'enfant sur lequel, ou à côté duquel, la carte est posée
  local p, best, bd = c.getPosition(), nil, 1e9
  for _, v in ipairs(enfants()) do
    local e, ne = v[1], v[2]
    if (n.sexe == "deux" or n.sexe == ne.sexe) and not e.held_by_color then
      local q = e.getPosition(); local dx, dz = (p.x - q.x) / F, (p.z - q.z) / F
      local P = {}
      if n.pr == "gauche" then P = {{-LV, 0}} elseif n.pr == "droite" then P = {{LV, 0}}
      elseif n.pr == "bas" then for i = 1, #membres(e, c.guid).bas + 1 do P[i] = {0, -i * LH} end
      else P = {{0, LH}, {0, 2 * LH}} end
      local pres = math.abs(dx) < 1.75 and math.abs(dz) < 2.45
      for _, s in ipairs(P) do if (dx - s[1]) ^ 2 + (dz - s[2]) ^ 2 < 1.2 then pres = true end end
      local d = dx * dx + dz * dz
      if pres and d < bd then best, bd = e, d end
    end
  end
  return best
end
local function enfantDe(c) local l = LIEN[c.guid] return l and getObjectFromGUID(l.e) end
local traite
local function reprend(e, pr)   -- la place se libère : la carte du même côté déjà posée sur l'enfant la prend
  if not fam(e) or pr == "bas" then return end
  for _, o in ipairs(getObjects()) do
    local n = fam(o)
    if n and n.pr == pr and not LIEN[o.guid] and not o.held_by_color and cible(o, n) == e then traite(o) return end
  end
end
function traite(c)   -- une carte Enfant ou Prestige vient d'être posée
  local n = fam(c)
  if not n or c.held_by_color then return end
  if n.pr == "enfant" then range(c) return end
  if n.pr == "possession" then return end
  local avant, e = enfantDe(c), cible(c, n)
  if e then
    local pris = membres(e, c.guid)[n.pr]
    if n.pr ~= "bas" and pris[1] then e = nil end   -- côté déjà pris : la carte n'est pas rattachée
  end
  if not e then LIEN[c.guid] = nil
  elseif not (avant and avant.guid == e.guid) then NK = NK + 1; LIEN[c.guid] = {e = e.guid, k = NK} end
  if avant and avant ~= e then range(avant); reprend(avant, n.pr) end
  if e then range(e) end
end
local function snapsFam(o)   -- points d'accroche attachés à la carte Enfant : ils se déplacent avec elle
  local n = fam(o)
  if not n or n.pr ~= "enfant" then return end
  local b, sp = o.getBounds(), {}
  local function pt(dx, dz, t)
    table.insert(sp, {position = o.positionToLocal({b.center.x + dx * F, b.center.y, b.center.z + dz * F}), rotation = {0, 0, 0}, rotation_snap = true, tags = {t .. " " .. n.sexe}})
  end
  pt(-LV, 0, "gauche"); pt(LV, 0, "droite"); pt(0, LH, "haut"); pt(0, 2 * LH, "haut")
  for i = 1, 6 do pt(0, -i * LH, "bas") end
  pcall(function() o.setSnapPoints(sp) end)
end
function onObjectDrop(_, o)
  if fam(o) then Wait.time(function() if not o.isDestroyed() then traite(o) end end, 0.4) end
end
-- Deux cartes d'une même famille (ou deux possessions) ne doivent pas former un paquet.
local function zoneFamilles(o) return o.getPosition().z < -33.5 * F end
function tryObjectEnterContainer(c, o)
  local a, b = fam(c), fam(o)
  if not (a and b) then return true end
  if a.pr == "enfant" then return b.pr == "enfant" and c.is_face_down end
  if b.pr == "enfant" then return false end
  return not (LIEN[c.guid] or cible(o, b) or zoneFamilles(c))
end
local SEPARE = {}
local function separe(c)   -- secours : si le jeu a quand même fait un paquet de 2 cartes, on les sépare
  if c.isDestroyed() or SEPARE[c.guid] or c.type ~= "Deck" or c.getName() ~= "" or c.getQuantity() ~= 2 then return end
  local lie = false
  for _, i in ipairs(c.getObjects()) do
    local ok, n = pcall(JSON.decode, i.gm_notes or "")
    if not (ok and type(n) == "table" and n.pr) then return end
    if LIEN[i.guid] or zoneFamilles(c) then lie = true end
  end
  if not lie then return end
  SEPARE[c.guid] = true
  local p = c.getPosition()
  local a = c.takeObject({position = {p.x, p.y + 2, p.z}, smooth = false})
  local b = c.remainder
  for i, x in ipairs({a, b}) do
    if x then
      x.setLock(true)
      Wait.condition(function() if x.isDestroyed() then return end
        if fam(x).pr == "possession" then x.setPosition({p.x, p.y + 0.1 * i, p.z + (i - 1) * LH * F}) end
        x.setLock(false); traite(x) end, function() return x.isDestroyed() or not x.spawning end, 5)
    end
  end
end
local entreeAvant, sortieAvant = onObjectEnterContainer, onObjectLeaveContainer
function onObjectEnterContainer(c, o)
  if entreeAvant then entreeAvant(c, o) end
  if c.type == "Deck" and c.getName() == "" then Wait.frames(function() pcall(separe, c) end, 3)
  else   -- carte défaussée, ou enfant mort remis dans son paquet : plus aucun lien
    local n, e = notes(o), enfantDe(o)
    LIEN[o.guid] = nil
    if e and n and n.pr then Wait.time(function() range(e); reprend(e, n.pr) end, 0.2) end
    for g, l in pairs(LIEN) do if l.e == o.guid then LIEN[g] = nil end end
  end
end
function onObjectLeaveContainer(c, o)
  if sortieAvant then sortieAvant(c, o) end
  Wait.condition(function() Wait.time(function() pcall(snapsFam, o) end, 0.8) end, function() return o.isDestroyed() or not o.spawning end, 10)
end
Wait.time(function() for _, v in ipairs(enfants()) do snapsFam(v[1]) end end, 4)

