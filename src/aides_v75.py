# v3.75 (23 déc. 2026) : textes des aides (partis, forts, prestige, Tempête, Occasion, dé des régions). À lancer une fois, depuis la racine.
import re
def rep(f, L):
    s = open(f, encoding='utf-8').read()
    for a, b in L:                                   # espaces simples et insécables confondues
        m = re.findall(re.escape(a).replace(r'\ ', '[ \u00a0\u202f]'), s)
        assert len(m) == 1, a
        s = s.replace(m[0], b)
    open(f, 'w', encoding='utf-8').write(s)
rep('src/aide_actions/aide_verso.html', [
 ('annonce son parti ; les mises vont à la caisse de la colonie.', 'annonce son parti ; les mises vont à la caisse de ce parti.'),
 (' Le fermier est du Parti de l’Intendant d’office, en dernière case.', ''),
 ('Un fort où personne n’a troqué cette année est retiré. La caisse de la colonie paie 1&nbsp;₶ par mission (gratuit en année I) ; une mission non payée est retirée.',
  'Fort avec une charge : retirez la charge, il revient côté lys. Fort sans charge : il se retourne en péril ; déjà en péril, il est retiré.'),
 ('Seulement si la tuile Occasion est sortie cette année, ou si c’est la dernière année.',
  'Le Parti du Gouverneur pioche 1 carte par fort français, le Parti de l’Intendant 1 par mission ; si Occasion est sortie, chacun 1 par fort et par mission. La main passe dans l’ordre des cases : 1 achat au plus chacun.')])
rep('src/aide_actions/aide_evenements.html', [
 ('Chaque navire en traversée lance un dé : coulé sur 1 ou 2. Si une Rivière calme sort à la fin du mois suivant, la tempête continue.',
  'Chaque navire en traversée lance un dé : coulé sur 1 ou 2. Chaque distillerie lance un dé : détruite sur 1. Si une Rivière calme sort à la fin du mois suivant, la tempête continue.'),
 ('Phase de prestige à l’hiver. À l’hiver, toute la défausse retourne au sac.',
  "Dé de Région : chacun défausse les cartes de sa Société de traite au symbole sorti (lac Supérieur = <img src='../assets/rapide_portage.png' style='width:36px;height:36px;vertical-align:-8px'> rapides). Plus de cartes à la phase de prestige. À l’hiver, toute la défausse retourne au sac."),
 ('(fort +2, +1 par milice, mission +1)', '(fort +2, mission +1)')])
rep('src/aide_actions/carte_mise_en_place.py', [('(caisse de la colonie)', '(caisse du parti)'), ('aide_mep_carte_v73.png', 'aide_mep_carte_v75.png')])
