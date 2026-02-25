def systeme_vote():
    ids_votants = set()
    votes = {"A": 0, "B": 0}

    while True:
        id_input = input("Entrez votre ID (ou 'fin' pour arrêter) : ").strip()

        if id_input.lower() == "fin":
            break

        try:
            id_electeur = int(id_input)
        except ValueError:
            print("ID invalide !\n")
            continue

        if id_electeur in ids_votants:
            print("Refusé (déjà voté)\n")
            continue

        vote = input("Entrez le candidat (A ou B) : ").strip().upper()

        if vote not in votes:
            print("Candidat invalide !\n")
            continue

        ids_votants.add(id_electeur)
        votes[vote] += 1

        print("Accepté\n")

    gagnant = max(votes, key=votes.get)
    print(f"\n{gagnant} gagne avec {votes[gagnant]} voix")


systeme_vote()