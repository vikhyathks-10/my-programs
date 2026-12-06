
from typing import List


# ---------------------------------------------------------
# PROGRAM 26: UNBOUNDED KNAPSACK
# ---------------------------------------------------------

def unbounded_knapsack(
    weights: List[int],
    values: List[int],
    capacity: int
) -> int:
    """
    Finds maximum value when each item can be selected
    unlimited times.

    Assumptions:
    - Weights are positive integers.
    - Values are non-negative integers.
    - Capacity is non-negative.
    """
    if len(weights) != len(values):
        raise ValueError("Weights and values must have equal length.")

    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")

    if any(weight <= 0 for weight in weights):
        raise ValueError("All weights must be positive.")

    if any(value < 0 for value in values):
        raise ValueError("Values cannot be negative.")

    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        weight = weights[i]
        value = values[i]

        # Forward iteration allows the same item to be reused.
        for current_capacity in range(weight, capacity + 1):
            dp[current_capacity] = max(
                dp[current_capacity],
                value + dp[current_capacity - weight]
            )

    return dp[capacity]


# ---------------------------------------------------------
# PROGRAM 27: ROD CUTTING
# ---------------------------------------------------------

def rod_cutting(prices: List[int]) -> int:
    """
    Finds maximum revenue by cutting a rod into pieces.

    prices[i] represents the price of a rod piece
    of length i + 1.

    Each piece length can be used unlimited times.
    """
    n = len(prices)

    if n == 0:
        return 0

    if any(price < 0 for price in prices):
        raise ValueError("Prices cannot be negative.")

    dp = [0] * (n + 1)

    for length in range(1, n + 1):
        for cut_length in range(1, length + 1):
            price = prices[cut_length - 1]

            dp[length] = max(
                dp[length],
                price + dp[length - cut_length]
            )

    return dp[n]


# ---------------------------------------------------------
# PROGRAM 28: COIN CHANGE - MINIMUM COINS
# ---------------------------------------------------------

def coin_change_minimum(coins: List[int], amount: int) -> int:
    """
    Returns the minimum number of coins required
    to make the given amount.

    Returns -1 if the amount cannot be formed.
    Each coin denomination can be used unlimited times.
    """
    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive.")

    # A value greater than the maximum possible coin count.
    infinity = amount + 1

    dp = [infinity] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for current_amount in range(coin, amount + 1):
            dp[current_amount] = min(
                dp[current_amount],
                1 + dp[current_amount - coin]
            )

    if dp[amount] == infinity:
        return -1

    return dp[amount]


# ---------------------------------------------------------
# PROGRAM 29: COIN CHANGE II - NUMBER OF COMBINATIONS
# ---------------------------------------------------------

def coin_change_combinations(coins: List[int], amount: int) -> int:
    """
    Counts the number of combinations to form the amount.

    Different orders of the same coins are considered
    the same combination.

    Each coin denomination can be used unlimited times.
    """
    if amount < 0:
        return 0

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive.")

    dp = [0] * (amount + 1)
    dp[0] = 1

    for coin in coins:
        for current_amount in range(coin, amount + 1):
            dp[current_amount] += dp[current_amount - coin]

    return dp[amount]


# ---------------------------------------------------------
# PROGRAM 30: COMBINATION SUM IV
# ---------------------------------------------------------

def combination_sum_iv(numbers: List[int], target: int) -> int:
    """
    Counts ordered combinations that add up to target.

    Different orders are considered different combinations.

    Assumes all numbers are positive integers.
    """
    if target < 0:
        return 0

    if any(number <= 0 for number in numbers):
        raise ValueError("All numbers must be positive.")

    dp = [0] * (target + 1)
    dp[0] = 1

    # Target sum is the outer loop.
    # This counts different orders separately.
    for current_sum in range(1, target + 1):
        for number in numbers:
            if current_sum >= number:
                dp[current_sum] += dp[current_sum - number]

    return dp[target]


# ---------------------------------------------------------
# RUN ALL FIVE PROGRAMS
# ---------------------------------------------------------

def run_all() -> None:
    print("\n========== PROGRAM 26 ==========")
    weights = [2, 3, 4]
    values = [4, 5, 7]
    capacity = 8

    print("Weights:", weights)
    print("Values:", values)
    print("Capacity:", capacity)
    print("Maximum value:", unbounded_knapsack(weights, values, capacity))

    print("\n========== PROGRAM 27 ==========")
    prices = [2, 5, 7, 8, 10]

    print("Prices:", prices)
    print("Rod length:", len(prices))
    print("Maximum revenue:", rod_cutting(prices))

    print("\n========== PROGRAM 28 ==========")
    coins = [1, 2, 5]
    amount = 11

    print("Coins:", coins)
    print("Amount:", amount)
    print("Minimum coins:", coin_change_minimum(coins, amount))

    print("\n========== PROGRAM 29 ==========")
    coins = [1, 2, 5]
    amount = 5

    print("Coins:", coins)
    print("Amount:", amount)
    print("Number of combinations:", coin_change_combinations(coins, amount))

    print("\n========== PROGRAM 30 ==========")
    numbers = [1, 2, 3]
    target = 4

    print("Numbers:", numbers)
    print("Target:", target)
    print("Ordered combinations:", combination_sum_iv(numbers, target))


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def main() -> None:
    while True:
        print("\n======================================")
        print(" MONTH 12 - DAY 6: UNBOUNDED KNAPSACK")
        print("======================================")
        print("26. Unbounded Knapsack")
        print("27. Rod Cutting")
        print("28. Coin Change - Minimum Coins")
        print("29. Coin Change II")
        print("30. Combination Sum IV")
        print("31. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "26":
            weights = [2, 3, 4]
            values = [4, 5, 7]
            capacity = 8
            print("Weights:", weights)
            print("Values:", values)
            print("Capacity:", capacity)
            print("Maximum value:", unbounded_knapsack(weights, values, capacity))

        elif choice == "27":
            prices = [2, 5, 7, 8, 10]
            print("Prices:", prices)
            print("Maximum revenue:", rod_cutting(prices))

        elif choice == "28":
            coins = [1, 2, 5]
            amount = 11
            print("Coins:", coins)
            print("Amount:", amount)
            print("Minimum coins:", coin_change_minimum(coins, amount))

        elif choice == "29":
            coins = [1, 2, 5]
            amount = 5
            print("Coins:", coins)
            print("Amount:", amount)
            print("Number of combinations:", coin_change_combinations(coins, amount))

        elif choice == "30":
            numbers = [1, 2, 3]
            target = 4
            print("Numbers:", numbers)
            print("Target:", target)
            print("Ordered combinations:", combination_sum_iv(numbers, target))

        elif choice == "31":
            run_all()

        elif choice == "0":
            print("Exiting Day 6. Keep practising!")
            break

        else:
            print("Invalid choice. Please enter 26–31 or 0.")


if __name__ == "__main__":
    main()
