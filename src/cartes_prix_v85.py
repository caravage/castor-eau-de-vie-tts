# v3.85 (1er janv. 2027) : Nouvelles de Paris, toutes les conditions se comptent en peaux, en France comme à Orange (décision de T).
# Bloc Ferme (T, 2 janv. 2027) : plus de quart ni de Prospérité.
# Seules ces 7 cartes sont redessinées (gabarit de cartes_v70.py) et recollées. Lancer depuis la racine du dépôt -> deck_prix_v85.jpg.
import sys
sys.path.insert(0, 'src')
from PIL import Image
import cartes_v70 as C
N = {  # carte : {ancienne condition : nouvelle}
 'laine': {'Plus de 4 tuiles par joueur en France': 'Plus de 4 peaux par joueur en France', 'Moins de tuiles à Orange que de joueurs': 'Moins de peaux à Orange que de joueurs'},
 'contrebande': {'Aucune tuile à Orange': 'Aucune peau à Orange'},
 'pur': {'Par paquet complet de 3 tuiles de castor gras en France': 'Par paquet complet de 3 peaux de castor gras en France', 'Moins de 3 tuiles de castor gras en France': 'Moins de 3 peaux de castor gras en France'},
 'besoins': {'Plus de 5 tuiles par joueur en France': 'Plus de 5 peaux par joueur en France', 'Moins de 3 tuiles par joueur en France': 'Moins de 3 peaux par joueur en France'},
 'feutrage': {'Plus de 3 tuiles de castor gras par joueur en France': 'Plus de 2 peaux de castor gras par joueur en France'},
 'reclament': {'Au moins 1 tuile par joueur à Orange': 'Au moins 1 peau par joueur à Orange'},
 'mode': {'Prospérité de la Ferme à 3 ou 4': 'Ferme sans Dette'},
}
q = next(c for c in C.PR if c['id'] == 'contrebande'); assert q['h'].count('pour éviter le quart') == 1; q['h'] = q['h'].replace('pour éviter le quart', 'pour en tirer un meilleur prix')
for c in C.PR:
    n = N.get(c['id'], {}); assert set(n) <= {t for t, _ in c['m']}, c['id']; c['m'] = [(n.get(t, t), v) for t, v in c['m']]
    assert not any('tuiles' in t or 'tuile ' in t for t, _ in c['m']), c['id']
A = Image.open('img/v18/deck_prix_v70.jpg').convert('RGB'); w, h = A.width // 5, A.height // 2
with C.sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
    for k, c in enumerate(C.PR):
        if c['id'] not in N: continue
        f = f"/tmp/prix_{c['id']}"; open(f + '.html', 'w').write(f"<!doctype html><meta charset=utf-8><link rel=stylesheet href='file://{C.FONTS}'><style>{C.CP}</style><body>{C.prix(c)}</body>")
        pg = b.new_page(viewport=dict(width=500, height=700), device_scale_factor=2); pg.goto('file://' + f + '.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400); pg.screenshot(path=f + '.png'); pg.close()
        A.paste(Image.open(f + '.png').convert('RGB').resize((w, h), Image.LANCZOS), (k % 5 * w, k // 5 * h))
    b.close()
A.save('img/v18/deck_prix_v85.jpg', quality=92)
