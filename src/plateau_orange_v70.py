# v3.70 : plateau, « Albany » → « Orange » (étiquette du fort anglais et rappel du Parti de l'Intendant).
# over_hd.png rendu depuis over.html (README, étape 2) ; seules les deux étiquettes sont recollées sur l'image en service.
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
S = 8000 / 5600; F = 2.490857; H = 'src/plateau_hd/'
ox = round(718 * S) - round(718 * S - 716 * S); oy = round(935 * S) - round(935 * S - (944 * S - 8 * F))
T = Image.open('img/v18/table_v3_64d_hd.jpg').convert('RGB')
b = Image.open(H + 'base_terrain_hd.png').convert('RGBA'); o = Image.open(H + 'over_hd.png').convert('RGBA')
for z in ((5500, 2860, 6000, 2990), (6640, 650, 6860, 730)):
    p = Image.alpha_composite(b.crop(z), o.crop(z)).convert('RGB'); T.paste(p, (z[0] + ox, z[1] + oy))
T.save('img/v18/table_v3_70_hd.jpg', quality=92, subsampling=0)
