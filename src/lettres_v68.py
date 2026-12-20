# Jetons « Lettre de change » v3.68 (20 déc. 2026, décision de T) : valeurs 1, 2 et 5 ₶ en nombre illimité ;
# une lettre vaut peaux × prix du castor, déjà grevée du quart ; les joueurs la changent en ₶ à l'hiver.
# Image carrée 480 px, coin arrondi au même rapport que tok_carre (mesh sac_carre.obj réutilisé pour les sacs).
# Usage (depuis src/) : python3 lettres_v68.py
from playwright.sync_api import sync_playwright
from polices import CSS, CHROME
COUL = {1: '#5C3A1A', 2: '#1F4E5A', 5: '#8E2A1E'}
def html(v):
    c = COUL[v]
    return (f"<!doctype html><meta charset=utf-8><style>{CSS}*{{box-sizing:border-box;margin:0}}body{{background:transparent}}</style>"
            f"<div style='position:absolute;left:9px;top:9px;width:462px;height:462px;border-radius:54px;background:#F2E9D2;border:8px solid {c}'>"
            f"<div style='position:absolute;inset:16px;border:3px solid {c};border-radius:36px;opacity:.55'></div>"
            f"<div style=\"position:absolute;left:0;right:0;top:46px;text-align:center;font:italic 50px/1 'IM Fell English';color:{c}\">Lettre<br>de change</div>"
            f"<div style=\"position:absolute;left:0;right:0;top:180px;text-align:center;font:700 220px/1 'Alegreya Sans';color:{c}\">{v}<span style='font-size:120px'> ₶</span></div>"
            "</div>")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME); pg = b.new_page(viewport={'width': 480, 'height': 480})
    for v in COUL:
        pg.set_content(html(v)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        pg.screenshot(path=f'../img/v18/lettre_{v}_v68.png', omit_background=True)
    b.close()
