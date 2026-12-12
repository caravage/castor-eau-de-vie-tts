# v3.67 (12 déc. 2026) : jetons voyageurs selon le livret (décision du 8 déc.) : 3 sortes, toutes à 2 ₶.
# Guide (= guide + pilote) : +1 au raccourci et aux traversées, rapides sans jet. Milicien (= milicien + forgeron) : ×2 au combat,
# répare un canot une fois. Interprète inchangé (+1 dé au troc). Reprend la mise en page des jetons v53 (src/qualite_v53.py).
# Usage (depuis src/) : python3 voyageurs_v67.py ../img/v18
import sys
OUT_ARG = sys.argv[1] if len(sys.argv) > 1 else 'out'
src = open(__file__.replace('voyageurs_v67.py', 'qualite_v53.py')).read()
a = src.index("    J = (('guide'"); b = src.index("    for k, titre, c, ic, n, e, prix in J:")
J = '''    J = (('guide', 'Guide', '#2F5E4A', ns['GUIDE_ICON'], '+1', "<span style='font-size:27px;line-height:1.05;display:block'>au raccourci<br>et aux traversées<br>rapides sans jet</span>", 2),
         ('milicien', 'Milicien', '#44464C', ns['FUSIL'], '×2', "<span style='font-size:28px;line-height:1.05;display:block'>au combat<br>répare 1 canot<br>(une fois)</span>", 2),
         ('interprete', 'Interprète', '#8A5A14', ns['WAMPUM'], '+1', 'dé au troc', 2))
'''
src = src[:a] + J + src[b:]
src = src[:src.rindex("if __name__ == '__main__':")].replace("f'voy53_{k}", "f'voy67_{k}")
sys.argv = ['x', OUT_ARG]; g = {'__name__': 'v67', '__file__': __file__}
exec(compile(src, 'qualite_v53.py', 'exec'), g)
g['PAGES'].clear(); g['voyageurs']()
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path=g['CHROME']); pg = br.new_page()
    for nom, w, h, doc in g['PAGES']:
        pg.set_viewport_size({'width': w, 'height': h}); pg.set_content(doc); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
        pg.screenshot(path=g['OUT'] + nom + '.png', omit_background=True, clip={'x': 0, 'y': 0, 'width': w, 'height': h})
    br.close()
print([p[0] for p in g['PAGES']])
