# v3.86 : aide recto sans « Jouer une carte » dans les actions gratuites (T, question 82), festin dans un Pays (85) ; verso : lettres de change (78), approvisionnement dès l'année II (79). Lancer depuis la racine du dépôt.
import sys
from PIL import Image
sys.path.insert(0, 'src')
from visuels_v80 import chrome, A, V
chrome(A + 'menu_actions_v86_rendu.html', V + 'aide_a_v86.png', 1500, 1471, 2)
chrome(A + 'aide_verso.html', V + 'aide_b_v86.png', 1600, 1600, 2)
for n in 'ab': Image.open(f'{V}aide_{n}_v86.png').convert('RGB').save(f'{V}aide_{n}_v86.png')
