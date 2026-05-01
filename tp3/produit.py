class Produit:
    """Classe de base pour tous les produits du marché.

    Attributes:
        nom (str): Nom du produit (ex. : "Tomates cerises")
        code_unique (str): Code d'identification unique du produit
        prix (float): Prix unitaire du produit en dollars
        quantite (int): Quantité disponible en stock
        en_vente (bool): Indique si le produit est actuellement proposé à la vente
                         sur le kiosque (False par défaut)
    """

    def __init__(self, nom, code_unique, prix, quantite):
        """Initialise un nouveau produit.

        Args:
            nom (str): Nom du produit
            code_unique (str): Code d'identification unique
            prix (float): Prix unitaire en dollars
            quantite (int): Quantité disponible en stock
        """
        self.nom = nom
        self.code_unique = code_unique
        self.prix = prix
        self.quantite = quantite
        self.en_vente = False

    def mettre_en_vente(self):
        """Marque le produit comme étant en vente, à condition que sa quantité
        soit supérieure à zéro.

        Returns:
            bool: True si l'opération réussit, False sinon (produit déjà en vente
                  ou quantité nulle)
        """
        if self.en_vente or self.quantite == 0:
            return False
        self.en_vente = True
        return True

    def retirer_de_la_vente(self):
        """Retire le produit de la vente sans le supprimer de l'inventaire.

        Returns:
            bool: True si l'opération réussit, False si le produit n'était pas en vente
        """
        if not self.en_vente:
            return False
        self.en_vente = False
        return True

    def vendre(self):
        """Enregistre la vente d'une unité du produit.

        Diminue la quantité de un si la vente est possible (produit en vente et
        quantité > 0). Si la quantité atteint zéro après la vente, le produit est
        automatiquement retiré de la vente.

        Returns:
            bool: True si la vente réussit, False sinon
        """
        if not self.en_vente or self.quantite == 0:
            return False
        self.quantite -= 1
        if self.quantite == 0:
            self.en_vente = False
        return True

    def __repr__(self):
        """Retourne une représentation textuelle du produit.

        Returns:
            str: Description du produit sous la forme :
                 "<nom> [<code_unique>] --- <prix>$ --- Qté : <quantite> --- en vente"
                 ou
                 "<nom> [<code_unique>] --- <prix>$ --- Qté : <quantite> --- hors vente"
        """
        statut = "en vente" if self.en_vente else "hors vente"
        return f"{self.nom} [{self.code_unique}] --- {self.prix}$ --- Qté : {self.quantite} --- {statut}"


def test_initialisation():
    """Teste l'initialisation d'un produit."""
    p = Produit("Tomates cerises", "A001", 3.50, 10)

    assert p.nom == "Tomates cerises", "Le nom n'est pas correctement initialisé"
    assert p.code_unique == "A001", "Le code unique n'est pas correctement initialisé"
    assert p.prix == 3.50, "Le prix n'est pas correctement initialisé"
    assert p.quantite == 10, "La quantité n'est pas correctement initialisée"
    assert p.en_vente == False, "Un nouveau produit ne devrait pas être en vente par défaut"

    print("Test d'initialisation réussi!")


def test_mettre_en_vente():
    """Teste la méthode mettre_en_vente."""
    p = Produit("Tomates cerises", "A001", 3.50, 10)

    # Mise en vente (devrait réussir)
    assert p.mettre_en_vente() == True, "La mise en vente devrait réussir"
    assert p.en_vente == True, "Le produit devrait être en vente"

    # Deuxième mise en vente (devrait échouer, déjà en vente)
    assert p.mettre_en_vente() == False, "La mise en vente d'un produit déjà en vente devrait échouer"

    # Produit avec quantité nulle
    p2 = Produit("Miel", "A002", 8.00, 0)
    assert p2.mettre_en_vente() == False, "La mise en vente d'un produit sans stock devrait échouer"

    print("Test de mise en vente réussi!")


def test_retirer_de_la_vente():
    """Teste la méthode retirer_de_la_vente."""
    p = Produit("Tomates cerises", "A001", 3.50, 10)
    p.mettre_en_vente()

    # Retrait (devrait réussir)
    assert p.retirer_de_la_vente() == True, "Le retrait devrait réussir"
    assert p.en_vente == False, "Le produit ne devrait plus être en vente"
    assert p.quantite == 10, "La quantité ne devrait pas changer lors d'un retrait"

    # Deuxième retrait (devrait échouer)
    assert p.retirer_de_la_vente() == False, "Le retrait d'un produit déjà hors vente devrait échouer"

    print("Test de retrait de la vente réussi!")


def test_vendre():
    """Teste la méthode vendre."""
    p = Produit("Tomates cerises", "A001", 3.50, 2)
    p.mettre_en_vente()

    # Première vente
    assert p.vendre() == True, "La vente devrait réussir"
    assert p.quantite == 1, "La quantité devrait être réduite de 1"
    assert p.en_vente == True, "Le produit devrait toujours être en vente"

    # Deuxième vente (quantité tombe à 0 -> retrait automatique)
    assert p.vendre() == True, "La vente devrait réussir"
    assert p.quantite == 0, "La quantité devrait être 0"
    assert p.en_vente == False, "Le produit devrait être retiré automatiquement de la vente"

    # Vente impossible (quantité nulle)
    assert p.vendre() == False, "La vente d'un produit épuisé devrait échouer"

    # Vente d'un produit non mis en vente
    p2 = Produit("Miel", "A002", 8.00, 5)
    assert p2.vendre() == False, "La vente d'un produit hors vente devrait échouer"

    print("Test de vente réussi!")


def test_repr():
    """Teste la méthode __repr__."""
    p = Produit("Tomates cerises", "A001", 3.50, 10)

    assert str(p) == "Tomates cerises [A001] --- 3.5$ --- Qté : 10 --- hors vente"

    p.mettre_en_vente()
    assert str(p) == "Tomates cerises [A001] --- 3.5$ --- Qté : 10 --- en vente"

    print("Test de la représentation textuelle réussi!")


def test_cycle_complet():
    """Teste un cycle complet de mise en vente et de vente."""
    p = Produit("Fromage", "F001", 12.00, 3)

    assert p.en_vente == False
    assert p.mettre_en_vente() == True
    assert p.vendre() == True
    assert p.quantite == 2
    assert p.retirer_de_la_vente() == True
    assert p.en_vente == False
    assert p.mettre_en_vente() == True
    assert p.vendre() == True
    assert p.vendre() == True
    assert p.quantite == 0
    assert p.en_vente == False, "Doit être retiré automatiquement à quantité zéro"

    print("Test du cycle complet réussi!")


# Exécution des tests
if __name__ == "__main__":
    print("Début des tests pour la classe Produit")
    test_initialisation()
    test_mettre_en_vente()
    test_retirer_de_la_vente()
    test_vendre()
    test_repr()
    test_cycle_complet()
    print("Tous les tests ont été passés avec succès!")
