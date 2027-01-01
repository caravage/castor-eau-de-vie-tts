# Cartes Bateaux et Distilleries v2 (pistes 8 et 9), dans le langage du plateau 6. Usage : cartes_parts_v2.py <matières> <sortie>
import sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import plateau as P, cartes_parts as C
from plateau_v2 import lisere
O,D=sys.argv[1:3]; d,im=P.d,P.im; I='#2A2218'; PA='url(papier_clair.png)'
CSS=P.CSS+P.ff('ASr','alegreya-sans')+P.ff('ASx','alegreya-sans').replace('latin-400','latin-ext-400')+".k{position:relative;width:600px;height:320px;overflow:hidden;border-radius:12px}"
def carte(typ,v,nom):
    nav=typ=='n'; n,x0,st=(5,262,67) if nav else (4,280,80)
    h=im('bleu2.jpg' if nav else 'or2.jpg',0,0,600)
    if v==8:
        h+=im('gn2.png' if nav else 'gd2.png',14,62,232 if nav else 232,'opacity:.9;clip-path:inset(0 0 %s 0);-webkit-mask-image:linear-gradient(90deg,#000 62%%,transparent 97%%),linear-gradient(transparent,#000 14%%);-webkit-mask-composite:source-in'%('0px'))
        if nav: h+=lisere(26,92,176,150,I,14,1.6)
        else: h+=d(50,102,128,128,f'border:1.6px solid {I};border-radius:50%')
    else:
        b=(26,92,176,150,'14px') if nav else (50,102,128,128,'50%')
        h+=d(*b[:4],f'border-radius:{b[4]};overflow:hidden;background:{PA};box-shadow:0 0 0 2px {I}',im('gn3.png' if nav else 'gd3.png',0,0,b[2]))
        e=6; h+=d(b[0]-e,b[1]-e,b[2]+2*e,b[3]+2*e,f"border:1.2px solid {I};border-radius:{'19px' if nav else '50%'}")
    h+=lisere(13,13,574,294,I,26,1.8)
    h+=d(0,24,600,46,f'font:38px/1 Fell;color:{I};white-space:nowrap',nom,'c')
    h+=d(232,80,334,1.4,f'background:{I}')
    for k in range(n):
        x=x0+k*st; h+=d(x-27,139,54,54,f'border-radius:50%;background:{PA};border:2px solid {I}')+d(x-22.5,143.5,45,45,f'border-radius:50%;border:1px solid {I}77')
        h+=d(x-24,199,48,30,f"font:26px/1 ASr,ASx;color:{I}",'1 ₶','c')
    if nav: h+=d(224,106,90,28,f"font:23px/1 FellI;color:{I}",'fondateur')
    h+=d(232,246,334,1.4,f'background:{I}')+d(232,252,334,40,f'font:27px/1 Fell;color:{I}','Armé à 5 parts.' if nav else 'Construite à 4 parts.','c')
    return f"<div class=k>{h}</div>"
if __name__=='__main__':
    C.fond((166,203,216),'bleu2.jpg'); C.fond((240,186,98),'or2.jpg')
    C.grav('DP825040.jpg',(330,60,2350,2130),'gn2.png',70,180); C.grav('DP841129.jpg',(1180,180,3000,2050),'gd2.png',35,185)
    C.grav('DP825040.jpg',(330,60,2750,2122),'gn3.png',70,185); C.grav('DP841129.jpg',(1420,230,2620,1430),'gd3.png',35,190)
    L=[(t,v,n) for v in (8,9) for t,n in (('n',"L’Aigle d’Or"),('d','Fonds-Saint-Jacques'))]
    def go(a):
        f=('bateau' if a[0]=='n' else 'distillerie')+f'_{a[1]}'; p=f'{O}/{f}.html'
        open(p,'w').write(f"<meta charset=utf-8><style>{CSS}</style>{carte(*a)}")
        P.subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir=/tmp/ch_{f}','--default-background-color=00000000','--force-device-scale-factor=2','--window-size=600,320',f'--screenshot={D}/{f}.png','file://'+p],check=True,capture_output=True); return f
    with ThreadPoolExecutor(4) as e: N=list(e.map(go,L))
    from PIL import ImageDraw,ImageFont
    W=Image.new('RGB',(2*1200+90+90,2*640+90),(58,46,38)); dr=ImageDraw.Draw(W); F=ImageFont.truetype(O+'/fell.ttf',90)
    for k,f in enumerate(N): q=Image.open(f'{D}/{f}.png').convert('RGBA'); W.paste(q,(120+1230*(k%2),30+670*(k//2)),q)
    for k in (0,1): dr.text((60,350+670*k),str(8+k),font=F,fill=(240,232,212),anchor='mm')
    W.save(f'{D}/cartes_bateaux_distilleries_prototypes_v2.jpg',quality=92)
