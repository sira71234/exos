age = int(input("Entrez votre âge:    "))
statut = input("Etes-vous membre: oui: O non: N:   ")
O = True
N = False

if age < 18:
    print("Accès Refusée")

elif 18 <= age < 21 and statut == "N":
    print("Accès autorisé, bracelet ROUGE")

elif age >= 21 or statut == "O":
    print("Accès total, bracelet VERT")
