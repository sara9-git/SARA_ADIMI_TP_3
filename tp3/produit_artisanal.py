from produit import Produit


class ProduitArtisanal(Produit):
    """Classe représentant un produit artisanal, hérite de Produit.

    Attributes:
        nom (str): Nom du produit
        code_unique (str): Code d'identification unique
        prix (float): Prix unitaire en dollars
        quantite (int): Quantité disponible en stock
        en_vente (bool): Indique si le produit est en vente (False par défaut)
        materiau (str): Matériau principal utilisé (ex. : "Céramique", "Bois", "Argent")
        fait_main (bool): Indique si l'objet est entièrement fait à la main
    """

    def __init__(self, nom, code_unique, prix, quantite, materiau, fait_main):
        """Initialise un nouveau produit artisanal.

        Args:
            nom (str): Nom du produit
            code_unique (str): Code d'identification unique
            prix (float): Prix unitaire en dollars
            quantite (int): Quantité disponible en stock
            materiau (str): Matériau principal utilisé
            fait_main (bool): True si l'objet est entièrement fait à la main, False sinon
        """
        # Appeler le constructeur de la classe parent et initialiser
        # les attributs spécifiques aux produits artisanaux
        super().__init__(nom, code_unique, prix, quantite)
        self.materiau = materiau
        self.fait_main = fait_main


def test_initialisation_artisanal():
    """Teste l'initialisation d'un produit artisanal."""
    p = ProduitArtisanal("Bol en céramique", "B001", 25.00, 4, "Céramique", True)

    assert p.nom == "Bol en céramique", "Le nom n'est pas correctement initialisé"
    assert p.code_unique == "B001", "Le code unique n'est pas correctement initialisé"
    assert p.prix == 25.00, "Le prix n'est pas correctement initialisé"
    assert p.quantite == 4, "La quantité n'est pas correctement initialisée"
    assert p.en_vente == False, "Un nouveau produit ne devrait pas être en vente par défaut"
    assert p.materiau == "Céramique", "Le matériau n'est pas correctement initialisé"
    assert p.fait_main == True, "L'attribut fait_main n'est pas correctement initialisé"

    print("Test d'initialisation du produit artisanal réussi!")


def test_repr_herite():
    """Teste que __repr__ est hérité de Produit sans redéfinition."""
    p = ProduitArtisanal("Bol en céramique", "B001", 25.00, 4, "Céramique", True)

    assert str(p) == "Bol en céramique [B001] --- 25.0$ --- Qté : 4 --- hors vente"

    p.mettre_en_vente()
    assert str(p) == "Bol en céramique [B001] --- 25.0$ --- Qté : 4 --- en vente"

    print("Test de la représentation textuelle héritée réussi!")


def test_heritage_methodes():
    """Teste que les méthodes héritées de Produit fonctionnent correctement."""
    p = ProduitArtisanal("Collier en argent", "B002", 45.00, 1, "Argent", True)

    assert p.mettre_en_vente() == True
    assert p.en_vente == True
    assert p.vendre() == True
    assert p.quantite == 0
    assert p.en_vente == False, "Doit être retiré automatiquement à quantité zéro"
    assert p.vendre() == False, "La vente d'un produit épuisé devrait échouer"

    print("Test des méthodes héritées réussi!")


def test_type_instance():
    """Teste les relations d'héritage."""
    p = ProduitArtisanal("Bol en céramique", "B001", 25.00, 4, "Céramique", True)

    assert isinstance(p, ProduitArtisanal), "L'objet devrait être une instance de ProduitArtisanal"
    assert isinstance(p, Produit), "L'objet devrait aussi être une instance de Produit (héritage)"

    print("Test des relations d'héritage réussi!")


# Exécution des tests
if __name__ == "__main__":
    print("Début des tests pour la classe ProduitArtisanal")
    test_initialisation_artisanal()
    test_repr_herite()
    test_heritage_methodes()
    test_type_instance()
    print("Tous les tests pour la classe ProduitArtisanal ont été passés avec succès!")
