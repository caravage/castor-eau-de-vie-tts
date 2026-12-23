"""Jetons Fort français (recto / verso en péril), Fort anglais, Mission : même gabarit hexagonal que leurs sacs.
Atlas 2048 x 1024 : moitié gauche = recto, moitié droite = verso (déjà orienté pour un retournement)."""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V=R+'/img/v18/'
OUT=sys.argv[1] if len(sys.argv)>1 else V
S=1024; BL=(251,247,238); OR=(250,208,28); NO=(30,26,22); RO=(178,34,52)
src=Image.open(V+'fort_hex.png').convert('RGB')
# masque des lys : saturation (jaune sur blanc), agrandi puis reseuillé
m=ImageChops.invert(src.split()[2]).resize((S*2,S*2),Image.LANCZOS).filter(ImageFilter.GaussianBlur(5))
m=m.point(lambda v:max(0,min(255,int((v-95)*6)))).resize((S,S),Image.LANCZOS)
k=S//256
BOX=[(48,52,126,138),(130,52,208,138),(89,127,167,212)]
def lys(i):
    b=[v*k for v in BOX[i]]; z=Image.new('L',(S,S),0); z.paste(m.crop(b),b[:2])
    if i==2: # ne garder que le lys du bas
        d=ImageDraw.Draw(z); d.rectangle((0,0,S,127*k),fill=0); d.rectangle((0,0,116*k,140*k),fill=0); d.rectangle((140*k,0,S,140*k),fill=0)
    else: ImageDraw.Draw(z).rectangle((0,137*k,S,S),fill=0)
    return z
def pose(im,mask,c): im.paste(Image.new('RGB',im.size,c),(0,0),mask)
def contour(mask,e=9): return ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(3)),mask.filter(ImageFilter.MinFilter(e)))
def fissure(im,pts,c,w=17):
    rnd=random.Random(7); d=ImageDraw.Draw(im); L=[]
    for (a,b),(e,f) in zip(pts,pts[1:]):
        n=5
        for j in range(n): t=j/n; L.append((a+(e-a)*t+rnd.randint(-20,20),b+(f-b)*t+rnd.randint(-14,14)))
    L.append(pts[-1]); N=len(L)
    G=[];D=[]
    for j,(x,y) in enumerate(L):
        q=w*(1-j/(N-1))**.7+2; G.append((x-q,y-q*.3)); D.append((x+q,y+q*.3))
    d.polygon(G+D[::-1],fill=c); return L
def recto_fr():
    im=Image.new('RGB',(S,S),BL); [pose(im,lys(i),OR) for i in range(3)]; return im
def recto_uk():
    im=Image.new('RGB',(S,S),BL); d=ImageDraw.Draw(im); a=70
    d.rectangle((S//2-a,0,S//2+a,S),fill=RO); d.rectangle((0,S//2-a,S,S//2+a),fill=RO); return im
def recto_mi():
    im=Image.new('RGB',(S,S),NO); d=ImageDraw.Draw(im)
    d.rectangle((464,246,560,796),fill=BL); d.rectangle((322,384,702,480),fill=BL); return im
GR=(188,182,170); FO=(120,113,102)
def verso_A():   # un seul lys reste, les deux autres ne sont plus qu'un contour
    im=Image.new('RGB',(S,S),GR); pose(im,contour(lys(0)),FO); pose(im,contour(lys(1)),FO); pose(im,lys(2),OR); return im
def verso_B():   # lys ternis, fort fendu
    im=Image.new('RGB',(S,S),GR); [pose(im,lys(i),FO) for i in range(3)]
    fissure(im,[(590,0),(500,300),(560,560),(420,800),(330,960)],NO,26); return im
def atlas(r,v):
    a=Image.new('RGB',(2*S,S)); a.paste(r,(0,0)); a.paste(v,(S,0)); return a
def mesh(path):
    t=[(0,-.57735),(.5,-.28868),(.5,.28868),(0,.57735),(-.5,.28868),(-.5,-.28868)]; h=.11
    o=[f'v {x:.5f} {h:.5f} {z:.5f}' for x,z in t]+[f'v {x:.5f} 0.00000 {z:.5f}' for x,z in t]
    e=.985
    o+=[f'vt {(.5+x*.866*e)/2:.5f} {.5-z*.866*e:.5f}' for x,z in t]        # recto
    o+=[f'vt {.5+(.5-x*.866*e)/2:.5f} {.5-z*.866*e:.5f}' for x,z in t]     # verso, lu après retournement
    o+=['vt 0.00200 0.00200']                                              # tranche : pixel sombre du coin
    o+=['vn 0 1 0','vn 0 -1 0']
    for i in range(6):
        a,b=t[i],t[(i+1)%6]; nx,nz=(a[0]+b[0])/2,(a[1]+b[1])/2; L=math.hypot(nx,nz); o.append(f'vn {nx/L:.4f} 0 {nz/L:.4f}')
    for i in range(1,5):
        o.append(f'f 1/1/1 {i+2}/{i+2}/1 {i+1}/{i+1}/1'); o.append(f'f 7/7/2 {i+7}/{i+7}/2 {i+8}/{i+8}/2')
    for i in range(6):
        a,b=i+1,(i+1)%6+1; n=i+3
        o.append(f'f {a}/13/{n} {b}/13/{n} {b+6}/13/{n}'); o.append(f'f {a}/13/{n} {b+6}/13/{n} {a+6}/13/{n}')
    open(path,'w').write('\n'.join(o)+'\n')
def coin(a): ImageDraw.Draw(a).rectangle((0,S-14,14,S),fill=NO); return a   # hors de l'hexagone
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    choix={'A':verso_A,'B':verso_B}
    for n,f in choix.items(): coin(atlas(recto_fr(),f())).save(f'{OUT}/jeton75_fort_fr_{n}.png')
    coin(atlas(recto_uk(),recto_uk())).save(f'{OUT}/jeton75_fort_uk.png'); coin(atlas(recto_mi(),recto_mi())).save(f'{OUT}/jeton75_mission.png')
    mesh(f'{OUT}/jeton_hex_v75.obj')
