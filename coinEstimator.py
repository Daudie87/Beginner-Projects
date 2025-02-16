# Coin weight in grams
pennyWeight = 2.5
nickelWeight = 5.0
dimeWeight = 2.268
quarterWeight = 5.670

# Amount of coins that fit in each type of wrapper
pennyWrapper = 50
nickelWrapper = 40
dimeWrapper = 50
quarterWrapper = 40

# Monetary value of each coin
pennyValue = 0.01
nickelValue = 0.05
dimeValue = 0.10
quarterValue = 0.25

def calculate_coins_and_wrappers(weight, coin_weight, wrapper_capacity):
    """
    Calculate the number of coins and wrappers needed based on the total weight.
    """
    if weight <= 0 or coin_weight <= 0 or wrapper_capacity <= 0:
        return 0, 0
    num_coins = int(weight / coin_weight)
    num_wrappers = num_coins // wrapper_capacity
    if num_coins % wrapper_capacity != 0:
        num_wrappers += 1
    return num_coins, num_wrappers

def calculate_total_value(num_pennies, num_nickels, num_dimes, num_quarters):
    """
    Calculate the total monetary value of all coins.
    """
    total_value = (
        (num_pennies * pennyValue) +
        (num_nickels * nickelValue) +
        (num_dimes * dimeValue) +
        (num_quarters * quarterValue)
    )
    return round(total_value, 2)

def main():
    print("Welcome to the Coin Estimator!")
    print("Please enter the weight of your coins in grams:")

    try:
        pennies_weight = float(input("Pennies: "))
        nickels_weight = float(input("Nickels: "))
        dimes_weight = float(input("Dimes: "))
        quarters_weight = float(input("Quarters: "))

        num_pennies, penny_wrappers = calculate_coins_and_wrappers(pennies_weight, pennyWeight, pennyWrapper)
        num_nickels, nickel_wrappers = calculate_coins_and_wrappers(nickels_weight, nickelWeight, nickelWrapper)
        num_dimes, dime_wrappers = calculate_coins_and_wrappers(dimes_weight, dimeWeight, dimeWrapper)
        num_quarters, quarter_wrappers = calculate_coins_and_wrappers(quarters_weight, quarterWeight, quarterWrapper)


        total_value = calculate_total_value(num_pennies, num_nickels, num_dimes, num_quarters)

        # Display results
        print("\n--- Results ---")
        print(f"Pennies: {num_pennies} coins, {penny_wrappers} wrappers")
        print(f"Nickels: {num_nickels} coins, {nickel_wrappers} wrappers")
        print(f"Dimes: {num_dimes} coins, {dime_wrappers} wrappers")
        print(f"Quarters: {num_quarters} coins, {quarter_wrappers} wrappers")
        print(f"\nTotal Monetary Value: ${total_value}")

    except ValueError:
        print("Invalid input. Please enter a valid number for the weight.")

if __name__ == "__main__":
    main()
