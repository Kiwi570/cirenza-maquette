"""Carte des expériences créatives (séances sur mesure), textes de Lisa mot pour mot.

Français : sa carte « CARTE DES EXPÉRIENCES CRÉATIVES » (private-classes-PRINT-draft-A4-FR.pdf, reçue le 6 décembre 2026).
Anglais : sa page actuelle cirenza.com/privateclasses (« CREATIVE EXPERIENCE MENU »), lue le 9 décembre 2026 ;
elle a demandé de ne rien traduire nous-mêmes. Accroche : nouvelle version du 8 décembre 2026, dans les deux langues.
Écarts entre les deux versions, à confirmer par Lisa : voir REPONSES-LISA-3.md.
"""

ACCROCHE = {
    "en": ["Learn to see like an artist.", "And find the courage to say it your way."],
    "fr": ["Apprenez à voir comme une artiste.", "Et trouvez le courage de le dire à votre façon."],
}

SURTITRE = {"en": "Creative experience menu", "fr": "Carte des expériences créatives"}

CITATION = {
    "en": "“No copies of the instructor's work to take home: just a painting only you could have made, with the fundamentals and a fresh eye to make your next one.”",
    "fr": "« Pas de copie de mes tableaux à emporter : une œuvre qui n’appartient qu’à vous, avec les bases et un regard neuf pour créer la suivante. »",
}

INTRO = {
    "en": ["Perfection doesn’t exist. If you want a copy of the world, take a photo. What we make here is better: work that is authentic, and unmistakably yours.",
           "You bring your curiosity, your willingness to push your boundaries and a good sense of humour."],
    "fr": ["La perfection n’existe pas. Si vous voulez une copie du monde, prenez une photo. Ce que nous créons ici vaut mieux : une œuvre authentique, qui ne ressemble qu’à vous.",
           "Vous apportez votre curiosité, l’envie de repousser vos limites et une bonne dose d’humour."],
}

TEMOIGNAGES = {
    "en": [("“Lisa is a fantastic teacher. Her warm and encouraging approach helped us overcome our initial inhibitions and really enjoy the process.”", "Lindee W. · Bespoke plein air day"),
           ("“She was entirely focused on us, curious about our lives and helped me to relax. We went up into the mountains for inspiration too.”", "Kim W. · Bespoke session"),
           ("“Not only is Lisa an established artist, but her true gift is teaching.”", "Laurie S. · Summer retreat")],
    "fr": [("« Lisa est une enseignante formidable. Son approche chaleureuse et encourageante nous a aidés à dépasser nos inhibitions du début et à vraiment apprécier le processus. »", "Lindee W. · Journée sur mesure en plein air"),
           ("« Elle était entièrement à notre écoute, curieuse de nos vies, et grâce à elle j’ai pu me détendre. Nous sommes aussi montés en montagne chercher l’inspiration. »", "Kim W. · Séance sur mesure"),
           ("« Lisa est une artiste reconnue, mais son vrai don, c’est d’enseigner. »", "Laurie S. · Retraite d’été")],
}

# Chaque expérience : titre, ligne de format, texte, lignes de prix, photo du site
GROUPES = [
    {"cle": "decouvertes", "titre": {"en": "Creative Discovery", "fr": "Découvertes créatives"}, "experiences": [
        {"titre": {"en": "Watercolour discovery", "fr": "Découverte de l’aquarelle"},
         "format": {"en": "Bespoke session · 2 hours · 1 to 8 people · families welcome, from age 8", "fr": "Séance sur mesure · 2 heures · 1 à 8 personnes · familles bienvenues, dès 8 ans"},
         "texte": {"en": "The magic of just enough water with the right paints, on good paper. A little colour theory and some mark making, then your choice: playful abstraction or seasonal subjects. You leave with 2 to 4 postcards using what you’ve learnt.",
                   "fr": "La magie de juste assez d’eau, avec les bonnes couleurs, sur un bon papier. Un peu de théorie des couleurs, quelques gestes et traces, puis à vous de choisir : abstraction ludique ou sujets de saison. Vous repartez avec 2 à 4 cartes postales qui mettent en pratique ce que vous avez appris."},
         "prix": {"en": ["€125 for one +€65 per extra person · family of 4 €200"], "fr": ["125 € pour une personne +65 € par personne supplémentaire · famille de 4 : 200 €"]},
         "photo": "cours/demo-aquarelle-automne"},
        {"titre": {"en": "Encaustic discovery", "fr": "Découverte de l’encaustique"},
         "format": {"en": "Bespoke session · 2 hours · 1 to 8 people · from age 14", "fr": "Séance sur mesure · 2 heures · 1 à 8 personnes · dès 14 ans"},
         "texte": {"en": "A rare technique, seldom taught: hot wax and charcoal on paper, in black and white. We explore tonal perspective and one-point perspective, then let the remarkable qualities of the wax express our beloved mountains.",
                   "fr": "Une technique rare, peu enseignée : cire chaude et fusain sur papier, en noir et blanc. Nous explorons la perspective tonale et la perspective à un point de fuite, puis laissons les qualités remarquables de la cire exprimer nos chères montagnes."},
         "prix": {"en": ["€130 for one +€65 per extra person"], "fr": ["130 € pour une personne +65 € par personne supplémentaire"]},
         "photo": "cours/cours-encaustique-sur-papier"},
        {"titre": {"en": "Carnet de voyage: mixed-media discovery", "fr": "Carnet de voyage : découverte des techniques mixtes"},
         "format": {"en": "Bespoke session · 2¼ hours · 1 to 8 people · families welcome, from age 8", "fr": "Séance sur mesure · 2 h 15 · 1 à 8 personnes · familles bienvenues, dès 8 ans"},
         "texte": {"en": "An accordion sketchbook of your stay, plus a kit to take home (or to your hotel) to keep recording the journey. Worth more than 1,100 phone photos.",
                   "fr": "Un carnet accordéon de votre séjour, et un kit à emporter (chez vous ou à l’hôtel) pour continuer à raconter le voyage. Bien plus précieux que 1 100 photos sur votre téléphone."},
         "prix": {"en": ["€140 for one +€70 per extra person · family of 4 €210 · kit worth €28 each included"], "fr": ["140 € pour une personne +70 € par personne supplémentaire · famille de 4 : 210 € · kit d’une valeur de 28 € par personne inclus"]},
         "photo": "cours/carnet-de-voyage-aquarelle"},
        {"titre": {"en": "Digital painting on iPad", "fr": "Peinture numérique sur iPad"},
         "format": {"en": "Bespoke session · 2 hours · 1 to 4 people · from age 12", "fr": "Séance sur mesure · 2 heures · 1 à 4 personnes · dès 12 ans"},
         "texte": {"en": "Winner of the Adobe Top Digital Artist award at the Salon d’Automne, I designed Apple’s plein air sessions in San Francisco. The same fundamentals of seeing, composition and colour, on the screen you already carry: bring your iPad and Pencil (or borrow one of mine) and keep painting long after your holiday.",
                   "fr": "Lauréate du prix Adobe « Top Digital Artist » au Salon d’Automne, j’ai conçu les sessions de peinture en plein air d’Apple à San Francisco. Les mêmes fondamentaux du regard, de la composition et de la couleur, sur l’écran que vous avez déjà avec vous : apportez votre iPad et votre Pencil (ou empruntez l’un des miens) et continuez à peindre bien après vos vacances."},
         "prix": {"en": ["€125 for one +€65 per extra person"], "fr": ["125 € pour une personne +65 € par personne supplémentaire"]},
         "photo": "artiste/lisa-peint-sur-ipad"},
    ]},
    {"cle": "aller-plus-loin", "titre": {"en": "Go Further", "fr": "Aller plus loin"}, "experiences": [
        {"titre": {"en": "Oils, acrylics or watercolours", "fr": "Huile, acrylique ou aquarelle"},
         "format": {"en": "2½-hour deep dive, or a series of 4 · 1 to 4 people", "fr": "Séance approfondie de 2 h 30, ou série de 4 · 1 à 4 personnes"},
         "texte": {"en": "For painters who want to dive deeper into materials, colour, composition and brushwork. Drawing on my extensive art library and decades at the easel, we look at why paint behaves as it does, and how artists through history achieved the results you’re seeking.",
                   "fr": "Pour les peintres qui veulent aller plus loin dans les matériaux, la couleur, la composition et la touche. En m’appuyant sur ma vaste bibliothèque d’art et sur des décennies passées au chevalet, nous regardons pourquoi la peinture se comporte comme elle le fait, et comment les artistes à travers l’histoire ont obtenu les résultats que vous recherchez."},
         "prix": {"en": ["Deep dive €150 for one +€75 per extra person", "Series of 4 From €500 +€250 per extra person"],
                  "fr": ["Séance approfondie : à partir de 150 € +75 € par personne supplémentaire", "Série de 4 : à partir de 500 € +250 € par personne supplémentaire"]},
         "photo": "cours/etudes-a-l-huile"},
        {"titre": {"en": "Mastering the brush: bring your lines to life", "fr": "Maîtrise du pinceau : animez vos traits"},
         "format": {"en": "2½-hour deep dive, or a series of 4 · any level · 1 to 4 people", "fr": "Séance approfondie de 2 h 30, ou série de 4 · tous niveaux · 1 à 4 personnes"},
         "texte": {"en": "Sumi-e is the art of bringing life to a single brushstroke: in its form, in how the brush is loaded from dark to pale, and in the breath. A first deep dive covers its history, from Zen monks to Hokusai’s ink sketches, forerunners of manga. We grind our own ink, try first strokes on different papers and add an Alpine twist, applying what we learnt to our local environment.",
                   "fr": "Le sumi-e est l’art de donner vie à un seul trait de pinceau : dans sa forme, dans la charge du pinceau, du sombre au pâle, et dans le souffle. Une première séance retrace son histoire, des moines zen aux croquis à l’encre de Hokusai, précurseurs du manga. Nous broyons notre encre, essayons nos premiers traits sur différents papiers et ajoutons une touche alpine, en appliquant ce que nous avons appris à notre environnement local."},
         "prix": {"en": ["Deep dive €150 for one +€75 per extra person", "Series of 4 From €500 +€250 per extra person"],
                  "fr": ["Séance approfondie : à partir de 150 € +75 € par personne supplémentaire", "Série de 4 : à partir de 500 € +250 € par personne supplémentaire"]},
         "photo": "cours/atelier-fusain"},
        {"titre": {"en": "Your practice, your voice", "fr": "Votre pratique, votre voix"},
         "format": {"en": "2½-hour deep dive, or a series of 4 · any medium, any level · 1 to 4 people", "fr": "Séance approfondie de 2 h 30, ou série de 4 · toutes techniques, tous niveaux · 1 à 4 personnes"},
         "texte": {"en": "For anyone seeking a serious practice, from beginners to working artists. Mixed media, encaustic, the science of materials, mastering digital tools and, above all, mastering your voice as an artist. Bring your work, or simply your questions, and I’ll shape the sessions around you.",
                   "fr": "Pour toute personne en quête d’une pratique sérieuse, des débutants aux artistes confirmés. Techniques mixtes, encaustique, science des matériaux, maîtrise des outils numériques et, surtout, maîtrise de votre voix d’artiste. Apportez votre travail, ou simplement vos questions, et je construirai les séances autour de vous."},
         "prix": {"en": ["Deep dive €150 for one +€75 per extra person", "Series of 4 From €500 +€250 per extra person"],
                  "fr": ["Séance approfondie : à partir de 150 € +75 € par personne supplémentaire", "Série de 4 : à partir de 500 € +250 € par personne supplémentaire"]},
         "photo": "cours/in-the-studio"},
    ]},
    {"cle": "ensemble", "titre": {"en": "Together", "fr": "Ensemble"}, "experiences": [
        {"titre": {"en": "The atelier in your chalet", "fr": "L’atelier dans votre chalet"},
         "format": {"en": "By appointment · 2½ hours · up to 10 people", "fr": "Sur rendez-vous · 2 h 30 · jusqu’à 10 personnes"},
         "texte": {"en": "Anywhere in La Clusaz, I bring the studio to you: the materials, everything to protect the surfaces, and a project we choose together ahead of time. Made at your own table, it goes home with you as a keepsake of your stay.",
                   "fr": "Partout à La Clusaz et dans les Aravis, j’apporte l’atelier chez vous : le matériel, tout ce qu’il faut pour protéger les surfaces, et un projet choisi ensemble à l’avance. Réalisée à votre propre table, l’œuvre repart avec vous, en souvenir de votre séjour."},
         "prix": {"en": ["€700 for up to 6", "+€75 per extra guest"], "fr": ["À partir de 700 € jusqu’à 6 personnes", "+75 € par invité supplémentaire"]},
         "photo": "cours/table-dessin-cheminee"},
        {"titre": {"en": "Many hands, one painting", "fr": "Une œuvre à plusieurs mains"},
         "format": {"en": "About 3 hours, with a hot-drink break · 3 to 10 people · from age 8", "fr": "Environ 3 heures, avec une pause boisson chaude · 3 à 10 personnes · dès 8 ans"},
         "texte": {"en": "One painting, many hands. From a favourite view of the Aravis, or a group portrait if you prefer, each of you paints a strip in your own way. The strips come together as one striking piece for your wall, made by all of you.",
                   "fr": "Un seul tableau, plusieurs mains. À partir d’une vue des Aravis qui vous est chère, ou d’un portrait de groupe si vous préférez, chacun peint une bande à sa manière. Réunies, les bandes forment une pièce marquante pour votre mur, créée par vous tous."},
         "prix": {"en": ["€650 for up to 6", "+€75 per extra guest"], "fr": ["À partir de 650 € jusqu’à 6 personnes", "+75 € par invité supplémentaire"]},
         "photo": "cours/atelier-groupe-grande-table"},
        {"titre": {"en": "Dare together", "fr": "Oser ensemble"},
         "format": {"en": "2 hours, longer on request · 4 to 16 people · larger groups on request", "fr": "2 heures, plus long sur demande · 4 à 10 personnes"},
         "texte": {"en": "Birthdays, reunions, wedding weekends, or friends who fancy something different. Large collaborative pieces, or a masterpiece each: your call. Here art is the vehicle, not the goal: we have fun and dare to push our boundaries, together.",
                   "fr": "Anniversaires, retrouvailles, week-ends de mariage, ou amis en quête d’autre chose. Ici, l’art est le véhicule, pas le but : on s’amuse et on ose repousser ses limites, ensemble."},
         "prix": {"en": ["€450 for up to 6", "+€75 per extra guest"], "fr": ["À partir de 450 € jusqu’à 6 personnes", "+75 € par invité supplémentaire"]},
         "photo": "cours/groupe-cartes-de-voeux"},
    ]},
]

ATELIER_OUVERT = {
    "titre": {"en": "Bonus Time in the Studio", "fr": "L’atelier en accès libre"},
    "surtitre": {"en": "Every Friday and Saturday afternoon · Open to all", "fr": "Tous les vendredis et samedis après-midi · Ouvert à tous"},
    "nom": {"en": "Open studio afternoons", "fr": "Atelier ouvert"},
    "format": {"en": "Fridays & Saturdays, 14:30–17:30 · Up to 10 guests · Under-12s with a participating adult",
               "fr": "Vendredis et samedis, de 14 h 30 à 17 h 30 · Jusqu’à 10 personnes · Moins de 12 ans accompagnés d’un adulte participant"},
    "texte": {"en": "An open afternoon to make art at your own pace—great for bad-weather days, families, or bringing a current painting project. Includes basic art materials (or bring your own) and a hot drink, with optional guidance and boutique supplies on site. Booking ahead is recommended; check the calendar for occasional exhibition closures.",
              "fr": "Un après-midi ouvert pour créer à votre rythme : idéal les jours de mauvais temps, en famille, ou pour avancer sur une peinture en cours. Matériel essentiel et boisson chaude compris, avec des conseils si vous le souhaitez et d’autres fournitures en boutique sur place. Il est conseillé de réserver ; consultez le calendrier pour les fermetures occasionnelles liées aux expositions."},
    "prix": {"en": "€35 standard · €25 under-12s (with an adult) and returning students (2+ sessions) · €100 for 4 visits or a family of 4",
             "fr": "35 € plein tarif · 25 € moins de 12 ans (avec un adulte) et élèves ayant suivi 2 cours ou plus · 100 € les 4 entrées ou la famille de 4"},
    "temoignage": {"en": ("“We walked in here randomly for a coffee after coming down from the mountain and ended up staying for a spontaneous watercolor session. What a nice way to slow down and relax with the whole family.”", "Kathrin G. · Open studio afternoon"),
                   "fr": ("« Nous sommes entrés par hasard pour un café en redescendant de la montagne, et nous sommes finalement restés pour une séance d’aquarelle improvisée. Quelle belle façon de ralentir et de se détendre en famille. »", "Kathrin G. · Après-midi atelier ouvert")},
    "photo": "cours/atelier-libre-pastel",
}

PLEIN_AIR = {
    "titre": {"en": "Outdoors", "fr": "En plein air"},
    "surtitre": {"en": "When the weather warms up", "fr": "Aux beaux jours"},
    "nom": {"en": "Painting outdoors, en plein air", "fr": "Peindre dehors, sur le motif"},
    "format": {"en": "From late spring · Half-day, full-day, or multi-day sessions", "fr": "Dès la fin du printemps · Demi-journée, journée ou plusieurs jours"},
    "texte": {"en": "Take the easels out into the Aravis—to a meadow, a lakeshore, or a view of the peaks. We observe and photograph along the walk in, and shift into the studio if inclement weather rolls in. Make lunch part of the day however you like, whether packing a picnic or reserving a table with a view.",
              "fr": "Emportez les chevalets dans les Aravis : dans un alpage, au bord d’un lac, ou face aux sommets. Nous observons et photographions sur le chemin, et nous replions à l’atelier si le temps se gâte. Faites du déjeuner un moment de la journée à votre guise, pique-nique dans le sac ou table réservée avec vue."},
    "prix": {"en": ["Half day (3½ hours, incl. travel & hike): €250 for one +€110 per extra person", "Full day (6 hours, excl. lunch): €450 for one +€200 per extra person (up to 4)", "Multi-day: on request", "Premium materials included"],
             "fr": ["Demi-journée (3 h 30, trajet et marche compris) : 250 € pour une personne +110 € par personne supplémentaire", "Journée (6 h, hors déjeuner) : 450 € pour une personne +200 € par personne supplémentaire (jusqu’à 4)", "Plusieurs jours : sur demande", "Matériel haut de gamme inclus"]},
    "photo": "retraites/peinture-en-plein-air",
}

ARTISTE = {
    "titre": {"en": "Your creative coach", "fr": "Votre artiste"},
    "texte": {"en": ["Lisa Cirenza’s paintings have been shown at the Grand Palais and the Carrousel du Louvre in Paris, the Asian Art Biennale in Dhaka, the Kyoto Museum of Art and Aqua Art Miami during Art Basel week. In 2022 a curator working with UNESCO chose her work for ‘Personal Structures’ at Palazzo Mora, Venice, during the Biennale.",
                     "Selected for the permanent collection of the new Stanford Hospital in California, her work hangs there alongside David Hockney, Roy Lichtenstein and Ellsworth Kelly, and in corporate, state and private collections across Europe, Asia and North America. She received the Adobe Top Digital Artist award at the Salon d’Automne in Paris and designed Apple’s plein air sessions in San Francisco, leading live sessions on the giant screen of its flagship store.",
                     "She trained at the Royal Drawing School and Central Saint Martins in London, and in sumi-e in Tokyo. She paints and exhibits from her gallery-atelier in La Clusaz, where she also helps others find their own creative voice."],
              "fr": ["Sociétaire du Salon d’Automne, Lisa Cirenza a exposé au Salon des Artistes Français (Grand Palais) et au Salon National des Beaux-Arts (Carrousel du Louvre), à la Biennale d’art asiatique de Dacca et au Musée d’art de Kyoto. En 2022, un commissaire travaillant avec l’UNESCO a choisi son travail pour « Personal Structures » au Palazzo Mora, à Venise, pendant la Biennale.",
                     "Sélectionnées pour la collection permanente du nouvel hôpital de Stanford, en Californie, ses œuvres y côtoient celles de David Hockney, Roy Lichtenstein et Ellsworth Kelly. Lauréate du prix Adobe « Top Digital Artist » au Salon d’Automne, elle a conçu les sessions de peinture en plein air d’Apple à San Francisco et animé des sessions en direct sur l’écran géant de son magasin phare.",
                     "Elle s’est formée à la Royal Drawing School et à Central Saint Martins à Londres, puis au sumi-e à Tokyo. Elle peint et expose dans sa galerie-atelier de La Clusaz, où elle transmet son savoir pour aider chacun à trouver sa propre voix."]},
}

APPROCHE = {
    "titre": {"en": "My approach", "fr": "Mon approche"},
    "texte": {"en": ["You take home a moment well observed, a physical memory of time spent connecting: to the world around you, to those around you, and to yourself.",
                     "Every session starts with looking, really looking, until you see the way an artist sees: the big shapes, and how all the minute details fit within. But you must trust what you see, and let go of “doing it right” to make room for your own voice. Creative fundamentals are our building blocks: composition, colour theory, mark making, and how our tools and paints work. Just enough science to enjoy the creative journey."],
              "fr": ["Vous repartez avec un instant bien observé, le souvenir tangible d’un temps passé à vous relier : au monde qui vous entoure, à ceux qui vous entourent, et à vous-même.",
                     "Chaque séance commence par regarder, vraiment regarder, jusqu’à voir comme voit un artiste : les grandes formes, et la façon dont tous les petits détails s’y inscrivent. Encore faut-il faire confiance à ce que l’on voit, et lâcher l’envie de « bien faire » pour laisser place à sa propre voix. Les fondamentaux de la création sont nos bases : la composition, la théorie des couleurs, le geste et la trace, le fonctionnement de nos outils et de nos peintures. Juste assez de science pour prendre plaisir au voyage créatif."]},
}

CONTACT = {
    "titre": {"en": "Let’s chat", "fr": "Parlons-en"},
    "intro": {"en": "Each bespoke session is exclusively yours: just you, a pair, a family or a group of friends.",
              "fr": "Chaque séance sur mesure vous est exclusivement réservée : en solo, à deux, en famille ou entre amis."},
    # Anglais seulement : la phrase française de la carte renvoie au QR code imprimé (« Scannez le code »)
    "details": {"en": "Send me a few details, and I’ll reply with ideas and dates.", "fr": None},
    "rarete": {"en": "I teach only a few exclusive sessions each month, Sunday to Thursday. Book before you travel, and your place at the table will be waiting.",
               "fr": "Je ne donne que quelques séances exclusives par mois, du dimanche au jeudi. Réservez avant votre départ, et votre place à la table vous attendra."},
}

BON_A_SAVOIR = {
    "titre": {"en": "Good to know", "fr": "Bon à savoir"},
    "items": {"en": [("Good to know.", "Prices include VAT and materials, except in Go Further, where you work with your own: getting to know them is part of the practice. For a first sumi-e session, I provide ink and brushes. English and French spoken."),
                     ("Ages.", "From age 8 (digital painting from 12, encaustic from 14). At open studio, under-12s come with an adult who joins in."),
                     ("Families.", "Family of 4 (2 adults, 2 children): watercolour €200 (+€20 per extra child), carnet de voyage €210."),
                     ("Booking.", "50% deposit, balance on the day. Free cancellation up to 72 hours before; after that, your deposit becomes a gift voucher, valid 12 months."),
                     ("Gift vouchers", "for any experience, valid 12 months."),
                     ("Outdoor days.", "Lunch is not included."),
                     ("Where.", "Espace Créa-Tea-Vité, 27 Passage du Mont Blanc, 74220 La Clusaz."),
                     ("Contact.", "cirenza.com · Instagram @espacecreateavite")],
              "fr": [("Bon à savoir.", "Prix TTC, matériel compris, sauf en « Aller plus loin » : vous y travaillez avec le vôtre, car apprendre à le connaître fait partie de la pratique. Pour une première séance de sumi-e, je fournis encre et pinceaux. Français et anglais parlés."),
                     ("Âges.", "Dès 8 ans (peinture numérique dès 12 ans, encaustique dès 14 ans). À l’atelier ouvert, les moins de 12 ans viennent avec un adulte qui participe."),
                     ("Familles.", "Famille de 4 (2 adultes, 2 enfants) : aquarelle 200 € (+20 € par enfant supplémentaire), carnet de voyage 210 €."),
                     ("Réservation.", "Acompte de 50 %, solde le jour même. Annulation gratuite jusqu’à 72 h avant ; au-delà, l’acompte devient un bon cadeau valable 12 mois."),
                     ("Bons cadeaux", "pour toute expérience, valables 12 mois."),
                     ("Journées en plein air.", "Le déjeuner n’est pas compris."),
                     ("Où.", "Espace Créa-Tea-Vité, 27 Passage du Mont Blanc, 74220 La Clusaz."),
                     ("Contact.", "cirenza.com · Instagram @espacecreateavite")]},
}
