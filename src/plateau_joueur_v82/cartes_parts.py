# Prototypes des cartes Bateaux (bleu clair) et Distilleries (jaune orangé). Positions des parts et de la tuile inchangées (cartes v53).
import sys, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import plateau as P
O,D=sys.argv[1:3]; FS=P.FS; G=__file__.rsplit('/',1)[0]+'/gravures/'
BLEU,OR=(146,196,217),(236,172,74)
def grav(f,box,out,lo,hi):   # gravure -> encre seule (niveaux étirés, papier transparent)
    g=np.asarray(Image.open(G+f).convert('L').crop(box).resize((1200,round(1200*(box[3]-box[1])/(box[2]-box[0]))),Image.LANCZOS)).astype(float)
    a=np.clip((hi-g)/(hi-lo),0,1)*255; im=np.zeros(g.shape+(4,),np.uint8); im[...,:3]=(28,23,18); im[...,3]=a; Image.fromarray(im).save(f'{O}/{out}'); print(out,im.shape)
def fond(ton,out):
    p=np.asarray(Image.open(O+'/papier.png').crop((0,0,1200,640))).astype(float); g=p.mean(2,keepdims=True)
    Image.fromarray(np.clip(np.array(ton)+(g-np.median(g))*1.7,0,255).astype(np.uint8)).save(f'{O}/{out}')
CSS=P.CSS+P.ff('ASb','alegreya-sans','700-normal')+P.ff('ASx','alegreya-sans','700-normal').replace('latin-700','latin-ext-700')+"""
.k{position:relative;width:600px;height:320px;overflow:hidden;border-radius:12px}"""
d,im=P.d,P.im
def carte(typ,v,nom):
    nav=typ=='n'; F='bleu.jpg' if nav else 'or.jpg'; n,x0,st=(5,262,67) if nav else (4,280,80); I='#1F1A14'; PA='url(papier_clair.png)'
    h=f"<img class=a src={F} style='left:0;top:0;width:600px'>"
    if v=='A':   # gravure sur toute la carte
        h+=im('gn.png' if nav else 'gd.png',0,40 if nav else 0,600,'opacity:%s'%(.72 if nav else .5))
    else:        # gravure à gauche, fondue dans la couleur
        h+=im('gn2.png' if nav else 'gd2.png',0,60,250 if nav else 250,'-webkit-mask-image:linear-gradient(90deg,#000 62%,transparent 96%)')
    h+=d(0,22,600,50,f'background:{PA};border-top:2px solid {I};border-bottom:2px solid {I}')+d(0,27,600,40,f'border-top:1px solid {I};border-bottom:1px solid {I}')
    h+=d(0,24,600,46,f'font:33px/1 SC;color:{I};padding-bottom:3px',nom,'c')
    if nav: h+=d(26,92,176,150,f'border:2px solid {I};border-radius:10px;background:rgba(255,255,255,{.35 if v=="A" else .22})')+d(32,98,164,138,f'border:1px dashed {I};border-radius:6px')
    else: h+=d(50,102,128,128,f'border:2px solid {I};border-radius:50%;background:rgba(255,255,255,{.35 if v=="A" else .22})')+d(57,109,114,114,f'border:1px dashed {I};border-radius:50%')
    lab='Bateau' if nav else 'Distillerie'
    if v=='A': h+=d(222,88,366,152,f'background:{PA};opacity:.0')
    for k in range(n):
        x=x0+k*st; h+=d(x-27,139,54,54,f'border-radius:50%;background:{PA};border:2px solid {I};box-shadow:0 2px 4px rgba(0,0,0,.35)')+d(x-22,144,44,44,f'border-radius:50%;border:1.2px dashed {I}99')
        h+=d(x-24,201,48,28,f"font:24px/1 ASb,ASx;color:{I};{'background:'+PA+';border-radius:5px' if v=='A' else ''}",'1 ₶','c')
    if nav: h+=d(222,103,110,28,f"font:22px/1 FellI;color:{I};{'background:'+PA+';border-radius:5px;' if v=='A' else ''}width:80px",'fondateur','c')
    t='Armé à 5 parts.' if nav else 'Construite à 4 parts.<br>Produit 4 eaux-de-vie.'
    st2=f'font:{25 if nav else 21}px/1.12 ASb;color:{I};text-align:center;'
    h+=d(232,246,334,58,st2+(f'background:{PA};border:1.5px solid {I}' if v=='A' else f'border-top:1.5px solid {I}'),t,'c')
    return f"<div class=k>{h}</div>"
if __name__=='__main__':
    fond(BLEU,'bleu.jpg'); fond(OR,'or.jpg')
    grav('DP825116.jpg',(40,120,1820,1130),'gn.png',70,178); grav('DP825040.jpg',(330,60,2350,2130),'gn2.png',70,180)
    grav('DP841129.jpg',(110,120,3440,1896),'gd.png',40,185); grav('DP841129.jpg',(1180,180,3000,2050),'gd2.png',35,185)
    L=[('n','A',"L’Aigle d’Or"),('n','B',"L’Aigle d’Or"),('d','A','Fonds-Saint-Jacques'),('d','B','Fonds-Saint-Jacques')]
    def go(a):
        f=('bateau' if a[0]=='n' else 'distillerie')+'_'+a[1]; P.CSS_=CSS; p=f'{O}/{f}.html'
        open(p,'w').write(f"<meta charset=utf-8><style>{CSS}</style>{carte(*a)}")
        P.subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir=/tmp/ch_{f}','--default-background-color=00000000','--force-device-scale-factor=2','--window-size=600,320',f'--screenshot={D}/{f}.png','file://'+p],check=True,capture_output=True); return f
    with ThreadPoolExecutor(4) as e: N=list(e.map(go,L))
    W=Image.new('RGB',(2*1200+90,2*640+90),(58,46,38))
    for k,f in enumerate(N): q=Image.open(f'{D}/{f}.png').convert('RGBA'); W.paste(q,(30+1230*(k%2),30+670*(k//2)),q)
    W.save(f'{D}/planche_bateaux_distilleries_v1.jpg',quality=92)
