class Marche:
    """Classe gérant l'ensemble des vendeurs et des produits du marché public.

    Attributes:
        nom (str): Nom du marché
        capacite_kiosques (int): Nombre maximal de vendeurs pouvant être inscrits
                                 simultanément
        vendeurs (list): Liste des vendeurs actuellement inscrits (liste vide par défaut)
    """

    def __init__(self, nom, capacite_kiosques):
        """Initialise un nouveau marché.

        Args:
            nom (str): Nom du marché
            capacite_kiosques (int): Capacité maximale en nombre de kiosques
        """
        self.nom = nom
        self.capacite_kiosques = capacite_kiosques
        self.vendeurs = []

    def inscrire_vendeur(self, vendeur):
        """Inscrit un vendeur au marché si la capacité maximale n'est pas atteinte.

        Args:
            vendeur (Vendeur): Le vendeur à inscrire

        Returns:
            bool: True si l'inscription réussit, False si le marché est complet
        """
        if len(self.vendeurs) >= self.capacite_kiosques:
            return False
        self.vendeurs.append(vendeur)
        return True

    def produits_disponibles(self):
        """Retourne la liste de tous les produits actuellement en vente,
        tous vendeurs confondus.

        Returns:
            list: Liste des produits dont l'attribut en_vente est True
        """
        produits = []
        for vendeur in self.vendeurs:
            for produit in vendeur.inventaire:
                if produit.en_vente:
                    produits.append(produit)
        return produits

    def rechercher_produits(self, critere, valeur):
        """Recherche des produits selon un critère parmi tous les inventaires.

        La recherche est insensible à la casse pour les chaînes de caractères.
        La recherche est exacte pour les autres types.

        Args:
            critere (str): Attribut sur lequel effectuer la recherche
                           ("nom", "categorie", "prix", etc.)
            valeur: Valeur recherchée

        Returns:
            list: Liste des produits correspondant au critère, tous vendeurs confondus
        """
        resultats = []
        for vendeur in self.vendeurs:
            for produit in vendeur.inventaire:
                if hasattr(produit, critere):
                    attr_value = getattr(produit, critere)
                    if isinstance(attr_value, str) and isinstance(valeur, str):
                        if valeur.lower() in attr_value.lower():
                            resultats.append(produit)
                    elif attr_value == valeur:
                        resultats.append(produit)
        return resultats

    def meilleur_vendeur(self):
        """Retourne le vendeur ayant le chiffre d'affaires le plus élevé.

        Returns:
            Vendeur: Le vendeur avec le chiffre d'affaires le plus élevé,
                     ou None si aucun vendeur n'est inscrit
        """
        if not self.vendeurs:
            return None
        return max(self.vendeurs, key=lambda v: v.chiffre_affaires)
