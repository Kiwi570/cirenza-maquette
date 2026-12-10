# Historique

## v9.0 · 10 décembre 2026 · lettre de Lisa du 10 décembre

Site Wix Headless de TEST et maquette Vercel uniquement ; cirenza.com n'est pas modifié (lecture seule).

Adresses (R1 à R6) :
- Les pages prennent les adresses du site actuel de Lisa, sans « .html », en anglais et sous `/fr/` : `/artworks`, `/bio`, `/cvhighlights`, `/press`, `/original-works`, `/commissions`, `/espace-crea-tea-vite`, `/privateclasses`, `/privatehire`, `/exhibitions`, `/connect`, `/june2027retreat`, `/sept2027alpinepause`, `/website-terms-and-privacy-policy`. Les autres gardent leur nom.
- Toutes les redirections passent en 301 : les 13 de sa liste, `/blog/…` vers `/post/…`, `/product-page/…` vers `/original-works`, chaque adresse en « .html » vers l'adresse sans « .html », les anciennes adresses de la maquette. `vercel.json` n'utilise plus `cleanUrls` (qui répond 308) : une règle par page.
- Retirées : les règles de `/creativitesansfrontieres`, `/service-page/…` (règle de groupe), `/feed`, `/single-post/…`, et celles des 8 pages « sans équivalent » (Lisa envoie sa décision).

Étape 1 sans boutique (P3, P4) :
- Un seul réglage, `BOUTIQUE_EN_LIGNE` dans `outils/contenu.py` : panier, icône, pages produit, prix et boutons d'achat disparaissent du site public. `/original-works` garde les œuvres et « Enquire about this work ». `--boutique oui` pour la copie d'entraînement.

Stages (E1) et textes (E2, annexes A à D) :
- Textes de la lettre recopiés mot pour mot ; suppressions de l'annexe B ; « On my easel » ; phrase du pied de page ; notes d'atelier. Les jumeaux français sans texte de Lisa sont laissés tels quels ou vides et listés pour elle.
- Page Espace refaite selon l'annexe D : nom complet, titre sur deux lignes, panorama au premier écran, logo sur une bande `#172B48`, horaires, annonces, adresse et plan, bloc L'Ourson supprimé, plus aucun émoji, titres écrits une seule fois.

Horaires (E2.10) :
- Lus dans les collections Wix « Horaires » et « Exceptions », relus par le navigateur à chaque visite. `assets/data/horaires.json` et l'éditeur `/manage/opening-hours` sont supprimés, ainsi que l'annonce « Fermeture de saison ». Nouveau : `outils/horaires_wix.py`, `outils/horaires-wix.json`.
- Vérifié de bout en bout : une fermeture ajoutée dans « Exceptions » s'affiche sur le site (annonce et statut « Closed ») sans publication, puis disparaît quand la ligne est supprimée.

Recherche (E2.15) :
- Plein texte : « plein air » et « matcha » donnent des résultats ; « retreat » et « retraite » montrent d'abord Painting in Paradise et Alpine Creative Pause ; le mot « Search » n'apparaît qu'une fois en haut de la page.

Vérifié : 73 pages sur ordinateur et téléphone (146 chargements, aucune erreur de script, aucune image cassée, aucun défilement horizontal), audit statique des liens, des ancres et des redirections.

Après la mise en ligne, le même jour :
- Vérifié en ligne : les 72 adresses répondent, les 243 redirections répondent 301 vers la bonne page, 18 adresses sans règle répondent 404 ; avant tout choix dans le bandeau, aucun cookie, aucun stockage, aucun appel de mesure ; trois envois réels de formulaires reçus par le Wix de test.
- Page Espace (D10) : la galerie défilante est nommée par son titre (`aria-labelledby`) au lieu de le répéter ; chaque titre n'existe qu'une fois dans le HTML.
- `outils/tableau_adresses.py` et `outils/adresses/` : tableau des redirections demandé par Lisa (R5). `REPONSES-LISA-4.md` : compte rendu Z, liste L, réponses S1 et S5.

Ne peut pas être tenu sur l'hébergement Wix de test : adresses sans « .html », redirections, retrait du badge « Built on Wix Headless » et des scripts de mesure Wix (E2.12, E2.13).

## v8.9 · 9 décembre 2026 · pages plus légères sur téléphone

Site Wix Headless de TEST uniquement ; cirenza.com n'est pas modifié.

Constat de l'audit : sur un téléphone récent (écran très dense), le navigateur chargeait presque partout la plus grande taille d'image, faute de taille intermédiaire. La police du nom de Lisa pesait 331 Ko pour un seul titre.

Corrigé :
- Images : une taille intermédiaire est ajoutée (1100 px pour les œuvres, 1200 px pour les photos ; 108 fichiers, `outils/tailles_intermediaires.py`). Les vignettes annoncent aussi leur vraie largeur à l'écran. Aucune image n'est recadrée ni retouchée.
- Poids des images chargées sur un téléphone de 390 px, page parcourue jusqu'en bas (mesure locale, avant → après) : accueil 2,7 → 2,1 Mo ; œuvres 8,3 → 4,4 Mo ; œuvres disponibles 2,6 → 2,1 Mo ; retraite 2,2 → 1,8 Mo ; l'Espace 1,4 → 1,2 Mo.
- Site Wix : la taille intermédiaire est fabriquée par Wix à partir de la grande image déjà en médiathèque (aucun nouvel envoi d'image).
- Police Fraunces (le nom de Lisa sur l'accueil) : 331 Ko → 54 Ko, rendu identique au pixel près (ordinateur, téléphone, français). Les fichiers complets restent dans `outils/polices` pour les images de partage.
- Lecteurs d'écran et commande vocale : trois boutons avaient un nom lu qui ne reprenait pas le texte affiché (panier de l'en-tête, vidéo de l'Espace, vidéos du processus). Le nom lu commence maintenant par le texte visible.

Vérifié après ces changements : 93 pages sur ordinateur et téléphone (186 chargements, aucune erreur de script, aucune image cassée, aucun défilement horizontal), 821 images affichées à trois densités d'écran sur le site et sur la copie Wix, tous les parcours visiteur (boutique, fiche produit, panier, formulaires, rétractation, cookies, devises, recherche).

Laissé tel quel, voulu :
- Effet de lecture mot à mot (accueil, presse) et étapes d'itinéraire estompées tant qu'elles ne sont pas actives (retraites) : contraste faible par dessin.
- Chiffres de 11 px dans les pastilles de la carte des retraites.

## v8.8 · 9 décembre 2026 · audit complet avant la bascule

Site Wix Headless de TEST uniquement ; cirenza.com n'est pas modifié.

Audit : 93 pages lues une à une (liens, ancres, images, champs, données structurées, plan du site), puis ouvertes en navigateur sur ordinateur et sur téléphone (erreurs de script, images, défilement horizontal, accessibilité WCAG A et AA), les 162 anciennes adresses testées en ligne, et tous les parcours rejoués (boutique, fiches, panier, formulaires, cookies, rétractation).

Corrigé :
- Téléphone : le bouton du menu n'avait plus de nom pour les lecteurs d'écran. Il s'appelle de nouveau « Menu », puis « Close » / « Fermer » une fois ouvert.
- Téléphone : la barre du haut était en 12 px et le nom du lieu coupé (« Espace … »). Elle passe à 13 px ; le statut des horaires s'affiche en entier, seul sur les écrans étroits, avec « Espace » dès 400 px de large.
- Téléphone : noms de la carte des retraites agrandis ; petits liens (« Paramètres des cookies », « Rechercher », changement de langue, liens fléchés) portés à 24 px de haut au moins.
- Accueil : le bouton « Prints » / « Tirages » n'appliquait pas le filtre (le filtre était écrit après l'ancre). Il arrive maintenant sur les tirages.
- Clavier : les bandes de photos, le panorama de l'Espace et les tableaux des pages légales (quand ils défilent) peuvent recevoir le focus et portent un nom.
- Contraste : la pastille de l'altimètre est opaque (son texte ambre passait sous le seuil AA au-dessus du pied de page bleu).
- Devises : les équivalents en livres, dollars et yens utilisaient des taux d'exemple du 20 novembre (4 à 7 % d'écart). Le site lit maintenant le taux du jour chez Wix (Currency Converter, source XE) au moment où le visiteur choisit une devise ; rien n'est gardé dans le navigateur. Si Wix ne répond pas, des taux de repli du 9 décembre servent.
- Plan du site : la page de recherche (non indexée) n'y figure plus ; la page 404 est toujours « noindex ».
- Éditeur des horaires (page cachée) : « outil interne » au lieu de « outil de la maquette ».

Préparé pour la bascule :
- Option `--lancement` du générateur : indexation ouverte (82 pages, les 11 pages privées ou techniques restent « noindex »), adresses canoniques, plan du site et données structurées sur `https://www.cirenza.com`, 170 redirections permanentes, plus d'en-tête `X-Robots-Tag`, fichiers `_redirects` et `_headers` pour Cloudflare Pages ou Netlify. Vérifié dans une copie ; la maquette en ligne ne change pas.

Constaté, non corrigé :
- Les 21 liens externes vers d'autres sites (presse, réseaux, cartes) n'ont pas pu être ouverts depuis l'outil de développement (réseau fermé) : à cliquer une fois à la main. Trois sont en `http://` (bit.ly, Made in Shoreditch, archive Mailchimp).
- L'effet de lecture mot à mot (accueil, presse) affiche les mots en clair avant leur lecture : contraste faible voulu, plein contraste une fois lus.
- Sept titres de page dépassent 70 caractères (Google les coupera).

Reste à faire avant de pointer le domaine (dépend des accès de Lisa) :
- Paiement : le panier affiche encore « Commande test : aucun paiement n'a été prélevé ». À remplacer par le paiement Wix de son site (Stripe de la SAS, acompte de 200 €, e-mail de commande : 4.5, 10.1, 10.2).
- Formulaires, boutique et accusé de réception vivent sur le site Wix de test : à recréer ou relier sur son site.
- Quatre œuvres renvoient vers des articles du blog actuel (« Read the story and watch the video ») : après la bascule, ces adresses mèneront à « Studio notes » tant que le nouveau site n'affiche pas les articles.
- Mailchimp (5.4), nom de la collection lucite (7.1), choix de l'hébergeur.

## v8.7 · 9 décembre 2026 · rétractation en ligne (lettre de Lisa, 4.2)

Site Wix Headless de TEST uniquement ; cirenza.com n'est pas modifié.

- Pied de page de toutes les pages : lien « Withdraw from the contract here » / « Renoncer au contrat ici ».
- Nouvelle page `/withdrawal` et `/fr/withdrawal` : nom, courriel, numéro de commande, bouton « Confirm withdrawal » / « Confirmer la rétractation ». La phrase d'introduction est reprise mot pour mot des CGV de Lisa (point 9) ; le générateur s'arrête si elle n'y figure plus.
- Après l'envoi, la page affiche ce qui vient d'être envoyé, avec la date et l'heure. Le numéro de commande peut arriver dans l'adresse (`?order=…`) : ce sera le lien du futur e-mail de commande (4.5).
- Wix, site de test : formulaire « Withdrawal » (Wix Forms) et automatisation « Withdrawal · acknowledgment of receipt ». Elle envoie tout de suite à l'acheteur un e-mail d'accusé de réception, en anglais puis en français, avec son nom, son numéro de commande, la date et l'heure. Texte provisoire, à valider par Lisa.
- Vérifié : 32 contrôles en navigateur (EN, FR, téléphone, envoi incomplet refusé, échec signalé, lien présent sur les 93 pages), un envoi réel accepté par Wix, e-mail vérifié en aperçu.
- À tester depuis une connexion normale : la réception de l'e-mail. Les envois partis de l'outil de développement sont classés en indésirables par Wix (adresse IP), donc l'automatisation ne se déclenche pas pour eux.
- Reste à construire : l'e-mail de commande (4.5), le vrai panier avec Stripe et l'acompte de 200 € (10.1, 10.2), Mailchimp (5.4), les redirections dans Wix (10.3).

## v8.6 · 9 décembre 2026 · relecture de la lettre de Lisa, point par point

Site Wix Headless de TEST uniquement ; cirenza.com n'est pas modifié.

- Bandeau cookies (4.1) : bouton « Details » / « Détails ». Il ouvre la vue détaillée : les deux catégories de la politique de cookies de Lisa (Essential, Functional), mot pour mot, lues dans `outils/legal/politique_cookies-<langue>.html`. La case « Functional » est décochée par défaut ; « Save my choice » / « Enregistrer mon choix » enregistre le choix par catégorie. « Accepter » et « Refuser » restent de même taille.
- Pied de page et page cookies en français : « Paramètres des cookies », comme dans sa politique (au lieu de « Réglages des cookies »).
- Étiquettes mono (9) : les quatre dernières sous 13 px passent à 13 px (sélecteur Artiste / Espace du menu, petit bouton, « (optional) » des formulaires, message des vidéos du procédé).
- Relecture complète de la lettre : parties 2, 5, 6, 7, 8 et 9 conformes ; 4.3 et 4.4 conformes.
- Reste à construire : le bouton de rétractation en ligne (4.2), l'e-mail de commande (4.5), le vrai panier avec Stripe et l'acompte de 200 € (10.1, 10.2), Mailchimp (5.4). Les redirections (10.3) n'existent que dans `vercel.json` : elles sont à créer dans le gestionnaire de redirections Wix au moment de la bascule.
- Vérifié en navigateur : bandeau (EN, FR, mobile), 77 pages balayées, panier, formulaires.

## v8.5 · 9 décembre 2026 · nettoyage avant la bascule

Site Wix Headless de TEST uniquement ; cirenza.com n'est pas modifié.

- Retiré partout : le bloc « Un seul compte de paiement · Stripe · SAS Atelier Truffle · SIRET » (boutique et pages d'œuvre).
- Panier : plus de ligne « Un seul panier, un seul paiement… », plus de « SAS Atelier Truffle · Stripe », plus de « Prix à compléter ».
- Pied de page : plus de forme juridique ni de SIRET (ils restent dans les mentions légales, reliées sur chaque page).
- Boutique : surtitres et introduction sans vendeur ni mode de paiement.
- Portfolio : plus de note sur Artwork Archive, plus de cadre « Visuel à demander », plus de note « à valider avec l'artiste ».
- Fiche d'une œuvre : une ligne seulement quand la donnée existe (plus de « à compléter », « telles qu'indiquées sur le site », « à vérifier », « image à confirmer »).
- Retirées aussi : les notes « sur le site final… » (sessions de co-création), « déjà en ligne sur cirenza.com » (vidéos), « tels que publiés sur le site actuel » (témoignages).
- Bandeau cookies : un vrai lien vers la politique de cookies, à la place de « texte de Lisa à venir ».
- Gardés : les six pages légales mot pour mot, la ligne « Organisé et facturé par… » des inscriptions, les cases des formulaires.
- Encore simulé : le paiement. Après « Commander », le panier affiche « Commande test : aucun paiement n'a été prélevé. » tant que le panier Wix n'est pas branché.
- Vérifié en navigateur : 77 pages balayées (texte affiché après JavaScript), panier, fiches, bandeau cookies, mobile.

## v8.4 · 9 décembre 2026 · une page dédiée par œuvre de la boutique

Site Wix Headless de TEST uniquement ; cirenza.com n'est pas modifié.

- Une page par produit Wix Stores : `/available-works/<slug>`, `/fr/oeuvres-disponibles/<slug>`. L'image et le titre des cartes de la boutique y mènent.
- Grande image et vignettes de toutes les photos, prix, formats, panier, description, « Enquire about this work », livraison et CGV.
- Page relue en direct dans Wix Stores (prix, formats, stock, photos) ; original vendu, produit retiré, panne de Wix gérés.
- Page « libre » (`/available-work?slug=…`) pour un produit ajouté dans Wix après la dernière génération.
- Titre, description, adresse canonique, données structurées `Product`, plan du site, recherche ; redirections `/product-page/<slug>`.
- Vérifié en navigateur : vraies données Wix (EN, FR, ordinateur, mobile), données simulées, panne, navigation.

## v8.3 · 9 décembre 2026 · boutique lue en direct dans Wix Stores

Site Wix Headless de TEST uniquement ; cirenza.com n'est pas modifié.

- « Available Works » / « Œuvres disponibles » lit Wix Stores en direct depuis le navigateur : prix, formats et prix par format, stock, toutes les photos, produits ajoutés ou masqués par Lisa.
- Original vendu : pastille rouge « Sold » / « Vendu », bouton inactif. Format épuisé : grisé. Tirage épuisé : « Sold out » / « Épuisé ».
- Vignettes des photos sous l'image principale.
- Traductions FR gardées par identifiant de produit tant que le texte anglais de Wix n'a pas changé ; sinon, le texte de Lisa tel quel.
- Si Wix ne répond pas, les cartes du générateur restent.
- Le bouton du panier garde les identifiants Wix (produit, variante) pour l'étape 2. Équivalents en devises et compteurs des filtres recalculés après la lecture.
- Vérifié en navigateur : vraies données Wix (EN, FR), données simulées (vendu, épuisé, nouveau produit, produit retiré, texte changé), panne de Wix ; formulaires revérifiés.

## v8.2 · 9 décembre 2026 · texture de la cire à gratter

- Mail de Lisa « Texture for scrape away image » : sa photo de cire remplace la couche dorée de l'image à gratter (accueil, au-dessus de Cool Reflections). Deux tailles en WebP (1200 et 640 px de large), centrées sans déformation. Vérifié en navigateur, sur ordinateur et sur mobile.

## v8.1 · 9 décembre 2026 · boutique et formulaires sur le site Wix Headless de test

Site Wix Headless de TEST uniquement (`outils/wix_headless.py`) ; cirenza.com n'est pas modifié.

- **Boutique** : 9 produits recréés dans Wix Stores (catalogue V3) d'après l'export de Lisa : 5 tirages visibles (description 6.5), 3 originaux (description + phrase 6.6), affiche masquée ; SKU, prix, stocks et 28 images ; Chasing The Ephemeral sans les variantes « White » (6.3). Cinq catégories comme dans son Wix. Nos pages utilisent les images et les identifiants du site de test (`outils/boutique_wix.py`).
- **Formulaires** : Wix Forms installé ; inscription de juin, inscription de septembre, contact et lettre d'information créés avec les textes de Lisa mot pour mot. Nos formulaires y envoient leurs réponses (jeton de visiteur anonyme, rien de stocké dans le navigateur) ; choix envoyés en anglais, langue de la page en champ caché.
- **Lettre d'information** : inscription comme contact Wix abonné ; Mailchimp à relier.
- **Contact** : bouton « Send / Envoyer » ; message prêt à envoyer par courriel si Wix ne répond pas.
- Correctif : le formulaire envoyé ne reste plus affiché sous le remerciement.
- Vérifié en navigateur (envois interceptés) : les 4 formulaires, l'échec du contact, les pages FR et EN ; trois vrais envois de test (contact, juin, lettre) depuis le serveur, puis suppression.

## v8 · 9 décembre 2026 · lettre de Lisa du 6 décembre

Réponses point par point : `REPONSES-LISA-3.md`. cirenza.com n'est pas modifié (lecture seule).

- **Pages légales et CGV** copiées mot pour mot depuis les PDF de Lisa, en anglais et en français : mentions légales, confidentialité, cookies, conditions d'utilisation, conditions générales de vente (avec le formulaire de rétractation), paiement et annulation des retraites. Adresses /legal-notice, /privacy, /cookies, /terms-of-use, /terms-of-sale, /retreat-terms (français sous /fr/) ; les anciennes adresses y renvoient. Aucun crochet publié ; date de mise à jour écrite le jour de la mise en ligne ; téléphone et adresse de retour remplis.
- **Pied de page** : les six liens légaux sur toutes les pages ; « VAT FR83 989 397 146 » / « TVA FR83 989 397 146 ».
- **Accroche** (8 décembre) : « Learn to see like an artist. And find the courage to say it your way. » / « Apprenez à voir comme une artiste. Et trouvez le courage de le dire à votre façon. »
- **Séances sur mesure** : la carte des expériences créatives de Lisa (dix expériences en trois familles, atelier ouvert, plein air, approche, témoignages, bon à savoir, tarifs exacts). Français : sa carte ; anglais : sa page /privateclasses, rien de traduit par nous.
- **Formulaires** : cases 5.1 (conditions des retraites, obligatoire, lien vers /retreat-terms), 5.2 (données de santé, obligatoire dès qu'un champ santé est rempli, texte d'aide), 5.3 (photos) et 5.4 (lettre d'information), décochées par défaut ; toutes les options de logement.
- **Boutique** : les cinq tirages et les trois originaux du Wix Stores de Lisa, avec leurs variantes, prix et images servies par Wix ; filtres Originaux / Tirages ; section « Lucite blocks » / « Blocs en lucite » ; délais de livraison renvoyés vers les CGV.
- **Panier** : case obligatoire « I have read and accept the terms of sale » / « J'ai lu et j'accepte les conditions générales de vente » (lien vers les CGV), bouton « Order with obligation to pay » / « Commander avec obligation de paiement ».
- **Polices et couleurs** : Lora pour les titres et le texte (italique pour les citations), Fraunces seulement pour le nom de Lisa, bleu profond `#172B48` pour le pied de page et le bandeau des témoignages ; étiquettes en 13 px graisse normale, adresse en 15 px ; grands titres un peu réduits.
- **En-tête** : plus aucun chevauchement entre 1 280 et 1 600 px (libellé « Search » seulement au-delà de 1 680 px).
- **Notes de maquette retirées** : « Mock-up », « to come », « example », lieux « à confirmer », transporteur « à confirmer », documentaire BBC « titre et année à venir ».

## v7.2 · 26 novembre 2026 · un seul compte de paiement

- La SAS vend aussi les œuvres (accord du comptable de Lisa) : le Stripe artiste est retiré. Un seul panier, un seul paiement, à l'Espace Créa-Tea-Vité (SAS Atelier Truffle).
- Pied de page, Commissions and Available Works, panier, pages légales : plus de mention « artiste-auteur » ni du SIRET artiste ; la SAS et son SIRET partout où l'on vend.
- Import Artwork Archive : `outils/import_artwork_archive.py` (images, Portfolio, règles de sélection), prêt pour l'export de Lisa.

## v7.1 · 25 novembre 2026 · nouvelle phrase de Lisa

- Partout (accueil, pied de page, déclaration, Notes d'atelier, `llms.txt`) : « Most people look up and see the Alps. I see a record of time, still being written, and light coaxing new life from every layer. » Version française : notre traduction, à relire par Lisa.

## v7 · 20 novembre 2026 · deuxième liste de Lisa

Réponses point par point : `REPONSES-LISA-2.md`.

- **Portfolio** : nouveau nom de Works (menu Artiste). « Enquire about this work » écrit à atelier@cirenza.com, aucun prix.
- **Commissions and Available Works** : nouveau nom de la boutique. Bloc Commandes en tête (texte et photos de Lisa à venir, trois commandes du Portfolio en attendant), bouton « Discuss a commission ». Chaque œuvre disponible affiche un prix ; « Price to come from Artwork Archive » quand il n'est pas encore public.
- **Bouton « Read the story and watch the video »** sur la fiche et sous l'œuvre dans les salles, seulement si un lien existe. Exemples : trois œuvres de Cuba et St Paul's, vers de vrais articles du blog actuel.
- **Devises** : sélecteur EUR, GBP, USD, JPY dans le pied de page de toutes les pages ; chaque prix en euros reçoit son équivalent (≈), le choix est gardé ; le paiement reste en euros. Taux d'exemple ; site final : convertisseur de Wix (taux XE quotidiens).
- **Cookies** : choix gardé 6 mois puis redemandé. Chaque vidéo garde une vignette « hébergée par Vimeo / Wix » avec « Accept and play » et « Cookie settings » tant que le visiteur n'a pas accepté.
- **Pages légales** EN/FR (mentions, confidentialité, cookies, conditions d'utilisation) liées du pied de page, avec les faits vérifiés : prestataires et données, stockage du navigateur, cookies de Vimeo (`__cf_bm`). L'ancienne adresse /website-terms-and-privacy-policy y renvoie.
- **Recherche** : libellé « Search » à côté de la loupe sur grand écran, champ en tête du menu, lien dans le pied de page.
- **Correctif** : sur mobile, le menu repasse en une colonne (la grille à 5 colonnes de la v6 l'écrasait).

## v6.1 · 20 novembre 2026 · copie sur le site Wix headless

- La maquette est en ligne à l'identique sur le site headless « Lisa Cirenza – Atelier » :
  https://headless-znxwbqojlvv-kiwixteam-1409.wix-site-host.com (63 pages, 440 images dans la médiathèque Wix).
  cirenza.com n'est pas modifié.
- Version « html » des liens : la recherche et les boutons d'inscription des retraites pointent juste depuis toutes les
  pages, y compris en français.
- `site.js` lit l'adresse des images dans `assets/js/medias.js` quand il existe (copie Wix), sinon dans `assets/`.
- Outil `outils/copie_wix.py` et table `connecteurs/medias-wix.tsv` (procédure dans `connecteurs/README.md`).

## v6 · 20 novembre 2026 · retours de Lisa (courriel du 20 novembre)

Réponses point par point : `REPONSES-LISA.md`.

**Retiré** : anciens postes en finance et en conseil (y compris dans les sources), retraite de mai 2027 (A Creative Pause), « places restantes », lien vers l'éditeur d'horaires, chalet privatif et remise pour participants déjà venus sur les pages, page modèle du cours en plein air, FAQ inventées (Lisa envoie la sienne), comptoir de l'Espace dans la boutique.

**Corrigé** :
- Alpine Creative Pause (septembre), noms des retraites et des séries en français sur les pages françaises.
- Maisons et Jardins mai 2022.
- Bio courte avec Dacca et le Salon d'Automne.
- La Gravité de la Grâce de décembre 2026 à avril 2027 (texte de la page en ligne, avec Le Petit Lapin).
- Prix en fourchette seule (phrase de Lisa) ; inscription anticipée de 100 € jusqu'au 5 décembre 2026.
- Programme jour par jour de juin repris mot pour mot de la page en ligne.
- Fermeture de saison jusqu'au 2 décembre dans les horaires.

**Ajouté** :
- Choix Artist | Espace ; menus de Lisa (Works avec la déclaration, Bio, CV, Press, Available Works ; L'Espace, Boutique & Tea Room, Co-Creating Sessions, Bespoke Courses & Workshops, Gather at the Espace, Contact ; Exhibitions & Events).
- Pages Boutique & Tea Room, Co-Creating Sessions, Exhibitions & Events, échéancier et conditions d'annulation (texte de Lisa, coordonnées de la SAS).
- Formulaires d'inscription /regjune27 et /septregistration : mêmes champs que les formulaires Wix en ligne, rattachés à leurs identifiants Wix, consentement santé, confirmation.
- « Enquire about this work » sur les pages d'œuvres et la fiche.
- Recherche sur tout le site.
- Bandeau cookies (« Refuser » aussi visible qu'« Accepter », rien de facultatif avant l'accord).
- Les trois vidéos du procédé du site actuel (chargées au clic, après accord).
- 145 redirections couvrant les 80 adresses vues dans Search Console.
- Les formulaires, la recherche et l'outil d'horaires restent en noindex après le lancement (`MAQUETTE = False` le jour J).

## v5 · novembre 2026 · réunion de suivi (horaires, SEO et GEO, connexions)

**Horaires**
- Une seule source, `assets/data/horaires.json`, au format des futures collections Wix « Horaires » et « Exceptions » : statut ouvert ou fermé, listes d'horaires, annonces de la barre du haut et données structurées en découlent.
- Éditeur pour Lisa (`/manage/opening-hours`, `/fr/gestion/horaires`, hors menu, lien en bas de page) : semaine, deuxième plage, fermetures et horaires spéciaux, messages anglais et français, aperçu sur tout le site, téléchargement du fichier.

**SEO et GEO**
- 53 titres et 52 descriptions uniques ; adresse de référence, `hreflang` (en, fr, x-default), `og:url`, `og:locale` sur chaque page.
- Données structurées : Person, ProfilePage, WebSite, ArtGallery et CafeOrCoffeeShop avec horaires, Event (trois retraites), FAQPage, ItemList de VisualArtwork, BreadcrumbList.
- `sitemap.xml`, `robots.txt` avec plan du site, `llms.txt` pour les moteurs de réponse.
- 57 redirections depuis les adresses de l'actuel site Wix (sitemap lu le 20 novembre 2026) ; le reste est à trancher (blog, résidence de mai, abonnements) : `AUDIT-SEO-GEO.md`.

**Pages**
- Retraites : places restantes (exemples), FAQ « Avant de réserver ».
- Cours privés : trois catégories, huit expériences avec durée, groupe et tarif (exemples), « Comment ça marche » pour les hôtels et conciergeries, lien « Demander cette séance » qui pré-remplit le formulaire.
- Presse : podcast (lien à venir).
- Boutique : tirages creativehub avec format, papier et référence (SKU) par variante, prix d'exemple.
- Contact : champs propres à chaque demande, envoi vers l'adresse de l'atelier ou de l'Espace selon l'objet.
- Invitation discrète vers l'autre langue selon la langue du navigateur, sans redirection.

**Connexions (site final en Wix Headless)**
- `connecteurs/artwork_archive_vers_wix.py` : export CSV d'Artwork Archive vers Wix Stores (création, masquage des œuvres vendues), mode essai par défaut, testé sur un export d'exemple.
- `connecteurs/README.md` : mail de vente à Lisa (automatisation Wix), connexion creativehub officielle à Wix, plan B par l'API.

## v4 · 11 novembre 2026 · brief de Lisa (« cirenza.com — content and design brief »)

Le brief de Lisa est la source unique des textes de l'artiste : textes anglais repris mot pour mot, traduits en français. La structure de la maquette est gardée (défilement en strates numérotées, fond crème, anglais officiel, horaires en haut, citation du FT, deux SIRET, comptes à rebours).

**Positionnement : « A Record of Time »**
- Titre : « Painter of light, water, rock and time » ; ligne d'accueil et description du brief ; citation : « Most people look up and see the Alps. I see a record of time being erased. »
- Accueil réordonné : ouverture (œuvre récente, en attendant la montagne à facettes), 01 Déclaration, 02 The Geology of the Invisible (Cool Reflections à gratter), 03 la série en tête puis l'Archive, 04 À l'atelier en ce moment, 05 Éditions de collection, 06 Presse, 07 L'Espace, 08 Trois retraites, lettre d'information.
- Calme visuel : plus de parallaxe ni de bandes qui glissent au défilement, plus de mots qui s'allument sur la citation, lettre d'information sans photo de fond.

**Œuvres**
- « A Record of Time » (`/works/a-record-of-time`, `/fr/oeuvres/strates-du-temps`) mène, en quatre groupes : sur le chevalet, glace-eau-roche, cire noir et blanc sur papier, Cool Reflections (Grand Palais 2025).
- Les séries anciennes (Cuba, London Tube, numérique, Hope and Optimism avec Dream Big…) passent sous « Archive », sur l'accueil, la page Œuvres et la boutique.

**L'artiste, parcours, presse, notes d'atelier**
- L'artiste : Emergence en ouverture, déclaration complète (`#declaration`), biographie longue en six couches (`#bio`), « Water, pigments, heat and wax », biographie courte pour la presse, liens PDF « à venir ».
- Parcours : CV sélectif du brief (formation, collections, expositions, à venir, foires, distinctions, presse, publications, conférences) ; « CV 2024 » et son PDF retirés.
- Presse : titre de l'article du FT (Rachel Spence, octobre 2017) ; anciennes parutions repliées dans « Archive ».
- Nouvelle page « Studio notes » (`/studio-notes`, `/fr/notes-d-atelier`) : le texte de Chamonix, le chevalet, recherches et procédé.

**Espace, cours, retraites**
- Nouvelle page « Private bespoke courses » (`/private-courses`, `/fr/cours-prives`) pour hôtels, conciergeries et organisateurs ; la page Cours reste en ligne mais sort de la navigation.
- Trois retraites 2027, toutes à La Clusaz : A Creative Pause (15 – 20 mai, programme à compléter), Painting in Paradise (21 – 26 juin, une journée au lac d'Annecy), Alpine Encaustics: Texture, Depth & Creative Voice (6 – 11 septembre, remplace Alpine Pause et Molten Magic, anciennes adresses redirigées).
- Grille de prix par chambre (2 450, 2 850, 3 295 €, chalet pour deux 5 500 €, partenaire non peintre 4 795 €), réductions, petite ligne sur les salles de bains.

**Boutique**
- Comptoir de l'atelier filtré en « A Record of Time », « Tirages · creativehub », « Archive » ; cinq petites encaustiques d'Artwork Archive avec leur prix (photo à venir).
- Éditions de collection : blocs d'acrylique 15 × 20 cm, trois séries.

**Technique**
- Barre du haut : Espace Créa-Tea-Vité, adresse, ouvert ou fermé ; annonces de fermeture datées (`ANNONCES` dans `outils/contenu.py`), affichées seulement pendant leurs dates.
- Lettre d'information : la langue de la page choisit la liste (anglaise ou française).
- Version 4 (`?v=4`), 51 pages, images de partage régénérées.

## v3 · 11 novembre 2026 · retours de Lisa

Construit en comparant la v2 (commit 4cbf194) et la v3, fichier par fichier.

**Une maison, deux côtés**
- Bascule « Atelier | Espace » dans l'en-tête et le menu ; liens et couleur selon le côté (ambre pour l'atelier de l'artiste-auteur, bleu pour l'Espace en SAS).
- Pied de page à deux colonnes : forme juridique, SIRET, courriel et réseaux de chaque entité ; « Mentions légales » et « Politique de confidentialité » en texte simple, à compléter.
- Nouvelle page Boutique (`/shop`, `/fr/boutique`) : comptoir de l'atelier (15 éditions limitées, 45 originaux sur demande, filtre gardé dans l'adresse) et comptoir de l'Espace (séances d'atelier ouvert à 30 €, places de retraite sur demande). Deux paniers, deux paiements simulés (Stripe 1 et Stripe 2), tampon de reçu, compteurs dans l'en-tête, l'œuvre s'envole vers le bon panier.

**Accueil, avec les mots de la nouvelle page d'accueil de Lisa**
- Accroche « Painting light, water, rock and time » ; œuvre d'ouverture : celle de son accueil (glacier qui se jette dans la mer).
- Section « Lire le temps » : l'Anthropocène, « In a melting world, I paint hope as light » (balayage de lumière), photos de Lisa à 4 ans, à 17 ans sur le champ de glace de Juneau, et aujourd'hui.
- « Sous la surface » reprend ses mots de Wax Fusion (le paradoxe, l'antidote au regard pressé).
- Nouvelle section « Portes d'entrée » : Collectionner, Créer, Visiter, Réunir (les publics de la réunion), « Ici, chacun trouve sa porte d'entrée » (M2616) ; les deux vantaux s'ouvrent au défilement.
- Presse : Wax Fusion et M2616 en tête. Retraites : Painting in Paradise et Autumn Alpine Pause.

**Œuvres**
- Nouvelle salle « Light, Water, Rock and Time » : 11 œuvres récentes du dossier de photos (titres à compléter depuis Artwork Archive).
- Titres et techniques tirés de Wax Fusion : Emergence (100 × 70 cm, nouvelle photo en haute définition, loupe), Seaside Village and the Pink Flowers (100 × 70 × 4 cm), Stand Tall and Face the Light (108 × 108 cm), Rose Coloured Glasses ; Dream Big devient « peinture numérique en couches sur Dibond ».
- Artwork Archive comme base maîtresse : `outils/artwork_archive.py` fusionne l'export CSV (titres, dimensions, années, techniques, statuts, prix masqués par défaut).
- Index public d'Artwork Archive (profil lisa-cirenza, lu à travers un moteur de recherche) : 15 fiches consignées dans `outils/artwork_archive_index.json` ; « The Grunge and the Glow of Havana » passe en vendue (et quitte la boutique), « Bank » datée de 2016.
- Where Do I Begin? : image confirmée (c'est celle que Lisa affiche avec ce titre sur sa nouvelle page d'accueil), mention « image à confirmer » retirée.

**L'artiste, presse, Espace, cours**
- L'artiste : section « Avec ses mots » (Wax Fusion, M2616) ; la photo réelle de Lisa à 17 ans remplace l'évocation générée ; nouvelle couche « À 50 ans, le grand saut ».
- Presse : dossier Wax Fusion (couverture, citations, lien vers le numéro à la p. 18) et article M2616 (à paraître).
- L'Espace : « De L'Ourson à Créa-Tea-Vité » (rénovation pensée par Lisa, cloche du Népal, piano, démonstrations, jeunes artistes, JO 2030) et la vidéo de visite, chargée au clic ; l'exposition La Gravité de la Grâce est présentée comme terminée.
- Cours : Painting with Fire 6 (cours en ligne, Essence of Mulranny) et cours privé en plein air (à compléter).
- Parcours : Salon d'Automne 2026 et La Gravité de la Grâce ajoutés à 2026.

**Retraites**
- Autumn Alpine Pause (6 – 11 septembre 2027, 8 participants, 2 450 – 3 295 €) remplace Molten Magic : pourquoi une pause, le poulet, la sauce et les épices, le carnet de recettes, deux recettes d'atelier, six jours, témoignages ; les anciennes adresses redirigent.
- Painting in Paradise : nouveaux prix (2 450 – 3 295 €), navettes, petit-déjeuner à l'atelier, jour 6, nouveaux témoignages, « A bit more about me ».

**Technique**
- Version 3 (`?v=3`), date du jour calculée à la génération.
- noindex dans chaque page et dans `vercel.json`, en-têtes nosniff et Referrer-Policy, plus de règle Cache-Control, `robots.txt` sans blocage.
- Images de partage 1200 × 630 en JPG, une par page et par langue (`assets/partage`), adresses absolues.
- Textes d'au moins 12 px partout.
- Nouveaux outils : `ajouter_medias.py` (ajout d'images sans tout repréparer), `medias_outils.py`, `images_partage.py`, `artwork_archive.py`.

## v2

- « Voir au mur » à l'échelle réelle, grattage de cire, six bandes de photos réelles qui glissent au défilement.

## v1

- Maquette « Strates » : 41 pages, anglais et français, salles d'exposition, fiche d'œuvre avec loupe, retraites, Espace.
