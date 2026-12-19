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

# Texte alternatif : toutes les photos sont des simulations avant / après
PIECES = {
    "salon-staging": ("Salon encombré avec jouets, étendoir et rideaux sombres", "Salon dégagé aux tons clairs avec mur vert sauge et canapé beige"),
    "chambre": ("Chambre en désordre avec lit défait et placard ouvert", "Chambre avec mur terre cuite, tête de lit en cannage et linge blanc"),
    "cuisine": ("Cuisine beige avec plan de travail chargé", "Cuisine aux façades vert sauge, plan de travail en bois et suspension en laiton"),
    "salon-deco": ("Salon aux murs blancs nus avec canapé gris", "Salon avec mur terre cuite, tableaux, tapis et lampe allumée"),
    "dressing": ("Dressing débordant avec vêtements au sol", "Dressing rangé avec paniers, boîtes et vêtements alignés"),
    "reorganisation": ("Pièce à vivre où le canapé coupe l'accès à la porte-fenêtre", "Pièce à vivre réorganisée avec coin repas près de la porte-fenêtre"),
    "balcon": ("Balcon nu avec deux chaises abîmées", "Balcon aménagé avec table ronde, plantes, tapis et guirlande lumineuse"),
    "table-fete": ("Salle à manger vide avec une table en bois", "Table de fête dressée avec nappe claire, fleurs, fanions et ballons pastel"),
}
ALTS = {
    "ambiance-chambre-beige-lin": "Chambre aux tons beiges, lit en lin clair et table de chevet en bois",
    "ambiance-entree-console-bois": "Entrée lumineuse avec console en bois, lampe, plantes et parquet à chevrons",
    "ambiance-salon-blanc-tableau-colore": "Salon blanc avec canapé d'angle, coussins colorés et grand tableau orange et rose",
} | {f"{n}-{suf}": f"Simulation, {suf.replace('apres', 'après')} : {t}" for n, v in PIECES.items() for suf, t in zip(("avant", "apres"), v)}
# titre, texte, prestation
PAIRES = {
    "salon-staging": ("Un salon prêt à être visité", "Les objets personnels sont rangés, la circulation est dégagée et des tons clairs mettent les volumes en valeur.", "home-staging"),
    "chambre": ("Une chambre apaisée", "Un mur terre cuite, du linge clair et deux chevets assortis donnent un point d'ancrage à la pièce.", "decoration"),
    "cuisine": ("Une cuisine rafraîchie sans la remplacer", "Façades repeintes en vert, plan de travail en bois et poignées en laiton : les meubles restent en place.", "conseil"),
    "salon-deco": ("Un salon qui prend du caractère", "Le mobilier est conservé. Une couleur au mur, un tapis, des rideaux et quelques cadres changent l'ambiance.", "decoration"),
    "dressing": ("Un dressing où tout trouve sa place", "Les vêtements sont triés et les petites affaires rangées dans des paniers et des boîtes.", "rangement"),
    "reorganisation": ("Les mêmes meubles, une autre disposition", "Le canapé longe le mur de briques et le coin repas rejoint la lumière, près du jardin.", "reorganisation"),
    "balcon": ("Un balcon où l'on a envie de s'installer", "Une petite table, des plantes en pot, un tapis et une guirlande créent une pièce en plus.", "terrasse"),
    "table-fete": ("Une table pour les grandes occasions", "Nappe, vaisselle, fleurs et fanions transforment une salle à manger ordinaire le temps d'une fête.", "evenements"),
}

# nom = menu et formulaire ; court = phrase des liens « À découvrir aussi » ; liens = pages complémentaires
SERVICES = [
 dict(cle="conseil", fichier="conseil-decoration-toulouse.html", nom="Conseil en décoration", photo="cuisine-apres",
  court="Un avis sur vos couleurs, vos matériaux ou vos meubles, avec un rapport rapide.", liens=["decoration", "reorganisation"]),
 dict(cle="decoration", fichier="decoration-interieur-toulouse.html", nom="Décoration d'intérieur", photo="salon-deco-apres",
  court="De quelques accessoires à un changement complet de style.", liens=["conseil", "realisations"]),
 dict(cle="rangement", fichier="rangement-desencombrement-toulouse.html", nom="Rangement et désencombrement", photo="dressing-apres",
  court="Trier, désencombrer et donner une place à chaque objet.", liens=["reorganisation"]),
 dict(cle="reorganisation", fichier="reorganisation-interieur-toulouse.html", nom="Réorganisation intérieure", photo="reorganisation-apres",
  court="Repenser la place des meubles et la circulation dans la pièce.", liens=["rangement", "decoration"]),
 dict(cle="evenements", fichier="decoration-evenement-toulouse.html", nom="Décoration événementielle", photo="table-fete-apres",
  court="Mariage, anniversaire, baby shower, Halloween et fêtes de fin d'année.", liens=["realisations"]),
 dict(cle="home-staging", fichier="home-staging-toulouse.html", nom="Home staging", photo="chambre-apres",
  court="Présenter votre logement sous son meilleur jour pour vendre ou louer.", liens=["rangement", "decoration"]),
 dict(cle="terrasse", fichier="decoration-terrasse-balcon-toulouse.html", nom="Terrasse et balcon", photo="balcon-apres",
  court="Aménager et décorer votre extérieur, petit ou grand.", liens=["inspirations"]),
]
