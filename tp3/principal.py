from marche import Marche
from marche_app import MarcheApp

# Le module suivant n'existe pas encore, on vous demande de le créer, incluant les
# trois fonctions «charger_...» accompagnées de leur documentation.
#
# IMPORTANT : Il est normal que l'inscription d'un nouveau vendeur via l'interface
# graphique ne modifie pas le fichier vendeurs.txt. Vous n'avez pas à gérer la
# sauvegarde automatique des nouvelles données dans les fichiers texte.
from gestion_fichiers import (
    charger_produits_alimentaires,
    charger_produits_artisanaux,
    charger_vendeurs,
)


def creer_donnees_marche():
    """Crée un objet Marche contenant des données de test.

    Cette fonction instancie un objet de la classe Marche avec le nom
    "Marché Public de Saint-Vallier" et une capacité de 10 kiosques.
    Elle crée ensuite :
      - Des objets ProduitAlimentaire, dont les informations sont lues à partir
        du fichier texte "donnees/produits_alimentaires.txt" fourni.
      - Des objets ProduitArtisanal, dont les informations sont lues à partir
        du fichier texte "donnees/produits_artisanaux.txt" que vous devez créer.
      - Des objets Vendeur, dont les informations sont lues à partir du fichier
        texte "donnees/vendeurs.txt" que vous devez créer.

    Chaque vendeur se voit ensuite attribuer une portion de l'inventaire selon
    la logique définie dans cette fonction.

    IMPORTANT : Vous devez obligatoirement utiliser des opérations classiques de
        lecture sur fichiers texte dans les trois fonctions «charger_...».
        L'utilisation de modules tels que csv, json, pickle ou équivalents
        n'est pas permise.

    Returns:
        Marche: L'objet marché contenant les données de test.
    """
    marche = Marche("Marché Public de Saint-Vallier", capacite_kiosques=10)

    # Chargement des vendeurs
    vendeurs = charger_vendeurs("donnees/vendeurs.txt")
    for vendeur in vendeurs:
        marche.inscrire_vendeur(vendeur)

    # Chargement et distribution des produits alimentaires
    produits_alimentaires = charger_produits_alimentaires("donnees/produits_alimentaires.txt")
    for i, produit in enumerate(produits_alimentaires):
        if marche.vendeurs:
            marche.vendeurs[i % len(marche.vendeurs)].ajouter_produit(produit)

    # Chargement et distribution des produits artisanaux
    produits_artisanaux = charger_produits_artisanaux("donnees/produits_artisanaux.txt")
    for i, produit in enumerate(produits_artisanaux):
        if marche.vendeurs:
            marche.vendeurs[i % len(marche.vendeurs)].ajouter_produit(produit)

    return marche


def main():
    """Point d'entrée du programme."""
    marche = creer_donnees_marche()
    app = MarcheApp(marche)
    app.mainloop()


if __name__ == "__main__":
    main()
