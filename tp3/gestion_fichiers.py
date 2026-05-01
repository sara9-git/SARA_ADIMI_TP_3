from produit_alimentaire import ProduitAlimentaire
from produit_artisanal import ProduitArtisanal
from vendeur import Vendeur


def charger_produits_alimentaires(chemin):
    """Lit un fichier texte et retourne une liste d'objets ProduitAlimentaire.

    Chaque ligne du fichier représente un produit alimentaire avec ses attributs
    séparés par le caractère '|', dans l'ordre suivant :
    nom|code_unique|prix|quantite|categorie|bio|date_peremption

    L'attribut bio est interprété comme True si la valeur est "True", False sinon.
    Les lignes vides sont ignorées.

    Args:
        chemin (str): Chemin vers le fichier texte contenant les données

    Returns:
        list: Liste d'objets ProduitAlimentaire créés à partir du fichier
    """
    produits = []
    fichier = open(chemin, "r", encoding="utf-8")
    for ligne in fichier:
        ligne = ligne.strip()
        if ligne:
            parties = ligne.split("|")
            nom = parties[0]
            code_unique = parties[1]
            prix = float(parties[2])
            quantite = int(parties[3])
            categorie = parties[4]
            bio = parties[5] == "True"
            date_peremption = parties[6]
            produit = ProduitAlimentaire(nom, code_unique, prix, quantite, categorie, bio, date_peremption)
            produits.append(produit)
    fichier.close()
    return produits


def charger_produits_artisanaux(chemin):
    """Lit un fichier texte et retourne une liste d'objets ProduitArtisanal.

    Chaque ligne du fichier représente un produit artisanal avec ses attributs
    séparés par le caractère '|', dans l'ordre suivant :
    nom|code_unique|prix|quantite|materiau|fait_main

    L'attribut fait_main est interprété comme True si la valeur est "True", False sinon.
    Les lignes vides sont ignorées.

    Args:
        chemin (str): Chemin vers le fichier texte contenant les données

    Returns:
        list: Liste d'objets ProduitArtisanal créés à partir du fichier
    """
    produits = []
    fichier = open(chemin, "r", encoding="utf-8")
    for ligne in fichier:
        ligne = ligne.strip()
        if ligne:
            parties = ligne.split("|")
            nom = parties[0]
            code_unique = parties[1]
            prix = float(parties[2])
            quantite = int(parties[3])
            materiau = parties[4]
            fait_main = parties[5] == "True"
            produit = ProduitArtisanal(nom, code_unique, prix, quantite, materiau, fait_main)
            produits.append(produit)
    fichier.close()
    return produits


def charger_vendeurs(chemin):
    """Lit un fichier texte et retourne une liste d'objets Vendeur.

    Chaque ligne du fichier représente un vendeur avec ses attributs de base
    séparés par le caractère '|', dans l'ordre suivant :
    nom|prenom|id_vendeur

    Les produits ne sont pas associés ici ; ils sont attribués séparément
    dans le fichier principal.py. Les lignes vides sont ignorées.

    Args:
        chemin (str): Chemin vers le fichier texte contenant les données

    Returns:
        list: Liste d'objets Vendeur créés à partir du fichier
    """
    vendeurs = []
    fichier = open(chemin, "r", encoding="utf-8")
    for ligne in fichier:
        ligne = ligne.strip()
        if ligne:
            parties = ligne.split("|")
            nom = parties[0]
            prenom = parties[1]
            id_vendeur = parties[2]
            vendeur = Vendeur(nom, prenom, id_vendeur)
            vendeurs.append(vendeur)
    fichier.close()
    return vendeurs
