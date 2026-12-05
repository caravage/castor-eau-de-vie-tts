# v3.56 : congé « Domaine du Roi » (offert chaque année par le fermier au joueur de son choix), au style des congés v3.52 → img/v18/cg56_domaine.png
import sys, os
import types, subprocess
sys.modules.setdefault('playwright', types.ModuleType('playwright')); m = types.ModuleType('playwright.sync_api'); m.sync_playwright = None; sys.modules.setdefault('playwright.sync_api', m)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conges_v52 import *
EMB = f"<img src='file://{IMG}embleme_conges.png' style='height:118px;opacity:.55;filter:grayscale(1) sepia(.3)'>"
t = (f"<div class=t style='border:3px solid {INK}'>{cartouche('Domaine du Roi', '#4E5B3A', EMB)}"
     f"<div style='position:absolute;left:22px;right:22px;bottom:22px;height:126px;display:flex;align-items:center;justify-content:center'>"
     f"{si('offert par le fermier')}</div></div>")
open('/tmp/cg56.html', 'w').write(html_de(t))
subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=400,400',
                '--default-background-color=00000000', '--virtual-time-budget=2000', f'--screenshot={OUT}cg56_domaine.png', 'file:///tmp/cg56.html'], capture_output=True)
print('ok')
