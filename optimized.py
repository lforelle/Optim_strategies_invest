import csv
import time


# Client max investment (€)
INVEST = 500


def read_values_from_csv():
    """Loading the CSV file."""
    shares_list = []
    with open("Liste_d_actions.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            shares_list.append((row["Actions #"],
                                row["Coût par action (en euros)"],
                                row["Bénéfice (après 2 ans)"]))
    return shares_list


def main():
    """Main program"""
    shares_list = read_values_from_csv()
    shares = []

    # Create a list of shares tuples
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
        shares.append(share_tuple)

    # Start the process execution for time measurement
    start = time.perf_counter()

    # Best possible benefice for each budget
    dp = [0] * (INVEST + 1)

    # Memorize the decisions taken
    choice = [[False] * (INVEST + 1) for _ in range(len(shares))]

    for i, share in enumerate(shares):
        cost = int(share[1])
        benefice = share[3]

        for budget in range(INVEST, cost - 1, -1):
            new_benefice = dp[budget - cost] + benefice

            if new_benefice > dp[budget]:
                dp[budget] = new_benefice
                choice[i][budget] = True

    # Rebuild combination
    budget = INVEST
    combination = []

    for index in range(len(shares) - 1, -1, -1):
        if choice[index][budget]:
            combination.append(shares[index])
            budget -= int(shares[index][1])

    # Results
    total_cost = sum(int(item[1]) for item in combination)
    total_benefice = sum(float(item[3]) for item in combination)

    end = time.perf_counter()

    print(f"Meilleur bénéfice: {total_benefice}")
    print(f"Meilleur cout: {total_cost}€")
    print("Meilleure combinaison:")
    tab_title = "Action     | Cout  |  +X% | Bénéfice"
    print("-" * len(tab_title))
    print(tab_title) 
    print("-" * len(tab_title))
    
    for share in combination:
        print(f"{share[0]:<10} | {share[1]:>4}€ | "
              f"{share[2]:>3}% | {share[3]:>6}€")
    print("-" * len(tab_title))

    print(f"\nTemps d'exécution : {end - start:.6f} secondes\n")


if __name__ == "__main__":
    main()
