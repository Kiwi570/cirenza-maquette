# Réponses à Lisa · lettre du 6 décembre 2026 · 9 décembre 2026

> **Charles, avant d'envoyer :** complète les lignes marquées ✎ (dates et créneaux), puis supprime ce bloc.

Bonjour Lisa,

Merci pour ta lettre très claire. Je reprends ta numérotation.

- **Fait** : tu peux le voir dès aujourd'hui sur l'adresse de test de la maquette (version 8) : https://headless-znxwbqojlvv-kiwixteam-1409.wix-site-host.com
- **À faire avec toi** : tout ce qui touche ton site Wix actuel. Je n'y ai rien modifié, je l'ai seulement consulté.

---

## 1. Calendrier, tests et transfert

### 1.1. Le 8 et le 15 décembre

- **Le 8 décembre** : je te dois une réponse franche. Le site n'était pas prêt pour tes vrais tests.
  - Les textes, les pages et la boutique sont prêts : c'est la version 8 de la maquette.
  - Il n'est pas encore relié à ton site Wix ni au Stripe de la SAS. Je ne peux pas le faire sans toi (point 1.3).
- **Le 15 décembre** : il reste possible si la séance 1 a lieu au plus tard le ✎ ___ décembre. Après la séance, il faut environ ✎ ___ jours de travail pour relier les produits, le panier et les formulaires, puis tes tests.
- **Ma règle** : je te confirme la date de bascule seulement quand tu as vu fonctionner un achat et un acompte sur l'adresse de test.

### 1.2. À quel site Wix et à quel Stripe

- **Aujourd'hui** : la maquette est sur un site Wix de test, dans mon compte (« Lisa Cirenza – Atelier »).
  - Il a huit produits de test (tes cinq tirages et tes trois originaux, recopiés) et trois formulaires de test. Aucun paiement réel n'y est possible.
  - Il ne touche pas cirenza.com.
- **Après la séance 1** : le nouveau site est relié à **ton** site Wix actuel :
  - ton compte et ton abonnement Premium (pas de deuxième abonnement) ;
  - tes produits, tes formulaires et tes contacts ;
  - le Stripe de la SAS Atelier Truffle, déjà branché sur ton site.

### 1.3. La méthode « Moving Your Site to a Custom Frontend »

- **Tu as vu juste**, mais j'ai vérifié en lecture seule : ton site utilise **l'ancien catalogue Wix Stores** (88 produits).
  - Cette méthode exige le nouveau catalogue.
  - D'après Wix, une boutique existante ne peut pas encore passer au nouveau catalogue.
  - Donc cette méthode n'est pas possible aujourd'hui pour ton site.
- **Ce que je propose** : la même idée, avec la version « gérée par nous » de Wix Headless, sur **ton** site.
  - On crée dans ton tableau de bord Wix (Headless Settings) une clé d'accès pour le nouveau site.
  - Les pages du nouveau site sont hébergées hors de Wix. Le panier, les commandes, les formulaires et les paiements restent dans ton site Wix.
  - **Paiement** : par la page de paiement sécurisée de Wix, avec le Stripe de la SAS. Elle peut s'ouvrir sur une adresse à ton nom, par exemple boutique.cirenza.com (réglage à confirmer pendant la séance 1).
  - **Abonnement** : le tien, inchangé. Seul l'hébergement des pages s'ajoute.
    - Il est gratuit chez Cloudflare Pages ou Netlify.
    - Chez Vercel, il coûte environ 20 $ par mois (offre Pro, nécessaire pour un site commercial).
    - On choisit ensemble.
  - **Formulaires** : ceux de l'ancien éditeur ne passent pas tels quels. Je les recrée dans ton site Wix, avec les mêmes champs et les cases de la partie 5.
  - **Bascule** : on fait pointer cirenza.com vers le nouveau site. Tes e-mails ne bougent pas.
  - **Retour en arrière** : on remet l'ancien réglage, et ton site actuel réapparaît tel quel (comptes quelques minutes à quelques heures).

### 1.4. L'adresse de test privée

- **Avant la bascule** : le nouveau site a sa propre adresse privée, invisible des moteurs de recherche, partagée avec toi seule.
- **Il est déjà relié à tes vrais systèmes**, donc oui, tu peux tester pour de vrai :
  - un achat payé par carte, que tu rembourses ensuite depuis Wix ;
  - un acompte sur un formulaire de retraite (à 1 € pendant le test, comme tu le proposais, ou à 200 €) ;
  - les e-mails de confirmation, envoyés par ton site Wix.
- **Je t'envoie ce lien** dès que la connexion fonctionne, après la séance 1.

### 1.5. L'ordre des étapes

Ton ordre est le bon. Seules les dates bougent :

1. **Mise en place** (séance 1, ✎ date) : le nouveau site est relié à ton site Wix, ton abonnement et ton Stripe, et le code passe sur ton GitHub. Il me faut ton nom d'utilisateur GitHub.
2. **Tests** (✎ du ___ au ___) : sur l'adresse privée, avec tes vrais produits et le Stripe de la SAS. cirenza.com reste en ligne, sans aucun changement.
3. **Décision ensemble** (✎ date).
4. **Bascule** (✎ date) : cirenza.com affiche le nouveau site, avec les redirections 301. Le retour en arrière reste possible.

### 1.6. Les deux séances

- **Séance 1, mise en place (1 h)** : ✎ créneau A ___ ou créneau B ___
- **Séance 2, tutoriel (1 h)** : ✎ créneau A ___ ou créneau B ___
- **Deux précisions pour la séance 2** :
  - **Le code n'est pas en Astro.** C'est un petit générateur en Python qui fabrique des pages HTML, avec un fichier de style et un fichier JavaScript. C'est plus simple à relire et à reprendre. Je te montre où changer un texte.
  - **Outil d'IA** : j'utilise Claude Code (Anthropic) pour écrire et vérifier le code.

---

## 2. Pages légales (fait)

- **Adresses** : six pages en anglais et en français, aux adresses que tu as choisies.
  - /legal-notice, /privacy, /cookies, /terms-of-use, /terms-of-sale, /retreat-terms ;
  - en français, les mêmes sous /fr/.
  - Les anciennes adresses de la maquette y renvoient.
- **Textes** : copiés mot pour mot depuis tes trois PDF.
  - Les titres de parties et les notes de travail sont retirés.
  - Le formulaire de rétractation est en bas de chaque page CGV, dans sa langue.
- **Remplacements** :
  - le téléphone +33 7 49 09 54 92 et l'adresse de retour (2.6 et 2.7) ;
  - les phrases qui annonçaient les crochets sont retirées (2.8) ;
  - aucun crochet n'est publié.
- **Date (2.5)** : elle s'écrit seule, le jour où la page est mise en ligne. Elle affiche aujourd'hui « 9 December 2026 » / « 9 décembre 2026 » et affichera la date de la bascule.
  - Exceptions, comme dans tes textes : les mentions légales n'ont pas de date, et la page des retraites garde son « Last updated: December 2026 ».
- **Pied de page (2.4)** :
  - les six liens sont sur toutes les pages ;
  - « VAT FR83 989 397 146 » / « TVA FR83 989 397 146 » remplace « VAT number to come ».

---

## 3. Les informations techniques pour compléter tes textes

### 3.1. Mesure d'audience et cookies

- **Mesure d'audience** : aucune.
  - Le nouveau site n'utilise ni Wix Analytics, ni Google Analytics, ni aucun autre outil.
- **Cookies publicitaires** : aucun.
  - Pas de publicité, pas de pixel de suivi.
  - Ta ligne « Not used… » / « Non utilisés… » peut revenir.
- **Sur les pages du nouveau site** : aucun cookie.
  - Le site garde quatre petits réglages dans le navigateur (stockage local, pas des cookies au sens technique). La loi les traite comme des cookies.
  - Tous sont utiles au service demandé, donc sans consentement préalable, mais ils doivent être listés.

  | Nom | À quoi il sert | Durée |
  |---|---|---|
  | `lc-cookies-v1` | Mémorise ton choix dans le bandeau cookies | 6 mois, puis le bandeau revient |
  | `lc-devise` | Mémorise la devise choisie (EUR, GBP, USD, JPY) | Jusqu'à ce que le visiteur efface les données de son navigateur |
  | `lc-paniers-v3` | Garde le contenu du panier | Jusqu'à la commande ou à l'effacement |
  | `lc-langue-vue` | Évite de reproposer la version française ou anglaise | Jusqu'à l'effacement |

- **Le choix de la devise** :
  - Ce n'est pas un cookie, c'est `lc-devise` ci-dessus.
  - Il peut figurer dans « Functional » / « Fonctionnels », dans les deux langues.
- **Vidéos Vimeo** : rien n'est chargé avant ton accord.
  - Après accord et lecture, Vimeo pose au moins `__cf_bm` (30 minutes, protection contre les robots).
  - Je refais le relevé complet sur l'adresse de test, avec ton vrai compte Vimeo.
- **Page de paiement Wix** : elle pose les cookies essentiels de Wix.
  - D'après la liste officielle de Wix : `XSRF-TOKEN` (session), `svSession` (12 mois), `bSession` (24 h), `client-session-bind` et `server-session-bind` (session).
  - Stripe ajoute `__stripe_mid` (1 an) et `__stripe_sid` (30 minutes), qui servent à la lutte contre la fraude.
- **Ce que tu as vu sur l'adresse de test actuelle** : `bSession`, `client-session-bind` et l'appel à frog.wix.com.
  - Ils viennent de l'hébergement Wix de ma maquette.
  - Avec la solution du point 1.3, les pages ne sont plus hébergées par Wix. Ces cookies n'apparaissent alors que sur la page de paiement.

### 3.2. Transferts hors de l'Union européenne

Ce que chaque prestataire publie à ce jour, à faire confirmer par ton juriste :

| Prestataire | Où | Garantie |
|---|---|---|
| Wix (Wix.com Ltd.) | Israël, sous-traitants aux États-Unis | Israël : décision d'adéquation de la Commission européenne. Sous-traitants américains : clauses contractuelles types (contrat de traitement de Wix). |
| Stripe | Irlande pour l'Europe, transferts vers les États-Unis | Data Privacy Framework (Stripe est certifié), clauses contractuelles types en secours. |
| Mailchimp (The Rocket Science Group, Intuit) | États-Unis | Data Privacy Framework, clauses contractuelles types en secours. |
| Vimeo (Vimeo.com, Inc.) | États-Unis | Data Privacy Framework. |
| creativehub | Royaume-Uni | Décision d'adéquation pour le Royaume-Uni, renouvelée le 19 décembre 2025 jusqu'au 27 décembre 2031. |
| Boxtal | France | Pas de transfert hors de l'UE. Pour un colis livré hors de l'UE, l'adresse va au transporteur du pays de livraison : c'est nécessaire à l'exécution de la commande. |
| Hébergeur des pages (point 1.3) | Selon notre choix | À ajouter à ta liste de prestataires. Je te donne sa garantie quand on l'a choisi. |

La liste officielle des entreprises certifiées est sur dataprivacyframework.gov.

### 3.3. Durées de conservation

Toutes sont réalisables, mais **Wix et Mailchimp ne suppriment rien tout seuls à une date donnée**.

- **Informations de santé (3 mois après le stage)** :
  - Je peux écrire un petit programme qui efface automatiquement les réponses santé d'un stage, 3 mois après sa fin.
  - Sinon, c'est à faire à la main, avec un rappel.
  - Attention : ces réponses arrivent aussi dans les e-mails de notification de atelier@cirenza.com. Il faut les supprimer là aussi. Je peux retirer les réponses santé de l'e-mail de notification, pour qu'elles restent seulement dans Wix.
- **Contacts et inscriptions (3 ans)** : un tri par an suffit, ou le même programme.
- **Factures (10 ans)** : Wix et Stripe les gardent. Rien à faire.
- **Lettre d'information** :
  - La désinscription est automatique.
  - « Après 3 ans sans ouverture » : Mailchimp sait isoler ces contacts, mais ne les supprime pas seul. C'est une action de cinq minutes par an.
- **Choix des cookies (6 mois)** : déjà en place.

### 3.4. Boxtal

**Boxtal n'est pas installé.** Ni par moi, ni sur ton site, d'après ce que je vois. Je ne peux donc pas encore te donner les transporteurs, les délais ni les tarifs.

- **Les tirages** sont imprimés et expédiés par creativehub, depuis le Royaume-Uni. Boxtal ne sert donc qu'aux **originaux** et aux **blocs en lucite**.
- **Je propose de l'installer avec toi**, pendant la séance 1 ou la séance 2, puisque c'est sur ton site.
  - On choisit les transporteurs et les pays ensemble.
  - On lit ensemble les délais et les prix de retour par zone.
  - Tu complètes ensuite tes CGV.
- **Frais de port payés par l'acheteur** : deux possibilités.
  - **Tarifs fixes par zone et par taille** (petit colis, grand colis) : simple, et sans poids à saisir.
  - **Tarifs calculés au poids** : il faut le poids et les dimensions de chaque colis (point 6.8).

---

## 4. Fonctions à construire

- **4.1. Bandeau cookies** : fait sur le nouveau site.
  - « Accepter » et « Refuser » ont la même taille.
  - Rien n'est chargé avant le consentement.
  - Le bouton « Details » / « Détails » ouvre la vue détaillée : tes deux catégories (Essential, Functional), mot pour mot, avec le choix par catégorie.
  - Le lien du pied de page s'appelle « Cookie settings » / « Paramètres des cookies », comme dans ta politique.
  - La page de paiement Wix suit les réglages de confidentialité de ton site Wix : on les règle ensemble à la séance 1.
- **4.2. Bouton de rétractation** : Wix Stores ne le propose pas tout fait.
  - L'aide Wix (mise à jour le 30 juin 2026) conseille d'ajouter un bouton qui mène à un formulaire. Des applications payantes existent aussi, mais on n'en a pas besoin.
  - **C'est construit, sur le site de test** :
    - un lien « Withdraw from the contract here » / « Renoncer au contrat ici » dans le pied de page de toutes les pages, donc visible pendant les 14 jours et au-delà ;
    - une page où l'acheteur indique son nom, son e-mail et son numéro de commande ;
    - un bouton « Confirm withdrawal » / « Confirmer la rétractation » ;
    - un e-mail d'accusé de réception envoyé tout de suite à l'acheteur par le site Wix, avec son nom, son numéro de commande, la date et l'heure.
  - **« Choisir la commande »** : sans compte client, l'acheteur saisit son numéro de commande. Le lien de l'e-mail de commande (4.5) le remplira à sa place.
  - **Le texte de l'e-mail est provisoire** : « We have received your withdrawal from the contract. » / « Nous avons bien reçu votre rétractation. » Envoie-moi ton texte, je le mets tel quel.
  - **La copie pour atelier@cirenza.com** : chaque rétractation arrive dans le tableau de bord Wix (Formulaires). On règle la notification par e-mail sur ton site, ensemble à la séance 1.
  - **Une question** : ta lettre dit « Withdraw from the contract here », mais tes CGV en anglais (partie 9) disent « Cancel contract here ». Lequel gardes-tu ? Les deux textes doivent être identiques.
- **4.3 et 4.4. Bouton et case du panier** : fait dans le panier du nouveau site.
  - La case « I have read and accept the terms of sale » / « J'ai lu et j'accepte les conditions générales de vente » est obligatoire et décochée par défaut. Elle renvoie à la page CGV.
  - Le bouton dit « Order with obligation to pay » / « Commander avec obligation de paiement ».
  - Sur la page de paiement Wix, on vérifie les mêmes réglages ensemble à la séance 1.
- **4.5. E-mail de confirmation de commande** : c'est ton site Wix qui l'envoie. On y ajoute les liens vers les CGV et vers la page de rétractation, ensemble à la séance 1.

---

## 5. Formulaires : les cases à cocher (fait sur la maquette)

- **Formulaires de juin et de septembre** :
  - 5.2 juste sous la question santé, avec son texte d'aide ;
  - puis 5.1, 5.3 et 5.4 en bas, avant le bouton d'envoi.
- **Inscription aux ateliers** (formulaire de contact, partie cours) : 5.3 et 5.4.
- **Toutes les cases sont décochées par défaut.** Les mots de 5.1 renvoient à /retreat-terms.
- **5.2 devient obligatoire dès qu'un champ santé est rempli.** C'est notre page qui le vérifie avant l'envoi, donc ça marche, même si Wix ne sait pas le faire seul.
- **5.4** ajoute l'adresse à Mailchimp une fois le formulaire relié (après la séance 1).

---

## 6. Boutique

- **Fait sur la maquette (6.1, 6.3 à 6.7)** :
  - **Tirages** : les cinq tirages, avec leurs tailles et prix exacts.
  - **Originaux** : les trois originaux.
  - **Images** : elles viennent directement de ton site Wix et s'affichent toutes.
  - **Chasing The Ephemeral** : sans les deux variantes « White », le 59 × 84 à 600 €.
  - **Descriptions** : les textes 6.5 et 6.6.
- **Pas encore fait dans ton Wix (6.2, 6.3, 6.5, 6.6)** : je n'y ai pas touché, et c'est voulu.
  - Si je rends les tirages visibles aujourd'hui, ils apparaissent tout de suite sur cirenza.com.
  - Je propose de faire ces changements avec toi à la séance 1, ou juste avant la bascule.
- **6.8. Poids** : c'est utile seulement si tu choisis les tarifs au poids (point 3.4). Il me faut alors, pour chaque original et chaque bloc en lucite :
  - le poids du colis prêt à partir, en kg ;
  - ses dimensions, en cm (longueur × largeur × hauteur).

  Pour les tirages, creativehub calcule lui-même l'envoi. Avec des tarifs fixes par zone, aucun poids n'est nécessaire.

## 7. Blocs en lucite

- **La section est prête** : « Lucite blocks » / « Blocs en lucite », à côté des originaux et des tirages.
- **La phrase « Blocks, years and prices to come » est retirée.**
- **Elle se remplira** avec ta collection Wix dès que tu me donnes son nom.

## 8. Séances sur mesure (fait)

- **La page Bespoke Courses** reprend ta carte : la nouvelle accroche, les dix expériences en trois familles, l'atelier ouvert, le plein air, ton approche, les témoignages, « Bon à savoir » et les tarifs exacts.
- **En anglais** : je n'ai rien traduit. J'ai repris les textes anglais de ta page actuelle /privateclasses.
- **Mais ta carte française et ta page anglaise ne disent pas toujours la même chose.** Peux-tu me dire laquelle fait foi, ou m'envoyer l'anglais ?
  - **Dare together** : « 4 to 16 people · larger groups on request » en anglais, « 4 à 10 personnes » en français. L'anglais a aussi une phrase de plus.
  - **Lieu** : « La Clusaz et dans les Aravis » en français, « La Clusaz » en anglais.
  - **Prix** : « À partir de » seulement en français.
  - **Ta présentation (« L'artiste »)** : les deux textes sont différents.
  - **« Parlons-en »** : la phrase française renvoie au QR code de la carte imprimée. Je ne l'ai pas mise sur le site français. L'anglais garde « Send me a few details, and I'll reply with ideas and dates. ».
  - **Hôtels et conciergeries** : cette partie de ta page actuelle n'est pas sur ta carte. Je l'ai retirée. Dis-moi si tu la veux.

## 9. Polices et couleurs (fait)

- **Polices** :
  - **Lora** pour les titres et le texte, en italique pour les citations.
  - **Fraunces** seulement pour ton nom.
  - **IBM Plex Mono** inchangée.
  - Les grands titres sont un peu plus petits.
- **Couleurs** :
  - **#24486A** reste pour les boutons, les liens et le sélecteur Artist / Espace.
  - **#172B48** pour le pied de page et le bandeau des témoignages.
- **Petits textes** : en graisse normale, les étiquettes passent en 13 px et l'adresse du pied de page en 15 px.

## 10. Toujours en attente de mon côté

- **10.1 Formulaires et acompte, et 10.2 panier et Stripe** : après la séance 1 (point 1.3).
- **10.3 Redirections 301** : la liste est prête, y compris /regjune27, /septregistration et /sept2027alpinepause. Elles s'activent à la bascule.
- **10.4 Notes de maquette** : retirées partout (« Mock-up », « to come », « example »).
- **10.5 Transfert** : ton site Wix reste ton site, rien n'est à transférer. Seul le code passe sur ton GitHub, à la séance 1.

---

## 11. Petits points à confirmer sur les textes publiés

Je n'ai rien inventé. Là où un crochet était retiré, voici ce qui en résulte.

**Mentions légales, confidentialité, cookies, CGU**
- **Médiateur** :
  - La partie 5 française est retirée. La numérotation française passe donc de 4 à 6.
  - La partie 5 anglaise garde sa phrase d'explication.
  - Les conditions d'utilisation (partie 9) renvoient au médiateur « voir les Mentions légales ».
- **Transferts (partie 4)** : la phrase « Les transferts reposent sur une décision d'adéquation ou sur les clauses contractuelles types… » se lit maintenant comme un fait. Le point 3.2 te permet de la préciser.
- **Délégué à la protection des données** : « Aucun délégué… n'est désigné » est publié sans « [À confirmer.] », comme tu l'as demandé.
- **Tableaux des cookies** : la ligne « Marketing / Publicité » est retirée avec son crochet. Elle peut revenir avec « Non utilisés » (point 3.1).
- **Phrase sur les noms des cookies** : « Les noms et durées des cookies figurent dans la vue détaillée du bandeau… » est retirée, car elle contenait un crochet. Le tableau du point 3.1 peut la remplacer.
- **Prix TTC ou HT (conditions d'utilisation, partie 4)** :
  - L'anglais dit « Prices are in euros and include French VAT ».
  - Le français dit « TTC ou HT selon l'indication de chaque page ».
  - Les deux ne disent pas la même chose.
- **Atout France** : aucun champ prévu dans les mentions légales. Faut-il l'y ajouter pour les retraites ?

**CGV**
- **Formulaire de rétractation** : ton PDF montre « Commandé le ()/reçu le () ». Le modèle officiel dit « (*) ». J'ai gardé « () ». Je remets « (*) » ?
- **Partie 7** : « Œuvres originales : » garde seulement la phrase sur le retrait à l'atelier, en attendant les délais.
- **Partie 8** : « Cela nous aide auprès du transporteur, mais vos droits ne dépendent pas de ce délai. » renvoie à un délai qui n'est plus écrit. Je peux mettre « 48 heures », ou retirer aussi cette phrase.
- **Partie 9** : « Les règles d'annulation de la section 11 s'appliquent à la place. » Mais la partie 11 ne contient plus de règles pour les ateliers et les séances.
- **Partie 14** : le paragraphe sur la médiation finit par « dans l'année qui suit : », sans rien après.

**Page des retraites**
- **La ligne pour les personnes invitées avant le 10 novembre 2026** est gardée. Confirmes-tu ?
- **La ligne légale du haut** finit sur le numéro de TVA, sans point final. J'en ajoute un ?

**Formulaires et boutique**
- **Juin, options couple** : la page de ton formulaire de juin m'est bloquée par une vérification anti-robots. J'ai donc repris la formulation du formulaire de septembre. Peux-tu la relire ?
- **Phrase « Please do take the time… »** : je l'ai gardée à côté de la case 5.1.
- **Stand Tall** : l'option 2, « Framed and Mounted Limited Edition Print – A2 size », est sur les deux variantes dans ton Wix. Est-ce voulu ?
- **Among Bark and Bloom** : sa description dans Wix est déjà bilingue. Elle s'affiche donc en entier sur les deux pages.
- **Œuvres sans titre** : elles affichent maintenant le nom de leur série.
- **Commandes** : la phrase « à venir » de la partie Commissions est retirée. La partie attend ton texte et tes photos.

À très vite,
Charles
