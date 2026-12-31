
# Définition du taux de change du dollar américain en franc guinéen
taux_usd = 8650.0

# Affichage du titre du programme
print("Convertisseur de devise GNF->USD | USD->GNF")

# Boucle permettant d'effectuer plusieurs conversions
while True:

    # Demande du sens de conversion à l'utilisateur
    sens = input("1. GNF vers USD | 2. USD vers GNF : ")

    # Vérification si l'utilisateur souhaite quitter le programme
    if sens == 'q':
        print("Au revoir !")
        break

    # Vérification de la validité du choix effectué
    if sens != '1' and sens != '2':
        print("Choix invalide ! Recommencer.")
        continue

    # Demande du montant à convertir
    montant = float(input("Entrez le montant à convertir : "))

    # Vérification pour empêcher les montants négatifs
    if montant < 0:
        print("Le montant doit être positif.")
        continue

    # Conversion du franc guinéen vers le dollar américain
    if sens == '1':
        print(f"{montant:.0f} GNF = {montant / taux_usd:.2f} USD")

    # Conversion du dollar américain vers le franc guinéen
    else:
        print(f"{montant:.2f} USD = {montant * taux_usd:.0f} GNF")
