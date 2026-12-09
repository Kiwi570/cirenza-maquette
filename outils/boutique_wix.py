"""Produits de la boutique, d'après l'export Wix Stores de Lisa (catalog_products.csv, 6 décembre 2026).

v8.1 (9 décembre 2026) : les 9 produits sont recréés dans la boutique du site Wix Headless de TEST
(outils/wix_headless.py), jamais sur cirenza.com. Les identifiants et les images ci-dessous sont ceux
de ce site de test : produits, variantes (par SKU) et images importées dans sa médiathèque.
Catégories créées comme dans son Wix : Original Paintings, Limited Edition Prints,
Living Life Outside the Lines, Ode to Eau, Posters (masquée).

v8.3 : ces données servent aux cartes écrites par le générateur (et au secours si Wix ne répond pas) ;
le navigateur relit ensuite Wix Stores en direct (assets/js/site.js, boutiqueDirecte). Les textes FR
restent attachés à l'identifiant du produit, avec le texte anglais traduit (data-source).
v8.4 : « slug » = adresse du produit dans Wix Stores ; c'est aussi l'adresse de sa page sur notre site
(/available-works/<slug>, /fr/oeuvres-disponibles/<slug>).

Lettre de Lisa du 6 décembre 2026, points 6.1 à 6.6 :
- Tirages : les cinq tirages en édition limitée à partir de 125 €, visibles (6.2), description 6.5.
- Originaux : Blissful Light, Among Bark and Bloom, Surface Currents, description existante + phrase 6.6.
- L'affiche Stand Tall And Face the Light (90 €) existe, mais reste masquée ; les deux variantes « White »
  de Chasing The Ephemeral sans SKU n'existent pas (6.3).
- Prix = prix du produit + supplément de la variante. Chasing The Ephemeral 59 × 84 : 600 €, à confirmer par Lisa (6.4).
"""

DESCRIPTION_TIRAGE = {
    "en": "Giclée print on Hahnemühle Photo Rag paper, limited edition. Each print comes with a certificate of authenticity.",
    "fr": "Tirage giclée sur papier Hahnemühle Photo Rag, en édition limitée. Chaque tirage est livré avec un certificat d'authenticité.",
}
CERTIFICAT_ORIGINAL = {
    "en": "Each original comes with a certificate of authenticity.",
    "fr": "Chaque œuvre originale est livrée avec un certificat d'authenticité.",
}

# Description existante dans Wix (texte de Lisa, non traduit), image principale (identifiant Wix et taille d'origine)
ORIGINAUX = [
    {"id": "76782d66-fb6c-4174-9fc4-aecf362ed0d5", "nom": "Blissful Light", "slug": "blissful-light", "prix": 200,
     "description": ["20 x 19.5 cm", "Encaustics on board"],
     "image": ("2d5176_b8ef961de8424e2b9a2c3e14b0abb12d~mv2.jpeg", 1200, 1187)},
    {"id": "f44bf9ea-144f-4b41-bb50-9b166a8c90ba", "nom": "Among Bark and Bloom", "slug": "among-bark-and-bloom", "prix": 175,
     "description": ["20 x 20 x 2 cm", "Encaustics on board", "We miss so much upon first glance...", "Nous passons à côté de tant de choses au premier coup d'œil..."],
     "image": ("2d5176_2800e2c1aa7c40f8a737370b950f89b2~mv2.jpg", 3456, 3446)},
    {"id": "6396c729-ae54-4a5b-8d91-c67422f95f7e", "nom": "Surface Currents", "slug": "surface-currents", "prix": 175,
     "description": ["23 x 16 x 2cm", "Encaustics and oils on paper mounted on board",
                     "Layered strokes and shifting marks move across the plane, capturing the fluid energy of the wax and pigments as they drift and mark the surface."],
     "image": ("2d5176_50a9cb18555049b88acecc44d0e8bf32~mv2.jpg", 2569, 3717)},
]

# Variantes : (libellé Wix de l'option, SKU, supplément). Prix de base : 125 €.
TIRAGES = [
    {"id": "1eddb030-2a4a-4fc5-a0a6-332ad025964d", "nom": "Stand Tall And Follow The Light With Alum", "slug": "stand-tall-and-follow-the-light-with-alum", "prix": 125,
     "image": ("2d5176_63448587ed9b463793e3ed27d6a759b3~mv2.jpg", 1800, 1800),
     "variantes": [("40cm x 40cm, 15.8inches x 15.8inches", "7916350-2771326", 0),
                   ("50cm x 50cm, 19.7inches x 19.7inches - White", "7916350-2771327", 225)]},
    {"id": "ba5403e1-0ae9-4856-97fe-55f0b0f4b9b6", "nom": "WhereDoIBegin", "slug": "wheredoibegin", "prix": 125,
     "image": ("2d5176_b11a9e7013bc4c3c93df144e414047c5~mv2.jpg", 1192, 1800),
     "variantes": [("30cm x 42cm, 11.7inches x 16.5inches", "8128479-2771317", 0),
                   ("42cm x 59cm, 16.5inches x 23.4inches - White", "8128479-2771318", 175),
                   ("59cm x 84cm, 23.4inches x 33.1inches - White", "8128479-2771319", 575)]},
    {"id": "50e16f38-846e-4b34-b89c-d81cd536f6d0", "nom": "Nerida", "slug": "nerida", "prix": 125,
     "image": ("2d5176_117a0d1d981746e386064ecb87e01192~mv2.jpg", 1800, 1271),
     "variantes": [("30cm x 42cm, 11.7inches x 16.5inches", "8114406-2754280", 0),
                   ("42cm x 59cm, 16.5inches x 23.4inches - White", "8114406-2771219", 175),
                   ("59cm x 84cm, 23.4inches x 33.1inches - White", "8114406-2761409", 575)]},
    {"id": "90582670-58b9-409e-bc58-1472f44c7b1e", "nom": "Glub Glub Glub", "slug": "glub-glub-glub", "prix": 125,
     "image": ("2d5176_ac12b4682fd1462fa727b775dc200ec5~mv2.jpg", 1273, 1800),
     "variantes": [("30cm x 42cm, 11.7inches x 16.5inches", "8032344-2697871", 0),
                   ("42cm x 59cm, 16.5inches x 23.4inches - White", "8032344-2771295", 175),
                   ("59cm x 84cm, 23.4inches x 33.1inches - White", "8032344-2761184", 575)]},
    {"id": "acb8fbc7-240c-4bf5-b86e-2a3ae323ce0f", "nom": "Chasing The Ephemeral", "slug": "chasing-the-ephemeral", "prix": 125,
     "image": ("2d5176_ddc82214167c4d449c212dc232b15975~mv2.jpg", 1800, 1273),
     "variantes": [("30cm x 42cm, 11.7inches x 16.5inches", "7916348-2609530", 0),
                   ("42cm x 59cm, 16.5inches x 23.4inches", "7916348-2771310", 175),
                   ("59cm x 84cm, 23.4inches x 33.1inches", "7916348-2761464", 475)]},
]


def url_wix(media, largeur):
    """Image Wix redimensionnée par le CDN de Wix (comme le fera le site final)."""
    return f"https://static.wixstatic.com/media/{media}/v1/fit/w_{largeur},h_{largeur},q_85,enc_auto/{media}"


# Variantes du site Headless de test, par SKU (pour le futur panier Wix : catalogItemId = produit, options.variantId = variante)
VARIANTES_WIX = {
    "7916350-2771326": "80fd339e-e662-4678-a79b-26f751755a4b",
    "7916350-2771327": "00c5fbff-c1a6-4f75-b3ae-819517d012cc",
    "8128479-2771317": "e6aa2fb4-add1-4236-a30e-3beb47fdca94",
    "8128479-2771318": "ad5adad1-6297-4ca7-8666-ca5aa6f74478",
    "8128479-2771319": "7e276900-e7be-46d9-8dd8-be3f427812f4",
    "8114406-2754280": "10c6383b-baf4-4ae3-9d87-2a093b19417e",
    "8114406-2771219": "a77b92ba-d9a1-4bb2-bf15-05bfbbcd148c",
    "8114406-2761409": "432c8487-589c-46a7-8554-11657cda3437",
    "8032344-2697871": "e0fa2eac-e23a-4c0b-86a2-12b25b987aa0",
    "8032344-2771295": "a2c4bca0-02e4-40e6-8337-23baab49a159",
    "8032344-2761184": "a3e8b686-d8e1-49aa-b459-3b67da36cb62",
    "7916348-2609530": "d2c8a91c-77cb-4113-856f-f5dfbc8f032b",
    "7916348-2771310": "84c091f0-bc04-4bd5-b7cb-cf0794d2fef7",
    "7916348-2761464": "6254cc20-3a1b-4e8d-958c-2dd50563278c",
}
# Originaux : une seule variante chacun
VARIANTES_ORIGINAUX = {
    "76782d66-fb6c-4174-9fc4-aecf362ed0d5": "3cd06b39-1d14-45ab-9514-0bb8b86d2ad5",
    "f44bf9ea-144f-4b41-bb50-9b166a8c90ba": "fb415432-8542-466c-b12c-7570b0301128",
    "6396c729-ae54-4a5b-8d91-c67422f95f7e": "79c9b94d-0cf8-4dab-9e92-d8dca8866463",
}
# Affiche masquée (6.1) : créée sur le site de test, absente de nos pages
AFFICHE_MASQUEE = {"id": "b4389c41-5c22-41bd-b48c-6b0a03ae3f7c", "nom": "Stand Tall And Face the Light Poster", "prix": 90, "sku": "6843444-2760851"}
