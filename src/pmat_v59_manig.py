# v3.59 : sous la piste de Soupçon, nombre de cartes Manigances piochées (moitié du soupçon, arrondie au-dessus)
import subprocess, os, sys
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FS=f"{R}/src/plateau_hd/node_modules/@fontsource"
CX=[1280+82*i for i in range(7)]; CY=64
PIOCHE=[(s+1)//2 for s in range(7)]
def html(src):
    els=f"<div style='position:absolute;left:1100px;top:100px;width:745px;height:54px;background:#E6DAB6'></div>"
    for i,x in enumerate(CX):
        els+=f"<div style='position:absolute;left:{x-36}px;top:{CY-36}px;width:72px;height:72px;display:flex;align-items:center;justify-content:center;font:700 30px AS;color:#B3A787'>{i}</div>"
        els+=(f"<div style='position:absolute;left:{x-17}px;top:105px;width:34px;height:46px;box-sizing:border-box;background:#5A2A4A;border-radius:4px;"
              f"box-shadow:inset 0 0 0 2px #5A2A4A,inset 0 0 0 3.5px #C9A9BC;display:flex;align-items:center;justify-content:center;font:800 28px AS;color:#F4EBD6'>{PIOCHE[i]}</div>")
    return f"""<html><head><meta charset='utf-8'><style>
@font-face{{font-family:AS;font-weight:700;src:url(file://{FS}/alegreya-sans/files/alegreya-sans-latin-700-normal.woff2)}}
@font-face{{font-family:AS;font-weight:800;src:url(file://{FS}/alegreya-sans/files/alegreya-sans-latin-800-normal.woff2)}}
@font-face{{font-family:Fell;font-style:italic;src:url(file://{FS}/im-fell-english/files/im-fell-english-latin-400-italic.woff2)}}
</style></head><body style='margin:0'><div style='position:relative;width:1860px;height:1200px;background:url(file://{src}) no-repeat'>{els}</div></body></html>"""
for k in range(3):
    src=f"{R}/img/v18/pmat_v53_{k}.png"; h=f"/tmp/pm/p{k}.html"; open(h,'w').write(html(src))
    out=f"{R}/img/v18/pmat_v59_{k}.png"
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',
        '--default-background-color=00000000','--window-size=1860,1200',f'--screenshot={out}',f'file://{h}'],check=True,capture_output=True)
    # garder la transparence des coins d'origine
    a=Image.open(src).convert('RGBA'); b=Image.open(out).convert('RGBA'); b.putalpha(a.getchannel('A')); b.save(out)
print('ok')
