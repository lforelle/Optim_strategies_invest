# charger le csv
import csv
import time


# Investissement client max (€)
INVEST = 500


def read_values_from_csv():
    shares_list = []
    with open("Liste_d_actions.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)  # utilise la 1re ligne comme en-têtes
        for row in reader:
            shares_list.append((row["Actions #"],
                                row["Coût par action (en euros)"],
                                row["Bénéfice (après 2 ans)"]))
    return shares_list


def main():
    # On recupere les données du CSV dans une liste
    shares_list = read_values_from_csv()
    actions = []

    # Calcul du benefice par action
    for share in shares_list:
        share_name = share[0]
        share_cost = int(share[1])
        share_gain = int(share[2].rstrip("%"))

        # Mesurer le nombre d'actions achetables
        total_gain = share_cost * share_gain / 100

        share_tuple = (
            share_name,
            share_cost,
            share_gain,
            total_gain
        )
        actions.append(share_tuple)

    combinaisons = [[]]

    # Liste toutes les combinaisons possibles
    for action in actions:
        nouvelles_combinaisons = []
        for combinaison in combinaisons:
            nouvelle_combinaison = combinaison + [action]
            nouvelles_combinaisons.append(nouvelle_combinaison)
        combinaisons.extend(nouvelles_combinaisons)

    meilleur_benefice = 0
    meilleur_cout = 0
    meilleure_combinaison = []

    # Duree du processus
    debut = time.perf_counter()

    for combinaison in combinaisons:
        cout_total = sum(action[1] for action in combinaison)
        benefice_total = sum(action[3] for action in combinaison)

        if cout_total <= 500 and benefice_total > meilleur_benefice:
            meilleur_benefice = benefice_total
            meilleur_cout = cout_total
            meilleure_combinaison = combinaison

    print("meilleur_benefice:", meilleur_benefice)
    print("meilleur_cout:", meilleur_cout)
    print("meilleure_combinaison:", meilleure_combinaison)

    fin = time.perf_counter()
    print(f"Temps d'exécution : {fin - debut:.2f} secondes")


if __name__ == "__main__":
    main()
