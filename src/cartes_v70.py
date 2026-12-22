# v3.70 (22 déc. 2026) : Grands événements (gabarit de src/grands_evenements/gen_full3.py) et Nouvelles de Paris (gabarit gazette).
# Produit img/v18/deck_grand_v70.jpg (4 × 2), deck_prix_v70.jpg (5 × 2), deck_prix_v70_back.jpg. Lancer depuis la racine du dépôt.
import os,sys,re,html,subprocess
from PIL import Image
from playwright.sync_api import sync_playwright
REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GE=REPO+'/src/grands_evenements/gen_full3.py'; IM=REPO+'/src/cartes_v70_img'; OUT='/tmp/cartes_v70'; os.makedirs(OUT,exist_ok=True)
s=open(GE).read().split('CARTES = [')[0].replace("os.path.dirname(os.path.abspath(__file__))",repr(REPO+'/src/grands_evenements')); exec(s)
_ph=photo
def photo(c):
    if 'src' not in c: return _ph(c)
    return f"<div class='img' style=\"background-image:url('file://{IM}/{c['src']}');background-position:{c['pos']};transform:scale({c.get('zoom',1)});transform-origin:{c['pos']}\"></div>"
nb=lambda t:re.sub(r"(\b(?:de|à|sur|lance|perd|rapporte|retire|posez|\d)) (\d|dé|₶|VP|ou)","\\1\u00a0\\2",re.sub(r" ([;:!?»])","\u00a0\\1",t).replace('« ','«\u00a0'))
EV=[
 dict(id='incendie',f=haut,img='incendie.jpg',pos='50% 62%',h=290,fs=19.5,titre="Incendie de la basse-ville",
  fx="Chaque joueur lance 1 dé et peut acheter des dés en plus, pour 2 ₶ chacun ; il garde le meilleur. Le joueur au dé le plus bas s'endette d'autant de cases de crédit que la valeur de son dé. En cas d'égalité, tous les ex aequo perdent."),
 dict(id='lachine',f=gauche,img='lachine.jpg',pos='50% 26%',zoom=1.3,w=340,fs=22,ty=110,titre="Massacre de Lachine",
  fx="La Force iroquoise augmente de 3. Un raid frappe immédiatement la rivière des Outaouais : les canots présents sont pillés et le portage est bloqué jusqu'au printemps suivant."),
 dict(id='ordonnance',f=gauche,img='ordonnance_lisse.jpg',pos='50% 34%',zoom=1.25,w=290,ty=62,fs=19.5,titre="Ordonnance royale",
  fx="<b>Prix FR à 3 ou moins</b><br>Cette année, aucun congé n'est émis. Dans chaque région, un fort est retiré, au choix du chef du Parti du Gouverneur.<br><br><b>Prix FR à 4 ou plus</b><br>Chaque joueur peut immédiatement tirer un congé. Puis on lance le dé de région pour y ajouter un nouveau fort."),
 dict(id='paix',f=haut,img='paix',h=258,fs=21.5,titre="Grande Paix de Montréal",
  fx="La Force iroquoise retombe à 0.<br>En août, posez 2 tuiles de castor sec par joueur à Montréal ; chaque joueur peut y faire un troc et surenchérir, comme s'il y avait un canot."),
 dict(id='guerre',f=haut,img='guerre.jpg',pos='42% 28%',zoom=1.1,h=262,fs=20,titre="Guerre avec l'Angleterre",
  fx="La Force iroquoise augmente de 2 et le Ravage de 1. Un joueur pris lors d'une vente à Orange perd 2 VP. Chaque navire qui traverse lance 1 dé ; sur 1 ou 2, il est coulé et remis au chantier. La carte est remélangée."),
 dict(id='detroit',f=haut,img='x',src='c_detroit.jpg',pos='45% 40%',zoom=1.07,h=305,fs=22,titre="Fondation du Détroit",
  fx="On pose un fort au Détroit,<br>qui devient une zone de traite <img src='file://"+REPO+"/src/assets/sym_tortue_fonce.png' style='height:52px;vertical-align:middle;margin-left:4px'>"),
 dict(id='amnistie',f=gauche,img='amnistie.jpg',pos='40% 60%',zoom=1.18,w=330,ty=150,fs=23,titre="Amnistie des coureurs des bois",
  fx="Chaque joueur retire 2 points de soupçon."),
]
# --- Nouvelles de Paris : feuille de gazette imprimée, 500 x 700
CP="""*{box-sizing:border-box;margin:0;padding:0}body{width:500px;height:700px;overflow:hidden}
.p{position:absolute;inset:0;background:#F8F4E8;color:#1E1814}
.cad{position:absolute;inset:13px;border:3px solid #1E1814}.cad2{position:absolute;inset:19px;border:1px solid #1E1814}
.ti{position:absolute;left:32px;right:32px;top:28px;height:76px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'IM Fell English SC';line-height:1}
.im{position:absolute;left:20px;right:20px;top:112px;height:236px;border-top:1px solid #1E1814;border-bottom:1px solid #1E1814;overflow:hidden}
.im div{position:absolute;inset:0;background-size:cover;filter:grayscale(1) contrast(1.12) brightness(1.06);mix-blend-mode:multiply}
.md{position:absolute;left:188px;top:292px;width:124px;height:112px;background:#EFE2C3;border:3px solid #1E1814;box-shadow:inset 0 0 0 3px #EFE2C3,inset 0 0 0 4px #1E1814;text-align:center;font-family:'Alegreya Sans'}
.md .a{font-size:18px;font-weight:700;margin-top:11px;line-height:1}.md .b{font-weight:800;line-height:1;font-size:58px;margin-top:3px}.md .st{font-size:29px;margin-top:16px}
.hi{position:absolute;left:42px;right:42px;top:414px;height:98px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'IM Fell English';font-style:italic;font-size:18.5px;line-height:1.24}
.mo{position:absolute;left:20px;right:20px;bottom:20px;height:166px;border-top:1px solid #1E1814;display:flex;flex-direction:column}
.r{flex:1;display:flex;align-items:center;padding:0 16px 0 22px;font-family:'Alegreya Sans';font-weight:500;font-size:20.5px;line-height:1.12;gap:14px}.r+.r{border-top:1px solid #1E1814}
.r .x{flex:1}.r .v{width:62px;height:48px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:32px;border:2.5px solid #1E1814}.v.m{background:#1E1814;color:#F8F4E8}"""
def prix(c):
    t={-2:"<div class='a'>Prix FR</div><div class='b'>−2</div>",2:"<div class='a'>Prix FR</div><div class='b'>+2</div>",-1:"<div class='a'>Prix FR</div><div class='b'>−1</div>",1:"<div class='a'>Prix FR</div><div class='b'>+1</div>",0:"<div class='a'>Prix FR</div><div class='b st'>stable</div>"}[c['t']]
    rows=''.join(f"<div class='r'><div class='x'>{nb(a)}</div><div class='v {'m' if v<0 else ''}'>{'−1' if v<0 else '+1'}</div></div>" for a,v in c['m'])
    return (f"<div class='p'><div class='cad'></div><div class='cad2'></div><div class='ti' style='font-size:{c.get('ts',37)}px'>{c['titre']}</div>"
     f"<div class='im'><div style=\"background-image:url('file://{IM}/{c['src']}');background-position:{c['pos']};transform:scale({c.get('zoom',1)});transform-origin:{c['pos']}\"></div></div>"
     f"<div class='md'>{t}</div><div class='hi'><span>{nb(c['h'])}</span></div><div class='mo'>{c.get('pre','')}{rows}</div></div>")
PR=[
 dict(id='laine',titre="Chapeaux mêlés de laine",ts=35,src='c_vliet.jpg',pos='50% 62%',t=-1,h="Les chapeliers de Paris mêlent laine et fourrures bon marché au castor. Ils ont besoin de moins de peaux.",
  m=[("Plus de 4 tuiles par joueur en France",-1),("Moins de tuiles à Orange que de joueurs",1)]),
 dict(id='contrebande',titre="Castor de contrebande",src='c_barque.jpg',pos='50% 62%',zoom=1.07,t=-1,h="Des marchands font passer du castor gras par Orange ou par l'Acadie pour éviter le quart, puis le revendent moins cher aux chapeliers de France.",
  m=[("Guerre avec l'Angleterre en cours",1),("Aucune tuile à Orange",1)]),
 dict(id='pur',titre="Chapeaux de pur castor",src='c_castor.jpg',pos='30% 88%',zoom=1.08,t=0,h="Depuis 1612, les chapeaux de castor doivent être faits « de pur bièvre », sans vigogne, lapin ni chameau ; un arrêt de 1670 le rappelle.",
  m=[("Par paquet complet de 3 tuiles de castor gras en France",1),("Moins de 3 tuiles de castor gras en France",-1)]),
 dict(id='besoins',titre="Les chapeliers fixent<br>leurs besoins",ts=34,src='c_luyken.jpg',pos='70% 47%',zoom=1.1,t=0,h="En 1715, les chapeliers de Paris fondent leur propre compagnie et veulent limiter le castor reçu aux besoins de la chapellerie du royaume.",
  m=[("Plus de 5 tuiles par joueur en France",-1),("Moins de 3 tuiles par joueur en France",1)]),
 dict(id='russie',titre="Ventes en Russie",src='c_tsar.jpg',pos='50% 38%',zoom=1.06,t=0,h="Une partie du castor part en Russie, mais les Anglais y vendent aussi le leur, et la « laine de Moscovie » revient concurrencer le castor chez les chapeliers de France.",
  m=[("La Rivière montre plus de ▲ que de ▼",1),("La Rivière montre plus de ▼ que de ▲",-1)]),
 dict(id='conseil',titre="Le prix du castor<br>au Conseil du roi",ts=34,src='c_code.jpg',pos='30% 13%',zoom=1.12,t=0,h="Faut-il fixer le prix du castor ou rendre le commerce libre ? On craint qu'en commerce libre les chapeliers manquent de castor.",
  pre="<div class='r' style='flex:.8;justify-content:center;text-align:center'>Vote secret du Parti de l'Intendant</div>",m=[("Majorité pour la hausse",1),("Majorité contre la hausse",-1)]),
 dict(id='feutrage',titre="Nouvelle technique<br>de feutrage",ts=34,src='c_foule.jpg',pos='46% 40%',zoom=1.06,t=1,h="La consommation de castor quintuple et les chapeliers apprennent à mieux employer le castor sec.",
  m=[("Tuile Baie d'Hudson sortie cette année",1),("Plus de 3 tuiles de castor gras par joueur en France",-1)]),
 dict(id='inspection',titre="Inspection des chapeliers",ts=35,src='c_staal2.jpg',pos='50% 46%',zoom=1.04,t=1,h="Le fermier achète la ferme de la Marque des chapeaux, qui lui ouvre les ateliers des chapeliers pour y réprimer les fraudes.",
  m=[("Cette année, l'Ordonnance royale a interdit les congés",1),("Cette année, l'Ordonnance royale a donné des congés",-1)]),
 dict(id='reclament',titre="Les chapeliers<br>réclament du castor",ts=34,src='c_atelier.jpg',pos='50% 60%',t=2,h="En 1714, Paris manque de castor. Les chapeliers renvoient les deux tiers de leurs ouvriers et demandent la permission d'acheter du castor anglais.",
  m=[("Au moins 1 tuile par joueur à Orange",-1),("Au moins 1 congé de 2 ans en cours par tranche de 2 joueurs",-1)]),
 dict(id='mode',titre="Mode des petits chapeaux",ts=35,src='c_mode.jpg',pos='50% 0%',t=-2,h="Les chapeaux deviennent plus petits et plus légers. Il faut moins de castor pour les faire.",
  m=[("Prospérité de la Ferme à 3 ou 4",1),("Force iroquoise à 4 ou plus",1)]),
]
DOS=(f"<div class='p'><div class='cad'></div><div class='cad2'></div><div style='position:absolute;left:20px;right:20px;top:20px;height:236px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:\"IM Fell English SC\";font-size:66px;line-height:1.02'>Nouvelles<br>de Paris</div>"
 f"<div class='im' style='top:256px;height:424px;border-bottom:0'><div style=\"background-image:url('file://{IM}/c_quinc.jpg');background-position:62% 60%;transform:scale(1.08)\"></div></div></div>")
def main():
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files'])
        def shot(n,css,body,w,h):
            f=f'{OUT}/{n}.html'; open(f,'w').write(f"<!doctype html><meta charset=utf-8><link rel=stylesheet href='file://{FONTS}'><style>{css}</style><body>{body}</body>")
            pg=b.new_page(viewport=dict(width=w,height=h),device_scale_factor=2); pg.goto('file://'+f); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
            o=pg.evaluate("""()=>{let r=[];const q=(a)=>[...document.querySelectorAll(a)];
             const fx=q('.fx')[0]; if(fx) r.push('bas '+Math.round(fx.getBoundingClientRect().bottom));
             for(const s of ['.ti','.hi','.r']) q(s).forEach(e=>{if(e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1) r.push('DEBORDE '+s)});return r}""")
            pg.screenshot(path=f'{OUT}/{n}.png'); pg.close(); print(n,o)
        for c in EV: c['fx']=nb(c['fx']); shot('ev_'+c['id'],CSS,c['f'](c),700,500)
        for c in PR: shot('prix_'+c['id'],CP,prix(c),500,700)
        shot('prix_dos',CP,DOS,500,700); b.close()
    def pl(ns,cols,w,h,out,g=36):
        r=(len(ns)+cols-1)//cols; S=Image.new('RGB',(cols*(w+g)+g,r*(h+g)+g),'#5b5248')
        for k,n in enumerate(ns): S.paste(Image.open(f'{OUT}/{n}.png').convert('RGB').resize((w,h),Image.LANCZOS),(g+k%cols*(w+g),g+k//cols*(h+g)))
        S.save(out,quality=92)
    pl(['prix_'+c['id'] for c in PR]+['prix_dos'],4,750,1050,OUT+'/planche_prix_v7.jpg')
    pl(['ev_'+c['id'] for c in EV],3,1050,750,OUT+'/planche_evenements_v7.jpg')
def planche(ns,cols,w,h,out):   # planche TTS, cartes bord à bord
    S=Image.new('RGB',(cols*w,-(-len(ns)//cols)*h),'#E8DBBB')
    for k,n in enumerate(ns): S.paste(Image.open(f'{OUT}/{n}.png').convert('RGB').resize((w,h),Image.LANCZOS),(k%cols*w,k//cols*h))
    S.save(f'{REPO}/img/v18/{out}',quality=92)
if __name__=='__main__':
    main()
    planche(['ev_'+k for k in ('incendie','lachine','guerre','ordonnance','paix','amnistie','detroit')],4,1050,750,'deck_grand_v70.jpg')
    planche(['prix_'+c['id'] for c in PR],5,750,1050,'deck_prix_v70.jpg')
    planche(['prix_dos'],1,750,1050,'deck_prix_v70_back.jpg')
