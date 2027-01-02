# Plaque v8 : règles du 2 janv. 2027 (plus de Prospérité, de politique qualitative ni de quart ; Dette 0 à 4 ; enchère du bail après la commande). Usage : ferme_v8.py <matières> <sortie>
import ferme_v7 as S
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
F=S.F; O,D,I,C,R,W,L0,R0=F.O,F.D,F.I,F.C,F.R,1408,F.L0,F.R0; n='ferme_proto_v8_'
d,im,t,sc,sec,rond,boite,filet=F.d,F.im,F.t,F.sc,F.sec,F.rond,F.boite,F.filet
POL=[('Prix fixe','Toutes les peaux sont achetées.'),('Quantitatif','Achat seulement s’il reste de la place<br>sur un navire en rade de Québec.'),('Commerce libre','Les marchands expédient et vendent<br>eux-mêmes, et paient un droit par peau.')]
HIV=[('Vente','peaux en France × Prix en France, +2 ₶ par peau grasse, versés à la Caisse.'),
 ('Fret','2 ₶ par place, pour les navires arrivés.'),
 ('Lettres de change','payées aux marchands.'),
 ('Profit','le fermier garde le reste.'),
 ('VP du fermier','−1 par Dette.'),
 ('Prix en France','1 carte Nouvelles de Paris.'),
 ('Faillite','si la Dette reste à 4, retournez la plaque (Compagnie). Les lettres de change de l’année ne sont pas payées.'),
 ('Enchère du bail','après la commande à La Rochelle.')]
def recto(jeu=0):
    h=F.tete('Ferme du castor')+sec(L0,160,1316,'Printemps',230)
    h+=t(L0,202,1136,'Le fermier fixe le prix du castor à Québec, de 1 à 4, et choisit sa politique d’achat.','r')
    for i,(a,b) in enumerate(POL):
        x=L0+379*i; h+=(filet(x,246,186) if i else '')+rond(x+189,280,'',34)+sc(x,322,379,a)+t(x+4,360,371,b,'r')
    h+=boite(1194,232,160,160)+sc(1172,410,204,'Domaine du Roi',25)
    y=464; dw=398; ex=L0+dw+30; ew=846-dw-30
    h+=sec(L0,y,dw,'Dette',130)+''.join(rond(L0+dw//2+(i-2)*80,y+84,i) for i in range(5))
    h+=t(L0+6,y+134,dw-6,'<b>+1</b> : la banque avance 5 ₶ quand la Caisse ne suffit pas.<br><b>−1</b> : 5 ₶ rendus à l’hiver, avant le profit. Obligatoire à 4.')
    h+=sec(ex,y,ew,'Enchère du bail',270)
    h+=t(ex,y+50,ew,"<b>Minimum</b> : Prix en France × dernière ligne entamée.<div style='height:5px'></div><b>Paiement</b> : tout de suite, en ₶ et / ou à crédit.<div style='height:5px'></div><b>VP</b> : 1 par tranche de 5 ₶ payée.<div style='height:5px'></div><b>Sans offre</b> : Ferme automatique 1 an.<div style='height:5px'></div>Videz ensuite « Castor en France ».")
    x=L0+330; y=724; h+=sec(L0,y,300,'Caisse',130)+boite(L0+9,y+56,282,202)+sec(x,y,516,'Entrepôt de Québec',330)+boite(x+9,y+140,498,118)
    h+=t(x,y+44,516,'<b>Achat</b> : lettre de change = peaux × prix du castor, +2 par peau grasse.<br><b>Automne</b> : chargez les navires en rade, 1 tuile par place.')
    F.HIV[:]=HIV; hx=924; h+=filet(hx-22,474,520)+sec(hx,464,R0-hx,'Hiver',120)+F.liste(hx,516,R0-hx,HIV).replace('margin-bottom:7px','margin-bottom:14px')
    if jeu:
        pn=lambda x,y:im(R+'pion_prix.png',x-30,y-30,60); h+=pn(1316-76*3,78)+pn(L0+189,280)+pn(L0+dw//2-160,548)
        h+=''.join(im(R+f,x+22+126*i,863,120) for i,f in enumerate(('tile_G1_sec.png','tile_G2_sec.png')))
    return h+F.compteur(F.YB,jeu)
if __name__=='__main__':
    F.V.O=O; F.V.entrelacs(); F.noeud()
    a=Image.open(O+'/papier.png'); m=Image.new('RGB',(W,2400)); m.paste(a,(0,0)); m.paste(a.transpose(Image.FLIP_TOP_BOTTOM),(0,1200)); m.save(O+'/papier2.png')
    def go(a): F.page(a[1],n+a[0],F.HF); Image.open(f'{D}/{n}{a[0]}.png').convert('RGB').resize((2112,F.HF*3//2),Image.LANCZOS).save(f'{D}/{n}{a[0]}.jpg',quality=90)
    with ThreadPoolExecutor(3) as e: list(e.map(go,(('recto',recto()),('recto_en_jeu',recto(1)),('verso_compagnie',S.VERSO))))
