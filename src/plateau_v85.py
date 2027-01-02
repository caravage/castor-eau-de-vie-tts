# v3.85 : Prix du castor de 1 à 4 (4 cases centrées) ; partis, case 2 et ligne « Par membre » (officiers et missionnaires 3 ₶, dés d'Orange).
# Relancer d'abord, dans src/plateau_hd : build_map_html.py, build_board_html.py, puis shot2.js (README) pour over.html et board.html.
# Usage (racine) : python3 src/plateau_v85.py <over.png> <board.png> ; seules ces zones sont recollées sur l'image en service.
import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
S = 8000 / 5600; F = 2.490857; H = 'src/plateau_hd/'
ox = round(718 * S) - round(718 * S - 716 * S); oy = round(935 * S) - round(935 * S - (944 * S - 8 * F))
T = Image.open('img/v18/table_v3_79_hd.jpg').convert('RGB')
b = Image.open(H + 'base_terrain_hd.png').convert('RGBA'); o = Image.open(sys.argv[1]).convert('RGBA')
for y0, y1 in ((146, 201), (258, 302)):
    z = tuple(round(v * F) for v in (2016, y0, 2770, y1))
    T.paste(Image.alpha_composite(b.crop(z), o.crop(z)).convert('RGB'), (z[0] + ox, z[1] + oy))
B = Image.open(sys.argv[2]).convert('RGB'); MX8 = 731 + 482.6 * 8
z = tuple(round(v * S) for v in (MX8 + 8, 700, MX8 + 938, 893)); T.paste(B.crop(z), z[:2])
T.save('img/v18/table_v3_85_hd.jpg', quality=92, subsampling=0)
T.crop((5900, 820, 8000, 2500)).resize((1400, 1120)).save('/tmp/w/cr.png')
