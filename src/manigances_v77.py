# v3.77, planche refaite en v3.78 (Eau-de-vie coupée : un 0 compte comme un 1) : paquet Manigances de 18 cartes (choix et retouches de T, 23 déc. 2026), textes identiques au doc « Cartes et tuiles ». Lancer depuis la racine du dépôt.
MAN = [
 ('Canotée de trop', 'Quand vous montez une expédition avec un congé.', 'Ce congé couvre deux de vos canots au lieu d’un. Chaque canot a sa propre carte Expédition.'),
 ('Faussaire', 'Quand un rival vient de choisir un congé.', 'Prenez-lui ce congé. Il en pioche un nouveau, puis choisit parmi tous ceux qui restent.'),
 ('Eau-de-vie coupée', 'Quand un rival utilise de l’eau-de-vie, avant son lancer.', 'Retirez 1 à chacun de ses dés. Un 0 compte comme un 1.'),
 ('Société secrète', 'Quand vous vendez à Orange.', 'Aucun dé de vérification n’est lancé contre vous.'),
 ('Rafler la traite', 'Quand un rival annonce un troc là où vous avez un canot debout.', 'Troquez avant lui, puis couchez ce canot. Votre rival peut surenchérir. Sinon, il reprend son tour et peut changer d’action.'),
 ('Détroussement', 'À tout moment, si un de vos canots est au même endroit qu’un canot rival sans milicien.', 'Ce canot rival perd 2 tuiles de peaux. Gardez-en une ; l’autre retourne au sac.'),
 ('Fausse dénonciation', 'À tout moment.', 'Un rival de votre choix prend 2 soupçons.'),
 ('En sous-main', 'Quand un joueur vient d’investir.', 'Sur la carte financée, remplacez jusqu’à 3 parts de vos rivaux par les vôtres. Ils ne sont pas remboursés.'),
 ('Dans le sillage', 'Quand un rival vient de monter une expédition.', 'Montez aussitôt une expédition, en plus de votre action à Montréal. Il vous faut un congé ou un coureur des bois.'),
 ('Transfuge', 'À votre tour.', 'Payez 2 ₶ à un rival et prenez une carte de sa Société de traite, jamais son Associé. Vous devez finir avec 3 cartes au plus.'),
 ('Kondiaronk, « le Rat »', 'Quand un Raid sort, avant de lire sa cible.', 'Choisissez la cible du raid : un lieu des Lacs d’en haut ou d’en bas, ou un des 2 portages près de Montréal.'),
 ('Rumeur de la Cour', 'Au printemps, avant le Grand événement.', 'Regardez les 2 premières cartes du paquet. Remettez-en une dessus et l’autre en dessous du paquet.'),
 ('Garnison détournée', 'À votre tour, si vous avez un canot dans une zone avec un fort.', 'Retournez le fort côté « en péril ». S’il porte une charge, prenez-la dans votre canot.'),
 ('Engagé débauché', 'À tout moment, si un de vos canots est au même endroit qu’un canot rival.', 'Prenez-lui jusqu’à 2 voyageurs. Ils montent dans votre canot, même au-delà de la limite de voyageurs.'),
 ('Collier sous terre', 'Quand un joueur, vous compris, annonce un troc aux Lacs d’en haut ou au Lac Supérieur.', 'Retournez le marqueur Alliance de la nation. Alliée, elle devient neutre ; neutre, elle devient alliée.'),
 ('Pêcheurs de l’île Percée', 'Quand vous vendez des fourrures à Montréal.', 'Vendez jusqu’à 2 tuiles au Prix FR. La banque vous paie aussitôt. +1 soupçon.'),
 ('Navire retenu au port', 'Quand un navire doit quitter Québec.', 'Ce navire ne part pas ce mois-ci. Il reste en rade de Québec.'),
 ('Affaire étouffée', 'Quand un rival joue une Manigance contre vous.', 'Cette Manigance est annulée. Elle est défaussée sans effet.'),
]
if __name__ == '__main__':
    src = open('src/manigances_v63.py', encoding='utf-8').read(); a, b = src.split('MAN = ['); b = b.split(')]\n', 1)[1]
    M = MAN; exec(a); E0 = E
    import os, re
    def E(t):  # insécables ; pas de coupure aux traits d'union
        t = re.sub(r'« ', '«\u00a0', t); t = re.sub(r' ([»:;₶])', '\u00a0\\1', t); t = re.sub(r'(\d) ', '\\1\u00a0', t)
        return re.sub(r"[\w’]+(?:-[\w’]+)+", lambda m: "<span style='white-space:nowrap'>" + m.group(0) + '</span>', E0(t))
    MAN = M
    b = b.replace("{31 if len(w) < 60 else 28}", '30').replace("{36 if len(fx) < 90 else 32}", '34').replace("'deck_man_v63'", "'deck_man_v78'")
    exec(b); os.remove('img/v18/deck_man_v78_back.png')  # dos inchangé : deck_man_v59_back.png
