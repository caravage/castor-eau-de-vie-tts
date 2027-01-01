# Matières : papier des gravures (cartes Enfants), encre des calligraphies (Met), cachets de cire.
import numpy as np, sys, os
from PIL import Image, ImageFilter, ImageDraw, ImageFont
O=sys.argv[1]; S='/mnt/project-files/cartes_enfants/sources/'; rng=np.random.default_rng(4)
H=os.path.dirname(os.path.abspath(__file__))+'/'
def flou(a,r):   # gaussien approché : 3 moyennes glissantes
    a=np.asarray(a,np.float64); k=max(1,int(round(r)))
    for ax in (0,1)*3:
        q=np.moveaxis(a,ax,0); q=np.concatenate([np.repeat(q[:1],k+1,0),q,np.repeat(q[-1:],k,0)]); c=np.cumsum(q,0); a=np.moveaxis((c[2*k+1:]-c[:-2*k-1])/(2*k+1),0,ax)
    return a
# 1. papier : morceaux vierges des gravures 72, 128, 12, 125 recousus avec fondu
P=[]
for f,b in (('72',(80,80,620,420)),('128',(160,80,520,580)),('12',(60,260,480,640)),('125',(860,240,1180,620))):
    a=np.asarray(Image.open(S+f+'.jpg').convert('RGB').crop(b)).astype(np.float32); l=np.stack([flou(a[...,i],45) for i in range(3)],2); P.append(a-l)
def papier(w,h,ton,force=1.6,grand=5):
    o=np.zeros((h+400,w+400,3),np.float32); p=np.zeros((h+400,w+400,1),np.float32); n=260; r=60
    t=np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/r,0.01,1); m=(t[:,None]*t[None,:])[...,None]
    for y in range(0,h+140,n-r):
        for x in range(0,w+140,n-r):
            a=P[rng.integers(4)]; i=rng.integers(a.shape[0]-n+1); j=rng.integers(a.shape[1]-n+1); c=a[i:i+n,j:j+n]
            if rng.random()<.5: c=c[:,::-1]
            o[y:y+n,x:x+n]+=c*m; p[y:y+n,x:x+n]+=m**2
    o=(o/np.sqrt(np.maximum(p,1e-4)))[30:30+h,30:30+w]
    b=rng.normal(size=(h//60+3,w//60+3)).astype(np.float32); g=np.asarray(Image.fromarray(b).resize((w,h),Image.BICUBIC))
    return Image.fromarray(np.clip(np.array(ton)+o*force+(flou(g,20)*grand)[...,None],0,255).astype(np.uint8))
papier(1408,1200,(229,226,216)).save(O+'/papier.png')
papier(1408,1200,(244,242,235),1.3,3).save(O+'/papier_clair.png')
# 2. encre : alpha = fond local - image
def encre(f,box,out,k=70,teinte=(42,34,24)):
    g=np.asarray(Image.open(H+f).convert('L').crop(box)).astype(np.float32)
    s=Image.fromarray(g).resize((g.shape[1]//8,g.shape[0]//8)).convert('L').filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))
    fond=np.asarray(s.resize((g.shape[1],g.shape[0]),Image.BICUBIC)).astype(np.float32)
    al=np.clip((fond-g-16)/k,0,1)*255
    im=np.zeros(g.shape+(4,),np.uint8); im[...,:3]=teinte; im[...,3]=al; im=Image.fromarray(im); im.save(O+'/'+out); print(out,im.size)
A,B='met_735585_calligraphie.jpg','met_735641_calligraphie.jpg'
encre(A,(700,880,1900,1960),'t0.png'); encre(B,(1000,960,2200,2040),'t1.png'); encre(A,(1900,880,3140,1960),'t2.png')
encre(B,(420,630,1180,1100),'boucle.png',50)
q=Image.open(O+'/boucle.png'); ImageDraw.Draw(q).polygon([(636,0),(760,0),(760,95),(690,80),(636,30)],fill=(0,0,0,0)); q.save(O+'/boucle.png')
# 3. cachets de cire aux couleurs des joueurs
def cachet(n,col,lettre):
    N=520; y,x=np.mgrid[:N,:N]-N/2; th=np.arctan2(y,x); d=np.hypot(x,y); R=205+sum(a*np.sin(k*th+f) for k,a,f in ((2,7,rng.random()*6),(3,8,rng.random()*6),(5,5,rng.random()*6),(7,3,rng.random()*6)))
    bord=np.clip((R-d)/26,0,1); h=np.sqrt(1-(1-bord)**2)*30; h-=np.clip((158-d)/10,0,1)*15
    i=Image.new('L',(N,N)); dr=ImageDraw.Draw(i); F=ImageFont.truetype(O+'/fell.ttf',210); dr.text((N/2,N/2),lettre,fill=255,font=F,anchor='mm'); dr.ellipse([N/2-140]*2+[N/2+140]*2,outline=255,width=6)
    h=h+flou(np.asarray(i).astype(np.float32),3)/255*9; h=flou(h,2.2)+flou(rng.normal(size=(N,N)),9)*9
    gy,gx=np.gradient(h); nz=1/np.sqrt(gx**2+gy**2+1); L=(-gx*-.5-gy*-.62+.6)*nz; sp=np.clip(L,0,1)**14*75
    c=np.array(col)[None,None]*(np.clip(L,0,1.2)[...,None]*1.12+.16)+sp[...,None]
    a=np.clip((R-d)/2.5,0,1)*255; Image.fromarray(np.dstack([np.clip(c,0,255),a]).astype(np.uint8)).save(f'{O}/cachet{n}.png')
for n,(c,l) in enumerate((((168,50,42),'M'),((47,94,142),'G'),((78,122,44),'C'))): cachet(n,c,l)
