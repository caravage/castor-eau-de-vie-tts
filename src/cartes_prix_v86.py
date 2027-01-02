# v3.86 (2 janv. 2027) : Nouvelles de Paris, les peaux se comptent « en France ou récoltées » (T, question 77) ; récoltée = canot, Montréal, Québec ou navire.
# « Ventes en Russie » : un dé, 1 à 3 baisse, 4 à 6 hausse, à la place des triangles de la Rivière (T, question 91).
# Seules ces 5 cartes sont redessinées et recollées sur deck_prix_v85.jpg. Lancer depuis la racine du dépôt -> deck_prix_v86.jpg.
import sys
sys.path.insert(0, 'src')
from PIL import Image
import cartes_v70 as C
M = {
 'laine': [('Plus de 4 peaux par joueur en France ou récoltées', -1), ('Moins de peaux à Orange que de joueurs', 1)],
 'pur': [('Par paquet complet de 3 peaux de castor gras en France ou récoltées', 1), ('Moins de 3 peaux de castor gras en France ou récoltées', -1)],
 'besoins': [('Plus de 5 peaux par joueur en France ou récoltées', -1), ('Moins de 3 peaux par joueur en France ou récoltées', 1)],
 'feutrage': [("Tuile Baie d'Hudson sortie cette année", 1), ('Plus de 2 peaux de castor gras par joueur en France ou récoltées', -1)],
 'russie': [('1 à 3', -1), ('4 à 6', 1)],
}
next(c for c in C.PR if c['id'] == 'russie')['pre'] = "<div class='r' style='flex:.8;justify-content:center;text-align:center'>Lancez 1 dé</div>"
A = Image.open('img/v18/deck_prix_v85.jpg').convert('RGB'); w, h = A.width // 5, A.height // 2
with C.sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
    for k, c in enumerate(C.PR):
        if c['id'] not in M: continue
        assert len(c['m']) == len(M[c['id']]) and sorted(v for _, v in c['m']) == sorted(v for _, v in M[c['id']]), c['id']
        c['m'] = M[c['id']]
        f = f"/tmp/prix_{c['id']}"; open(f + '.html', 'w').write(f"<!doctype html><meta charset=utf-8><link rel=stylesheet href='file://{C.FONTS}'><style>{C.CP}</style><body>{C.prix(c)}</body>")
        pg = b.new_page(viewport=dict(width=500, height=700), device_scale_factor=2); pg.goto('file://' + f + '.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400); pg.screenshot(path=f + '.png'); pg.close()
        A.paste(Image.open(f + '.png').convert('RGB').resize((w, h), Image.LANCZOS), (k % 5 * w, k // 5 * h))
    b.close()
A.save('img/v18/deck_prix_v86.jpg', quality=92)
