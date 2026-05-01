class Vendeur:
    """Classe représentant un vendeur inscrit au marché.

    Attributes:
        nom (str): Nom de famille du vendeur
        prenom (str): Prénom du vendeur
        id_vendeur (str): Identifiant unique du vendeur
        inventaire (list): Liste de tous les produits appartenant au vendeur
                           (liste vide par défaut)
        chiffre_affaires (float): Montant total des ventes réalisées par le vendeur
                                  depuis le début de la session (0.0 par défaut)
    """

    def __init__(self, nom, prenom, id_vendeur):
        """Initialise un nouveau vendeur.

        Args:
            nom (str): Nom de famille
            prenom (str): Prénom
            id_vendeur (str): Identifiant unique
        """
        self.nom = nom
        self.prenom = prenom
        self.id_vendeur = id_vendeur
        self.inventaire = []
        self.chiffre_affaires = 0.0

    def ajouter_produit(self, produit):
        """Ajoute un produit à l'inventaire du vendeur.

        Args:
            produit (Produit): Le produit à ajouter
        """
        self.inventaire.append(produit)

    def mettre_en_vente(self, code_unique):
        """Met en vente le produit correspondant au code unique donné.

        Args:
            code_unique (str): Code d'identification du produit à mettre en vente

        Returns:
            bool: True si l'opération réussit, False si le produit est introuvable
                  ou si la mise en vente échoue
        """
        # Chercher le produit dans l'inventaire selon son code_unique,
        # puis appeler sa méthode mettre_en_vente
        for produit in self.inventaire:
            if produit.code_unique == code_unique:
                return produit.mettre_en_vente()
        return False

    def retirer_de_la_vente(self, code_unique):
        """Retire de la vente le produit correspondant au code unique donné.

        Args:
            code_unique (str): Code d'identification du produit à retirer

        Returns:
            bool: True si l'opération réussit, False si le produit est introuvable
                  ou si le retrait échoue
        """
        # Chercher le produit dans l'inventaire selon son code_unique,
        # puis appeler sa méthode retirer_de_la_vente
        for produit in self.inventaire:
            if produit.code_unique == code_unique:
                return produit.retirer_de_la_vente()
        return False

    def enregistrer_vente(self, code_unique):
        """Enregistre la vente d'une unité du produit correspondant au code unique donné.

        Si la vente réussit, le prix du produit est ajouté au chiffre d'affaires du vendeur.

        Args:
            code_unique (str): Code d'identification du produit vendu

        Returns:
            bool: True si la vente réussit, False si le produit est introuvable
                  ou si la vente échoue
        """
        # Chercher le produit dans l'inventaire selon son code_unique,
        # appeler sa méthode vendre, et si elle réussit, mettre à jour chiffre_affaires
        for produit in self.inventaire:
            if produit.code_unique == code_unique:
                if produit.vendre():
                    self.chiffre_affaires += produit.prix
                    return True
                return False
        return False

    def produits_en_vente(self):
        """Retourne la liste des produits de l'inventaire actuellement en vente.

        Returns:
            list: Liste des produits dont l'attribut en_vente est True
        """
        return [produit for produit in self.inventaire if produit.en_vente]

    def __repr__(self):
        """Retourne une représentation textuelle du vendeur.

        Returns:
            str: Description sous la forme :
                 "<prenom> <nom> (ID: <id_vendeur>) --- CA : <chiffre_affaires>$"
        """
        return f"{self.prenom} {self.nom} (ID: {self.id_vendeur}) --- CA : {self.chiffre_affaires}$"


# Exécution des tests
if __name__ == "__main__":
    print("Début des tests pour la classe Vendeur")
    # TODO: Ajouter des tests pour toutes les méthodes de la classe Vendeur.
    #
    # - Inspirez-vous de la structure des tests déjà présents dans les modules
    #   produit, produit_alimentaire et produit_artisanal.
    # - Créez des objets Vendeur et Produit (fictifs ou réels selon vos besoins).
    # - Testez ajouter_produit :
    #     - Vérifiez que le produit est bien ajouté à l'inventaire
    # - Testez mettre_en_vente avec un code valide :
    #     - Vérifiez que la méthode retourne True
    #     - Vérifiez que le produit est bien en vente
    # - Testez mettre_en_vente avec un code invalide :
    #     - Vérifiez que la méthode retourne False
    # - Testez retirer_de_la_vente avec un code valide :
    #     - Vérifiez que la méthode retourne True
    #     - Vérifiez que le produit n'est plus en vente
    # - Testez retirer_de_la_vente avec un code invalide :
    #     - Vérifiez que la méthode retourne False
    # - Testez enregistrer_vente avec un produit en vente :
    #     - Vérifiez que la méthode retourne True
    #     - Vérifiez que la quantité du produit est diminuée de 1
    #     - Vérifiez que le chiffre d'affaires du vendeur est mis à jour
    # - Testez enregistrer_vente avec un produit hors vente ou un code invalide :
    #     - Vérifiez que la méthode retourne False
    #     - Vérifiez que le chiffre d'affaires ne change pas
    # - Testez produits_en_vente :
    #     - Vérifiez que seuls les produits en vente sont retournés
    # - Testez __repr__ pour vous assurer que l'affichage correspond aux attentes
    from produit import Produit

    def test_ajouter_produit():
        """Teste la méthode ajouter_produit."""
        v = Vendeur("Tremblay", "Marie", "V001")
        p = Produit("Tomates cerises", "A001", 3.50, 10)
        v.ajouter_produit(p)
        assert len(v.inventaire) == 1, "L'inventaire devrait contenir 1 produit"
        assert v.inventaire[0] == p, "Le produit ajouté devrait être dans l'inventaire"
        print("Test ajouter_produit réussi!")

    def test_mettre_en_vente_valide():
        """Teste mettre_en_vente avec un code valide."""
        v = Vendeur("Tremblay", "Marie", "V001")
        p = Produit("Tomates cerises", "A001", 3.50, 10)
        v.ajouter_produit(p)
        assert v.mettre_en_vente("A001") == True, "La mise en vente devrait réussir"
        assert p.en_vente == True, "Le produit devrait être en vente"
        print("Test mettre_en_vente (code valide) réussi!")

    def test_mettre_en_vente_invalide():
        """Teste mettre_en_vente avec un code invalide."""
        v = Vendeur("Tremblay", "Marie", "V001")
        assert v.mettre_en_vente("INEXISTANT") == False, "Devrait retourner False pour un code inconnu"
        print("Test mettre_en_vente (code invalide) réussi!")

    def test_retirer_de_la_vente_valide():
        """Teste retirer_de_la_vente avec un code valide."""
        v = Vendeur("Tremblay", "Marie", "V001")
        p = Produit("Tomates cerises", "A001", 3.50, 10)
        v.ajouter_produit(p)
        v.mettre_en_vente("A001")
        assert v.retirer_de_la_vente("A001") == True, "Le retrait devrait réussir"
        assert p.en_vente == False, "Le produit ne devrait plus être en vente"
        print("Test retirer_de_la_vente (code valide) réussi!")

    def test_retirer_de_la_vente_invalide():
        """Teste retirer_de_la_vente avec un code invalide."""
        v = Vendeur("Tremblay", "Marie", "V001")
        assert v.retirer_de_la_vente("INEXISTANT") == False, "Devrait retourner False pour un code inconnu"
        print("Test retirer_de_la_vente (code invalide) réussi!")

    def test_enregistrer_vente_en_vente():
        """Teste enregistrer_vente avec un produit en vente."""
        v = Vendeur("Tremblay", "Marie", "V001")
        p = Produit("Tomates cerises", "A001", 3.50, 10)
        v.ajouter_produit(p)
        v.mettre_en_vente("A001")
        assert v.enregistrer_vente("A001") == True, "La vente devrait réussir"
        assert p.quantite == 9, "La quantité devrait être diminuée de 1"
        assert v.chiffre_affaires == 3.50, "Le chiffre d'affaires devrait être mis à jour"
        print("Test enregistrer_vente (produit en vente) réussi!")

    def test_enregistrer_vente_hors_vente():
        """Teste enregistrer_vente avec un produit hors vente et un code invalide."""
        v = Vendeur("Tremblay", "Marie", "V001")
        p = Produit("Miel", "A002", 8.00, 5)
        v.ajouter_produit(p)
        assert v.enregistrer_vente("A002") == False, "La vente d'un produit hors vente devrait échouer"
        assert v.chiffre_affaires == 0.0, "Le chiffre d'affaires ne devrait pas changer"
        assert v.enregistrer_vente("INEXISTANT") == False, "Devrait retourner False pour un code inconnu"
        print("Test enregistrer_vente (hors vente / code invalide) réussi!")

    def test_produits_en_vente():
        """Teste la méthode produits_en_vente."""
        v = Vendeur("Tremblay", "Marie", "V001")
        p1 = Produit("Tomates cerises", "A001", 3.50, 10)
        p2 = Produit("Miel", "A002", 8.00, 5)
        v.ajouter_produit(p1)
        v.ajouter_produit(p2)
        v.mettre_en_vente("A001")
        en_vente = v.produits_en_vente()
        assert len(en_vente) == 1, "Un seul produit devrait être en vente"
        assert en_vente[0] == p1, "Le produit en vente devrait être p1"
        print("Test produits_en_vente réussi!")

    def test_repr_vendeur():
        """Teste la méthode __repr__ du vendeur."""
        v = Vendeur("Tremblay", "Marie", "V001")
        assert str(v) == "Marie Tremblay (ID: V001) --- CA : 0.0$"
        print("Test __repr__ vendeur réussi!")

    test_ajouter_produit()
    test_mettre_en_vente_valide()
    test_mettre_en_vente_invalide()
    test_retirer_de_la_vente_valide()
    test_retirer_de_la_vente_invalide()
    test_enregistrer_vente_en_vente()
    test_enregistrer_vente_hors_vente()
    test_produits_en_vente()
    test_repr_vendeur()
    print("Tous les tests ont été passés avec succès!")
