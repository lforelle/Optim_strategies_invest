import csv
import time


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
    actions = []

    # Creation of list of shares tuples
    for share in shares_list:
        share_name = share[0]
        share_cost = int(share[1])
        share_gain = int(share[2].rstrip("%"))

        total_gain = share_cost * share_gain / 100

        share_tuple = (
            share_name,
            share_cost,
            share_gain,
            total_gain
        )
        actions.append(share_tuple)

    combinations = [[]]

    # List all possible tuple combinations
    for action in actions:
        new_combinations = []
        for combination in combinations:
            new_combination = combination + [action]
            new_combinations.append(new_combination)
        combinations.extend(new_combinations)

    best_gain = 0
    best_cost = 0
    best_combination = []

    # Processus execution time measurement
    debut = time.perf_counter()

    # Sum of costs and benefits per combination
    for combination in combinations:
        cout_total = sum(action[1] for action in combination)
        benefice_total = sum(action[3] for action in combination)

        if cout_total <= INVEST and benefice_total > best_gain:
            best_gain = benefice_total
            best_cost = cout_total
            best_combination = combination

    fin = time.perf_counter()

    print(f"Meilleur benefice: {best_gain}€")
    print(f"Meilleur cout: {best_cost}€")
    print("Meilleure combinaison:")
    for action in best_combination:
        print(f"{action[0]:<10} | {action[1]:>4}€ | "
              f"{action[2]:>3}% | {action[3]}€")

    print(f"\nTemps d'exécution : {fin - debut:.2f} secondes\n")


if __name__ == "__main__":
    main()
