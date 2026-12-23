# v3.75 : cartouches des partis (officier / missionnaire 2 ₶, une caisse par parti). Relancer d'abord build_map_html.py puis over_hd.png (README, étapes 1 et 2) ;
# seules les deux plaquettes sont recollées sur l'image en service.
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
S = 8000 / 5600; F = 2.490857; H = 'src/plateau_hd/'
ox = round(718 * S) - round(718 * S - 716 * S); oy = round(935 * S) - round(935 * S - (944 * S - 8 * F))
T = Image.open('img/v18/table_v3_73_hd.jpg').convert('RGB')
b = Image.open(H + 'base_terrain_hd.png').convert('RGBA'); o = Image.open(H + 'over_hd.png').convert('RGBA')
z = tuple(round(v * F) for v in (2010, 20, 2780, 408))
p = Image.alpha_composite(b.crop(z), o.crop(z)).convert('RGB'); T.paste(p, (z[0] + ox, z[1] + oy))
T.save('img/v18/table_v3_75_hd.jpg', quality=92, subsampling=0); print(z, ox, oy)
