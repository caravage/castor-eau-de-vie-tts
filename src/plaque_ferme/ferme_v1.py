# Plaque de la Ferme (recto, verso Compagnie) et compteur « Castor en France », style des plateaux joueur v82. Usage : ferme_v1.py <matières> <sortie>
import sys, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter
import plateau as P, plateau_v2 as V
O,D=sys.argv[1:3]; d,im,I=P.d,P.im,V.I; C='#7A4E1E'; R='/home/user/caravage/castor-eau-de-vie-tts/img/v18/'
W,HF,HC=1408,1046,748; L0,R0=46,1362
CSS=P.CSS+P.ff('T','alegreya-sans')+P.ff('T','alegreya-sans','700-normal').replace('}',';font-weight:700}')+f"""
.pl{{border-radius:0!important;height:auto;background-size:1408px 1200px}} .t{{font:23px/27px T;color:{I}}} .t b{{font-weight:700}} .r{{text-align:center}}"""
def t(x,y,w,s,c='',st=''): return f"<div class='a t {c}' style='left:{x}px;top:{y}px;width:{w}px;{st}'>{s}</div>"
def sc(x,y,w,s,px=31,col=I): return d(x,y,w,px+6,f'font:{px}px/1 SC;color:{col};text-align:center;white-space:nowrap',s)
def sec(x,y,w,s,tw):  # titre de section : filet, plume, filet
    a=(w-tw)/2; return d(x,y+20,a,2,f'background:{C}')+d(x+w-a,y+20,a,2,f'background:{C}')+d(x,y,w,44,f'font:27px/1 Main;color:{I};white-space:nowrap',s,'c')
def rond(x,y,n,r=36,st=''): return d(x-r,y-r,2*r,2*r,f'border:2.5px solid {I};border-radius:50%;background:#F7F5EE;box-shadow:inset 0 0 0 3px #F7F5EE,inset 0 0 0 4px {I}88;font:33px Fell;color:{I}bb;{st}',n,'c')
def boite(x,y,w,h): return d(x,y,w,h,'background:rgba(250,248,241,.5)')+V.lisere(x-9,y-9,w+18,h+18,C,30,2)
def filet(x,y,h): return d(x,y,2,h,f'background:{C}')
def noeud():
    a=np.asarray(Image.open(O+'/noeud0.png')).copy(); a[...,:3]=[int(C[i:i+2],16) for i in (1,3,5)]; Image.fromarray(a).save(O+'/noeudF.png')
def tete(nom,px=66):
    h=V.lisere(18,18,W-36,HF-36,C,46,3)
    h+=f"<div class='a' style='left:66px;top:40px;text-align:center'><div style='font:{px}px/70px Fell;color:{I};white-space:nowrap'>{nom}</div><img src='noeudF.png' style='width:180px;display:block;margin:-2px auto 0'></div>"
    h+=d(1316-76*6-36-216,62,200,40,f'font:33px/1 FellI;color:{I};text-align:right;white-space:nowrap','Prix en France')
    return h+''.join(rond(1316-76*(6-i),78,i+2) for i in range(7))
def liste(x,y,w,L):
    h=f"<div class='a' style='left:{x}px;top:{y}px;width:{w}px'>"
    for n,(a,b) in enumerate(L,1): h+=f"<div style='display:flex;margin-bottom:12px'><div style='font:30px/27px Fell;color:{C};width:32px;flex:none'>{n}</div><div class='t'><b>{a}</b>{' : '+b if b else ''}</div></div>"
    return h+'</div>'
POL=[('Prix fixe','Toutes les peaux sont achetées.'),('Quantitatif','Achat seulement s’il reste de la place sur un navire en rade de Québec.'),('Qualitatif','Castor gras seulement.'),('Commerce libre','Les marchands expédient et vendent eux-mêmes, et paient un droit par peau.')]
HIV=[('Vente','peaux en France × Prix en France, +2 ₶ par peau grasse, versés à la Caisse.'),
 ('Fret','2 ₶ par place, pour les navires arrivés.'),
 ('Lettres de change','payées aux marchands. Refuser 5 ₶ à un joueur : Prospérité −1.'),
 ('Bail','versé au roi.'),('Profit','le fermier garde le reste.'),
 ('Prospérité','ajustez-la, puis le fermier marque autant de VP, −1 par Dette.'),
 ('Prix en France','1 carte Nouvelles de Paris.'),('Enchère du bail','pour 1 an.')]
def recto(jeu=0):
    h=tete('Ferme du castor')
    h+=sec(L0,160,1316,'Printemps',230)
    h+=t(L0,202,1136,'Le fermier fixe le prix du castor à Québec, de 1 à 4, et choisit sa politique d’achat.','r')
    for i,(a,b) in enumerate(POL):
        x=L0+284*i; h+=(filet(x,246,186) if i else '')+rond(x+142,280,'',34)+sc(x,322,284,a)+t(x+14,360,256,b,'r')
    h+=boite(1194,232,160,160)+sc(1172,410,204,'Domaine du Roi',25)
    y=464
    h+=sec(L0,y,300,'Dette',120)+''.join(rond(L0+150+(i-1)*88,y+84,i) for i in range(3))
    h+=t(L0+6,y+134,292,'<b>+1</b> : la banque avance 10 ₶ quand la Caisse ne suffit pas.<br><b>−1</b> : 10 ₶ rendus à l’hiver, obligatoire à 2.')
    x=L0+330; h+=sec(x,y,516,'Prospérité',200)+''.join(rond(x+258+(i-2)*88,y+84,i) for i in range(5))
    h+=t(x+20,y+134,500,"<b>+1</b> : tout est payé, Dette à 0.<br><b>−1</b> : la banque a avancé cette année.<br><b>Mise à 0</b> : la Dette reste bloquée à 2.<br><b>À 0, faillite</b> : retournez la plaque (Compagnie).")
    y=724; h+=sec(L0,y,300,'Caisse',130)+boite(L0+9,y+56,282,202)
    h+=sec(x,y,516,'Entrepôt de Québec',330)+boite(x+9,y+140,498,122)
    h+=t(x,y+44,516,'<b>Achat</b> : lettre de change = peaux × prix du castor, +2 par peau grasse, moins 1 ₶ par tranche de 4 ₶.<br><b>Automne</b> : chargez les navires en rade, 1 tuile par place.')
    hx=924; h+=filet(hx-22,474,520)+sec(hx,464,R0-hx,'Hiver',120)+liste(hx,516,R0-hx,HIV)
    if jeu: 
        pn=lambda x,y:im(R+'pion_prix.png',x-30,y-30,60); h+=pn(1316-76*3,78)+pn(L0+142,280)+pn(L0+150-88,548)+pn(x+258-88,548)
        h+=''.join(im(R+f,x+22+124*i,865,120) for i,f in enumerate(('tile_G1_sec.png','tile_G2_sec.png')))
    return h
def verso(jeu=0):
    h=tete('Compagnie de la Colonie',50)
    h+=sec(L0,160,1316,'Parts de Compagnie',330)
    h+=boite(L0+9,222,826,450)
    x=924; h+=filet(x-22,216,778)
    Q=[('Conversion','À la faillite, chaque joueur convertit en secret des parts de navire ou de distillerie en parts de Compagnie. Une part convertie est retirée : le navire ou la distillerie ne sert plus tant que ses parts ne sont pas toutes reprises.'),
       ('Vote','1 part = 1 vote sur le prix d’achat et sur les dividendes. Égalité : le plus gros capital.'),
       ('Achat','Toutes les peaux sont achetées.'),('Dividendes','Versés aux parts de Compagnie, au prorata.')]
    h+=f"<div class='a' style='left:{x}px;top:222px;width:{R0-x}px'>"+''.join(f"<div style='font:31px/36px SC;color:{C}'>{a}</div><div class='t' style='margin-bottom:22px'>{b}</div>" for a,b in Q)+'</div>'
    y=724; h+=sec(L0,y,300,'Caisse',130)+boite(L0+9,y+56,282,202)+sec(L0+330,y,516,'Entrepôt de Québec',330)+boite(L0+339,y+56,498,202)
    return h
def compteur(jeu=0):
    h=V.lisere(18,18,W-36,HC-36,C,46,3)+sec(L0+10,34,640,'Castor en France',290)
    cx,cy,p,q=L0+14,84,128,121; s=115
    for r in range(5):
        for k in range(5):
            n=5*r+k+1; f=k==4; x=cx+p*k; y=cy+q*r
            h+=d(x,y,s,s,f'border:{3 if f else 2}px solid {C if f else I+"77"};border-radius:10px;background:{"rgba(122,78,30,.16)" if f else "rgba(250,248,241,.55)"};font:{46 if f else 36}px Fell;color:{C if f else I+"99"}',n,'c')
    h+=t(cx,cy+5*q-1,632,'Une tuile avance d’autant de cases que de peaux.','r')
    X=742; w=(R0-X-10)/7; h+=sec(X,34,R0-X,'Vente, selon le Prix en France',530)
    for c in range(7):
        for r in range(5):
            h+=d(X+w*c,cy+q*r,w,s,f'font:37px Fell;color:{I};'+('background:rgba(122,78,30,.10);' if c%2==0 else ''),(r+1)*5*(c+2),'c')
    for r in range(1,5): h+=d(X,cy+q*r-4,w*7,1.5,f'background:{C}88')
    for c in range(7): h+=d(X+w*c,cy-2,w,26,f'font:23px/26px T;font-weight:700;color:{C};text-align:center',f'× {c+2}')
    h+=t(X,cy+5*q-1,R0-X,'+2 ₶ par peau grasse','r')
    if jeu:
        n=0
        for v,g in ((1,'sec'),(1,'sec'),(2,'sec'),(1,'sec'),(1,'gras'),(2,'sec'),(1,'sec'),(3,'sec'),(1,'sec')):
            n+=v; k=n-1; h+=im(R+f'tile_G{v}_{g}.png',cx+p*(k%5)-2,cy+q*(k//5)-2,120,'filter:drop-shadow(0 2px 3px rgba(40,30,20,.5))')
    return h
def page(c,f,h):
    p=f'{O}/{f}.html'; open(p,'w').write(f"<meta charset=utf-8><style>{CSS}</style><div class='pl' style='height:{h}px'>{c}</div>")
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir=/tmp/ch_{f}','--force-device-scale-factor=2',f'--window-size={W},{h}',f'--screenshot={D}/{f}.png','file://'+p],check=True,capture_output=True)
if __name__=='__main__':
    V.O=O; V.entrelacs(); noeud(); N='ferme_proto_v1_'
    L=[(recto(),N+'recto',HF),(verso(),N+'verso_compagnie',HF),(compteur(),N+'compteur',HC),(recto(1),N+'recto_en_jeu',HF),(compteur(1),N+'compteur_en_jeu',HC)]
    with ThreadPoolExecutor(5) as e: list(e.map(lambda a:page(*a),L))
    F=lambda n:Image.open(f'{D}/{N}{n}.png').convert('RGB')
    def planche(a,b,out):
        q=[F(a),F(b)]; w=q[0].width; M=Image.new('RGB',(w+80,sum(i.height for i in q)+100),(58,46,38)); M.paste(q[0],(40,40)); M.paste(q[1],(40,60+q[0].height)); M.resize((M.width*7//10,M.height*7//10),Image.LANCZOS).save(f'{D}/{out}',quality=90)
    planche('recto_en_jeu','compteur_en_jeu',N+'planche_en_jeu.jpg'); planche('verso_compagnie','compteur',N+'planche_verso.jpg')
