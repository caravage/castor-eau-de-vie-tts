# v3.75 : tuiles Tempête (+ distillerie détruite sur 1, + retour au sac à l'hiver) et Occasion (+ dé des régions, repris de Saison abondante).
from PIL import Image
V = 'img/v18/'; K = 2; BG = (242, 234, 212)
o = lambda n: Image.open(V + f'evt53_{n}.png').convert('RGBA').resize((600, 600), Image.LANCZOS)
box = lambda *b: tuple(v * K for v in b)
t = o('tempete'); bg = t.getpixel((40, 560))
titre, nuit, calme, un = t.crop(box(60, 72, 240, 137)), t.crop(box(20, 145, 282, 203)), t.crop(box(60, 204, 240, 260)), t.crop(box(176, 146, 224, 194))
t.paste(bg, box(8, 46, 292, 286))
t.alpha_composite(titre, box(60, 52)); t.alpha_composite(nuit, box(20, 119)); t.alpha_composite(calme, box(20, 231))
a = Image.open('src/assets/alambic_gravure.png').convert('RGBA'); a = a.crop(a.getbbox()); a.thumbnail((66 * K, 50 * K), Image.LANCZOS)
t.alpha_composite(a, (140 * K - a.width // 2, 202 * K - a.height // 2)); t.alpha_composite(un, box(176, 178))
# ↻ avec flocon de Baie d'Hudson, à la même place, repris en encre noire
h = o('hudson').crop(box(232, 228, 272, 272)).convert('L'); m = h.point(lambda v: max(0, min(255, round((232 - v) * 255 / 160))))
t.paste(Image.new('RGBA', m.size, (42, 34, 24, 255)), box(232, 226), m); t.save(V + 'evt75_tempete.png')
c = o('occasion'); c.alpha_composite(o('abondante').crop(box(118, 222, 182, 284)), box(118, 222)); c.save(V + 'evt75_occasion.png')
