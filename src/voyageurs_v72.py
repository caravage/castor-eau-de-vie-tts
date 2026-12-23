# v3.72 : jetons voyageurs recadrés (texte centré, rien ne dépasse) ; Guide = carte déroulée, « +1 aux raccourcis, aux traversées et aux rapides ».
# Reprend la mise en page des jetons v53 (src/qualite_v53.py). Produit voy72_*.png et l'icône de l'aide src/aide_actions/ic/guide.png. Usage (depuis src/) : python3 voyageurs_v72.py ../img/v18
import sys, os
OUT_ARG = sys.argv[1] if len(sys.argv) > 1 else 'out'
AIDE = os.path.dirname(os.path.abspath(__file__)) + '/aide_actions/ic/'
CARTE = """<svg width='210' height='150' viewBox='0 0 210 150' stroke='#2A2418' stroke-linejoin='round' stroke-linecap='round'>
<path d='M24 26 Q105 14 186 26 L186 126 Q105 114 24 126 Z' fill='#E6CF9A' stroke-width='4'/>
<path d='M40 26 L40 126' stroke='#B99A5B' stroke-width='2'/><path d='M170 26 L170 126' stroke='#B99A5B' stroke-width='2'/>
<path d='M52 58 Q66 40 90 48 Q104 53 98 63 Q82 76 62 72 Q50 69 52 58 Z' fill='#8FB6BE' stroke-width='2.6'/>
<path d='M97 60 Q116 58 120 74 Q124 92 142 90 Q156 88 163 104' fill='none' stroke='#4E8C99' stroke-width='5'/>
<path d='M60 104 Q84 86 104 98 Q122 108 136 66' fill='none' stroke='#8E2F25' stroke-width='4' stroke-dasharray='3 9'/>
<path d='M130 44 L146 60 M146 44 L130 60' stroke='#8E2F25' stroke-width='5'/><circle cx='58' cy='105' r='5' fill='#2A2418' stroke='none'/>
<rect x='12' y='18' width='18' height='116' rx='9' fill='#F3E3BA' stroke-width='4'/><rect x='180' y='18' width='18' height='116' rx='9' fill='#F3E3BA' stroke-width='4'/></svg>"""
src = open(__file__.replace('voyageurs_v72.py', 'qualite_v53.py')).read()
a = src.index("    J = (('guide'"); b = src.index("    for k, titre, c, ic, n, e, prix in J:")
J = '''    css += f".i{{top:80px;height:108px}}.i svg{{max-width:200px;max-height:108px}}.x{{position:absolute;left:8px;top:182px;width:256px;height:140px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}.x .n,.x .e{{position:static;width:auto}}.x .n{{font-size:46px;line-height:46px}}.x .e{{font-size:27px;line-height:29px}}"
    J = (('guide', 'Guide', '#2F5E4A', CARTE, '+1', 'aux raccourcis,<br>aux traversées<br>et aux rapides', 2),
         ('milicien', 'Milicien', '#44464C', ns['FUSIL'], '×2', 'au combat<br>répare 1 canot<br>(une fois)', 2),
         ('interprete', 'Interprète', '#8A5A14', ns['WAMPUM'], '+1', 'dé au troc', 2))
    page('ic_guide', 300, 432, f"<div class=t style='background:#2F5E4A'><div class=h style='font-size:62px;top:4px'>Guide</div><div class=p><div class=i style='top:0;height:334px'>{CARTE.replace("width='210' height='150'", "width='262' height='187'")}</div></div></div>", css.replace('max-width:200px;max-height:108px', ''))
'''
src = src[:a] + J + src[b:]
src = src.replace("<div class=n style='color:{c}'>{n}</div><div class=e>{e}</div></div></div>", "<div class=x><div class=n style='color:{c}'>{n}</div><div class=e>{e}</div></div></div></div>")
src = src[:src.rindex("if __name__ == '__main__':")].replace("f'voy53_{k}", "f'voy72_{k}")
sys.argv = ['x', OUT_ARG]; g = {'__name__': 'v72', '__file__': __file__, 'CARTE': CARTE}
exec(compile(src, 'qualite_v53.py', 'exec'), g)
g['PAGES'].clear(); g['voyageurs']()
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path=g['CHROME']); pg = br.new_page()
    for nom, w, h, doc in g['PAGES']:
        pg.set_viewport_size({'width': w, 'height': h}); pg.set_content(doc); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
        pg.screenshot(path=AIDE + 'guide.png' if nom == 'ic_guide' else g['OUT'] + nom + '.png', omit_background=True, clip={'x': 0, 'y': 0, 'width': w, 'height': h})
    br.close()
print([p[0] for p in g['PAGES']])
