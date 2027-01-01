# Plateaux de joueur définitifs (piste 6) : pmat_v82_0/1/2.jpg, 2816 x 2400. Usage : rendu_pmat82.py <matières> <sortie img/v18>
import sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import plateau as P, plateau_v2 as V
O,S=sys.argv[1:3]; V.entrelacs(); P.CSS+='.pl{border-radius:0!important}'; P.D=O
def go(k): P.page(V.plat(k,6,0),f'pmat_v82_{k}'); Image.open(f'{O}/pmat_v82_{k}.png').convert('RGB').save(f'{S}/pmat_v82_{k}.jpg',quality=92)
with ThreadPoolExecutor(3) as e: list(e.map(go,range(3)))
