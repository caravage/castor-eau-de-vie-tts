# Cartes Bateaux et Distilleries définitives (piste 9) : 6 + 4. Emplacements aux dimensions des jetons du module (600 px = 4,2 unités) :
# tuile navire 1,19 x 1,0413 = 170 x 149 px ; jeton distillerie 0,77 x 1,05 = 110 x 150 px. Usage : cartes_parts_v3.py <matières> <sortie img/v18>
import sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import plateau as P, cartes_parts as C, cartes_parts_v2 as V
from plateau_v2 import lisere
O,D=sys.argv[1:3]; d,im=P.d,P.im; I=V.I; PA=V.PA
NAV=[("L’Aigle d’Or",'DP825040',(330,60,2750,2188),70,185),('Le Courageux','DP825028',(1700,80,3815,1940),60,185),('Le Jardin de Hollande','DP825116',(30,60,1087,990),70,178),
     ('Le Saint-Jean-Baptiste','DP825116',(1205,480,1785,990),70,178),('La Famille','DP825039',(1600,170,3430,1780),70,200),('Le Vieux Siméon','DP832776',(70,30,960,812),70,185)]
DIS=[('Fonds-Saint-Jacques','DP841129',(1440,180,2661,1830),35,190),('La Lise','DP841129',(2500,800,3440,2070),35,190),('Petit-Goâve','DP841120',(1800,60,2920,1573),35,195),('Saint-Louis','DP841120',(2200,1000,3258,2430),35,195)]
def carte(typ,i,nom):
    nav=typ=='n'; n,x0,st=(5,262,67) if nav else (4,280,80); b=(27,90.5,174,153) if nav else (57,89,114,154)
    h=im('bleu2.jpg' if nav else 'or2.jpg',0,0,600)
    h+=d(*b,f'border-radius:12px;overflow:hidden;background:{PA};box-shadow:0 0 0 2px {I}',f"<img src='g{typ}{i}.png' style='width:100%;height:100%;object-fit:cover'>")
    h+=d(b[0]-6,b[1]-6,b[2]+12,b[3]+12,f'border:1.2px solid {I};border-radius:17px')+lisere(13,13,574,294,I,26,1.8)
    h+=d(0,24,600,46,f'font:38px/1 Fell;color:{I};white-space:nowrap',nom,'c')+d(232,80,334,1.4,f'background:{I}')
    for k in range(n):
        x=x0+k*st; h+=d(x-27,139,54,54,f'border-radius:50%;background:{PA};border:2px solid {I}')+d(x-22.5,143.5,45,45,f'border-radius:50%;border:1px solid {I}77')+d(x-24,199,48,30,f"font:26px/1 ASr,ASx;color:{I}",'1 ₶','c')
    if nav: h+=d(224,106,90,28,f"font:23px/1 FellI;color:{I}",'fondateur')
    return h+d(232,246,334,1.4,f'background:{I}')+d(232,252,334,40,f'font:27px/1 Fell;color:{I}','Armé à 5 parts.' if nav else 'Construite à 4 parts.','c')
def go(a):
    t,i,(nom,f,box,lo,hi)=a; C.grav(f+'.jpg',box,f'g{t}{i}.png',lo,hi); n=f"carte_{'navire' if t=='n' else 'distillerie'}82_{i+1}"; p=f'{O}/{n}.html'
    open(p,'w').write(f"<meta charset=utf-8><style>{V.CSS} .k{{border-radius:0}}</style><div class=k>{carte(t,i,nom)}</div>")
    P.subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir=/tmp/ch_{n}','--force-device-scale-factor=2','--window-size=600,320',f'--screenshot={O}/{n}.png','file://'+p],check=True,capture_output=True)
    Image.open(f'{O}/{n}.png').convert('RGB').save(f'{D}/{n}.jpg',quality=92); return n
if __name__=='__main__':
    C.fond((166,203,216),'bleu2.jpg'); C.fond((240,186,98),'or2.jpg')
    L=[('n',i,x) for i,x in enumerate(NAV)]+[('d',i,x) for i,x in enumerate(DIS)]
    with ThreadPoolExecutor(5) as e: N=list(e.map(go,L))
    W=Image.new('RGB',(3*600+80,4*320+100),(58,46,38))
    for k,n in enumerate(N): W.paste(Image.open(f'{D}/{n}.jpg').resize((600,320),Image.LANCZOS),(20+620*(k%3),20+340*(k//3)))
    W.save('/tmp/out/mini.png')
