
# Importation du module date pour obtenir la date du jour
from datetime import date

# Importation du module csv pour manipuler les fichiers CSV
import csv


# Définition de la classe Transaction
class Transaction:
    """Représente une opération Mobile Money."""

    # Constructeur permettant d'initialiser une transaction
    def __init__(self, client, type_op, montant):
        self.client = client
        self.type_op = type_op
        self.montant = montant

        # Enregistrement automatique de la date de la transaction
        self.jour = date.today().isoformat()

    # Méthode permettant de calculer la commission d'une transaction
    def commission(self):
        """Calcule la commission selon le type d'opération."""

        # Application d'un taux de 0,5 % pour les dépôts et 1 % pour les retraits
        taux = 0.005 if self.type_op == "depot" else 0.01

        return self.montant * taux

    # Méthode spéciale permettant de définir l'affichage d'une transaction
    def __str__(self):
        """Retourne une représentation textuelle de la transaction."""

        return f"{self.jour} | {self.type_op:<8} | {self.client} | {self.montant} GNF"

    # Méthode de classe permettant de reconstruire les transactions depuis un fichier CSV
    @classmethod
    def depuis_csv(cls, chemin):
        """Lit un fichier CSV et reconstruit la liste des transactions."""

        # Création d'une liste vide pour stocker les transactions
        transactions = []

        # Ouverture du fichier CSV en mode lecture
        with open(chemin, "r", encoding="utf-8") as f:

            # Lecture du fichier CSV sous forme de dictionnaires
            lecteur = csv.DictReader(f)

            # Parcours de chaque ligne du fichier
            for ligne in lecteur:

                # Création d'un objet Transaction à partir des données du CSV
                t = cls(
                    ligne["client"],
                    ligne["type_op"],
                    int(ligne["montant"])
                )

                # Récupération de la date enregistrée dans le fichier
                t.jour = ligne["jour"]

                # Ajout de la transaction dans la liste
                transactions.append(t)

        # Retour de la liste des transactions reconstruites
        return transactions


# Définition d'une classe pour les transactions internationales
# Elle hérite de la classe Transaction
class TransactionInternationale(Transaction):

    # Constructeur de la classe TransactionInternationale
    def __init__(self, client, type_op, montant, pays):
        """Initialise une transaction internationale."""

        # Appel du constructeur de la classe parente
        super().__init__(client, type_op, montant)

        # Enregistrement du pays de destination
        self.pays = pays

    # Redéfinition de la méthode commission pour les opérations internationales
    def commission(self):
        """Calcule une commission fixe de 2 %."""

        return self.montant * 0.02

    # Redéfinition de la méthode d'affichage
    def __str__(self):
        """Retourne les informations de la transaction internationale."""

        return f"{super().__str__()} | Pays : {self.pays}"


# Création d'une liste contenant les transactions de la journée
journee = [
    Transaction("Fanta Camara", "depot", 300000),
    Transaction("Mamadou Bah", "retrait", 150000),
    Transaction("Aissatou Diallo", "depot", 800000),

    # Création d'une transaction internationale vers le Sénégal
    TransactionInternationale("Ibrahima Diallo", "depot", 1000000, "Sénégal")
]


# Affichage de toutes les transactions réalisées dans la journée
print("=== TRANSACTIONS DU JOUR ===")

for t in journee:
    print(t)


# Calcul de la somme totale des commissions
gain = sum(t.commission() for t in journee)

# Affichage du montant total des commissions
print(f"\nCommissions du jour : {gain:.0f} GNF")


# Écriture des transactions dans un fichier CSV
with open("transactions.csv", "w", encoding="utf-8", newline="") as f:

    # Création de l'objet permettant d'écrire dans le fichier CSV
    w = csv.writer(f)

    # Écriture de la première ligne contenant les noms des colonnes
    w.writerow(["jour", "client", "type_op", "montant", "pays"])

    # Parcours de toutes les transactions pour les enregistrer
    for t in journee:

        # Récupération du pays s'il existe, sinon une chaîne vide
        pays = getattr(t, "pays", "")

        # Écriture des informations de chaque transaction dans le CSV
        w.writerow([t.jour, t.client, t.type_op, t.montant, pays])


# Reconstruction des transactions enregistrées dans le fichier CSV
transactions_relues = Transaction.depuis_csv("transactions.csv")


# Affichage des transactions relues depuis le fichier CSV
print("\n=== TRANSACTIONS RELUES ===")

for t in transactions_relues:
    print(t)


# Calcul du montant total des dépôts enregistrés
total_depots = sum(
    t.montant for t in transactions_relues
    if t.type_op == "depot"
)

# Affichage du montant total des dépôts
print(f"\nTotal des dépôts : {total_depots} GNF")


# Confirmation de la création du fichier CSV
print("\nFichier transactions.csv créé avec succès !")
