# v3.59 : paquet Manigances (15 cartes, textes du doc « Cartes et tuiles »), style des cartes Rivière v57 (sans marge blanche)
src = open('src/cartes_v57.py').read().split("D = json.load")[0]
exec(src)
K = '#5A2A4A'
MAN = [('Canotée de trop', 'Pendant votre action « Monter une expédition ».', 'Ajoutez un canot de plus à une expédition.'),
 ('Faussaire', 'Après qu’un joueur a choisi un congé et qu’il en reste encore au moins un autre disponible.', 'Prenez à sa place le congé qu’il vient de choisir ; il pioche 1 congé de plus et choisit parmi ceux qui restent. +1 soupçon.'),
 ('Eau-de-vie coupée', 'Pendant votre action Troquer ou Trafiquer.', 'Vos eaux-de-vie comptent double pour toute l’action.'),
 ('Société secrète', 'Pendant votre action « Vendre des fourrures ».', 'Vendez à Albany : aucun dé de vérification n’est lancé contre vous.'),
 ('Rafler la traite', 'Au moment où un joueur annonce un troc dans votre zone.', 'Troquez à sa place (hors de votre tour).'),
 ('Détroussement', 'À tout moment.', 'Une expédition adverse dans votre zone perd 2 charges ; vous en gardez 1. +1 soupçon.'),
 ('Commandant complaisant', 'Quand une expédition arrive dans une zone de troc.', 'Dans un lac avec un fort, réservez 1 peau visible.'),
 ('Fausse dénonciation', 'À tout moment.', 'Un joueur au choix : +2 soupçon.'),
 ('En sous-main', 'Après qu’un joueur a investi dans des parts.', 'Remplacez jusqu’à 2 parts de joueurs adverses avec les vôtres sur la ou les cartes financées.'),
 ('Dans le sillage', 'Après qu’un joueur a monté une expédition.', 'Montez une expédition immédiatement.'),
 ('Fermier du quart', 'En hiver, avant le paiement des lettres de change.', 'Le quart de toutes les lettres de change vous est versé, au lieu de la colonie.'),
 ('Transfuge', 'À votre tour.', 'Prenez une carte permanente à un rival en lui payant 3 ₶.'),
 ('Kondiaronk, « le Rat »', 'Quand une tuile Raid sort.', 'Vous choisissez l’effet et la cible.'),
 ('Rumeur de la Cour', 'Au printemps, avant la pioche du Grand événement.', 'Regardez la carte du dessus et remettez-la dessus ou dessous.'),
 ('Brigue', 'Pendant la phase de prestige.', 'Choisissez votre carte Prestige avant le joueur placé juste au-dessus de vous dans votre parti.')]
CSS += ".w{font-family:EN;font-style:italic;color:#5A2A4A;line-height:1.2;padding:10px 26px 0}"
def mcard(t, w, fx):
    return (f"<div class='c'><div class='in' style='--k:{K}'><div class='band'>Manigance</div><div class='t'>{E(t)}</div><div class='rule'></div>"
            f"<div class='w' style='font-size:{31 if len(w) < 60 else 28}px'>{E(w)}</div><div class='fx' style='--fs:{36 if len(fx) < 90 else 32}px'>{E(fx)}</div></div></div>")
print(sheet('deck_man_v59', [mcard(*m) for m in MAN], K, 'Manigances', 'piochées au printemps'))
