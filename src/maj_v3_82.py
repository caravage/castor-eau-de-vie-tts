# v3.82 (1er janv. 2027) : plateaux de joueur refaits (papier des gravures, liseré de couleur, 3 emplacements de société, largeur 12,32 au lieu de 16,275) ;
# cartes Navire sur fond bleu clair et Distillerie sur fond jaune orangé, emplacements à la taille des jetons ; les jetons Distillerie s'accrochent (Snap) ;
# points d'accroche attachés recalculés une fois toutes les pièces chargées. Images : src/plateau_joueur_v82/. À lancer sur le JSON de v3.81.
import json
F='Castor_et_eau-de-vie.json'; d=json.load(open(F,encoding='utf-8')); O=d['ObjectStates']; L=d['LuaScript']
assert d['SaveName'].endswith('v3.81'); J=lambda x: json.dumps(x,ensure_ascii=False)
U='https://raw.githubusercontent.com/caravage/castor-eau-de-vie-tts/main/img/v18/'
def image(o,f):
    for k in ('ImageURL','ImageSecondaryURL'):
        if o['CustomImage'].get(k): o['CustomImage'][k]=U+f
def place(o,x=None,z=None,**kw):   # GMNotes et Transform ensemble (le Lua replace tout d'après les GMNotes)
    n=json.loads(o['GMNotes']); t=o['Transform']
    if x is not None: n['x']=round(x,3); t['posX']=n['x']
    if z is not None: n['z']=round(z,3); t['posZ']=n['z']
    n.update(kw); o['GMNotes']=J(n)
N={}
for o in O: N.setdefault(o.get('Nickname') or '',o)
# Plateaux de joueur : 1408 x 1200 px à 114,2857 px par unité
PX=1860/16.275; X=lambda px:(px-704)/PX; Z=lambda py:(600-py)/PX
CX={'rouge':-20.86,'bleu':.629,'vert':22.12}; CZ=-27.825
SN=[[round(X(x),3),round(Z(222+277),3),1] for x in (256,704,1152)]+[[round(X(1316-76*(6-i)),3),round(Z(78),3),0] for i in range(7)]
for k,(c,x) in enumerate(CX.items()):
    o=N[f'Plateau du joueur {c}']; image(o,f'pmat_v82_{k}.jpg'); w=round(1408/PX,3); place(o,w=w,d=10.5,snapw=SN); o['Transform'].update(scaleX=w/2,scaleZ=w/2)
    place(N[f'Soupçon {c}'],x+X(860),CZ+Z(78))
    for n,px,py in ((f'Entrepôt · Marchandises ({c})',138,1012),(f'Entrepôt · Eau-de-vie ({c})',282,1012),(f'Entrepôt · Fourrures ({c})',868,1012),(f'Capital circulant {c}',1172,1092)): place(N[n],x+X(px),CZ+Z(py))
    for n,dx in ((f'Marchandises {c}',-5.46),(f'Eau-de-vie {c}',-3.87),(f'Grand canot {c}',-1.58),(f'Moyen canot {c}',1.135),(f'Petit canot (coureurs des bois) {c}',3.12),(f'Pion {c}',4.6),(f'Parts {c}',5.75),
                 (f'Expéditions · Grand canot ({c})',8.12),(f'Expéditions · Moyen canot ({c})',8.12),(f'Expéditions · Coureurs des bois ({c})',8.12)): place(N[n],x+dx)
    for p in N[f'Parts {c}']['ContainedObjects']: 
        m=json.loads(p['GMNotes']); m['x']=round(x+5.75,3); p['GMNotes']=J(m)
# Cartes et jetons Navire / Distillerie : centre de l'emplacement = point d'accroche = place de départ du jeton
def parts(nom,i,typ):
    c=N[f'Carte de {typ} · {nom}']; j=N[('Navire · ' if typ=='navire' else 'Distillerie · ')+nom]; image(c,f'carte_{typ}82_{i}.jpg')
    K=600/4.2; cx,cy=114,(167 if typ=='navire' else 166); xs=[262+67*k for k in range(5)] if typ=='navire' else [280+80*k for k in range(4)]
    s=[[round((cx-300)/K,3),round((160-cy)/K,3),1]]+[[round((q-300)/K,3),round((160-166)/K,3),0] for q in xs]; place(c,snapw=s)
    b=json.loads(c['GMNotes'])
    for t in [j]+list((j.get('States') or {}).values()): place(t,b['x']+s[0][0],b['z']+s[0][1]); t['Snap']=True
for i,n in enumerate(['L’Aigle d’Or','Le Courageux','Le Jardin de Hollande','Le Saint-Jean-Baptiste','La Famille','Le Vieux Siméon'],1): parts(n,i,'navire')
for i,n in enumerate(['Fonds-Saint-Jacques','La Lise','Petit-Goâve','Saint-Louis'],1): parts(n,i,'distillerie')
def lua(a,b):
    global L; assert L.count(a)==1,a; L=L.replace(a,b)
lua('local SOUP0, SOUPAS = 0.753, 0.910','local SOUP0, SOUPAS = 1.365, 0.665')
A='Wait.time(function() menus(); majCapital(); snapsTous(); snapsW() end, 4)'
lua(A,A+'\nWait.condition(function() Wait.time(snapsW, 4) end, allLoaded, 60, function() snapsW() end)   -- images lentes : points d’accroche reposés après la mise à l’échelle')
d['LuaScript']=L; s=J(d); s=json.dumps(d,ensure_ascii=False,indent=2).replace('eau-de-vie v3.81','eau-de-vie v3.82')
for x in ('pmat_v80','carte_navire53','carte_distillerie53','v3.81"'): assert x not in s,x
open(F,'w',encoding='utf-8').write(s)
