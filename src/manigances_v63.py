# v3.63 : 6 textes mis à jour d'après le doc « Cartes et tuiles » (Eau-de-vie coupée, Commandant complaisant, En sous-main, Corruption d’un commis de la Ferme, Transfuge, Kondiaronk).
# v3.59 : paquet Manigances (15 cartes, textes du doc « Cartes et tuiles »), style des cartes Rivière v57 (sans marge blanche)
src = open('src/cartes_v57.py').read().split("D = json.load")[0]
exec(src)
K = '#5A2A4A'
MAN = [('Canotée de trop', 'Pendant votre action « Monter une expédition ».', 'Ajoutez un canot de plus à une expédition.'),
 ('Faussaire', 'Après qu’un joueur a choisi un congé et qu’il en reste encore au moins un autre disponible.', 'Prenez à sa place le congé qu’il vient de choisir ; il pioche 1 congé de plus et choisit parmi ceux qui restent. +1 soupçon.'),
 ('Eau-de-vie coupée', 'Pendant l’action Troquer ou Trafiquer d’un rival.', 'Son eau-de-vie est coupée : −1 à chacun de ses dés pour cette action.'),
 ('Société secrète', 'Pendant votre action « Vendre des fourrures ».', 'Vendez à Albany : aucun dé de vérification n’est lancé contre vous.'),
 ('Rafler la traite', 'Au moment où un joueur annonce un troc dans votre zone.', 'Troquez à sa place (hors de votre tour).'),
 ('Détroussement', 'À tout moment.', 'Une expédition adverse dans votre zone perd 2 charges ; vous en gardez 1. +1 soupçon.'),
 ('Commandant complaisant', 'Quand une expédition arrive dans une zone de traite.', 'Dans une zone avec un fort où vous avez une expédition, prenez 1 tuile visible.'),
 ('Fausse dénonciation', 'À tout moment.', 'Un joueur au choix : +2 soupçon.'),
 ('En sous-main', 'Après qu’un joueur a investi dans des parts.', 'Remplacez 3 parts de rivaux par les vôtres sur la ou les cartes financées.'),
 ('Dans le sillage', 'Après qu’un joueur a monté une expédition.', 'Montez une expédition immédiatement.'),
 ('Corruption d’un commis de la Ferme', 'En hiver, avant le paiement des lettres de change.', 'Le quart de toutes les lettres de change vous est versé, au lieu de la colonie.'),
 ('Transfuge', 'À votre tour.', 'Prenez une carte Société de traite à un rival en lui payant 2 ₶ (4 cartes maximum chez vous).'),
 ('Kondiaronk, « le Rat »', 'Quand une tuile Raid sort, avant sa résolution.', 'Vous choisissez vous-même la cible du raid.'),
 ('Rumeur de la Cour', 'Au printemps, avant la pioche du Grand événement.', 'Regardez la carte du dessus et remettez-la dessus ou dessous.'),
 ('Brigue', 'Pendant la phase de prestige.', 'Choisissez votre carte Prestige avant le joueur placé juste au-dessus de vous dans votre parti.')]
CSS += ".w{font-family:EN;font-style:italic;color:#5A2A4A;line-height:1.2;padding:10px 26px 0}"
def mcard(t, w, fx):
    return (f"<div class='c'><div class='in' style='--k:{K}'><div class='band'>Manigance</div><div class='t'>{E(t)}</div><div class='rule'></div>"
            f"<div class='w' style='font-size:{31 if len(w) < 60 else 28}px'>{E(w)}</div><div class='fx' style='--fs:{36 if len(fx) < 90 else 32}px'>{E(fx)}</div></div></div>")
print(sheet('deck_man_v63', [mcard(*m) for m in MAN], K, 'Manigances', 'piochées au printemps'))
