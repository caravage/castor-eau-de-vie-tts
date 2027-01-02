# Plaque v15 VALIDÉE (v14 + règle des cartes Nouvelles de Paris) (compteur à gauche, place de la carte Nouvelles de Paris à droite, Dette 0 à 3 ; v13 : Domaine du Roi en bas à gauche, 3 politiques égales, Dette 4 rouge), VP achetés au Prix en France, sans bloc Enchère du bail : règles du 2 janv. 2027 (plus de Prospérité, de politique qualitative ni de quart ; Dette 0 à 4 ; enchère du bail après la commande). Usage : ferme_v8.py <matières> <sortie>
import ferme_v4 as F4
C0=F4.compteur
import ferme_v7 as S
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
F=S.F; O,D,I,C,R,W,L0,R0=F.O,F.D,F.I,F.C,F.R,1408,F.L0,F.R0; n='ferme_v15_'
d,im,t,sc,sec,rond,boite,filet=F.d,F.im,F.t,F.sc,F.sec,F.rond,F.boite,F.filet
POL=[('Prix fixe','Toutes les peaux sont achetées.'),('Quantitatif','Achat seulement s’il reste de la place<br>sur un navire en rade de Québec.'),('Commerce libre','Les marchands expédient et vendent<br>eux-mêmes, et paient un droit par peau.')]
HIV=[('Vente','peaux en France × Prix en France,<br>+2 ₶ par peau grasse, versés à la Caisse.'),
 ('Fret','2 ₶ par place, pour les navires arrivés.'),
 ('Lettres de change','payées aux marchands.'),
 ('Dette','rendez tout ce que la Caisse permet.'),
 ('VP du fermier','il peut en acheter, au Prix en France chacun.'),
 ('Profit','le fermier garde le reste.'),
 ('Prix en France','1 carte Nouvelles de Paris.'),
 ('Faillite','si la Dette reste à 3, retournez la plaque (Compagnie). Les lettres de change de l’année ne sont pas payées.'),
 ('Enchère du bail','après la commande à La Rochelle.')]
def bas(h,dx,jeu=0):  # compteur ramené à gauche, place de la carte (3,5 x 4,9 unités = 400 x 560 px) à droite
    h=f"<div class='a' style='left:{L0-dx}px;top:0'>{h}</div>"+sec(796,F.YB,R0-796,'Nouvelles de Paris',310)+boite(879,F.YB+64,400,560)+t(796,F.YB+658,R0-796,'Carte tirée pendant l’année : appliquez-la tout de suite.','r')
    return h+(im('carte_prix.png',879,F.YB+64,400,'border-radius:14px') if jeu else '')
C1=F.compteur; F.compteur=lambda y,jeu=0:bas(C0(y),734); VERSO=F.verso(); F.compteur=C1
def recto(jeu=0):
    h=F.tete('Ferme du castor')+sec(L0,160,1316,'Printemps',230)
    h+=t(L0,202,1316,'Le fermier fixe le prix du castor à Québec, de 1 à 4, et choisit sa politique d’achat.','r')
    for i,(a,b) in enumerate(POL):
        x=L0+439*i; h+=(filet(x,246,186) if i else '')+rond(x+219,280,'',34)+sc(x,322,438,a)+t(x+4,360,430,b,'r')
    h+=boite(714,481,160,160)+sc(692,659,204,'Domaine du Roi',25)
    y=464; dw=616
    h+=sec(L0,y,dw,'Dette',130)+''.join(rond(L0+dw//2+(i-1.5)*80,y+84,i,st='background:#B3261E;color:#fff;box-shadow:inset 0 0 0 3px #B3261E,inset 0 0 0 4px #ffffffaa' if i==3 else '') for i in range(4))
    h+=t(L0+6,y+134,dw-6,'<b>+1</b> : la banque avance 5 ₶ quand la Caisse ne suffit pas.<br><b>−1</b> : 5 ₶ rendus à l’hiver, après les lettres de change.')
    x=L0+330; y=724; h+=sec(L0,y,300,'Caisse',130)+boite(L0+9,y+56,282,202)+sec(x,y,516,'Entrepôt de Québec',330)+boite(x+9,y+140,498,118)
    h+=t(x,y+44,516,'<b>Achat</b> : lettre de change = peaux × prix du castor,<br>+2 par peau grasse.<br><b>Automne</b> : chargez les navires en rade, 1 tuile par place.')
    F.HIV[:]=HIV; hx=924; h+=filet(hx-22,474,520)+sec(hx,464,R0-hx,'Hiver',120)+F.liste(hx,516,R0-hx,HIV).replace('margin-bottom:7px','margin-bottom:10px')
    if jeu:
        pn=lambda x,y:im(R+'pion_prix.png',x-30,y-30,60); h+=pn(1316-76*3,78)+pn(L0+219,280)+pn(L0+dw//2-120,548)
        h+=''.join(im(R+f,x+22+126*i,863,120) for i,f in enumerate(('tile_G1_sec.png','tile_G2_sec.png')))
    return h+bas(F.compteur(F.YB,jeu),642,jeu)
if __name__=='__main__':
    F.V.O=O; F.V.entrelacs(); F.noeud()
    a=Image.open(O+'/papier.png'); m=Image.new('RGB',(W,2400)); m.paste(a,(0,0)); m.paste(a.transpose(Image.FLIP_TOP_BOTTOM),(0,1200)); m.save(O+'/papier2.png')
    def go(a): F.page(a[1],n+a[0],F.HF); Image.open(f'{D}/{n}{a[0]}.png').convert('RGB').resize((2112,F.HF*3//2),Image.LANCZOS).save(f'{D}/{n}{a[0]}.jpg',quality=90)
    with ThreadPoolExecutor(3) as e: list(e.map(go,(('recto',recto()),('recto_en_jeu',recto(1)),('verso_compagnie',VERSO))))
