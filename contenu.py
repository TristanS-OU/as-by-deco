"""Coordonnées, photos et liens du site. Les textes des pages sont dans textes.md. Après une modification : python3 build.py"""
CONFIG = {
    # Adresse finale du site, ex. "https://www.exemple.fr". Vide = maquette non indexée par Google.
    "DOMAINE": "",
    "NOM": "Anne-Sophie Oger",
    "MARQUE": "AS By Déco",
    "METIER": "Décoratrice d'intérieur",
    "TEL": "07 66 69 19 96",
    "TEL_INT": "+33766691996",
    "EMAIL": "asbydeco@outlook.fr",
    "INSTAGRAM": "https://www.instagram.com/asbydeco/",
    # Mentions légales : à compléter par la cliente
    "STATUT": "", "SIRET": "", "ADRESSE": "", "HEB_NOM": "", "HEB_ADRESSE": "", "HEB_TEL": "",
}

# Texte alternatif : décrire ce que la photo montre vraiment
ALTS = {
    "anne-sophie-oger-decoratrice-interieur": "Portrait d'Anne-Sophie Oger, décoratrice d'intérieur à Toulouse",
    "decoration-baby-shower-buffet": "Buffet de baby shower avec ballons, guirlande en lettres et plantes",
    "decoration-baby-shower-macarons": "Présentoir de macarons roses et verts, fruits et feuillage",
    "decoration-baby-shower-salle-ballons": "Salle décorée pour une baby shower, grande table blanche et ballons roses",
    "decoration-baby-shower-rose-vert": "Décoration de baby shower avec bouquet de roses blanches et gâteau de couches",
    "buffet-vert-campagne-chic": "Buffet vert sauge surmonté de cadres et d'une lampe, chaise ancienne vert tendre",
    "decoration-console-bleu-blanc": "Console en bois avec vases bleus et blancs, glaïeuls roses et tableau bleu",
    "decoration-console-miroir-dore": "Console avec miroir doré, vases turquoise et bouquet bleu",
    "rangement-dressing-organisation": "Dressing organisé avec vêtements suspendus et rangés par couleur",
    "decoration-etagere-bleue": "Étagère murale avec plat bleu, branches et poterie bleue",
    "rangement-placard-paniers-boites": "Placard rangé avec paniers tressés, boîtes étiquetées et linge plié",
    "decoration-halloween-restaurant-castelginest": "Décoration de cheminée pour Halloween au restaurant Les Jardins de Castelginest",
    "cheminee-restaurant-avant-decoration": "Cheminée du restaurant Les Jardins de Castelginest avant sa décoration",
    "decoration-halloween-cheminee-marbre": "Cheminée en marbre décorée de dentelle noire, citrouilles et bougies",
    "decoration-cuisine-verte-bois": "Cuisine aux façades vertes, plan de travail en bois et table haute",
    "douche-carrelage-bleu": "Salle de bain avec douche en carrelage bleu vertical",
    "entree-sol-bois-suspensions": "Entrée et pièce à vivre avec sol en bois et suspensions claires",
    "cuisine-ouverte-jardin-table-bois": "Cuisine ouverte sur le jardin avec table haute en bois",
    "plan-3d-reorganisation-interieur": "Plan en 3D d'une pièce à vivre avec canapé d'angle, coin repas et rangements",
    "salle-a-manger-rose-cuivre-fleurs": "Salle à manger vieux rose avec suspensions en cuivre et bouquets",
    "decoration-salle-a-manger-rose": "Salle à manger aux murs roses, chaises en velours et suspensions colorées",
    "inspiration-decoration-mediterraneenne": "Inspiration déco méditerranéenne avec canapé terre cuite, tableau coloré et touches de bleu",
    "ambiance-chambre-beige-lin": "Chambre aux tons beiges, lit en lin clair et table de chevet en bois",
    "ambiance-entree-console-bois": "Entrée lumineuse avec console en bois, lampe, plantes et parquet à chevrons",
    "ambiance-salon-blanc-tableau-colore": "Salon blanc avec canapé d'angle, coussins colorés et grand tableau orange et rose",
    "table-bois-relooking-decoration-interieur": "Table en bois remise en état et transformée en table basse",
    "table-bois-avant-remise-en-etat": "Table en bois au plateau taché avant sa remise en état",
    "table-ete-sous-tonnelle": "Grande table d'été dressée sous une tonnelle, chaises en rotin et bouquets",
    "amenagement-decoration-terrasse": "Terrasse avec citronnier en pot, fauteuils aux coussins jaunes et bougainvillier",
    "verre-bleu-pichet-motifs": "Verre bleu et pichet à motifs bleus sur une table rouge",
}

# nom = menu et formulaire ; court = phrase des liens « À découvrir aussi » ; liens = pages complémentaires
SERVICES = [
 dict(cle="conseil", fichier="conseil-decoration-toulouse.html", nom="Conseil en décoration", photo="decoration-console-bleu-blanc",
  court="Un avis sur vos couleurs, vos matériaux ou vos meubles, avec un rapport rapide.", liens=["decoration", "reorganisation"]),
 dict(cle="decoration", fichier="decoration-interieur-toulouse.html", nom="Décoration d'intérieur", photo="decoration-salle-a-manger-rose",
  court="De quelques accessoires à un changement complet de style.", liens=["conseil", "realisations"]),
 dict(cle="rangement", fichier="rangement-desencombrement-toulouse.html", nom="Rangement et désencombrement", photo="rangement-placard-paniers-boites",
  court="Trier, désencombrer et donner une place à chaque objet.", liens=["reorganisation"]),
 dict(cle="reorganisation", fichier="reorganisation-interieur-toulouse.html", nom="Réorganisation intérieure", photo="plan-3d-reorganisation-interieur",
  court="Repenser la place des meubles et la circulation dans la pièce.", liens=["rangement", "decoration"]),
 dict(cle="evenements", fichier="decoration-evenement-toulouse.html", nom="Décoration événementielle", photo="decoration-baby-shower-rose-vert",
  court="Mariage, anniversaire, baby shower, Halloween et fêtes de fin d'année.", liens=["realisations"]),
 dict(cle="home-staging", fichier="home-staging-toulouse.html", nom="Home staging", photo="decoration-cuisine-verte-bois",
  court="Présenter votre logement sous son meilleur jour pour vendre ou louer.", liens=["rangement", "decoration"]),
 dict(cle="terrasse", fichier="decoration-terrasse-balcon-toulouse.html", nom="Terrasse et balcon", photo="amenagement-decoration-terrasse",
  court="Aménager et décorer votre extérieur, petit ou grand.", liens=["inspirations"]),
]
