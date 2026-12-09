"""Produits de la boutique pour les tests, d'après l'export Wix Stores de Lisa (catalog_products.csv, 6 décembre 2026).

Lettre de Lisa du 6 décembre 2026, points 6.1 à 6.6 :
- Tirages : les cinq tirages en édition limitée à partir de 125 € (images de creativehub, stockées chez Wix).
- Originaux : Blissful Light, Among Bark and Bloom, Surface Currents (images de son site actuel).
- L'affiche Stand Tall And Face the Light reste masquée ; les deux variantes « White » de Chasing The Ephemeral sont retirées.
- Prix = prix du produit + supplément de la variante. Chasing The Ephemeral 59 × 84 : 600 €, à confirmer par Lisa (6.4).
Sur le site final, ces données viennent directement de Wix Stores (même nom, même SKU, même image).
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
    {"id": "product_3c978bcb-3492-4454-67ce-46c798b47a36", "nom": "Blissful Light", "prix": 200,
     "description": ["20 x 19.5 cm", "Encaustics on board"],
     "image": ("d002ab_5f73b6a1476c4b3093d9465ea8aac2a4~mv2.jpeg", 1200, 1187)},
    {"id": "product_7ab71bd4-fe3a-1e8c-caf1-f8e3032731e5", "nom": "Among Bark and Bloom", "prix": 175,
     "description": ["20 x 20 x 2 cm", "Encaustics on board", "We miss so much upon first glance...", "Nous passons à côté de tant de choses au premier coup d'œil..."],
     "image": ("d002ab_0b44066b61f04d21965de1bb064fc9fd~mv2.jpg", 3456, 3446)},
    {"id": "product_be8d6063-0f16-c01c-01fc-9df4cca4640e", "nom": "Surface Currents", "prix": 175,
     "description": ["23 x 16 x 2cm", "Encaustics and oils on paper mounted on board",
                     "Layered strokes and shifting marks move across the plane, capturing the fluid energy of the wax and pigments as they drift and mark the surface."],
     "image": ("d002ab_16d94966fe1f4beda62b72bb2920132b~mv2.jpg", 2569, 3717)},
]

# Variantes : (libellé Wix de l'option, SKU, supplément). Prix de base : 125 €.
TIRAGES = [
    {"id": "product_cb4c58c9-3e83-4ac7-b8ed-ccd1e6eb131b", "nom": "Stand Tall And Follow The Light With Alum", "prix": 125,
     "image": ("47a93e_0643dda82d8b4285ba8f868c5dd5ee7f~mv2.jpg", 1800, 1800),
     "variantes": [("40cm x 40cm, 15.8inches x 15.8inches", "7916350-2771326", 0),
                   ("50cm x 50cm, 19.7inches x 19.7inches - White", "7916350-2771327", 225)]},
    {"id": "product_b01c4fe4-1d3b-4317-92d1-49b43e5f9227", "nom": "WhereDoIBegin", "prix": 125,
     "image": ("47a93e_88ddf02c3b4745f3b2c4b263ed7e1f72~mv2.jpg", 1192, 1800),
     "variantes": [("30cm x 42cm, 11.7inches x 16.5inches", "8128479-2771317", 0),
                   ("42cm x 59cm, 16.5inches x 23.4inches - White", "8128479-2771318", 175),
                   ("59cm x 84cm, 23.4inches x 33.1inches - White", "8128479-2771319", 575)]},
    {"id": "product_9a2420dc-6941-42c8-bbc9-7979be483ad7", "nom": "Nerida", "prix": 125,
     "image": ("47a93e_9d29c6ecd3a94e58b9dbf40f38e948db~mv2.jpg", 1800, 1271),
     "variantes": [("30cm x 42cm, 11.7inches x 16.5inches", "8114406-2754280", 0),
                   ("42cm x 59cm, 16.5inches x 23.4inches - White", "8114406-2771219", 175),
                   ("59cm x 84cm, 23.4inches x 33.1inches - White", "8114406-2761409", 575)]},
    {"id": "product_d814377a-efec-40a6-8fda-e93ccbf00c5f", "nom": "Glub Glub Glub", "prix": 125,
     "image": ("47a93e_c134350e3e424538b62293574099fb1e~mv2.jpg", 1273, 1800),
     "variantes": [("30cm x 42cm, 11.7inches x 16.5inches", "8032344-2697871", 0),
                   ("42cm x 59cm, 16.5inches x 23.4inches - White", "8032344-2771295", 175),
                   ("59cm x 84cm, 23.4inches x 33.1inches - White", "8032344-2761184", 575)]},
    {"id": "product_2ddc0737-1c42-4502-b79a-8f678506a080", "nom": "Chasing The Ephemeral", "prix": 125,
     "image": ("47a93e_51493ea666424289b0fbdfa5e8fb4daf~mv2.jpg", 1800, 1273),
     "variantes": [("30cm x 42cm, 11.7inches x 16.5inches", "7916348-2609530", 0),
                   ("42cm x 59cm, 16.5inches x 23.4inches", "7916348-2771310", 175),
                   ("59cm x 84cm, 23.4inches x 33.1inches", "7916348-2761464", 475)]},
]


def url_wix(media, largeur):
    """Image Wix redimensionnée par le CDN de Wix (comme le fera le site final)."""
    return f"https://static.wixstatic.com/media/{media}/v1/fit/w_{largeur},h_{largeur},q_85,enc_auto/{media}"
