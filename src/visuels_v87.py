# v3.87 : aide Printemps / Hiver, zone détruite = marqueur Ravagé retourné (T, question 97). Lancer depuis la racine du dépôt.
import sys
from PIL import Image
sys.path.insert(0, 'src')
from visuels_v80 import chrome, A, V
chrome(A + 'aide_verso.html', V + 'aide_b_v87.png', 1600, 1600, 2)
Image.open(V + 'aide_b_v87.png').convert('RGB').save(V + 'aide_b_v87.png')
# Cartes Expédition des coureurs des bois sans la place du jeton (question 99) : seules les 3 cases « coureurs » des planches exp53 sont redessinées.
import re
src = open('src/expeditions_v5.py', encoding='utf-8').read().split('P=[(')[0]
src = re.sub(r"<div style='display:flex;align-items:center'>\{cadre\(SL,SL,'Coureur<br>des bois'\)\}</div>", '', src)
N = {}; exec(src, N); assert 'cadre(SL,SL,\'Coureur' not in src
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox']); pg = b.new_page(viewport={'width': 1050, 'height': 2250})
    for c, col in (('rouge', '#A8322A'), ('bleu', '#2F5E8E'), ('vert', '#4E7A2C')):
        pg.set_content(f"<html><head><meta charset='utf-8'>{N['FONT']}</head><body style='margin:0;background:transparent'>{''.join(N['card'](l, 'c', col) for l in 'ABC')}</body></html>")
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(1000); pg.screenshot(path='/tmp/exp87.png', omit_background=True)
        im = Image.open(V + f'exp53_{c}.png').convert('RGBA'); im.paste(Image.open('/tmp/exp87.png').convert('RGBA'), (2100, 0)); im.save(V + f'exp87_{c}.png')
    b.close()
# Contenant des raids iroquois (question 101) : la tuile Raid iroquois sans son chiffre.
im = Image.open(V + 'evt53_raid1_b.png').convert('RGBA'); w, h = im.size
im.paste(im.getpixel((round(w * .2), round(h * .8))), (round(w * .38), round(h * .725), round(w * .62), round(h * .94))); im.save(V + 'sac_raids_v87.png')
