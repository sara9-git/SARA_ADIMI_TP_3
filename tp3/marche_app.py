import tkinter as tk
from tkinter import ttk, messagebox
from vendeur import Vendeur


class MarcheApp(tk.Tk):
    """Interface graphique pour le système de gestion du marché public."""

    def __init__(self, marche):
        """Initialise l'interface graphique.

        Args:
            marche (Marche): Instance du marché à gérer
        """
        super().__init__()

        self.marche = marche
        self.title(f"Gestion du marché : {self.marche.nom}")
        self.geometry("950x650")

        self.creer_interface()

    def creer_interface(self):
        """Crée les widgets de l'interface."""
        self.conteneur_onglets = ttk.Notebook(self)
        self.conteneur_onglets.pack(fill="both", expand=True, padx=10, pady=10)

        self.onglet_produits = ttk.Frame(self.conteneur_onglets)
        self.conteneur_onglets.add(self.onglet_produits, text="Produits")

        self.onglet_vendeurs = ttk.Frame(self.conteneur_onglets)
        self.conteneur_onglets.add(self.onglet_vendeurs, text="Vendeurs")

        self.onglet_transactions = ttk.Frame(self.conteneur_onglets)
        self.conteneur_onglets.add(self.onglet_transactions, text="Transactions")

        self.onglet_statistiques = ttk.Frame(self.conteneur_onglets)
        self.conteneur_onglets.add(self.onglet_statistiques, text="Statistiques")

        self.configurer_onglet_produits()
        self.configurer_onglet_vendeurs()
        self.configurer_onglet_transactions()
        self.configurer_onglet_statistiques()

        # Actualiser les statistiques à chaque changement d'onglet
        self.conteneur_onglets.bind("<<NotebookTabChanged>>", self._on_tab_changed)

    def _on_tab_changed(self, event):
        """Actualise les statistiques lors du changement d'onglet."""
        onglet_actuel = self.conteneur_onglets.tab(self.conteneur_onglets.select(), "text")
        if onglet_actuel == "Statistiques":
            self.actualiser_statistiques()

    # -------------------------------------------------------------------------
    # Onglet Produits
    # -------------------------------------------------------------------------

    def configurer_onglet_produits(self):
        """Configure l'onglet d'affichage et de recherche des produits en vente."""
        frame_recherche = ttk.LabelFrame(self.onglet_produits, text="Recherche de produits")
        frame_recherche.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame_recherche, text="Critère:").grid(row=0, column=0, padx=5, pady=5)
        self.critere_var = tk.StringVar()
        criteres = ttk.Combobox(frame_recherche, textvariable=self.critere_var, state="readonly")
        criteres["values"] = ("nom", "categorie", "materiau")
        criteres.grid(row=0, column=1, padx=5, pady=5)
        criteres.current(0)

        ttk.Label(frame_recherche, text="Valeur:").grid(row=0, column=2, padx=5, pady=5)
        self.valeur_var = tk.StringVar()
        ttk.Entry(frame_recherche, textvariable=self.valeur_var).grid(
            row=0, column=3, padx=5, pady=5
        )

        ttk.Button(
            frame_recherche, text="Rechercher", command=self.rechercher_produits
        ).grid(row=0, column=4, padx=5, pady=5)

        ttk.Button(
            frame_recherche, text="Réinitialiser", command=self.reinitialiser
        ).grid(row=0, column=5, padx=5, pady=5)

        frame_liste = ttk.LabelFrame(self.onglet_produits, text="Produits en vente")
        frame_liste.pack(fill="both", expand=True, padx=10, pady=10)

        colonnes = ("vendeur", "type", "nom", "prix", "quantite", "details")
        self.arbre_produits = ttk.Treeview(frame_liste, columns=colonnes, show="headings")

        self.arbre_produits.heading("vendeur", text="Vendeur")
        self.arbre_produits.heading("type", text="Type")
        self.arbre_produits.heading("nom", text="Nom")
        self.arbre_produits.heading("prix", text="Prix ($)")
        self.arbre_produits.heading("quantite", text="Qté")
        self.arbre_produits.heading("details", text="Détails")

        self.arbre_produits.column("vendeur", width=130)
        self.arbre_produits.column("type", width=110)
        self.arbre_produits.column("nom", width=170)
        self.arbre_produits.column("prix", width=70)
        self.arbre_produits.column("quantite", width=50)
        self.arbre_produits.column("details", width=200)

        scrollbar = ttk.Scrollbar(
            frame_liste, orient="vertical", command=self.arbre_produits.yview
        )
        self.arbre_produits.configure(yscrollcommand=scrollbar.set)

        self.arbre_produits.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.actualiser_liste_produits()

    def reinitialiser(self):
        """Réinitialise le champ de recherche et réaffiche la liste complète des produits en vente.

        Returns:
            None
        """
        # Vider le champ de valeur de recherche et réafficher tous les produits en vente
        self.valeur_var.set("")
        self.actualiser_liste_produits()

    def rechercher_produits(self):
        """Lance une recherche et affiche les résultats dans la liste."""
        critere = self.critere_var.get()
        valeur = self.valeur_var.get()

        if not valeur:
            messagebox.showwarning(
                "Avertissement", "Veuillez entrer une valeur de recherche.", parent=self
            )
            return

        resultats = self.marche.rechercher_produits(critere, valeur)
        self._peupler_arbre_produits(resultats)

    def actualiser_liste_produits(self):
        """Actualise la liste des produits en vente."""
        self._peupler_arbre_produits(self.marche.produits_disponibles())

    def _peupler_arbre_produits(self, produits):
        """Peuple l'arbre des produits avec la liste fournie.

        Args:
            produits (list): Liste de produits à afficher
        """
        from produit_alimentaire import ProduitAlimentaire
        from produit_artisanal import ProduitArtisanal

        for item in self.arbre_produits.get_children():
            self.arbre_produits.delete(item)

        for vendeur in self.marche.vendeurs:
            for produit in vendeur.inventaire:
                if produit in produits:
                    if isinstance(produit, ProduitAlimentaire):
                        type_produit = "Alimentaire"
                        details = f"{produit.categorie} | {'bio' if produit.bio else 'non bio'} | exp. {produit.date_peremption}"
                    elif isinstance(produit, ProduitArtisanal):
                        type_produit = "Artisanal"
                        details = f"{produit.materiau} | {'fait main' if produit.fait_main else 'industriel'}"
                    else:
                        type_produit = "Autre"
                        details = ""

                    self.arbre_produits.insert(
                        "",
                        "end",
                        values=(
                            f"{vendeur.prenom} {vendeur.nom}",
                            type_produit,
                            produit.nom,
                            f"{produit.prix:.2f}",
                            produit.quantite,
                            details,
                        ),
                    )

    # -------------------------------------------------------------------------
    # Onglet Vendeurs
    # -------------------------------------------------------------------------

    def configurer_onglet_vendeurs(self):
        """Configure l'onglet de gestion des vendeurs."""
        frame_ajout = ttk.LabelFrame(self.onglet_vendeurs, text="Inscription d'un vendeur")
        frame_ajout.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame_ajout, text="Nom:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.nom_var = tk.StringVar()
        ttk.Entry(frame_ajout, textvariable=self.nom_var).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_ajout, text="Prénom:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.prenom_var = tk.StringVar()
        ttk.Entry(frame_ajout, textvariable=self.prenom_var).grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame_ajout, text="ID:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.id_var = tk.StringVar()
        ttk.Entry(frame_ajout, textvariable=self.id_var).grid(row=2, column=1, padx=5, pady=5)

        ttk.Button(
            frame_ajout, text="Inscrire", command=self.inscrire_vendeur
        ).grid(row=3, column=0, columnspan=2, pady=10)

        frame_liste = ttk.LabelFrame(self.onglet_vendeurs, text="Vendeurs inscrits")
        frame_liste.pack(fill="both", expand=True, padx=10, pady=10)

        colonnes = ("id", "nom", "prenom", "nb_produits", "ca")
        self.arbre_vendeurs = ttk.Treeview(frame_liste, columns=colonnes, show="headings")

        self.arbre_vendeurs.heading("id", text="ID")
        self.arbre_vendeurs.heading("nom", text="Nom")
        self.arbre_vendeurs.heading("prenom", text="Prénom")
        self.arbre_vendeurs.heading("nb_produits", text="Produits en vente")
        self.arbre_vendeurs.heading("ca", text="CA ($)")

        self.arbre_vendeurs.column("id", width=80)
        self.arbre_vendeurs.column("nom", width=140)
        self.arbre_vendeurs.column("prenom", width=140)
        self.arbre_vendeurs.column("nb_produits", width=130)
        self.arbre_vendeurs.column("ca", width=100)

        scrollbar = ttk.Scrollbar(
            frame_liste, orient="vertical", command=self.arbre_vendeurs.yview
        )
        self.arbre_vendeurs.configure(yscrollcommand=scrollbar.set)

        self.arbre_vendeurs.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.actualiser_liste_vendeurs()

    def inscrire_vendeur(self):
        """Inscrit un nouveau vendeur au marché."""
        nom = self.nom_var.get().strip()
        prenom = self.prenom_var.get().strip()
        id_vendeur = self.id_var.get().strip()

        if nom and prenom and id_vendeur:
            for v in self.marche.vendeurs:
                if v.id_vendeur == id_vendeur:
                    messagebox.showwarning(
                        "Avertissement",
                        f"L'identifiant '{id_vendeur}' est déjà utilisé.",
                        parent=self,
                    )
                    return

            vendeur = Vendeur(nom, prenom, id_vendeur)
            if self.marche.inscrire_vendeur(vendeur):
                self.nom_var.set("")
                self.prenom_var.set("")
                self.id_var.set("")
                self.actualiser_liste_vendeurs()
                self.actualiser_listes_transactions()
                messagebox.showinfo(
                    "Succès",
                    f"{prenom} {nom} a été inscrit avec succès.",
                    parent=self,
                )
            else:
                messagebox.showerror(
                    "Erreur",
                    f"Le marché est complet ({self.marche.capacite_kiosques} kiosques). "
                    "Impossible d'inscrire un nouveau vendeur.",
                    parent=self,
                )
        else:
            messagebox.showwarning(
                "Avertissement", "Tous les champs sont obligatoires.", parent=self
            )

    def actualiser_liste_vendeurs(self):
        """Actualise la liste des vendeurs affichés."""
        for item in self.arbre_vendeurs.get_children():
            self.arbre_vendeurs.delete(item)

        for vendeur in self.marche.vendeurs:
            self.arbre_vendeurs.insert(
                "",
                "end",
                values=(
                    vendeur.id_vendeur,
                    vendeur.nom,
                    vendeur.prenom,
                    len(vendeur.produits_en_vente()),
                    f"{vendeur.chiffre_affaires:.2f}",
                ),
            )

    # -------------------------------------------------------------------------
    # Onglet Transactions
    # -------------------------------------------------------------------------

    def configurer_onglet_transactions(self):
        """Configure l'onglet de gestion des transactions (ventes et retraits)."""
        frame_selection = ttk.LabelFrame(
            self.onglet_transactions, text="Sélection du vendeur et du produit"
        )
        frame_selection.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame_selection, text="Vendeur:").grid(
            row=0, column=0, padx=5, pady=5, sticky="e"
        )
        self.vendeur_var = tk.StringVar()
        self.combo_vendeur = ttk.Combobox(
            frame_selection, textvariable=self.vendeur_var, state="readonly", width=30
        )
        self.combo_vendeur.grid(row=0, column=1, padx=5, pady=5)
        self.combo_vendeur.bind("<<ComboboxSelected>>", self._on_vendeur_selectionne)

        ttk.Label(frame_selection, text="Produit:").grid(
            row=1, column=0, padx=5, pady=5, sticky="e"
        )
        self.produit_var = tk.StringVar()
        self.combo_produit = ttk.Combobox(
            frame_selection, textvariable=self.produit_var, state="readonly", width=40
        )
        self.combo_produit.grid(row=1, column=1, padx=5, pady=5)

        frame_actions = ttk.LabelFrame(self.onglet_transactions, text="Actions")
        frame_actions.pack(fill="x", padx=10, pady=5)

        ttk.Button(
            frame_actions,
            text="Enregistrer une vente",
            command=self.enregistrer_vente,
        ).grid(row=0, column=0, padx=10, pady=8)

        ttk.Button(
            frame_actions,
            text="Mettre en vente",
            command=self.mettre_en_vente,
        ).grid(row=0, column=1, padx=10, pady=8)

        ttk.Button(
            frame_actions,
            text="Retirer de la vente",
            command=self.retirer_de_la_vente,
        ).grid(row=0, column=2, padx=10, pady=8)

        frame_inventaire = ttk.LabelFrame(
            self.onglet_transactions, text="Inventaire du vendeur sélectionné"
        )
        frame_inventaire.pack(fill="both", expand=True, padx=10, pady=10)

        colonnes = ("code", "nom", "prix", "quantite", "statut")
        self.arbre_inventaire = ttk.Treeview(
            frame_inventaire, columns=colonnes, show="headings"
        )

        self.arbre_inventaire.heading("code", text="Code")
        self.arbre_inventaire.heading("nom", text="Nom")
        self.arbre_inventaire.heading("prix", text="Prix ($)")
        self.arbre_inventaire.heading("quantite", text="Qté")
        self.arbre_inventaire.heading("statut", text="Statut")

        self.arbre_inventaire.column("code", width=90)
        self.arbre_inventaire.column("nom", width=200)
        self.arbre_inventaire.column("prix", width=80)
        self.arbre_inventaire.column("quantite", width=60)
        self.arbre_inventaire.column("statut", width=100)

        scrollbar = ttk.Scrollbar(
            frame_inventaire, orient="vertical", command=self.arbre_inventaire.yview
        )
        self.arbre_inventaire.configure(yscrollcommand=scrollbar.set)

        self.arbre_inventaire.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.actualiser_listes_transactions()

    def _on_vendeur_selectionne(self, event):
        """Met à jour l'inventaire affiché et la liste de produits lors du choix d'un vendeur."""
        self.actualiser_inventaire_vendeur()
        self.actualiser_combo_produits()

    def actualiser_listes_transactions(self):
        """Actualise les listes déroulantes de vendeurs et de produits."""
        self.combo_vendeur["values"] = [
            f"{v.prenom} {v.nom} ({v.id_vendeur})" for v in self.marche.vendeurs
        ]
        self.vendeur_var.set("")
        self.produit_var.set("")

        for item in self.arbre_inventaire.get_children():
            self.arbre_inventaire.delete(item)

    def actualiser_combo_produits(self):
        """Actualise la liste déroulante des produits du vendeur sélectionné."""
        vendeur = self._vendeur_selectionne()
        if vendeur:
            self.combo_produit["values"] = [
                f"{p.nom} ({p.code_unique})" for p in vendeur.inventaire
            ]
        else:
            self.combo_produit["values"] = []
        self.produit_var.set("")

    def actualiser_inventaire_vendeur(self):
        """Actualise le tableau d'inventaire du vendeur sélectionné."""
        for item in self.arbre_inventaire.get_children():
            self.arbre_inventaire.delete(item)

        vendeur = self._vendeur_selectionne()
        if not vendeur:
            return

        for produit in vendeur.inventaire:
            self.arbre_inventaire.insert(
                "",
                "end",
                values=(
                    produit.code_unique,
                    produit.nom,
                    f"{produit.prix:.2f}",
                    produit.quantite,
                    "en vente" if produit.en_vente else "hors vente",
                ),
            )

    def _vendeur_selectionne(self):
        """Retourne l'objet Vendeur actuellement sélectionné dans le menu déroulant.

        Returns:
            Vendeur | None: Le vendeur sélectionné, ou None si aucun n'est sélectionné
        """
        vendeur_str = self.vendeur_var.get()
        if not vendeur_str:
            return None
        id_vendeur = vendeur_str.split("(")[-1].strip(")")
        for v in self.marche.vendeurs:
            if v.id_vendeur == id_vendeur:
                return v
        return None

    def _code_produit_selectionne(self):
        """Retourne le code unique du produit sélectionné dans le menu déroulant.

        Returns:
            str | None: Le code unique, ou None si aucun produit n'est sélectionné
        """
        produit_str = self.produit_var.get()
        if not produit_str:
            return None
        return produit_str.split("(")[-1].strip(")")

    def enregistrer_vente(self):
        """Enregistre la vente d'une unité du produit sélectionné."""
        vendeur = self._vendeur_selectionne()
        code = self._code_produit_selectionne()

        if not vendeur or not code:
            messagebox.showwarning(
                "Avertissement",
                "Veuillez sélectionner un vendeur et un produit.",
                parent=self,
            )
            return

        if vendeur.enregistrer_vente(code):
            messagebox.showinfo(
                "Succès",
                f"Vente enregistrée pour le produit {code}.",
                parent=self,
            )
            self.actualiser_inventaire_vendeur()
            self.actualiser_liste_vendeurs()
            self.actualiser_liste_produits()
        else:
            messagebox.showerror(
                "Erreur",
                "La vente a échoué. Le produit est peut-être hors vente ou épuisé.",
                parent=self,
            )

    def mettre_en_vente(self):
        """Met en vente le produit sélectionné."""
        vendeur = self._vendeur_selectionne()
        code = self._code_produit_selectionne()

        if not vendeur or not code:
            messagebox.showwarning(
                "Avertissement",
                "Veuillez sélectionner un vendeur et un produit.",
                parent=self,
            )
            return

        if vendeur.mettre_en_vente(code):
            messagebox.showinfo(
                "Succès",
                f"Le produit {code} est maintenant en vente.",
                parent=self,
            )
            self.actualiser_inventaire_vendeur()
            self.actualiser_liste_produits()
        else:
            messagebox.showerror(
                "Erreur",
                "Impossible de mettre ce produit en vente (déjà en vente ou stock nul).",
                parent=self,
            )

    def retirer_de_la_vente(self):
        """Retire de la vente le produit sélectionné."""
        vendeur = self._vendeur_selectionne()
        code = self._code_produit_selectionne()

        if not vendeur or not code:
            messagebox.showwarning(
                "Avertissement",
                "Veuillez sélectionner un vendeur et un produit.",
                parent=self,
            )
            return

        if vendeur.retirer_de_la_vente(code):
            messagebox.showinfo(
                "Succès",
                f"Le produit {code} a été retiré de la vente.",
                parent=self,
            )
            self.actualiser_inventaire_vendeur()
            self.actualiser_liste_produits()
        else:
            messagebox.showerror(
                "Erreur",
                "Impossible de retirer ce produit (déjà hors vente).",
                parent=self,
            )

    # -------------------------------------------------------------------------
    # Onglet Statistiques
    # -------------------------------------------------------------------------

    def configurer_onglet_statistiques(self):
        """Configure l'onglet des statistiques du marché."""
        frame_meilleur = ttk.LabelFrame(
            self.onglet_statistiques, text="Meilleur vendeur de la session"
        )
        frame_meilleur.pack(fill="x", padx=10, pady=10)

        self.label_meilleur_vendeur = ttk.Label(
            frame_meilleur, text="---", font=("Arial", 11, "bold")
        )
        self.label_meilleur_vendeur.pack(padx=10, pady=8)

        frame_tableau = ttk.LabelFrame(
            self.onglet_statistiques, text="Tableau de bord des vendeurs"
        )
        frame_tableau.pack(fill="both", expand=True, padx=10, pady=10)

        colonnes = ("vendeur", "nb_en_vente", "nb_total", "ca")
        self.arbre_stats = ttk.Treeview(frame_tableau, columns=colonnes, show="headings")

        self.arbre_stats.heading("vendeur", text="Vendeur")
        self.arbre_stats.heading("nb_en_vente", text="Produits en vente")
        self.arbre_stats.heading("nb_total", text="Produits (total inventaire)")
        self.arbre_stats.heading("ca", text="Chiffre d'affaires ($)")

        self.arbre_stats.column("vendeur", width=200)
        self.arbre_stats.column("nb_en_vente", width=150)
        self.arbre_stats.column("nb_total", width=200)
        self.arbre_stats.column("ca", width=180)

        scrollbar = ttk.Scrollbar(
            frame_tableau, orient="vertical", command=self.arbre_stats.yview
        )
        self.arbre_stats.configure(yscrollcommand=scrollbar.set)

        self.arbre_stats.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def actualiser_statistiques(self):
        """Met à jour l'onglet Statistiques.

        Affiche pour chaque vendeur son nombre de produits en vente, le total de
        son inventaire et son chiffre d'affaires. Met également à jour l'étiquette
        indiquant le meilleur vendeur.

        Returns:
            None
        """
        for item in self.arbre_stats.get_children():
            self.arbre_stats.delete(item)

        for vendeur in self.marche.vendeurs:
            self.arbre_stats.insert(
                "",
                "end",
                values=(
                    f"{vendeur.prenom} {vendeur.nom}",
                    len(vendeur.produits_en_vente()),
                    len(vendeur.inventaire),
                    f"{vendeur.chiffre_affaires:.2f}",
                ),
            )

        meilleur = self.marche.meilleur_vendeur()
        if meilleur and meilleur.chiffre_affaires > 0:
            self.label_meilleur_vendeur.config(
                text=f"{meilleur.prenom} {meilleur.nom} --- CA : {meilleur.chiffre_affaires:.2f}$"
            )
        else:
            self.label_meilleur_vendeur.config(
                text="Aucune vente enregistrée pour le moment."
            )
