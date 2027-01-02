# Bail minimum : deux options sur la plaque v4. A = 1 ₶ par peau vendue (compteur), B = 3 x Prix en France (sous la piste). Usage : ferme_v5_bail.py <matières> <sortie>
import sys
import ferme_v4 as F
from PIL import Image
O,D,I,C=F.O,F.D,F.I,F.C; d,t=F.d,F.t; H0=F.HIV[:]; pied="Tuile de 2 ou 3 peaux : sautez 1 ou 2 cases avant de la poser."
def etape(s): F.HIV[:]=H0[:-1]+[('Enchère du bail',s)]
etape('au moins 1 ₶ par peau vendue en France.'); F.HF=1776
A=F.recto2(1); assert A.count(pied)==1
A=A.replace(pied,pied+'<br><b>Bail minimum : 1 ₶ par peau, lu sur la dernière case couverte.</b>')
etape('au moins le bail minimum, sous le Prix en France.'); F.HF=1744
B=F.recto2(1)
for u,v,k in (('top:42px;width:72px','top:32px;width:72px',7),('top:62px;width:250px','top:52px;width:250px',1),('top:48px;width:60px','top:38px;width:60px',1)): assert B.count(u)==k,(u,B.count(u)); B=B.replace(u,v)
B+=d(1316-76*6-36-266,110,250,36,f'font:33px/1 FellI;color:{I};text-align:right;white-space:nowrap','Bail minimum')
for i in range(7): B+=d(1316-76*(6-i)-30,108,60,38,f'background:{C};border-radius:4px;box-shadow:inset 0 0 0 2px {C},inset 0 0 0 3.5px #E3CDA6;font:25px AS;color:#F7F0DF;white-space:nowrap',f'{3*(i+2)}&nbsp;₶','c')
n='ferme_proto_v5_bail_'
if __name__=='__main__':
    F.V.O=O; F.V.entrelacs(); F.noeud()
    a=Image.open(O+'/papier.png'); m=Image.new('RGB',(1408,2400)); m.paste(a,(0,0)); m.paste(a.transpose(Image.FLIP_TOP_BOTTOM),(0,1200)); m.save(O+'/papier2.png')
    for c,k,h in ((A,'A',1776),(B,'B',1744)):
        F.page(c,n+k,h); Image.open(f'{D}/{n}{k}.png').convert('RGB').resize((2112,h*3//2),Image.LANCZOS).save(f'{D}/{n}{k}.jpg',quality=90)
    # planche : zone utile de chaque option, même échelle, étape 9 dessous ; le rond montre l'exemple
    def z(k,x,y,w,h): return f"<div class='a' style='left:0;top:0;width:{w}px;height:{h}px;overflow:hidden'><img src='{D}/{n}{k}.png' style='position:absolute;width:1408px;left:{-x}px;top:{-y}px'></div>"
    def rep(x,y,w,h,r): return d(x,y,w,h,f'border:6px solid #C23B2A;border-radius:{r}')
    T=lambda x,s,u:d(x,24,760,50,f'font:700 36px/44px T;color:#F4EFE2',s)+d(x,72,760,40,f'font:28px/36px T;color:#F4EFE2',u)
    h="<div class='a' style='left:0;top:0;width:1620px;height:1060px;background:#3A2E26'></div>"
    h+=T(40,'A. 1 ₶ par peau vendue en France','13 peaux vendues : bail minimum 13 ₶')+T(830,'B. 3 × le Prix en France','Prix à 5 : bail minimum 15 ₶')
    h+=d(40,130,740,746,'',z('A',668,1000,740,746))+rep(40+734-668+2*128-9,130+1022+54-1000+2*121-9,133,133,'18px')
    h+=d(830,130,750,152,'',z('B',630,0,750,152))
    h+=rep(830+1316-76*3-34-630,130+105,68,44,'8px')
    h+=d(40,896,500,110,'',z('A',900,912,500,80))+d(830,306,500,110,'',z('B',900,912,500,80))
    F.page(h,n+'planche',1060,1620); Image.open(f'{D}/{n}planche.png').convert('RGB').save(f'{D}/{n}planche.jpg',quality=90)
