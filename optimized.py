import time
import re


# CSV files to test
# CSV_FILE = "Liste_d_actions.csv"
# CSV_FILE = "dataset1_Python+P7.csv"
CSV_FILE = "dataset2_Python+P7.csv"

# Client max investment (€)
INVEST_EURO = 500
INVEST = int(INVEST_EURO * 100)


def read_values_from_csv():
    """Loading the CSV file."""
    shares_list = []
    with open(CSV_FILE, mode="r", encoding="utf-8") as f:
        for row in f:
            shares_list.append(row.strip().split(","))
    return shares_list


def main():
    """Main program"""
    shares_list = read_values_from_csv()
    shares = []

    # Create a list of shares tuples
    for share in shares_list:
        try:
            share_cost = float(re.sub(r'[^0-9.]+$', '', share[1]))
            if share_cost < 0:
                continue
            share_gain = float(re.sub(r'[^0-9.]+$', '', share[2]))
        except ValueError:
            continue
        share_name = share[0]
        share_cost = round(100 * share_cost)
        share_gain = share_gain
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
        cost = share[1]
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
    total_cost = (sum(int(item[1]) for item in combination)) / 100
    total_benefice = (sum(float(item[3]) for item in combination)) / 100

    end = time.perf_counter()

    print(f"Meilleur bénéfice: {total_benefice:.2f}€")
    print(f"Meilleur cout: {total_cost}€")
    print("Meilleure combinaison:")
    tab_title = "Action     |   Cout  |  +X%   | Bénéfice"
    print("-" * len(tab_title))
    print(tab_title)
    print("-" * len(tab_title))

    for share in combination:
        print(f"{share[0]:<10} | {share[1]/100:>6}€ | "
              f"{share[2]:>5}% | {share[3]/100:>6.2f}€")
    print("-" * len(tab_title))

    print(f"\nTemps d'exécution : {end - start:.6f} secondes\n")


if __name__ == "__main__":
    main()
