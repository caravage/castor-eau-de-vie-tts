# v3.86 (T, question 87) : Banc à Notre-Dame et Pêche de Blanc-Sablon sans effet (payées à la banque). Coût et VP inchangés.
# Les 2 cartes sont rendues avec le gabarit de /mnt/project-files/cartes_enfants/v15_paquet.py, puis recollées sur deck_prestige_int_v85.jpg.
# D’abord : prep.py <sources> <dossier de travail>/pl (même dossier cartes_enfants). Usage, depuis la racine du dépôt : python3 src/prestige_v86.py "$PWD" <dossier de travail>
import json, os
S = '/mnt/project-files/cartes_enfants/'; DEUX = ('Banc à Notre-Dame', 'Pêche de Blanc-Sablon')
L = json.load(open('src/cartes_prestige_v85.json', encoding='utf-8'))
for c in L:
    if c['titre'] in DEUX: assert c['effet'].startswith('Payez à la caisse'); c['effet'] = ''
json.dump(L, open('src/cartes_prestige_v86.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
exec(open(S + 'v15_paquet.py').read().rsplit("if __name__ == '__main__':", 1)[0])
ordre = [c['titre'] for c in L if c['parti'] == 'intendant']; T = {c['titre']: c for c in complete()}
cs = [dict(T[t], effet='') for t in DEUX]   # le JSON partagé a la même correction
im = Image.open(shot('v86', 1200, 840, f"<div class='gr' style='grid-template-columns:repeat(2,600px)'>{''.join('<div>' + carteP(c) + '</div>' for c in cs)}</div>")).convert('RGB')
A = Image.open('img/v18/deck_prestige_int_v85.jpg').convert('RGB'); assert A.size == (4200, 5040)
for n, t in enumerate(DEUX):
    i = ordre.index(t); A.paste(im.crop((n * 600, 0, n * 600 + 600, 840)), (i % 7 * 600, i // 7 * 840)); print(t, i)
A.save('img/v18/deck_prestige_int_v86.jpg', quality=92)
