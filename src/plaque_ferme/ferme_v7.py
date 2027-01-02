# Plaque v6 : bail minimum = Prix en France x dernière ligne entamée du compteur (x1 à x5 au bout des lignes). Usage : ferme_v7.py <matières> <sortie>
import inspect
import ferme_v4 as F
from PIL import Image
O,D,I,C,W=F.O,F.D,F.I,F.C,1408; F.HF=1776; n='ferme_proto_v7_'
VERSO=F.verso()   # compteur sans multiplicateur : plus de bail côté Compagnie
assert F.HIV[3][0]=='Bail'; F.HIV[3]=('Bail','montant de l’enchère, versé au roi.')
F.HIV[-1]=('Enchère du bail','au moins Prix en France × dernière ligne entamée du compteur. Le plus offrant devient fermier pour 1 an.')
L=inspect.getsource(F.liste); assert L.count('margin-bottom:9px')==1; exec(L.replace('margin-bottom:9px','margin-bottom:7px'),F.__dict__)
s=inspect.getsource(F.compteur)
for a,b in (('cx,cy,p,q=734,','cx,cy,p,q=642,'),("avant de la poser.'","avant de la poser.<br><b>Bail minimum = Prix en France × dernière ligne entamée.</b>'"),("    if jeu:","""    for r in range(5): h+=d(cx+5*p+2,cy+q*r+(s-58)//2,78,58,f'background:{C};border-radius:4px;box-shadow:inset 0 0 0 2px {C},inset 0 0 0 3.5px #E3CDA6;font:36px AS;color:#F7F0DF',f'×{r+1}','c')
    if jeu:""")): assert s.count(a)==1,a; s=s.replace(a,b)
exec(s,F.__dict__)
if __name__=='__main__':
    F.V.O=O; F.V.entrelacs(); F.noeud()
    a=Image.open(O+'/papier.png'); m=Image.new('RGB',(W,2400)); m.paste(a,(0,0)); m.paste(a.transpose(Image.FLIP_TOP_BOTTOM),(0,1200)); m.save(O+'/papier2.png')
    for k,j in (('recto',F.recto2(0)),('recto_en_jeu',F.recto2(1)),('verso_compagnie',VERSO)): F.page(j,n+k,F.HF); Image.open(f'{D}/{n}{k}.png').convert('RGB').resize((2112,F.HF*3//2),Image.LANCZOS).save(f'{D}/{n}{k}.jpg',quality=90)
    # planche : exemple chiffré
    d=F.d; R=lambda x,y,w,h:d(x,y,w,h,'border:6px solid #C23B2A;border-radius:14px')
    z=lambda l,t,x,y,w,h:f"<div class='a' style='left:{l}px;top:{t}px;width:{w}px;height:{h}px;overflow:hidden'><img src='{D}/{n}recto_en_jeu.png' style='position:absolute;width:1408px;left:{-x}px;top:{-y}px'></div>"
    h="<div class='a' style='left:0;top:0;width:868px;height:1034px;background:#3A2E26'></div>"+d(40,20,800,50,'font:700 34px/44px T;color:#F4EFE2','Prix 5 × ligne 3 = bail minimum 15 ₶')
    h+=z(40,84,620,4,788,126)+R(40+1316-76*3-45-620,84+29,90,90)+z(40,230,620,1006,788,764)+R(40+642+640-620-4,230+1076+242+28-1006-6,90,70)
    F.page(h,n+'planche',1034,868); Image.open(f'{D}/{n}planche.png').convert('RGB').save(f'{D}/{n}planche.jpg',quality=90)
