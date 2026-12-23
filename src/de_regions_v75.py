# v3.75 : dé des régions, faces lac Supérieur : picto des rapides ajouté en bas à droite (Occasion : cartes Outaouais et Saint-Laurent).
from PIL import Image, ImageDraw
A = Image.open('img/v18/cdice_zones.png').convert('RGB'); C = 2048 // 3; K = 3; D = 230
b = Image.new('RGBA', (D * K, D * K)); d = ImageDraw.Draw(b); u = D * K / 164      # repère de rapide_portage.png (164 px)
d.ellipse((0, 0, D * K - 1, D * K - 1), fill=(243, 238, 226)); d.ellipse((7 * u, 7 * u, 157 * u, 157 * u), outline=(42, 36, 24), width=round(4.5 * u))
T = (78, 142, 158); L = lambda p: [(x * u, y * u) for x, y in p]
d.polygon(L([(50, 55), (71, 42), (71, 68)]), fill=T); d.rectangle(L([(70, 51), (113, 59)])[0] + L([(70, 51), (113, 59)])[1], fill=T)
for x0, y, n in ((49, 101, 3), (61, 118, 2)):
    for k in range(n):
        x = x0 + k * 22.5; q = L([(x, y), (x + 10.5, y - 9), (x + 21, y)]); d.line(q, fill=T, width=round(4 * u), joint='curve')
        for a, c in q: r = 2 * u; d.ellipse((a - r, c - r, a + r, c + r), fill=T)
b = b.resize((D, D), Image.LANCZOS)
for col in (0, 2):                                   # faces 1 et 6, tournées de 180° dans le gabarit
    o = (col * C, 2048 - C); f = A.crop((*o, o[0] + C, o[1] + C)).rotate(180).convert('RGBA')
    f.alpha_composite(b, (C - D - 18, C - D - 18)); A.paste(f.convert('RGB').rotate(180), o)
A.save('img/v18/cdice_regions_v75.png')
