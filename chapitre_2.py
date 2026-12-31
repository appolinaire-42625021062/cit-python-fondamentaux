
# Initialisation du stock avec les quantités disponibles de chaque produit
stock = {
    "riz": 40,
    "huile": 12,
    "sucre": 55,
    "farine": 8
}


# Fonction permettant d'ajouter une quantité à un produit du stock
def ajouter(stock, produit, quantite):
    """Ajoute une quantité au stock d'un produit."""
    
    # Mise à jour du stock : si le produit n'existe pas, sa quantité initiale est 0
    stock[produit] = stock.get(produit, 0) + quantite

    # Affichage de la nouvelle quantité disponible
    print(f"+{quantite} {produit} -- Nouveau stock: {stock[produit]}")


# Fonction permettant de vendre une quantité d'un produit
def vendre(stock, produit, quantite):
    """Effectue une vente si le produit et la quantité sont disponibles."""

    # Vérification de l'existence du produit dans le stock
    if produit not in stock:
        print(f"Erreur ! {produit} inconnu.")
        return False

    # Vérification de la disponibilité de la quantité demandée
    if stock[produit] < quantite:
        print(f"Erreur ! Stock insuffisant. {stock[produit]} restants")
        return False

    # Déduction de la quantité vendue du stock
    stock[produit] -= quantite

    return True


# Fonction permettant d'afficher un rapport détaillé du stock
def rapport(stock, seuil=10):
    """Affiche les quantités disponibles et les alertes de réapprovisionnement."""

    # Parcours des produits dans l'ordre alphabétique
    for produit, qte in sorted(stock.items()):

        # Vérification du seuil minimum de stock
        alerte = "A réapprovisionner" if qte < seuil else ""

        # Affichage du produit, de sa quantité et de son éventuelle alerte
        print(f"{produit:<10} : {qte} {alerte}")


# Fonction permettant de calculer la valeur totale du stock
def valeur_stock(stock, prix):
    """Calcule la valeur financière totale des produits en stock."""

    # Multiplication des quantités par les prix unitaires
    # La méthode get() retourne 0 si aucun prix n'est défini pour un produit
    return sum(
        qte * prix.get(produit, 0)
        for produit, qte in stock.items()
    )


# Définition des prix unitaires de chaque produit en GNF
prix = {
    "riz": 380000,
    "huile": 45000,
    "sucre": 12000,
    "farine": 30000,
    "tomate": 8000
}


# Affichage de la valeur financière initiale du stock
print(f"Valeur du stock : {valeur_stock(stock, prix)}")

# Appel de la fonction pour calculer la valeur du stock
valeur_stock(stock, prix)

# Affichage du stock initial
print(stock)


# Ajout de 30 unités de tomates au stock
ajouter(stock, "tomate", 30)

# Affichage du stock après l'ajout
print(stock)


# Vente de 35 unités de riz
vendre(stock, "riz", 35)

# Affichage du stock après la vente
print(stock)


# Génération du rapport final du stock avec les alertes
rapport(stock)
