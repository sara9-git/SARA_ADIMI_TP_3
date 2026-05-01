from produit import Produit


class ProduitAlimentaire(Produit):
    """Classe représentant un produit alimentaire, hérite de Produit.

    Attributes:
        nom (str): Nom du produit
        code_unique (str): Code d'identification unique
        prix (float): Prix unitaire en dollars
        quantite (int): Quantité disponible en stock
        en_vente (bool): Indique si le produit est en vente (False par défaut)
        categorie (str): Catégorie du produit (ex. : "Légumes", "Fromages", "Boulangerie")
        bio (bool): Indique si le produit est certifié biologique
        date_peremption (str): Date de péremption au format JJ/MM/AAAA
    """

    def __init__(self, nom, code_unique, prix, quantite, categorie, bio, date_peremption):
        """Initialise un nouveau produit alimentaire.

        Args:
            nom (str): Nom du produit
            code_unique (str): Code d'identification unique
            prix (float): Prix unitaire en dollars
            quantite (int): Quantité disponible en stock
            categorie (str): Catégorie du produit
            bio (bool): True si le produit est certifié biologique, False sinon
            date_peremption (str): Date de péremption au format JJ/MM/AAAA
        """
        super().__init__(nom, code_unique, prix, quantite)
        self.categorie = categorie
        self.bio = bio
        self.date_peremption = date_peremption

    def __repr__(self):
        """Retourne une représentation textuelle du produit alimentaire.

        Si le produit est bio, ajoute la mention "(bio)" après le nom.

        Returns:
            str: Description sous la forme :
                 "Carottes (bio) [A001] --- 3.50$ --- Qté : 10 --- en vente"
                 ou
                 "Baguette [A002] --- 2.00$ --- Qté : 5 --- hors vente"
        """
        statut = "en vente" if self.en_vente else "hors vente"
        nom_affiche = f"{self.nom} (bio)" if self.bio else self.nom
        return f"{nom_affiche} [{self.code_unique}] --- {self.prix}$ --- Qté : {self.quantite} --- {statut}"


def test_initialisation_alimentaire():
    """Teste l'initialisation d'un produit alimentaire."""
    p = ProduitAlimentaire("Carottes", "A001", 3.50, 10, "Légumes", True, "15/07/2026")

    assert p.nom == "Carottes", "Le nom n'est pas correctement initialisé"
    assert p.code_unique == "A001", "Le code unique n'est pas correctement initialisé"
    assert p.prix == 3.50, "Le prix n'est pas correctement initialisé"
    assert p.quantite == 10, "La quantité n'est pas correctement initialisée"
    assert p.en_vente == False, "Un nouveau produit ne devrait pas être en vente par défaut"
    assert p.categorie == "Légumes", "La catégorie n'est pas correctement initialisée"
    assert p.bio == True, "L'attribut bio n'est pas correctement initialisé"
    assert p.date_peremption == "15/07/2026", "La date de péremption n'est pas correctement initialisée"

    print("Test d'initialisation du produit alimentaire réussi!")


def test_repr_alimentaire():
    """Teste la méthode __repr__ pour un produit alimentaire."""
    p_bio = ProduitAlimentaire("Carottes", "A001", 3.50, 10, "Légumes", True, "15/07/2026")
    assert str(p_bio) == "Carottes (bio) [A001] --- 3.5$ --- Qté : 10 --- hors vente"

    p_non_bio = ProduitAlimentaire("Baguette", "A002", 2.00, 5, "Boulangerie", False, "20/04/2026")
    assert str(p_non_bio) == "Baguette [A002] --- 2.0$ --- Qté : 5 --- hors vente"

    p_bio.mettre_en_vente()
    assert str(p_bio) == "Carottes (bio) [A001] --- 3.5$ --- Qté : 10 --- en vente"

    print("Test de la représentation textuelle du produit alimentaire réussi!")


def test_heritage_alimentaire():
    """Teste que les méthodes héritées de Produit fonctionnent correctement."""
    p = ProduitAlimentaire("Miel", "A003", 8.00, 1, "Épicerie", True, "31/12/2027")

    assert p.mettre_en_vente() == True
    assert p.en_vente == True
    assert p.vendre() == True
    assert p.quantite == 0
    assert p.en_vente == False
    assert p.vendre() == False

    print("Test des méthodes héritées du produit alimentaire réussi!")


# Exécution des tests
if __name__ == "__main__":
    print("Début des tests pour la classe ProduitAlimentaire")
    test_initialisation_alimentaire()
    test_repr_alimentaire()
    test_heritage_alimentaire()
    print("Tous les tests pour la classe ProduitAlimentaire ont été passés avec succès!")
