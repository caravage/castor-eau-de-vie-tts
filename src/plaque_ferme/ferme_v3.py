# Plaque de la Ferme (recto, verso Compagnie) et compteur « Castor en France », style des plateaux joueur v82. Usage : ferme_v1.py <matières> <sortie>
import sys, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter
import plateau as P, plateau_v2 as V
O,D=sys.argv[1:3]; d,im,I=P.d,P.im,V.I; C='#7A4E1E'; R='/home/user/caravage/castor-eau-de-vie-tts/img/v18/'
W,HF=1408,1744; L0,R0=46,1362
CSS=P.CSS+P.ff('T','alegreya-sans')+P.ff('T','alegreya-sans','700-normal').replace('}',';font-weight:700}')+f"""
.pl{{border-radius:0!important;height:auto;background:url(papier2.png)}} .t{{font:23px/27px T;color:{I}}} .t b{{font-weight:700}} .r{{text-align:center}}"""
def t(x,y,w,s,c='',st=''): return f"<div class='a t {c}' style='left:{x}px;top:{y}px;width:{w}px;{st}'>{s}</div>"
def sc(x,y,w,s,px=23,col=I): return d(x,y,w,px+6,f'font:{px}px/1 Main;color:{col};text-align:center;white-space:nowrap',s)
def sec(x,y,w,s,tw):  # titre de section : filet, plume, filet
    a=(w-tw)/2; return d(x,y+20,a,2,f'background:{C}')+d(x+w-a,y+20,a,2,f'background:{C}')+d(x,y,w,44,f'font:27px/1 Main;color:{I};white-space:nowrap',s,'c')
def rond(x,y,n,r=36,st=''): return d(x-r,y-r,2*r,2*r,f'border:2.5px solid {I};border-radius:50%;background:#F7F5EE;box-shadow:inset 0 0 0 3px #F7F5EE,inset 0 0 0 4px {I}88;font:33px Fell;color:{I}bb;{st}',n,'c')
def boite(x,y,w,h): return d(x,y,w,h,'background:rgba(250,248,241,.5)')+V.lisere(x-9,y-9,w+18,h+18,C,30,2)
def filet(x,y,h): return d(x,y,2,h,f'background:{C}')
def noeud():
    a=np.asarray(Image.open(O+'/noeud0.png')).copy(); a[...,:3]=[int(C[i:i+2],16) for i in (1,3,5)]; Image.fromarray(a).save(O+'/noeudF.png')
def tete(nom,px=46):
    h=V.lisere(18,18,W-36,HF-36,C,46,3)
    h+=f"<div class='a' style='left:66px;top:40px;text-align:center'><div style='font:{px}px/74px Main;color:{I};white-space:nowrap'>{nom}</div><img src='noeudF.png' style='width:180px;display:block;margin:-2px auto 0'></div>"
    h+=d(1316-76*6-36-266,64,250,40,f'font:25px/1 Main;color:{I};text-align:right;white-space:nowrap','Prix en France')
    return h+''.join(rond(1316-76*(6-i),78,i+2) for i in range(7))
def liste(x,y,w,L):
    h=f"<div class='a' style='left:{x}px;top:{y}px;width:{w}px'>"
    for n,(a,b) in enumerate(L,1): h+=f"<div style='display:flex;margin-bottom:9px'><div style='font:30px/27px Fell;color:{C};width:32px;flex:none'>{n}</div><div class='t'><b>{a}</b>{' : '+b if b else ''}</div></div>"
    return h+'</div>'
POL=[('Prix fixe','Toutes les peaux sont achetées.'),('Quantitatif','Achat seulement s’il reste de la place sur un navire en rade de Québec.'),('Qualitatif','Castor gras seulement.'),('Commerce libre','Les marchands expédient et vendent eux-mêmes, et paient un droit par peau.')]
HIV=[('Vente','peaux en France × Prix en France, +2 ₶ par peau grasse, versés à la Caisse.'),
 ('Fret','2 ₶ par place, pour les navires arrivés.'),
 ('Lettres de change','payées aux marchands. Refuser 5 ₶ à un joueur : Prospérité −1.'),
 ('Bail','versé au roi.'),('Profit','le fermier garde le reste.'),
 ('Prospérité','ajustez-la, puis le fermier marque autant de VP, −1 par Dette.'),
 ('Prix en France','1 carte Nouvelles de Paris.'),('Faillite','si la Prospérité est à 0. Les lettres de change de l’année ne sont pas payées.'),('Enchère du bail','pour 1 an.')]
def recto(jeu=0):
    h=tete('Ferme du castor')
    h+=sec(L0,160,1316,'Printemps',230)
    h+=t(L0,202,1136,'Le fermier fixe le prix du castor à Québec, de 1 à 4, et choisit sa politique d’achat.','r')
    for i,(a,b) in enumerate(POL):
        x=L0+284*i; h+=(filet(x,246,186) if i else '')+rond(x+142,280,'',34)+sc(x,322,284,a)+t(x+14,360,256,b,'r')
    h+=boite(1194,232,160,160)+sc(1172,410,204,'Domaine du Roi',17)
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
def rubriques(y,L):
    return f"<div class='a' style='left:{L0}px;top:{y}px;width:640px'>"+''.join(f"<div style='font:24px/38px Main;color:{I};padding-left:16px'>{a}</div><div class='t' style='margin-bottom:{g}px'>{b}</div>" for a,b,g in L)+'</div>'
def compteur(y0,jeu=0):
    cx,cy,p,q=734,y0+54,128,121; s=115
    h=sec(cx,y0,R0-cx,'Castor en France',290)
    for n in range(1,26):
        r,k=divmod(n-1,5); f=k==4
        h+=d(cx+p*k,cy+q*r,s,s,f'border:{3 if f else 2}px solid {C if f else I+"77"};border-radius:10px;background:{"rgba(122,78,30,.16)" if f else "rgba(250,248,241,.55)"};font:{46 if f else 36}px Fell;color:{C if f else I+"99"}',n,'c')
    h+=t(cx,cy+5*q-1,628,'Tuile de 2 ou 3 peaux : sautez 1 ou 2 cases avant de la poser.','r')
    if jeu:
        n=0
        for v,g in ((1,'sec'),(1,'sec'),(2,'sec'),(1,'sec'),(1,'gras'),(2,'sec'),(1,'sec'),(3,'sec'),(1,'sec')):
            n+=v; k=n-1; h+=im(R+f'tile_G{v}_{g}.png',cx+p*(k%5)-2,cy+q*(k//5)-2,120,'filter:drop-shadow(0 2px 3px rgba(40,30,20,.5))')
    return h
YB=1022
def recto2(jeu=0):
    return recto(jeu)+compteur(YB,jeu)+sec(L0,YB,640,'Enchère du bail',290)+t(L0,YB+52,640,"""Chaque hiver, dès l’année I, les joueurs enchérissent en ₶. Le plus offrant devient fermier pour 1 an ; le fermier sortant peut réenchérir. Égalité : le plus riche l’emporte.<div style='height:9px'></div><b>Bail</b> : c’est le montant offert. Il est payé au roi à l’hiver, après les lettres de change.<div style='height:9px'></div><b>Exemple</b> : 12 peaux vendues à 4 rapportent 48 ₶. Fret 8, lettres 18, bail 15 : il reste 7 ₶ au fermier.""")+sec(L0,YB+284,640,'Sans fermier',240)+t(L0,YB+336,640,'Année I, ou si personne n’enchérit : prix fixe, prix du castor inchangé, pas de Caisse. La banque paie toutes les lettres de change. Prospérité et Dette ne bougent pas.')+sec(L0,YB+440,640,'Peaux et Caisse',290)+t(L0,YB+492,640,"""Les peaux refusées restent au marchand.<div style='height:11px'></div>Les peaux sans place à bord restent à l’Entrepôt pour l’année suivante.<div style='height:11px'></div>La lettre de change reste due même si les peaux n’arrivent pas.<div style='height:11px'></div>Le fermier peut compléter la Caisse avec ses ₶.""")
def verso(jeu=0):
    h=tete('Compagnie de la Colonie',33)+sec(L0,160,1316,'Parts de Compagnie',350)+boite(L0+9,222,1298,450)
    y=724; h+=sec(L0,y,420,'Caisse',130)+boite(L0+9,y+56,402,202)+sec(L0+450,y,866,'Entrepôt de Québec',330)+boite(L0+459,y+56,848,202)
    Q=[('Faillite','La plaque reste définitivement de ce côté : plus de fermier, plus de politique d’achat. Les lettres de change de l’année ne sont pas payées.',32),
       ('Conversion','Chaque joueur convertit en secret des parts de navire ou de distillerie en parts de Compagnie. Une part convertie est retirée : le navire ou la distillerie ne sert plus tant que ses parts ne sont pas toutes reprises.',32),
       ('Achat','Toutes les peaux sont achetées.',32),
       ('Vote','1 part = 1 vote sur le prix d’achat et sur les dividendes. Égalité : le plus gros capital.',32),
       ('Dividendes','Versés aux parts de Compagnie, au prorata.',0)]
    return h+compteur(YB)+sec(L0,YB,640,'Règles',150)+rubriques(YB+46,Q)
def page(c,f,h,W=W):
    p=f'{O}/{f}.html'; open(p,'w').write(f"<meta charset=utf-8><style>{CSS}</style><div class='pl' style='width:{W}px;height:{h}px'>{c}</div>")
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir=/tmp/ch_{f}','--force-device-scale-factor=2',f'--window-size={W},{h}',f'--screenshot={D}/{f}.png','file://'+p],check=True,capture_output=True)
if __name__=='__main__':
    V.O=O; V.entrelacs(); noeud(); a=Image.open(O+'/papier.png'); m=Image.new('RGB',(W,2400)); m.paste(a,(0,0)); m.paste(a.transpose(Image.FLIP_TOP_BOTTOM),(0,1200)); m.save(O+'/papier2.png'); N='ferme_proto_v3_'
    L=[(recto2(),N+'recto',HF),(verso(),N+'verso_compagnie',HF),(recto2(1),N+'recto_en_jeu',HF)]
    with ThreadPoolExecutor(3) as e: list(e.map(lambda a:page(*a),L))
    for _,n,_ in L: Image.open(f'{D}/{n}.png').convert('RGB').resize((W*3//2,HF*3//2),Image.LANCZOS).save(f'{D}/{n}.jpg',quality=90)
