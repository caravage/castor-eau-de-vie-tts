# v3.70 (22 déc. 2026) : « Albany » devient « Orange », le nom français d'époque (Tardif 2020, p. 23 ; Dechêne 2008, p. 211).
# Les générateurs existants sont relancés avec les textes corrigés, puis seules les cartes concernées sont recollées
# sur les planches en service : les autres cartes restent identiques au pixel près. Lancer depuis la racine du dépôt.
import os, subprocess, sys
from PIL import Image
V = 'img/v18/'
def genere(script, remplace):
    s = open('src/' + script).read()
    for a, b in remplace:
        assert a in s, (script, a); s = s.replace(a, b)
    exec(compile(s, script, 'exec'), {'__name__': 'gen'})
def recolle(ancien, neuf, cases, cw, ch, sortie):
    A = Image.open(V + ancien).convert('RGB'); N = Image.open(neuf).convert('RGB'); assert A.size == N.size, (A.size, N.size)
    for i in cases:
        b = (i % 10 * cw, i // 10 * ch, (i % 10 + 1) * cw, (i // 10 + 1) * ch); A.paste(N.crop(b), b[:2])
    A.save(V + sortie, quality=92)
if __name__ == '__main__':
    genere('cartes_v61.py', [('cartes_v56.json', 'cartes_v68.json'), ('cartes_img_v61.json', 'cartes_img_v68.json'), ("'deck_riv_v61'", "'tmp_riv'"), ("'deck_pers_v61'", "'tmp_pers'")])
    recolle('deck_riv_v61.jpg', V + 'tmp_riv.jpg', (6, 12, 14), 500, 700, 'deck_riv_v70.jpg')
    recolle('deck_pers_v68.jpg', V + 'tmp_pers.jpg', (14,), 500, 700, 'deck_pers_v70.jpg')
    genere('manigances_v63.py', [("'deck_man_v63'", "'tmp_man'")])
    recolle('deck_man_v63.png', V + 'tmp_man.png', (3,), 500, 700, 'deck_man_v70.png')
    genere('prestige_v56.py', [("'deck_prestige_gouv_v56'", "'tmp_gouv'"), ("'deck_prestige_int_v56'", "'tmp_int'")])
    recolle('deck_prestige_int_v56.jpg', V + 'tmp_int.jpg', (6,), 600, 840, 'deck_prestige_int_v70.jpg')
    # Aide recto : les deux mentions, recollées depuis le rendu de menu_actions_v66_rendu.html (/tmp/aide_new.png, ×2) ; Grand événement « Guerre »
    A = Image.open(V + 'aide_a_v66.png').convert('RGB'); N = Image.open('/tmp/aide_new.png').convert('RGB')
    for (x0, y0, x1, y1), dy in (((2100, 1262, 2370, 1304), 1), ((1230, 2268, 1450, 2302), 2)):
        A.paste(N.crop((x0, y0, x1, y1)), (x0, y0 + dy))
    A.save(V + 'aide_a_v70.png')
