# Lisa Cirenza · maquette v9.0 (direction « Strates », série « A Record of Time »)

Site statique (HTML, CSS, JavaScript), sans étape de construction, prêt pour Vercel.
Adresse de la maquette : https://cirenza-maquette.vercel.app

- Anglais à la racine (version officielle), français sous `/fr/`.
- 73 pages (anglais et français), aux adresses du site actuel de Lisa : `/artworks`, `/bio`, `/cvhighlights`, `/press`, `/original-works`, `/commissions`, `/espace-crea-tea-vite`, `/privateclasses`, `/privatehire`, `/exhibitions`, `/connect`, `/june2027retreat`, `/sept2027alpinepause`, `/regjune27`, `/septregistration`, `/retreat-terms`, `/website-terms-and-privacy-policy`, les mêmes sous `/fr/`. Table complète : `outils/contenu.py`, `PAGES`.
- Site final : **Wix Headless**. Notre code reste la vitrine (GitHub, hébergement comme la maquette, branches de prévisualisation et retour en arrière inchangés) ; Wix sert de coulisses (Wix Stores, paiements, collections CMS que Lisa modifie).
- `vercel.json` (écrit par le générateur) : une règle par page pour l'adresse sans « .html », une redirection 301 de chaque adresse en « .html » vers l'adresse sans « .html », les redirections 301 des anciennes adresses (`outils/seo.py`), noindex (`X-Robots-Tag`) tant que le site est une maquette, en-têtes de sécurité de base. Jamais de `X-Frame-Options`.
- Polices hébergées avec le site (`assets/polices`) : Lora (titres et texte), Fraunces (le nom de Lisa seulement) et IBM Plex Mono, licence SIL OFL. Fraunces est servie en version allégée (réglages du titre figés, lettres latines seulement, 54 Ko au lieu de 331) ; les fichiers complets restent dans `outils/polices` pour les images de partage.
- Images en trois tailles (640, 1100 ou 1200, 1600 px) : le navigateur prend la plus petite qui suffit à l'écran. Sur le site Wix, la taille intermédiaire est fabriquée par Wix à partir de la grande image.
- Formulaires envoyés au site Wix Headless de test (Wix Forms). Rétractation en ligne : page `/withdrawal` et `/fr/withdrawal`, lien « Renoncer au contrat ici » en pied de page, accusé de réception envoyé par Wix. Boutique : fermée sur le site public pour l'étape 1 (un seul réglage, voir « v9.0 ») ; la page des œuvres disponibles montre les œuvres sans prix, avec « Enquire about this work ». Sur la copie d'entraînement (`--boutique oui`), la boutique est lue en direct dans Wix Stores, panier et paiements encore simulés.
- Devises : le taux du jour est lu chez Wix (Currency Converter) quand le visiteur choisit la livre, le dollar ou le yen ; des taux de repli servent si Wix ne répond pas.
- **Bascule** : `python3 -I outils/generer.py <copie du dépôt> --lancement` produit le site prêt pour le domaine de Lisa (indexation ouverte sauf pages privées, adresses canoniques sur `https://www.cirenza.com`, redirections permanentes, fichiers `_redirects` et `_headers` pour Cloudflare Pages ou Netlify). `--domaine https://…` change le domaine. À lancer dans une copie : la maquette en ligne reste en `noindex`. Le générateur rappelle alors ce qui reste à brancher (paiement, site Wix de Lisa, articles du blog).

## v9.0 · lettre de Lisa du 10 décembre 2026

Site Wix Headless de TEST et maquette Vercel uniquement ; cirenza.com n'est pas modifié.

- **Adresses** : chaque page répond à l'adresse du site actuel de Lisa, sans « .html », en anglais et sous `/fr/` (table `PAGES` de `outils/contenu.py`). Les redirections sont toutes en 301 : les 13 de sa liste (`outils/seo.py`, `SECTION_3`), `/blog/…` vers `/post/…`, `/product-page/…` vers `/original-works`, les adresses en « .html », les anciennes adresses de la maquette. Les 8 pages « sans équivalent » de sa liste n'ont aucune règle (`ORPHELINES`) : elle envoie sa décision.
- **Boutique, un seul réglage** : `BOUTIQUE_EN_LIGNE` dans `outils/contenu.py`. À `False` (étape 1) : plus de panier ni d'icône, plus de pages produit, plus de bouton d'achat ni de prix ; la page `/original-works` garde les œuvres et « Enquire about this work ». Copie d'entraînement : `python3 -I outils/generer.py <copie> --boutique oui`.
- **Horaires** : lus dans les collections Wix « Horaires » (7 lignes : `numero` 1 = lundi … 7 = dimanche, `ouvert`, `debut`, `fin`, `debut2`, `fin2`, `surRendezVous`) et « Exceptions » (`du`, `au`, `ferme`, `debut`, `fin`, `afficherDes`, `messageEn`, `messageFr`). Le navigateur les relit à chaque visite : une heure changée dans le tableau de bord Wix change sur le site sans nouvelle publication. `python3 -I outils/horaires_wix.py .` rafraîchit la copie `outils/horaires-wix.json` que le générateur écrit dans les pages (premier affichage, données structurées, navigateur sans JavaScript). Les deux collections existent sur le site de test ; elles sont à créer dans le site Wix de Lisa au transfert.
- **Recherche** : plein texte. L'index (`assets/data/recherche-en.json`, `-fr.json`) contient le texte de chaque page ; les deux retraites sortent en tête pour « retreat », « retraite », « stage ».
- **Page Espace** : panorama au premier écran, logo rond sur une bande `#172B48`, horaires, annonces, adresse et plan sur la page (`assets/img/plan/espace-la-clusaz.webp`, fond © OpenStreetMap, image hébergée avec le site), titres écrits une seule fois.
- **Textes** : ceux de la lettre, mot pour mot. Aucune phrase n'a été écrite ou traduite par nous ; ce qui manque est vide et figure dans la liste envoyée à Lisa.
- **Tableau des redirections pour Lisa (R5)** : `python3 -I outils/tableau_adresses.py .` écrit `outils/adresses/redirections-R5.csv` (ce que demande sa lettre) et `redirections-hors-liste.csv` (anciennes adresses trouvées sur son site, absentes de sa liste), à partir de `vercel.json`. Réponse écrite : `REPONSES-LISA-4.md` (tableau Z, liste L, réponses S1 et S5).
- **Ce que l'hébergement Wix de test ne sait pas faire** : adresses sans « .html », redirections, retrait du badge « Built on Wix Headless » et des scripts de mesure Wix. Ces points sont tenus sur l'hébergement relié à GitHub (maquette Vercel) ; Wix reste les coulisses (formulaires, boutique, horaires).

## Une maison, deux côtés (réunion de cadrage)

Un seul site, deux univers clairement séparés, une couleur chacun :

| | Atelier · Lisa Cirenza Fine Art | Espace Créa-Tea-Vité |
|---|---|---|
| Forme | artiste-auteur, SIRET 888 534 534 00019 | SAS, SIRET 989 397 146 00014 |
| Pages | Œuvres et salles, L'artiste, Notes d'atelier, Parcours, Presse | L'Espace, Cours privés, Retraites, Événements privés |
| Vend | originaux, éditions limitées (impression à la demande), commandes | séances d'atelier, places de retraite, boutique (matériel, cadeaux) |
| Paiement | compte Stripe n° 1 | compte Stripe n° 2 |
| Couleur | ambre de cire `#8a4f0e` | bleu des murs de l'Espace `#24486a` |

- En-tête : bascule « Atelier | Espace » ; les liens changent selon le côté où l'on se trouve.
- Pied de page : deux colonnes, une par entité, avec forme juridique, SIRET, courriel et réseaux propres.
- Boutique : deux comptoirs, deux paniers, deux encaissements. Une commande ne mélange jamais les deux entités. L'œuvre ajoutée s'envole vers le panier de son comptoir.

### Architecture proposée pour le site final (headless)

- **Wix** reste l'outil d'administration : textes, pages, retraites, cours, agenda (Wix CMS), boutique (Wix Stores), réservations (Wix Bookings). Lisa modifie les contenus elle-même ; la mise en page reste dans le code (dépôt GitHub au nom de Lisa).
- **Artwork Archive** reste la base maîtresse des œuvres (voir plus bas).
- **Domaine** : reste chez GoDaddy, pointé vers l'hébergement du site.
- **Un seul compte Stripe** (depuis la v7.2) : celui de la SAS Atelier Truffle, qui vend aussi les œuvres.
- **Montage retenu (v8)** : le catalogue Wix Stores de Lisa est l'ancien (V1), donc la migration « Moving your site to a custom frontend » est impossible. Proposition : Wix Headless « géré par nous » sur son propre site (même abonnement, même Stripe), pages hébergées hors de Wix, paiement sur la page sécurisée de Wix. Détail : `REPONSES-LISA-3.md`, point 1.3.
- **SumUp** : terminaux de l'Espace, sans lien avec le site.

## Base des œuvres : Artwork Archive

Artwork Archive (https://www.artworkarchive.com/pieces) est la base de référence : titres, dimensions, années, techniques, prix, disponibilités et numéros d'inventaire y sont tenus par Lisa. `outils/catalogue.py` n'en est que le relevé de travail.

1. Dans Artwork Archive : Pieces, puis Export, au format CSV.
2. `python3 -I outils/artwork_archive.py export.csv --rapport` : rapproche chaque pièce par numéro d'inventaire (table `CORRESPONDANCES` du script) ou par titre, et écrit `outils/artwork_archive.json`.
3. `python3 -I outils/generer.py . --liens propres` : les données d'Artwork Archive l'emportent sur le relevé.

Les prix ne s'affichent que si `AFFICHER_PRIX = True` dans `outils/generer.py` (décision de Lisa) ; sinon « prix sur demande ».

**État au 11 novembre 2026.** La page privée (`/pieces`) demande la connexion de Lisa. Son profil public, https://www.artworkarchive.com/profile/lisa-cirenza (environ 40 œuvres), est protégé par une vérification anti-robot : il ne peut pas être lu par un script, et elle n'a pas été contournée. Ce que l'index d'un moteur de recherche en montre est consigné dans `outils/artwork_archive_index.json` (15 fiches, sans images) :
- appliqué au site : « The Grunge and the Glow of Havana » est vendue (titre exact d'Artwork Archive, retirée de la boutique) ; « Bank » est de 2016 (prix connu, non affiché) ;
- absentes du site et à importer avec l'export : Where the Mountains Breathe (2025, encaustique sur papier, 34 × 25,5 cm, 145 €), Light Across the Thaw (encaustique sur panneau, 30 × 30 cm, 240 €), Blissful Light (2024, 200 €), Doucement Entrelacés (2024, 80 €), The Silence of Thawing Waters, Talking to the Wild (2023), The Blues (2021), Lost in the trees, and missing the Forest (2019), Cycles, Heat Waves, Chasing the Ephemeral (240 €), UH-Huh (125 €), A moment in Havanna (150 €) ;
- certaines de ces œuvres sont sans doute parmi les 11 œuvres récentes sans titre de la maquette, mais sans les images rien ne permet de les rapprocher : aucun titre n'a été attribué au hasard.

## v8.4 · une page dédiée par œuvre de la boutique (9 décembre 2026)

Site Wix Headless de TEST uniquement ; cirenza.com n'est pas touché (son plan du site public a seulement été lu pour les adresses).

- **Une page par produit Wix Stores** : `/available-works/<slug>` en anglais, `/fr/oeuvres-disponibles/<slug>` en français (même slug que dans Wix). Dans la boutique, l'image et le titre de chaque carte y mènent.
- **Contenu** : grande image, toutes les photos en vignettes, type (original, tirage), titre, prix, choix du format, bouton du panier, description, « Enquire about this work » (courriel à atelier@, comme sur le Portfolio), livraison et retrait, lien vers les CGV. Retour « All available works ».
- **En direct, comme les cartes** : la page relit Wix Stores à l'ouverture (prix, formats, stock, photos, texte). Original vendu : « Sold » / « Vendu ». Produit retiré ou masqué dans Wix : « This work is no longer available. » / « Cette œuvre n'est plus disponible. », sans prix ni bouton. Si Wix ne répond pas, la page du générateur reste telle quelle.
- **Nouveau produit ajouté par Lisa** : sa carte apparaît dans la boutique et mène à une page « libre » (`/available-work?slug=…`, `/fr/oeuvre-disponible?slug=…`), remplie entièrement en direct. À la génération suivante du site, il reçoit sa page à adresse propre (ajouter le produit dans `outils/boutique_wix.py`).
- **Référencement** : titre, description, adresse canonique, liens anglais / français, image de partage et données structurées `Product` (prix et disponibilité mis à jour par le navigateur d'après Wix) ; pages ajoutées au plan du site et à la recherche du site. La page « libre » est en noindex.
- **Redirections** (à la bascule) : `/product-page/<slug>` de l'ancien site vers la nouvelle page du même produit ; les autres produits de l'ancien site vont vers la boutique, comme avant.
- Vérifié en navigateur : vraies réponses Wix (EN, FR, ordinateur et mobile), réponses simulées (prix changé, format épuisé, original vendu, produit retiré, nouveau produit sur la page libre, slug inconnu, devise GBP, vignettes, panier), panne de Wix, navigation boutique → page → retour.

## v8.3 · boutique lue en direct dans Wix Stores (9 décembre 2026)

Étape 1 sur 3 (étape 2 : vrai panier Wix et paiement Stripe ; étape 3 : le reste du site relié à Wix). Site Wix Headless de TEST uniquement ; cirenza.com n'est pas touché.

- La page « Available Works » / « Œuvres disponibles » lit le catalogue Wix Stores depuis le navigateur du visiteur (identifiant public, jeton visiteur anonyme, aucun cookie, rien de stocké) : nom, prix, formats et prix de chaque format, stock, toutes les photos. Code : `boutiqueDirecte()` dans `assets/js/site.js`.
- **Ce que Lisa change dans Wix apparaît sans nous** : un prix, un format, une photo ajoutée, un produit masqué (il disparaît), un nouveau produit (il apparaît, rangé selon sa catégorie : Original Paintings → Originaux, Limited Edition Prints → Tirages, une catégorie « lucite » → Bloc en lucite).
- **Stock** : un original vendu (stock à 0) reste affiché avec une pastille rouge « Sold » / « Vendu » et un bouton inactif ; un format de tirage épuisé est grisé dans la liste ; un tirage entièrement épuisé affiche « Sold out » / « Épuisé ».
- **Photos** : la première en grand, les autres en vignettes sous l'image (les mises en situation des tirages, par exemple).
- **Traductions** : chaque carte garde son identifiant Wix (`data-wix-id`) et le texte anglais que nous avons traduit (`data-source`). Tant que ce texte n'a pas changé dans Wix, la page française garde notre traduction. Si Lisa le modifie, la page française montre son nouveau texte tel quel, jamais une traduction de notre cru, jusqu'à la mise à jour de la traduction (`outils/boutique_wix.py`).
- **Secours** : si Wix ne répond pas, les cartes écrites par le générateur restent affichées telles quelles.
- Le bouton « Add to basket » garde l'identifiant du produit et de la variante Wix, prêts pour le vrai panier (étape 2).
- Vérifié en navigateur : vraies réponses Wix (pages EN et FR, 8 appels), réponses simulées (original vendu, prix changé, format épuisé, tirage épuisé, produit retiré, texte modifié, deux nouveaux produits, devise GBP, vignettes, filtres, ajout au panier), panne de Wix.

## v8.2 · texture de la cire à gratter (mail de Lisa du 9 décembre 2026)

- Accueil, « La géologie de l'invisible » : la couche à gratter au-dessus de Cool Reflections est maintenant la photo de cire envoyée par Lisa (« Texture for website scrape »), à la place de la couche dorée. La photo couvre toute l'œuvre, centrée, sans déformation.
- Fichiers : `assets/img/decors/texture-cire-lisa-3x4-1200.webp` et `-640.webp` (photo HEIC d'origine 4284 × 5712, convertie ; le navigateur charge la petite version sur les petits écrans).

## v8.1 · boutique et formulaires sur le site Wix Headless de test (9 décembre 2026)

Tout est sur le site Wix Headless de TEST « Lisa Cirenza – Atelier » (`outils/wix_headless.py`). cirenza.com n'est jamais modifié : son export a seulement été lu.

- **Boutique Wix Stores (catalogue V3)** : les 9 produits de son export, recréés avec leurs SKU, prix, stocks et toutes leurs images (28, importées dans la médiathèque du site de test). Tirages visibles avec la description 6.5, originaux avec leur description et la phrase 6.6, Chasing The Ephemeral sans les deux variantes « White » sans SKU (6.3), 59 × 84 à 600 € (6.4, à confirmer), affiche Stand Tall And Face the Light créée mais masquée. Catégories comme dans son Wix : Original Paintings, Limited Edition Prints, Living Life Outside the Lines, Ode to Eau, Posters (masquée). Identifiants des produits et des variantes : `outils/boutique_wix.py` (pour le futur panier) ; les images de nos pages viennent maintenant du site de test.
- **Wix Forms** : quatre formulaires créés, avec les libellés et les cases de Lisa mot pour mot : inscription de juin (Painting in Paradise Registration), inscription de septembre (Alpine Creative Pause Registration), contact, lettre d'information. Nos pages envoient leurs réponses avec un jeton de visiteur anonyme, demandé au moment de l'envoi et gardé en mémoire seulement (rien de stocké dans le navigateur). Les choix (logement, niveau, activités, objet du contact) partent en anglais, quelle que soit la langue de la page ; un champ caché indique la langue. Les réponses arrivent dans le tableau de bord Wix du site de test (Formulaires).
- **Lettre d'information (5.4)** : la case et le formulaire du pied de page inscrivent la personne comme contact Wix abonné aux e-mails. La synchronisation avec Mailchimp reste à brancher (lien du formulaire d'inscription Mailchimp de Lisa, ou accès à son compte).
- **Contact** : si l'envoi à Wix échoue, le message reste prêt à partir par la messagerie du visiteur, comme avant.
- Correctif : après l'envoi, le formulaire restait affiché sous le message de remerciement (règle `display: grid` plus forte que `hidden`).
- Pas encore branché : l'acompte de 200 € et le panier (avec Stripe), prévus ensemble.
- Note de test : envoyés depuis un serveur de centre de données, les envois sont classés en indésirables par Wix (motif `IP_BLOCKLISTED`). Depuis une connexion normale, ils arrivent dans les réponses. Les envois de test ont été supprimés.

## v8 · lettre de Lisa du 6 décembre 2026

Voir `REPONSES-LISA-3.md` (réponses point par point, en français, à envoyer à Lisa) et `CHANGELOG.md`.
- **Pages légales et CGV** mot pour mot depuis ses PDF : `outils/legal/*.html` (un fichier par page et par langue, `{{DATE}}` devient la date de mise en ligne). Adresses : /legal-notice, /privacy, /cookies, /terms-of-use, /terms-of-sale, /retreat-terms (et /fr/…).
- **Séances sur mesure** : `outils/carte_experiences.py` (carte de Lisa en français, sa page /privateclasses en anglais).
- **Boutique** : `outils/boutique_wix.py` (cinq tirages et trois originaux de son Wix Stores, images servies par Wix), case CGV obligatoire et bouton « Order with obligation to pay ».
- **Formulaires** : cases 5.1 à 5.4 (`CASES` dans `outils/contenu.py`).
- **Polices et couleurs** : Lora, Fraunces pour son nom, bleu profond `#172B48` pour le pied de page.

## v7 · deuxième liste de Lisa (20 novembre 2026)

Voir `REPONSES-LISA-2.md` (réponses point par point, en anglais, à envoyer à Lisa).
- **Portfolio** (ex-Works) avec « Enquire about this work » vers atelier@cirenza.com, sans prix ; **Commissions and Available Works** (ex-boutique) avec un bloc Commandes en tête et un prix sur chaque œuvre disponible.
- **Bouton « Read the story and watch the video »** par œuvre, seulement si un lien existe (`outils/contenu.py`, `HISTOIRES`).
- **Devises** (EUR, GBP, USD, JPY) dans le pied de page, prix indicatifs, paiement en euros (`DEVISES`).
- **Cookies** : choix gardé 6 mois ; vignette « hébergée par Vimeo / Wix » avec « Accept and play » sur chaque vidéo.
- **Pages légales** (EN/FR) : mentions, confidentialité, cookies, conditions d'utilisation, avec les faits vérifiés.
- **Recherche** plus visible : libellé dans l'en-tête, champ en tête du menu, lien dans le pied de page.

## v6 · retours de Lisa du 20 novembre 2026

Voir `REPONSES-LISA.md` (réponses point par point, à envoyer à Lisa) et `CHANGELOG.md`. Architecture retenue : un seul site (ce code), deux coulisses Wix.
- **Espace (SAS Atelier Truffle)** : le site Wix actuel de cirenza.com, avec ses formulaires d'inscription (juin `2ba9da25-…`, septembre `a0aeff52-…`), Wix Payments (compte Stripe de la SAS), Bookings, contacts, automatisations, blog (35 articles) et traductions.
- **Artiste (Lisa Cirenza, artiste-auteur)** : le site Wix headless créé le 20 novembre (`385612fb-…`, Wix Stores), pour Available Works, tirages creativehub et éditions, avec le second compte Stripe.

## v5 · ce qui a été ajouté après la réunion de suivi (novembre 2026)

- **Horaires, une seule source** : depuis la v9.0, les deux collections Wix CMS « Horaires » et « Exceptions » (voir « v9.0 »). Le fichier `assets/data/horaires.json` et l'éditeur `/manage/opening-hours` n'existent plus.
- **SEO et GEO** : titres et descriptions uniques, adresses de référence, `hreflang`, données structurées schema.org, `sitemap.xml`, `robots.txt`, `llms.txt`, FAQ des retraites, 57 redirections de l'ancien site Wix. Détail et liste du jour du lancement : `AUDIT-SEO-GEO.md`.
- **Retraites** : places restantes sur les cartes et les fiches (chiffres d'exemple), FAQ « Avant de réserver ».
- **Formulaire de contact** : champs propres à chaque demande (retraite, cours privé, événement), envoyés vers la bonne adresse (atelier ou Espace) en lignes « Libellé : valeur », lisibles par Lisa comme par un futur agent.
- **Cours privés** : catégories, expériences, durée, groupe et tarif par expérience, déroulé pour les hôtels et conciergeries (tout en exemples, en attendant la synthèse de Lisa).
- **Presse** : le podcast (lien à venir, lecteur chargé au clic).
- **Boutique** : tirages creativehub avec format, papier et référence (SKU) par variante (prix d'exemple).
- **Langue** : invitation discrète vers l'autre langue selon le navigateur, une seule fois, sans redirection.
- **Connexions** : `connecteurs/README.md` (Artwork Archive vers Wix par export CSV et script, mail de vente à Lisa, creativehub par sa connexion Wix officielle).

### Exemples à remplacer (marqués « example » sur le site)

| Où | Quoi | Fichier |
|---|---|---|
| Retraites | Places réservées (moitié pour juin et septembre, réunion) | `outils/retraites.py`, `PLACES` |
| Presse | Podcast : émission, titre, lien | `outils/contenu.py`, `PRESSE` |

## Revenir en arrière

Chaque version publiée est gardée dans une branche du dépôt (`archive/v2` à `archive/v7.2`). Vercel garde aussi chaque déploiement.
- Le plus rapide : Vercel, onglet Deployments, choisir le déploiement voulu, puis « Promote to Production ».
- Ou dans GitHub : remettre `main` sur la branche d'archive voulue.

## Sources

- **v4** : « cirenza.com — content and design brief », de Lisa à Charles (novembre 2026) : source unique des textes de l'artiste (positionnement, déclaration, bios, notes d'atelier, CV sélectif, presse, retraites et prix). Textes anglais repris mot pour mot.
- **v3** : nouvelle page d'accueil de cirenza.com (novembre 2026), pages des retraites, Wax Fusion n° XIV (automne 2026, p. 18 – 31), article M2616 (à paraître), vidéo « Un petit tour de l'Espace » (Vimeo, chargée au clic), dossier de photos du 5 novembre 2026.

## Réponses aux questions de Lisa (brief, « My questions for you »)

- **Les éditions de collection dans la même boutique, avec leur filtre ou leur page ?** Oui. Elles sont vendues par l'atelier, donc sur le même compte Stripe que les œuvres. La maquette les montre dans la boutique (section « Collectors' editions », filtre de l'atelier) ; sur le site final, une collection « Collectors' editions » dans Wix Stores, avec sa propre page.
- **Quel format et quel hébergement pour les vidéos ?** Des clips courts (30 à 90 s) en MP4 H.264 1080p, hébergés sur Vimeo (déjà utilisé pour la visite de l'Espace), avec les sous-titres français en fichier `.vtt` ajouté à la vidéo ; le lecteur ne se charge qu'au clic, comme dans la maquette, pour que la page reste rapide. Pour de très courtes boucles muettes de procédé (chaleur, cire, eau), un MP4 de 2 à 4 Mo servi avec le site suffit.
- **Mettre à jour « In the studio now » soi-même en une ou deux minutes ?** Oui, sur le site final : une collection Wix CMS « À l'atelier » (une photo, une phrase, l'œuvre liée) que Lisa modifie depuis son téléphone. Dans la maquette, ce bloc se règle dans `outils/contenu.py` (`SERIE_ACTUELLE`) et `outils/catalogue.py` (groupe « On my easel »).
- **Est-ce que cela change le devis ?** Réponse de Charles. Ajouts de la v4 par rapport au cadrage : pages Studio notes, Private bespoke courses et A Creative Pause, grille de prix par chambre, éditions de collection en boutique, annonces de fermeture, CV restructuré, deux listes de lettre d'information.

## À fournir par Lisa (à compléter)

- **Depuis la réunion de suivi :** le lien du podcast (émission, titre), les articles M2616 et Wax Fusion parus, les horaires définitifs, la synthèse des cours privés (catégories, expériences, tarifs), l'accès à creativehub (ou la connexion faite ensemble), les chiffres de remplissage des retraites.
- **Artwork Archive (priorité)** : l'export de l'inventaire (Pieces, tout sélectionner, Export, CSV ou Excel), idéalement avec les images. Il donne titres, dimensions, années, techniques et prix des œuvres récentes (affichées « titre à compléter »), des œuvres sur le chevalet et des petites encaustiques de la boutique (affichées « photo à venir »).
- **Images annoncées dans le brief** : la montagne à facettes de l'ouverture (une œuvre récente la remplace en attendant), le visage qui se dissout dans l'eau et l'écume (déclaration), l'abstraction bleu pâle griffée et la montagne brumeuse sur l'eau sombre, Cool Reflections en entier et en détail à la lumière du jour, les photos d'expédition du champ de glace de Juneau, les blocs d'acrylique photographiés comme des objets, l'exposition des taxis de Londres.
- **PDF** : CV complet et dossier de presse (liens « à venir » sur la page de l'artiste).
- **A Creative Pause** : le programme jour par jour (la page annonce « programme à venir »).
- **Alpine Encaustics** : la maquette reprend les textes de l'ancienne page Alpine Pause (pourquoi ralentir, le poulet, la sauce et les épices, six jours) : à confirmer ou à remplacer.
- **À vérifier dans le brief** :
  - Financial Times : le brief cite « NYC Commuters » comme image d'ouverture de l'article, la légende de l'article dit « NYC Contrasts ».
  - Maisons et Jardins : 2021 dans le brief ; la version en ligne de l'article est datée de mai 2022.
  - Salles de bains : la grille dit « private shower and washbasin », la petite ligne explique « Private bathroom » ; harmoniser le libellé.
  - Wax Fusion et M2616 ne sont pas dans la liste de presse du brief ; la maquette les garde en tête, comme les plus récents.
  - Orthographe : « Jean-Pierre Braz » (brief) ou « Brazs » (ancien site).
  - BBC : titre et année du documentaire.
- **Boutique** : partenaire d'impression (creativehub), papiers et prix de chaque tirage ; prix des éditions de collection ; transporteur et tarifs ; politique de prix des originaux.
- **Cours privés** : durées, tailles de groupe et tarifs partenaires.
- **Mentions légales, politique de confidentialité, conditions générales de vente** pour chacune des deux entités ; hébergeur ; assurances.
- **Lettre d'information** : les deux listes Mailchimp (anglaise : collectionneurs et retraites ; française : l'Espace).
- **Prochaine exposition** à l'Espace et horaires définitifs (19 h ou 18 h 30).

## Modifier les contenus

Les textes et données sont dans `outils/` (exclu du déploiement) : `contenu.py`, `retraites.py`, `catalogue.py`.
Puis, depuis le dossier du site :

```
python3 -I outils/images_partage.py .
python3 -I outils/generer.py . --liens propres
```

Fermetures exceptionnelles : ajouter une ligne à `ANNONCES` dans `outils/contenu.py` (dates de début et de fin, texte anglais et français) ; elle s'affiche en haut de toutes les pages pendant ces dates seulement.

Nouvelles images : les déposer dans un dossier `oeuvres/<id>.jpg` et `photos/<dossier>/<nom>.jpg`, les déclarer dans `outils/ajouts_v3.json` (ou un nouveau manifeste), puis `python3 -I outils/ajouter_medias.py <dossier> .`. Lancer ensuite `python3 -I outils/tailles_intermediaires.py .` pour créer les tailles intermédiaires. Les œuvres ne sont jamais recadrées ni retouchées : seul le redimensionnement est appliqué.

## À la mise en ligne définitive

- Retirer : noindex (balise `robots` des pages et `X-Robots-Tag` de `vercel.json`), mention « Maquette », formulaires, paniers et paiements simulés, mentions « à compléter ».
- Brancher : Wix (CMS, Stores, Bookings), les deux comptes Stripe, l'export Artwork Archive, la lettre d'information.
- Garder : les crédits des photos, la mention « Photo d'ambiance » sur les images d'ambiance générées.
