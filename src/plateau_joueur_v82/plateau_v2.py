# Plateau de joueur v2 : liseré à la couleur de la famille, filets fins, sans ronds de canots. Usage : plateau_v2.py <matières> <sortie>
import sys, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter
import plateau as P
O,D=sys.argv[1:3]; d,im=P.d,P.im; I='#2A2218'
J=[('Le Moyne','#A8322A'),('Gamelin','#2F5E8E'),('Couagne','#4E7A2C')]
SX=[56,504,952]; SY,SW,SH=222,400,554; L0,R0=46,1362
def entrelacs():
    g=np.asarray(Image.open(__file__.rsplit('/',1)[0]+'/met_735835_entrelacs.jpg').convert('L').crop((600,760,3200,1700)).filter(ImageFilter.GaussianBlur(3)).resize((1040,376),Image.LANCZOS)).astype(float)
    f=np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(14))).astype(float); a=np.clip((f-g-12)/34,0,1)*255
    for k,(_,c) in enumerate(J):
        o=np.zeros(g.shape+(4,),np.uint8); o[...,:3]=[int(c[i:i+2],16) for i in (1,3,5)]; o[...,3]=a; Image.fromarray(o).save(f'{O}/noeud{k}.png')
def lisere(x,y,w,h,c,r,e,int_=True):
    # filet fermé, coins rentrants avec une boucle de plume
    def coin(tx,ty,sx,sy): return f"<g transform='translate({tx} {ty}) scale({sx*r/40} {sy*r/40})'><path d='M40 0 C14 0 20 26 32 20 C42 13 26 4 16 16 C4 26 13 42 20 32 C26 20 0 14 0 40' fill='none' stroke='{c}' stroke-width='{e*40/r}' stroke-linecap='round'/><circle cx='9' cy='9' r='{3.4}' fill='{c}'/></g>"
    s=f"<path d='M{r} 0H{w-r}M{w} {r}V{h-r}M{w-r} {h}H{r}M0 {h-r}V{r}' stroke='{c}' stroke-width='{e}' fill='none'/>"+coin(0,0,1,1)+coin(w,0,-1,1)+coin(w,h,-1,-1)+coin(0,h,1,-1)
    return f"<svg class='a' style='left:{x-6}px;top:{y-6}px' width='{w+12}' height='{h+12}' viewBox='-6 -6 {w+12} {h+12}'>{s}</svg>"
def titre(y,t,c): return d(L0,y+20,458,2,f'background:{c}')+d(R0-458,y+20,458,2,f'background:{c}')+d(504,y,400,44,f'font:27px/1 Main;color:{I};white-space:nowrap',t,'c')
def plat(k,v,jeu):
    n,c=J[k]; h=lisere(18,18,1372,1164,c,46,3)
    h+=f"<div class='a' style='left:66px;top:42px;text-align:center'><div style='font:66px/70px Fell;color:{I};white-space:nowrap'>Famille {n}</div><img src='noeud{k}.png' style='width:200px;display:block;margin:0 auto'></div>"
    h+=d(672,62,130,40,f'font:33px/1 FellI;color:{I};text-align:right','Soupçon')
    for i in range(7):
        x=1316-76*(6-i); h+=d(x-36,42,72,72,f'border:2.5px solid {I};border-radius:50%;background:#F7F5EE;box-shadow:inset 0 0 0 3px #F7F5EE,inset 0 0 0 4px {I}88;font:33px Fell;color:{I}bb',i,'c')
        h+=d(x-17,120,34,46,"background:#5A2A4A;border-radius:4px;box-shadow:inset 0 0 0 2px #5A2A4A,inset 0 0 0 3.5px #C9A9BC;font:28px AS;color:#F4EBD6",(i+1)//2,'c')
    h+=titre(166,'Société de traite',c)
    for i,x in enumerate(SX):
        if v==7: h+=d(x,SY,SW,SH,'background:url(papier_clair.png);box-shadow:0 1px 5px rgba(60,50,35,.35)')+P.texte(i,x+6,SY+30,SW-12,SH-60,.5)
        else: h+=d(x,SY,SW,SH,'background:rgba(250,248,241,.5)')
        h+=lisere(x-9,SY-9,SW+18,SH+18,c,30,2)   # case = carte Rivière / Associé du module : 3,5 x 4,85 unités = 400 x 554 px
        if jeu: h+=im(f'c{i}.jpg',x,SY,SW)
    h+=titre(791,'Entrepôt à Québec',c)
    for i,t in enumerate(('Cargaisons','Canots','Fourrures','Capital')):
        x=L0+329*i; h+=(d(x,846,2,310,f'background:{c}') if i else '')+d(x,842,329,40,f'font:33px/1 SC;color:{c if i==3 else I};text-align:center',t)
    h+=P.compte(L0+329*3+30,890,262,'font:27px/32px FellI',32,I,c)
    return h
if __name__=='__main__':
    entrelacs(); L=[(0,6,0),(1,6,0),(2,6,0),(0,6,1)]; nom=lambda a:f"v2_plateau{a[1]}_{['rouge','bleu','vert'][a[0]]}{'_en_jeu' if a[2] else ''}"
    with ThreadPoolExecutor(6) as e: list(e.map(lambda a:P.page(plat(*a),nom(a)),L))
    W=Image.new('RGB',(2*1408+90,2*1200+90),(58,46,38))
    for n,a in enumerate(L):
        q=Image.open(f'{D}/{nom(a)}.png').convert('RGBA').resize((1408,1200),Image.LANCZOS); W.paste(q,(30+1438*(n%2),30+1230*(n//2)),q)
    W.save(f'{D}/plateau6_trois_familles_v3.jpg',quality=90)
