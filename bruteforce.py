# charger le csv
import csv


# Investissement client max (€)
INVEST = 500


def read_values_from_csv():
    actions_list = []
    with open("Liste_d_actions.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)  # utilise la 1re ligne comme en-têtes
        for row in reader:
            actions_list.append((row["Actions #"],
                                 row["Coût par action (en euros)"],
                                 row["Bénéfice (après 2 ans)"]))
    return actions_list


def main():
    # On recupere les données du CSV dans une liste
    actions_list = read_values_from_csv()

    for action in actions_list:
        action_name = action[0]
        action_cost = int(action[1])
        action_gain = int(action[2].rstrip("%"))

        # Nb d'actions financables pour la somme INVEST investie
        number_of_shares_buyed = INVEST // action_cost

        print(f"{action_name:<10} => Cout unitaire: {action_cost:>3}€"
              f"    /   Var(2ans): {action_gain:>3}%", end="")

        # Mesurer le nombre d'actions achetables
        print(f"  / Nb actions pour {INVEST}€: {number_of_shares_buyed:<5}"
              f"  /  Gains à 2ans: "
              f"{(number_of_shares_buyed * action_cost)*action_gain/100:>6}€")

# Classer les valeurs dans un  tableau suivant l'ordre decroissant
# des gains à 2 ans


if __name__ == "__main__":
    main()
