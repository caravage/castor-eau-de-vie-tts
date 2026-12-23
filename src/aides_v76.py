# v3.76 : les aides « Printemps et hiver » et « Événements du mois » viennent des versions modifiables de T (fichiers Main.dc.html).
# python3 src/aides_v76.py verso.dc.html evenements.dc.html  -> src/aide_actions/aide_verso.html et aide_evenements.html (polices locales, images du dépôt)
import os, re, sys
def page(src, dst, titre):
    s = open(src, encoding='utf-8').read()
    corps = s.split('</helmet>')[1].split('</x-dc>')[0].strip()
    def img(m):
        f = m.group(1); p = '../assets/' + f if os.path.exists('src/assets/' + f) else '../../img/v18/' + f
        assert os.path.exists(os.path.join('src/aide_actions', p)), f
        return f'src="{p}"'
    corps = re.sub(r'src="img/([^"]+)"', img, corps)
    open(dst, 'w', encoding='utf-8').write(f'<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<title>{titre}</title>\n'
        '<!-- Tiré de la version modifiable de T (src/aides_v76.py) : ne pas éditer ici sans la mettre à jour aussi. -->\n'
        '<link rel="stylesheet" href="../plateau_hd/fonts.css">\n<style>*{box-sizing:border-box;margin:0}body{margin:0}</style>\n</head>\n<body>\n' + corps + '\n</body>\n</html>\n')
page(sys.argv[1], 'src/aide_actions/aide_verso.html', 'Aide de jeu : printemps et hiver')
page(sys.argv[2], 'src/aide_actions/aide_evenements.html', 'Aide de jeu : événements du mois')
