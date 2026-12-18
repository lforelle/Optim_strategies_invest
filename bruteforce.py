import csv
import time
from decimal import Decimal


# Client max investment (€)
INVEST = 500


def read_values_from_csv():
    """Loading the CSV file."""
    shares_list = []
    with open("Liste_d_actions.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)  # utilise la 1re ligne comme en-têtes
        for row in reader:
            shares_list.append((row["Actions #"],
                                row["Coût par action (en euros)"],
                                row["Bénéfice (après 2 ans)"]))
    return shares_list


def main():
    """Main program"""
    shares_list = read_values_from_csv()
    shares = []

    # Creation of list of shares tuples
    for share in shares_list:
        share_name = share[0]
        share_cost = Decimal(share[1])
        share_gain = Decimal(share[2].rstrip("%"))

        total_gain = share_cost * share_gain / 100

        share_tuple = (
            share_name,
            share_cost,
            share_gain,
            total_gain
        )
        shares.append(share_tuple)

    # Processus execution time measurement
    debut = time.perf_counter()

    # List all possible tuple combinations
    combinations = [[]]

    for share in shares:
        new_combinations = []
        for combination in combinations:
            new_combination = combination + [share]
            new_combinations.append(new_combination)
        combinations.extend(new_combinations)

    best_gain = 0
    best_cost = 0
    best_combination = []

    # Sum of costs and benefits per combination
    for combination in combinations:
        cout_total = sum(share[1] for share in combination)
        benefice_total = sum(share[3] for share in combination)

        if cout_total <= INVEST and benefice_total > best_gain:
            best_gain = benefice_total
            best_cost = cout_total
            best_combination = combination

    fin = time.perf_counter()

    print(f"Meilleur benefice: {best_gain:.2f}€")
    print(f"Meilleur cout: {best_cost}€")
    print("Meilleure combinaison:")
    tab_title = "Action     |   Cout  |  +X%   | Bénéfice"
    print("-" * len(tab_title))
    print(tab_title)
    print("-" * len(tab_title))

    for share in best_combination:
        print(f"{share[0]:<10} | {share[1]:>6}€ | "
              f"{share[2]:>5}% | {share[3]:>6.2f}€")
    print("-" * len(tab_title))

    print(f"\nTemps d'exécution : {fin - debut:.6f} secondes\n")


if __name__ == "__main__":
    main()
