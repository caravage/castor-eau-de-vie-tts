# Prototypes du plateau de joueur, 3 emplacements. Usage : python3 plateau.py <dossier matières> <dossier sortie>
import sys, os
from concurrent.futures import ThreadPoolExecutor
import subprocess
O,D=sys.argv[1:3]; FS='/tmp/s/f/node_modules/@fontsource/'
def ff(n,f,p='400-normal'): return f"@font-face{{font-family:{n};src:url(file://{FS}{f}/files/{f}-latin-{p}.woff2)}}"
CSS=ff('Main','meddon')+ff('Fell','im-fell-english')+ff('FellI','im-fell-english','400-italic')+ff('SC','im-fell-english-sc')+ff('AS','alegreya-sans','800-normal')+"""
*{box-sizing:border-box}body{margin:0;color:#2A2218}.a{position:absolute}.c{display:flex;align-items:center;justify-content:center}
.pl{position:relative;width:1408px;height:1200px;overflow:hidden;border-radius:10px;background:url(papier.png);box-shadow:inset 0 0 60px rgba(90,78,55,.28)}"""
J=[('Le Moyne','#8E2A22'),('Gamelin','#274F78'),('Couagne','#41661F')]
SX=[52,504,956]; SY,SW,SH=186,400,554          # emplacements : cartes 63,5 x 88 mm, même échelle que l'ancien plateau
BX=[39,377,715,1053]; BY,BW,BH=812,316,350
def d(x,y,w,h,s='',t='',c=''): return f"<div class='a {c}' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px;{s}'>{t}</div>"
def im(f,x,y,w,s=''): return f"<img class='a' src='{f}' style='left:{x}px;top:{y}px;width:{w}px;{s}'>"
def canot(n,w):
    cw=(w-24)/n; r=''.join(f"<rect x='{12+i*cw+3:.1f}' y='8' width='{cw-6:.1f}' height='18' fill='#fff' stroke='#2A2218' stroke-width='2'/>" for i in range(n))
    return f"<svg width='{w}' height='36' viewBox='0 0 {w} 36'><path d='M2 4 L{w-2} 4 L{w-12} 32 L12 32 Z' fill='#F7F3EA' stroke='#2A2218' stroke-width='3'/>{r}</svg>"
def soupcon(y,num,cercle):
    h=''
    for i in range(7):
        x=1326-76*(6-i)
        h+=d(x-36,y-36,72,72,f'border-radius:50%;{cercle};{num}',i,'c')
        h+=d(x-17,y+41,34,46,"background:#5A2A4A;border-radius:4px;box-shadow:inset 0 0 0 2px #5A2A4A,inset 0 0 0 3.5px #C9A9BC;font:28px AS;color:#F4EBD6",(i+1)//2,'c')
    return h
def sacs(y,st): return ''.join(d(BX[1]+BW/2+s*70-60,y-60,120,120,f'border-radius:50%;{st}',canot(n,w),'c') for s,n,w in ((-1,3,84),(1,5,92)))
LC=[('','livres','15 max'),('+','cargaisons','10 max'),('+','parts',''),('−','dette','')]
def compte(x,y,w,f,lh,col,trait):
    h=''.join(d(x,y+i*lh,24,lh,f,a)+d(x+26,y+i*lh,w-26,lh,f+';white-space:nowrap',b+(f" <span style='font-size:.8em'>({c})</span>" if c else '')) for i,(a,b,c) in enumerate(LC))
    return h+d(x,y+4*lh+6,w,3,f'background:{trait}')+d(x,y+4*lh+50,30,40,f'{f};font-size:38px','=')
# ---------- 1. minute de notaire, manuscrite
def encre(x,y,w,h,col='#2A2218',e=5): return d(x,y,w,h,f'border:{e}px solid {col};filter:url(#main)')+d(x+e+5,y+e+5,w-2*e-10,h-2*e-10,f'border:2px solid {col};filter:url(#main)')
MAIN="<svg width='0' height='0' style='position:absolute'><filter id='main' x='-5%' y='-5%' width='110%' height='110%'><feTurbulence baseFrequency='.007' numOctaves='2' seed='3'/><feDisplacementMap in='SourceGraphic' scale='5' xChannelSelector='R' yChannelSelector='G'/></filter><filter id='bord' x='-5%' y='-5%' width='110%' height='110%'><feTurbulence baseFrequency='.035' numOctaves='4' seed='8'/><feDisplacementMap in='SourceGraphic' scale='7'/></filter></svg>"
def texte(i,x,y,w,h,op): return d(x,y,w,h,f'opacity:{op};background:url(t{i}.png) 50% 2%/auto 49% no-repeat,url(t{(i+1)%3}.png) 50% 98%/auto 49% no-repeat;-webkit-mask-image:linear-gradient(90deg,transparent 9%,#000 15%,#000 85%,transparent 91%)')
def p1(k,jeu=False):
    n,col=J[k]; T=lambda s,c='#2A2218':f'font:{s}px/1 Main;color:{c};white-space:nowrap'
    h=im(f'cachet{k}.png',40,18,128)+d(184,38,600,80,T(39,col),'Famille '+n)+d(186,104,400,50,T(27),'Société de traite')
    h+=d(664,48,150,40,T(23)+';text-align:right','Soupçon')+soupcon(62,"font:700 32px Fell;color:#6f6550","border:2.5px solid #2A2218;background:rgba(250,248,241,.6);")
    for i,x in enumerate(SX):
        h+=d(x,SY,SW,SH,'background:rgba(250,248,241,.45)')+encre(x-13,SY-13,SW+26,SH+26)+texte(i,x+6,SY+26,SW-12,SH-50,.34)+im('boucle.png',x-38,SY-42,190)
    if jeu: h+=''.join(im(f'c{i}.jpg',x,SY,SW) for i,x in enumerate(SX))
    h+=d(44,768,800,40,T(25),'Entrepôt à Québec')
    for i,(x,t) in enumerate(zip(BX,('Cargaisons','Canots','Fourrures','Capital'))):
        c=col if i==3 else '#2A2218'
        h+=d(x,BY,BW,BH,'background:rgba(250,248,241,.45)')+encre(x,BY,BW,BH,c,4)+d(x,BY+26,BW,40,T(23,c)+';text-align:center',t)
    h+=sacs(BY+190,'border:2.5px solid #2A2218')+compte(BX[3]+28,BY+76,BW-48,'font:27px/32px FellI',32,col,'#2A2218')
    return MAIN+h
# ---------- 2. formulaire imprimé, blancs remplis à la main
def cadre(x,y,w,h,c='#2A2218'): return d(x,y,w,h,f'border:6px solid {c}')+d(x+9,y+9,w-18,h-18,f'border:1.5px solid {c}')
def p2(k,jeu=False):
    n,col=J[k]; SCf=lambda s,c='#2A2218':f'font:{s}px/1 SC;color:{c};white-space:nowrap'
    h=d(14,14,1380,1172,'border:2px solid #2A2218')+d(20,20,1368,1160,'border:6px solid #2A2218')
    h+=d(52,42,640,66,SCf(58),'Société de traite')+d(54,118,110,36,'font:30px/1 FellI','Famille')+d(160,146,470,0,'border-bottom:2.5px dotted #2A2218')+d(185,104,430,60,f'font:38px/1 Main;color:{col};white-space:nowrap',n)
    h+=d(690,58,124,40,'font:32px/1 FellI;text-align:right','Soupçon')+soupcon(76,"font:33px Fell;color:#2A2218cc","border:2px solid #2A2218;background:#F7F5EE;box-shadow:inset 0 0 0 3px #F7F5EE,inset 0 0 0 4px #2A2218")
    for i,x in enumerate(SX): h+=d(x-12,SY-6,SW+24,SH+24,'background:#F7F5EE')+cadre(x-12,SY-6,SW+24,SH+24)
    if jeu: h+=''.join(im(f'c{i}.jpg',x,SY+6,SW) for i,x in enumerate(SX))
    h+=d(40,787,1328,1.5,'background:#2A2218')+d(504,766,400,40,SCf(36)+';background:url(papier.png) -504px -766px;text-align:center','Entrepôt à Québec')
    y=BY+8; H=BH-8
    h+=d(40,y,1328,H,'border:4px solid #2A2218;background:#F7F5EE')
    for i,t in enumerate(('Cargaisons','Canots','Fourrures','Capital')):
        x=40+332*i; c=col if i==3 else '#2A2218'
        h+=(d(x,y,1.5,H,'background:#2A2218') if i else '')+d(x,y+18,332,40,SCf(32,c)+';text-align:center',t)
    h+=d(40,y+62,1328,1.5,'background:#2A2218')
    h+=''.join(d(40+332*1.5+s*72-60,y+140,120,120,'border:2px solid #2A2218;border-radius:50%',canot(m,w),'c') for s,m,w in ((-1,3,84),(1,5,92)))
    h+=compte(1060,y+72,284,'font:27px/32px FellI',32,col,'#2A2218')
    return h
# ---------- 3. liasse : un acte scellé par emplacement
def feuille(x,y,w,h,rot=0,pli=True):
    p='background-image:linear-gradient(180deg,transparent 33%,rgba(80,70,50,.20) 33.2%,rgba(255,255,255,.5) 33.9%,transparent 36%,transparent 66%,rgba(80,70,50,.20) 66.2%,rgba(255,255,255,.5) 66.9%,transparent 69%),url(papier_clair.png)' if pli else 'background:url(papier_clair.png)'
    return d(x,y,w,h,f'filter:drop-shadow(0 3px 5px rgba(50,40,25,.5));transform:rotate({rot}deg)',d(0,0,w,h,f'{p};filter:url(#bord)'))
def p3(k,jeu=False):
    n,col=J[k]; SCf=lambda s,c='#2A2218':f'font:{s}px/1 SC;color:{c};white-space:nowrap'
    h=d(52,34,700,66,SCf(60,col),'Famille '+n)+d(54,104,500,50,'font:30px/1 Main','Société de traite')
    h+=d(690,44,124,40,'font:32px/1 FellI;text-align:right','Soupçon')+soupcon(62,"font:33px Fell;color:#6f6550","border:2px solid #2A2218;background:url(papier_clair.png)")
    for i,x in enumerate(SX):
        h+=feuille(x-16,SY-12,SW+32,SH+28,(-.5,.35,-.25)[i])+texte(i,x+6,SY+20,SW-12,SH-44,.55)
        h+=im(f'cachet{k}.png',x+SW-82,SY+SH-34,96,'filter:drop-shadow(0 2px 3px rgba(40,30,20,.5))')+(im('c%d.jpg'%i,x,SY,SW) if jeu else '')
    h+=d(44,778,800,40,'font:25px/1 Main','Entrepôt à Québec')
    y=BY+18; H=BH-20
    for i,(x,t) in enumerate(zip(BX,('Cargaisons','Canots','Fourrures','Capital'))):
        c=col if i==3 else '#2A2218'
        h+=feuille(x,y,BW,H,(.3,-.3,.25,-.2)[i],False)+d(x,y+18,BW,40,SCf(33,c)+';text-align:center',t)+d(x+40,y+58,BW-80,2,f'background:{c}')
    h+=sacs(y+180,'border:2px solid #2A2218')+compte(BX[3]+26,y+66,BW-52,'font:27px/30px FellI',30,col,'#2A2218')
    return MAIN+h
def page(c,f,w=1408,h=1200):
    p=f'{O}/{f}.html'; open(p,'w').write(f"<meta charset=utf-8><style>{CSS}</style><div class='pl'>{c}</div>")
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir=/tmp/ch_{f}','--default-background-color=00000000','--force-device-scale-factor=2',f'--window-size={w},{h}',f'--screenshot={D}/{f}.png','file://'+p],check=True,capture_output=True)
if __name__=='__main__':
    from PIL import Image
    a=Image.open('/home/user/caravage/castor-eau-de-vie-tts/img/v18/deck_pers_v80.jpg')
    for i,(c,l) in enumerate(((0,0),(6,0),(3,1))): a.crop((c*500,l*700,c*500+500,l*700+700)).resize((800,1108)).save(f'{O}/c{i}.jpg',quality=92)
    N=('proto1_minute_de_notaire','proto2_formulaire_imprime','proto3_liasse_scellee'); P=(p1,p2,p3)
    L=[(P[i](0,j),N[i]+('_en_jeu' if j else '')) for j in (False,True) for i in range(3)]
    with ThreadPoolExecutor(6) as e: list(e.map(lambda a:page(*a),L))
    W=Image.new('RGB',(3*1000+80,2*852+60),(58,46,38))
    for n,(_,f) in enumerate(L):
        q=Image.open(f'{D}/{f}.png').convert('RGBA').resize((1000,852),Image.LANCZOS); W.paste(q,(20+1020*(n%3),20+872*(n//3)),q)
    W.save(f'{D}/planche_prototypes_v1.jpg',quality=90)
