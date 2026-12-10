# Réponses à Lisa · lettre du 10 décembre 2026 · version 9.0

> **Charles, avant d'envoyer :**
> 1. **Adresse de test.** Lisa testait sur l'adresse Wix (`headless-…wix-site-host.com`). Les adresses sans « .html », les 301 et le retrait du badge n'y sont pas possibles. Cette lettre lui demande de vérifier sur `cirenza-maquette.vercel.app`. À confirmer.
> 2. **Hébergement du site final.** L'offre gratuite de Vercel interdit l'usage commercial. Il faut choisir (Vercel Pro, Netlify ou Cloudflare Pages) et compléter les lignes ✎ du point 2.
> 3. **Règle 0.4 de Lisa** (aucun texte écrit ou reformulé par une IA). Je n'ai écrit aucun texte pour le site. Les e-mails de confirmation (E1.11) ne sont pas rédigés : à écrire par toi, ou à lui demander.
> 4. **Guide G4.** Lisa pense que les textes vivent dans `donnees-en.js`. Ils vivent dans `outils/contenu.py`, puis dans les pages générées. Le guide devra le dire, et il faut décider comment elle modifie un texte seule.
> 5. **Site Wix de test.** Trois envois d'essai y sont arrivés aujourd'hui (nom « Maquette v9.0 (essai, à supprimer) »). Pour que Lisa teste E2.10 et E1.8 avant le transfert, il faut l'inviter sur ce site. Ligne ✎ au point 7.
> 6. **Pièces à joindre :** `outils/adresses/redirections-R5.csv` et `outils/adresses/redirections-hors-liste.csv`.
>
> Puis supprime ce bloc.

Bonjour Lisa,

Voici la version 9.0, faite d'après ta lettre du 10 décembre, numéro par numéro. Je n'ai écrit, reformulé ni traduit aucun texte : ce qui manque est vide et figure dans ta liste (partie 4).

Dans l'ordre : où vérifier, ce qui n'est pas possible tel quel, le compte rendu Z, ta liste L, le tableau des adresses, mes réponses écrites, et ce que j'attends de toi.

---

## 1. Où vérifier cette version

- **Adresse à utiliser : https://cirenza-maquette.vercel.app** (français : https://cirenza-maquette.vercel.app/fr).
- Toutes les adresses du tableau Z se lisent derrière cette adresse. Exemple : `/bio` veut dire https://cirenza-maquette.vercel.app/bio.
- cirenza.com n'est pas modifié. Je l'ai seulement lu.

## 2. Ce qui n'est pas possible tel quel, et ce que je propose

**L'adresse Wix de test ne peut pas tenir trois de tes demandes.** Je l'ai vérifié le 10 décembre. Cet hébergement de fichiers Wix (`headless-…wix-site-host.com`) :

- ne sert aucune adresse sans « .html », sauf l'accueil. C'est pour cela que tu as vu une seule adresse marcher sur 36 ;
- ne permet aucune redirection ;
- ajoute lui-même le badge « Built on WIX Headless » et ses scripts de mesure (deux appels à `frog.wix.com` par page). Je ne peux pas les retirer.

**Ce que je propose** : le site final est hébergé comme la maquette, par un hébergeur relié à ton GitHub. Wix reste les coulisses : formulaires, horaires, boutique, paiements.

- Tes adresses, les 301, pas de badge, aucune mesure : tout est déjà vrai sur l'adresse du point 1.
- C'est aussi ce que demande ta copie d'entraînement (G3) : une adresse construite depuis une branche de ton GitHub.
- Hébergeur et coût : ✎ ___.
- La version 9.0 est aussi déposée sur l'adresse Wix de test, avec « .html », pour comparer.

---

## 3. Z · Compte rendu

### P · Deux étapes

| N° | Fait ? | Si pas fait, pourquoi · remarque | Où vérifier |
|---|---|---|---|
| P3 | Fait | Un seul réglage (`BOUTIQUE_EN_LIGNE`). Plus de panier ni d'icône, plus de pages par œuvre, plus de prix ni de bouton d'achat. La page garde les œuvres et « Enquire about this work » / « Se renseigner sur cette œuvre ». | `/original-works`, `/fr/original-works` (c'est `/available-works.html`, à ton adresse, voir R1) |
| P4 | Prêt, pas en ligne | La copie avec boutique est générée et testée chez moi (pages par œuvre, panier). Son adresse privée dépend de G1 et G3. | — |

### E1 · Parcours des stages

| N° | Fait ? | Si pas fait, pourquoi · remarque | Où vérifier |
|---|---|---|---|
| E1.1 | Fait | | `/`, `/retreats`, `/june2027retreat`, `/sept2027alpinepause` ; `/fr`, `/fr/retraites`, `/fr/june2027retreat`, `/fr/sept2027alpinepause` |
| E1.2 | Fait | | toutes les pages |
| E1.3 | Fait en anglais | C1, C2, C3 mot pour mot. Français : voir C1 à C3 plus bas. | `/june2027retreat`, `/sept2027alpinepause` |
| E1.4 | Fait | Après la suppression, le reste de la phrase commence par une majuscule : « The mountains, the kind company… », « La montagne, la bonne compagnie… ». Dis-moi si tu la veux autrement. | `/sept2027alpinepause`, `/fr/sept2027alpinepause` |
| E1.5 | Fait | L'endroit est vide (liste L, ligne 16). | `/sept2027alpinepause`, `/fr/sept2027alpinepause` |
| E1.6 | Fait | Les huit corrections, a à h. Rien d'autre. | `/june2027retreat` |
| E1.7 | Fait | Rien ajouté. Le clic ouvre le formulaire de contact, déjà réglé sur le bon stage. Envoi réel testé le 10 décembre : la demande arrive dans les formulaires Wix du site de test. Si tu veux un choix de créneau dans un agenda : liste L, ligne 26. | `/june2027retreat`, `/sept2027alpinepause` |
| E1.8 | Fait, sauf « ta boîte Wix » | Les deux adresses répondent sans « .html ». Deux envois réels le 10 décembre (juin en anglais, septembre en français) : reçus avec toutes les réponses, dans les formulaires Wix du site de test. Cases de consentement : inchangées depuis la version 8.9, identiques à ta lettre du 5 décembre. Ta boîte Wix : après G2. | `/regjune27`, `/septregistration`, `/fr/regjune27`, `/fr/septregistration` |
| E1.9 | Pas fait | La Stripe de la SAS est branchée sur ton site Wix. Je ne peux la relier que lorsque le projet est dans ton compte (G2), pendant la séance d'installation. | — |
| E1.10 | Fait | Français non touché. | `/retreat-terms` |
| E1.11 | Pas fait | Aucun e-mail de confirmation n'est réglé. Les textes viennent de toi (règle 0.4) : liste L, ligne 28. Attention : le message affiché après l'envoi annonce déjà un e-mail et un reçu d'acompte (liste L, ligne 27). | — |
| E1.12 | Fait | Lien présent sur les deux formulaires et les deux pages stages, en anglais et en français. | `/regjune27`, `/septregistration`, `/june2027retreat`, `/sept2027alpinepause` |
| E1.13 | Pas fait | La case existe et sa réponse est enregistrée avec l'inscription. Rien ne part vers Mailchimp aujourd'hui : il me faut l'accès à ton Mailchimp, ou le nom exact de tes deux listes. | — |

### E2 · Le reste du site

| N° | Fait ? | Si pas fait, pourquoi · remarque | Où vérifier |
|---|---|---|---|
| E2.1 | Fait | Les 37 pages anglaises et les 36 pages françaises. | pied de n'importe quelle page |
| E2.2 | Fait | Voir D1 et D2. | `/espace-crea-tea-vite` |
| E2.3 | Fait | Voir B1 à B13. | — |
| E2.4 a | Fait | Paragraphe A2-1. | `/`, `/artworks` |
| E2.4 b | Fait | A2-1, A2-2, A2-3. | `/bio` |
| E2.4 c | Fait | Les six paragraphes A4, sans intertitres. | `/bio` |
| E2.4 d | Fait | A3. | `/bio` |
| E2.4 e | Fait | A1. | `/studio-notes` |
| E2.4 f | Fait | J'ai seulement retiré du français ce qui a disparu de l'anglais. Rien d'ajouté. Liste L, lignes 19 à 23. | `/fr`, `/fr/artworks`, `/fr/bio`, `/fr/notes-d-atelier` |
| E2.5 | Fait | Titre et texte C4, avec ta correction. Sur `/artworks`, le bloc porte le titre de la série (« A Record of Time ») : l'ancien titre n'y figurait pas. | `/`, `/artworks`, `/studio-notes` |
| E2.6 | Fait | La phrase n'apparaît plus qu'une fois, en paragraphe seul. | `/studio-notes` |
| E2.7 | Fait | Retirée des menus et des pieds de page. Un lien « Studio notes → » reste dans le corps de l'accueil, sous ton statement : liste L, ligne 34. | `/studio-notes`, `/fr/notes-d-atelier` |
| E2.8 | Fait | | `/`, `/espace-crea-tea-vite` |
| E2.9 | Fait | Voir D1 à D12. | `/espace-crea-tea-vite` |
| E2.10 | Fait sur le site de test | Le site lit les collections « Horaires » et « Exceptions » à chaque visite. Fichier `horaires.json` supprimé, éditeur supprimé, annonce « Fermeture de saison » supprimée. Test fait : une fermeture ajoutée dans « Exceptions » s'affiche sur le site sans publication, puis disparaît quand je la supprime. Les deux collections sont dans le Wix de test : je ne touche pas à ton site avant G2. | `/espace-crea-tea-vite`, bandeau du haut de chaque page |
| E2.11 | Fait | Rien changé. Liste L, ligne 25. | — |
| E2.12 | Fait sur l'adresse du point 1 | Mesuré le 10 décembre sur 72 pages, avant tout choix dans le bandeau : aucune requête vers `frog.wix.com`, site-bi ou site-analytics, aucun cookie, rien dans le stockage du navigateur. Seuls appels extérieurs : `www.wixapis.com` (lecture des horaires) et `static.wixstatic.com` (quelques photos). Sur cet hébergement, la phrase du bandeau est donc exacte : je ne propose pas de nouveau texte. Texte actuel à valider : liste L, ligne 29. Impossible sur l'adresse Wix de test (point 2). | toutes les pages |
| E2.13 | Fait sur l'adresse du point 1 | Aucun badge. Impossible sur l'adresse Wix de test (point 2). | toutes les pages |
| E2.14 | Fait | Liste L, ligne 24. | — |
| E2.15 | Fait | « plein air » : 3 résultats (4 en français). « matcha » : 1. « retreat » et « retraite » : les deux stages en premier. Le mot « Search » n'apparaît qu'une fois en haut. | `/search`, `/fr/recherche` |
| E2.16 | Fait | Rien touché. | — |

### Annexe B · Suppressions

| N° | Fait ? | Remarque | Où vérifier |
|---|---|---|---|
| B1 | Fait | | `/`, `/fr` |
| B2 | Fait | | `/`, `/artworks` |
| B3 | Fait | | `/`, `/artworks` |
| B4 | Fait | | `/`, `/original-works` |
| B5 | Fait | Les trois titres. | `/` |
| B6 | Fait | Toutes les salles. | `/works/a-record-of-time` et les autres |
| B7 | Fait | | `/`, `/espace-crea-tea-vite` |
| B8 | Fait | La même légende reste sous Emergence dans `/studio-notes` et dans la salle `/works/a-record-of-time` : c'est la ligne « technique » de la fiche de l'œuvre. Liste L, ligne 35. | `/bio` |
| B9 | Fait | Bloc entier supprimé. | `/espace-crea-tea-vite` |
| B10 | Fait | La phrase à 30 € reste comme description Google de `/co-creating-sessions`, invisible sur la page. Dis-moi si je la retire. | `/espace-crea-tea-vite` |
| B11 | Fait | Même point que E1.5. | `/sept2027alpinepause` |
| B12 | Fait | Toute la section podcast est retirée. | `/press` |
| B13 | Fait | Remplacé par C4. | `/`, `/artworks`, `/studio-notes` |

### Annexe C · Tes textes

| N° | Fait ? | Remarque | Où vérifier |
|---|---|---|---|
| C1, C2, C3 | Fait en anglais | Français : j'ai mis le texte de cirenza.com/fr, mot pour mot. Il est plus ancien et ne suit pas phrase à phrase ton nouvel anglais. Liste L, ligne 17. | `/june2027retreat`, `/sept2027alpinepause` et leurs jumelles |
| C4 | Fait | Français : texte de cirenza.com/fr. Liste L, ligne 18. | `/`, `/artworks`, `/studio-notes` |

### Annexe D · Page Espace

| N° | Fait ? | Remarque |
|---|---|---|
| D1 | Fait | « Créativité » n'apparaît plus comme nom du lieu sur aucune page. |
| D2 | Fait | « Espace » puis « Créa-Tea-Vité », jamais coupé. Vérifié à 390 px et à 1440 px. |
| D3 | Fait | Panorama au premier écran, jusqu'au bord droit. Logo rond sur une bande `#172B48`. |
| D4 | Fait | Horaires, annonce des fermetures, adresse avec une carte, lien vers la carte du salon de thé. La carte est une image hébergée avec le site (fond © OpenStreetMap) : aucun service de cartes n'est appelé. Trois liens ouvrent Google Maps, Apple Plans et OpenStreetMap. Mots ajoutés pour ce bloc : liste L, ligne 36. |
| D5 | Fait | Non modifié. Liste L, ligne 13. |
| D6 | Fait | Non modifiée. Liste L, ligne 14. |
| D7 | Fait | Bloc absent en anglais et en français. |
| D8 | Fait | Plus aucun emoji. Les quatre emojis étaient dans le bloc supprimé en D7 : il ne reste donc rien à numéroter 01 à 04. |
| D9 | Fait | Textes des cartes non changés. Liste L, lignes 11 et 12. |
| D10 | Fait | Titres affichés en entier, chaque titre une seule fois dans le HTML, case grise supprimée. Les 4 photos : liste L, ligne 15. |
| D11 | Fait | Les deux balises disent « two » / « deux ». |
| D12 | Fait | Plus de promesse de sous-titres. |

Où vérifier : `/espace-crea-tea-vite` et `/fr/espace-crea-tea-vite`.

### R · Adresses et redirections

| N° | Fait ? | Remarque | Où vérifier |
|---|---|---|---|
| R1 | Fait | Les 36 adresses répondent (tableau ci-dessous). Chaque adresse en « .html » renvoie en 301 vers l'adresse sans « .html » : anciens noms (`/artist.html` → `/bio`) et nouveaux (`/bio.html` → `/bio`). `/feed` et `/post/…` restent libres pour le blog. | tableau ci-dessous |
| R2 | Fait | Les 13, en 301, en anglais et sous `/fr/`. | fichier CSV |
| R3 | Fait | `/blog/…` → `/post/…`, en 301. | fichier CSV |
| R4 | Fait | `/product-page/…` → `/original-works`, en 301. | fichier CSV |
| R5 | Fait | Deux fichiers joints (partie 5). | — |
| R6 | Rien fait | Aucune règle pour ces 8 adresses. J'ai retiré celles que j'avais mises dans une version précédente. Sans ta décision, elles afficheront la page « introuvable ». | — |

Les 36 adresses, relevées en ligne le 10 décembre (200 = la page s'affiche) :

| Adresse | Anglais | Français (`/fr` devant) |
|---|---|---|
| `/` | 200 | 200 |
| `/artworks` | 200 | 200 |
| `/bio` | 200 | 200 |
| `/cvhighlights` | 200 | 200 |
| `/press` | 200 | 200 |
| `/original-works` | 200 | 200 |
| `/commissions` | 200 | 200 |
| `/espace-crea-tea-vite` | 200 | 200 |
| `/privateclasses` | 200 | 200 |
| `/privatehire` | 200 | 200 |
| `/exhibitions` | 200 | 200 |
| `/connect` | 200 | 200 |
| `/june2027retreat` | 200 | 200 |
| `/sept2027alpinepause` | 200 | 200 |
| `/regjune27` | 200 | 200 |
| `/septregistration` | 200 | 200 |
| `/retreat-terms` | 200 | 200 |
| `/website-terms-and-privacy-policy` | 200 | 200 |

J'ai aussi testé en ligne les 243 redirections une à une : toutes répondent 301 et mènent à la bonne page.

### G · Ton accès et la formation

| N° | Fait ? | Pourquoi |
|---|---|---|
| G1 | Pas fait | J'attends ton identifiant GitHub. |
| G2 | Pas fait | À faire avec toi, pendant la séance d'installation : je ne touche pas à ton compte Wix sans toi. |
| G3 | Prêt, pas en ligne | La copie avec boutique existe (P4). Son adresse privée dépend de G1 et de l'hébergeur (point 2). |
| G4 | Pas fait | Je l'écris quand G1 à G3 sont en place, pour que chaque chemin du guide soit le vrai. |
| G5 | Noté | L'ordre est le tien. |
| G6 | Noté | Pendant ta période d'essai. |

### S · Étape 2

| N° | Fait ? | Remarque |
|---|---|---|
| S1 | Fait | Réponses écrites en partie 6. |
| S2, S3, S4 | Pas fait | Étape 2. |
| S5 | En partie | Réponse en partie 6. Délais et coûts de retour : il me manque tes colis types. |
| S6, S7 | Pas fait | Étape 2. S7 : je ne renomme rien. |

### L · Ta liste

| N° | Fait ? | Remarque |
|---|---|---|
| L1 à L4 | Fait | Partie 4. Je la mets à jour à chaque version. |

---

## 4. L · Ta liste à remplir (version 9.0)

☐ = à remplir. Je cocherai à chaque version.

| | N° | Page EN | Page FR | Endroit exact | Ce qu'il faut |
|---|---|---|---|---|---|
| ☐ | 1 | `/` | `/fr` | Premier écran, sous ton nom (B1) | Texte EN et FR |
| ☐ | 2 | `/`, `/artworks` | `/fr`, `/fr/artworks` | Sous le titre de la série A Record of Time (B2) | Texte EN et FR |
| ☐ | 3 | `/`, `/artworks` | `/fr`, `/fr/artworks` | Phrase sur l'Archive (B3) | Texte EN et FR |
| ☐ | 4 | `/`, `/original-works` | `/fr`, `/fr/original-works` | Section des blocs en lucite, les trois phrases (B4) | Texte EN et FR |
| ☐ | 5 | `/` | `/fr` | Trois titres : bas du premier écran, section des séries, section des blocs (B5) | Titres EN et FR, ou rien |
| ☐ | 6 | `/works/…` (les salles) | `/fr/oeuvres/…` | Indication de défilement en haut de chaque salle (B6) | Texte EN et FR, ou rien |
| ☐ | 7 | `/`, `/espace-crea-tea-vite` | `/fr`, `/fr/espace-crea-tea-vite` | Encadré de la lettre d'information, les deux phrases (B7) | Texte EN et FR |
| ☐ | 8 | `/bio` | `/fr/bio` | Accroche sous ton nom, et légende de l'image Emergence (B8) | Texte EN et FR |
| ☐ | 9 | `/espace-crea-tea-vite` | `/fr/espace-crea-tea-vite` | Bloc d'histoire supprimé (B9, D7) | Texte EN et FR, si tu veux un bloc |
| ☐ | 10 | `/espace-crea-tea-vite` | `/fr/espace-crea-tea-vite` | Cartes « Boutique & Tea Room » et « Co-Creating Sessions », la phrase de chaque carte (B10) | Texte EN et FR |
| ☐ | 11 | `/espace-crea-tea-vite` | `/fr/espace-crea-tea-vite` | Carte « Co-Creating Sessions » (D9) | Nom et prix (30 € ou 35 €) |
| ☐ | 12 | `/espace-crea-tea-vite` | `/fr/espace-crea-tea-vite` | Carte des cours sur mesure (D9) | Ligne de prix |
| ☐ | 13 | `/espace-crea-tea-vite` | `/fr/espace-crea-tea-vite` | Bloc d'accueil « Join workshops, explore exhibitions… » (D5) | Ton nouveau texte EN et FR |
| ☐ | 14 | `/espace-crea-tea-vite` | `/fr/espace-crea-tea-vite` | Citation Wax Fusion « Art is my vehicle… » (D6) | Ton choix |
| ☐ | 15 | `/espace-crea-tea-vite` | `/fr/espace-crea-tea-vite` | 4 photos sans texte alternatif (D10) : vignette de la vidéo, canapé du salon, atelier libre au pastel, rangements de l'atelier | Une courte description par photo, EN et FR |
| ☐ | 16 | `/sept2027alpinepause` | `/fr/sept2027alpinepause` | Phrase sous le titre (E1.5, B11) | Texte EN et FR |
| ☐ | 17 | `/june2027retreat`, `/sept2027alpinepause` | `/fr/june2027retreat`, `/fr/sept2027alpinepause` | Paragraphes C1, C2, C3 en français | Traduction française à valider ou à fournir |
| ☐ | 18 | `/`, `/artworks`, `/studio-notes` | `/fr`, `/fr/artworks`, `/fr/notes-d-atelier` | Bloc « Currently on my Easels » en français (C4) | Validation |
| ☐ | 19 | `/`, `/artworks` | `/fr`, `/fr/artworks` | Statement, paragraphe A2-1 | Traduction française à valider |
| ☐ | 20 | `/bio` | `/fr/bio` | Statement, A2-1 à A2-3 | Traduction française à valider |
| ☐ | 21 | `/bio` | `/fr/bio` | Long bio, les six paragraphes A4 | Traduction française à valider |
| ☐ | 22 | `/bio` | `/fr/bio` | Short bio, A3 | Traduction française à valider |
| ☐ | 23 | `/studio-notes` | `/fr/notes-d-atelier` | Essai, A1 | Traduction française à valider |
| ☐ | 24 | `/press` | `/fr/press` | Liens Traits D'Co et podcast My Unlikely Career (E2.14) | Les deux liens |
| ☐ | 25 | toutes | toutes | Adresse e-mail de l'Espace, aujourd'hui art@cirenza.com (E2.11) | À confirmer |
| ☐ | 26 | `/june2027retreat`, `/sept2027alpinepause` | les jumelles | Bouton « Schedule a discovery call » (E1.7) | Validation, ou le lien de ton agenda |
| ☐ | 27 | `/regjune27`, `/septregistration` | les jumelles | Message affiché après l'envoi : « Thank you, your place is on its way! We have received your registration. You'll receive a confirmation email with your deposit receipt and the next steps. » | Texte à valider ou à remplacer, EN et FR |
| ☐ | 28 | — | — | E-mails de confirmation des deux stages, au participant et à toi (E1.11) | Textes EN et FR |
| ☐ | 29 | toutes | toutes | Bandeau cookies (E2.12) : « This site sets no cookies and does not track your visit. Videos (Vimeo, Wix Video) and audio players may set their own cookies when you play them: we only load them with your consent. » · « Ce site ne pose aucun cookie et ne mesure pas votre visite. Les vidéos (Vimeo, Wix Video) et lecteurs audio peuvent poser leurs propres cookies quand vous les lancez : nous ne les chargeons qu'avec votre accord. » | Validation |
| ☐ | 30 | — | — | Les 8 pages sans équivalent (R6) | Ta décision |
| ☐ | 31 | — | — | 60 anciennes adresses de ton site actuel, absentes de ta liste (second fichier CSV) | Garder ou supprimer |
| ☐ | 32 | `/terms-of-sale` | `/fr/terms-of-sale` | Tes CGV parlent du panier et du paiement en ligne, alors que la boutique est fermée pour l'étape 1 | Ta décision |
| ☐ | 33 | `/cvhighlights` | `/fr/cvhighlights` | Ligne « Art training » : « sumi ink under a master in Japan » | Garder ou supprimer |
| ☐ | 34 | `/` | `/fr` | Lien « Studio notes → » sous ton statement (E2.7) | Garder ou retirer |
| ☐ | 35 | `/studio-notes`, `/works/a-record-of-time` | les jumelles | Légende sous Emergence : « Chalk paint, pigments, pastels, oils and hot wax, archivally applied » (B8) | Garder ou supprimer |
| ☐ | 36 | `/espace-crea-tea-vite` | `/fr/espace-crea-tea-vite` | Mots ajoutés pour le bloc D4 : « Opening hours » / « Horaires », « Map » / « Plan », et le texte alternatif de la carte | Validation |

---

## 5. R5 · Tableau des adresses

Deux fichiers joints, quatre colonnes comme demandé : ancienne adresse ; nouvelle adresse ; type ; langue.

- **`redirections-R5.csv`** : 183 lignes. Ce que ta lettre demande.
  - R2 : 26 lignes (tes 13 adresses, en anglais et sous `/fr/`).
  - R1 : 153 lignes (adresses en « .html » et anciennes adresses de la maquette).
  - R3 : 2 lignes. R4 : 2 lignes. « … » veut dire « tout ce qui suit ».
- **`redirections-hors-liste.csv`** : 60 lignes. D'anciennes adresses de ton site actuel, trouvées en le parcourant, absentes de ta liste. Exemples : `/retreat1`, `/shop-1`, `/service-page/co-creating-sessions`. Elles renvoient aujourd'hui vers la page la plus proche. À toi de dire si je les garde (liste L, ligne 31).

Aucune règle pour : les 8 pages de ta section 2, et les 5 adresses de ta section 5.

Une précision : une adresse écrite avec une barre à la fin (`/bio/`) est renvoyée vers `/bio` par l'hébergeur, avec le code 308. Ce cas n'est pas dans ta liste.

---

## 6. Réponses écrites

### S1 a. Pourquoi le panier est-il fait sur mesure ?

Oui, c'était pour les deux vendeurs. Au départ il y avait deux entités, donc deux paniers et deux encaissements : le panier standard de Wix ne sait pas le faire. Depuis ta décision (tout passe par la Stripe de la SAS), cette raison n'existe plus. Le panier n'a plus qu'une seule caisse depuis la version 8.5.

### S1 b. Le panier peut-il utiliser le paiement Wix ?

Oui. C'est la voie normale d'un site Wix Headless.

- Notre page montre le panier. Le bouton de commande envoie l'acheteur sur la page de paiement de Wix, sur ton site Wix.
- Commandes, e-mails, remboursements et relance de panier abandonné passent alors par ton tableau de bord, comme avant.
- Il faut pour cela le projet dans ton compte (G2), avec Wix Stores et la Stripe de la SAS. Je remplace ensuite l'étape « Test order » par le paiement Wix (S2).
- Une réserve : ton site utilise l'ancienne version du catalogue Wix Stores. D'après la documentation de Wix, le paiement fonctionne avec les deux versions. Je ne peux le confirmer qu'en le testant sur ton compte.

### S1 c. Un produit ajouté dans Wix Stores apparaît-il seul sur le site ?

Oui. La boutique lit Wix Stores à chaque visite, sans reconstruction et sans moi.

- Un produit ajouté apparaît dans la section de sa catégorie Wix Stores, avec son prix et ses photos.
- Un prix, une photo ou un stock changé apparaît à la visite suivante. Un original dont le stock est à zéro s'affiche « Sold ».
- La page dédiée du nouveau produit existe aussi sans reconstruction.
- **Ce sera le catalogue de ton compte.** Aujourd'hui le site lit le catalogue du site de test (huit produits recopiés). Après G2, deux réglages le font lire le tien.
- Même réserve qu'en b : la lecture des produits est à adapter à l'ancienne version de ton catalogue.
- Ton test (un produit ajouté sur la copie d'entraînement) est possible dès que G2 et G3 sont faits.

### S5. Boxtal

Ce que je peux affirmer, d'après [l'aide de Wix](https://support.wix.com/fr/article/wix-stores-intégrer-boxtal) :

- **Pays** : un commerçant établi en France peut livrer dans 10 pays, avec 15 transporteurs (dont Mondial Relay, Relais Colis, FedEx, Colissimo, Chronopost, UPS, DHL).
- **Coût** : l'application est gratuite, sans abonnement. On paie chaque étiquette au tarif négocié par Boxtal.
- **Suivi** : le numéro de suivi revient seul dans la commande, dans ton tableau de bord Wix.

Ce que je ne peux pas encore te donner : les délais et le coût d'un retour. Ils dépendent du transporteur, du pays, de la taille et du poids du colis. Je n'ai trouvé aucun tarif public. Ils se lisent dans Boxtal une fois le compte ouvert avec tes colis.

Ce que je propose pour l'étape 2 : on ouvre le compte ensemble, j'y entre trois colis types, et je t'envoie le tableau pays, délai, coût aller, coût retour.

---

## 7. Ce que j'attends de toi

Pour l'étape 1, dans l'ordre :

1. **Ton identifiant GitHub** (G1).
2. **Ta décision sur l'hébergement** (point 2).
3. **Un créneau d'une heure pour la séance d'installation** : projet Wix dans ton compte (G2), collections des horaires, formulaires, acompte Stripe de 200 € (E1.9). Créneaux possibles : ✎ ___.
4. **Mailchimp** : un accès, ou le nom exact de tes deux listes (E1.13).
5. **Les textes des stages** : lignes 16, 17, 26, 27 et 28 de ta liste.
6. **Le reste de ta liste** (partie 4).
7. **Tes décisions sur les adresses** : lignes 30 et 31.
8. ✎ Si tu veux tester les horaires et les formulaires avant la séance, je t'invite sur le site Wix de test.

Pour l'étape 2 : la taille et le poids de trois colis types (un petit original, un grand, un bloc en lucite), et les pays où tu veux livrer.

Charles
