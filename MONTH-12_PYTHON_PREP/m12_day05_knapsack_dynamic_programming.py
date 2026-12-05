
from typing import List


# ---------------------------------------------------------
# PROGRAM 21: 0/1 KNAPSACK
# ---------------------------------------------------------

def knapsack_01(
    weights: List[int],
    values: List[int],
    capacity: int
) -> int:
    """
    Finds the maximum value without exceeding capacity.
    Each item can be selected at most once.

    Assumptions:
    - Weights are non-negative integers.
    - Values are non-negative integers.
    - Capacity is non-negative.
    """
    if len(weights) != len(values):
        raise ValueError("Weights and values must have equal length.")

    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")

    if any(weight < 0 for weight in weights):
        raise ValueError("Weights cannot be negative.")

    if any(value < 0 for value in values):
        raise ValueError("Values cannot be negative.")

    # dp[c] = maximum value achievable with capacity c.
    dp = [0] * (capacity + 1)

    for weight, value in zip(weights, values):
        # Traverse backwards so each item is used only once.
        for current_capacity in range(capacity, weight - 1, -1):
            dp[current_capacity] = max(
                dp[current_capacity],
                value + dp[current_capacity - weight]
            )

    return dp[capacity]


# ---------------------------------------------------------
# PROGRAM 22: SUBSET SUM
# ---------------------------------------------------------

def subset_sum(numbers: List[int], target: int) -> bool:
    """
    Determines whether a subset has the required sum.

    Each element can be used at most once.
    Assumes non-negative integers.
    """
    if target < 0:
        return False

    if any(number < 0 for number in numbers):
        raise ValueError("All numbers must be non-negative.")

    # dp[s] indicates whether sum s is achievable.
    dp = [False] * (target + 1)
    dp[0] = True

    for number in numbers:
        # Backward traversal prevents reusing an element.
        for current_sum in range(target, number - 1, -1):
            if dp[current_sum - number]:
                dp[current_sum] = True

    return dp[target]


# ---------------------------------------------------------
# PROGRAM 23: PARTITION EQUAL SUBSET SUM
# ---------------------------------------------------------

def can_partition_equal_subset(numbers: List[int]) -> bool:
    """
    Determines whether the array can be divided into
    two subsets having equal sums.

    Assumes non-negative integers.
    """
    if any(number < 0 for number in numbers):
        raise ValueError("All numbers must be non-negative.")

    total = sum(numbers)

    # Odd total cannot be divided into two equal integers.
    if total % 2 != 0:
        return False

    target = total // 2

    return subset_sum(numbers, target)


# ---------------------------------------------------------
# PROGRAM 24: COUNT SUBSETS WITH SUM K
# ---------------------------------------------------------

def count_subsets_with_sum(numbers: List[int], target: int) -> int:
    """
    Counts the number of subsets whose sum equals target.

    Each element is considered separately, even if
    duplicate values are present.

    Assumes non-negative integers.
    """
    if target < 0:
        return 0

    if any(number < 0 for number in numbers):
        raise ValueError("All numbers must be non-negative.")

    # dp[s] = number of subsets that produce sum s.
    dp = [0] * (target + 1)
    dp[0] = 1

    for number in numbers:
        # Backward traversal ensures each item is used once.
        for current_sum in range(target, number - 1, -1):
            dp[current_sum] += dp[current_sum - number]

    return dp[target]


# ---------------------------------------------------------
# PROGRAM 25: MINIMUM SUBSET SUM DIFFERENCE
# ---------------------------------------------------------

def minimum_subset_sum_difference(numbers: List[int]) -> int:
    """
    Divides the array into two subsets such that the
    absolute difference between their sums is minimum.

    Assumes non-negative integers.
    """
    if any(number < 0 for number in numbers):
        raise ValueError("All numbers must be non-negative.")

    total = sum(numbers)

    # Only sums up to total // 2 are required.
    target = total // 2

    dp = [False] * (target + 1)
    dp[0] = True

    for number in numbers:
        for current_sum in range(target, number - 1, -1):
            if dp[current_sum - number]:
                dp[current_sum] = True

    # Find the largest achievable sum not exceeding half.
    for subset_sum_value in range(target, -1, -1):
        if dp[subset_sum_value]:
            other_sum = total - subset_sum_value
            return abs(other_sum - subset_sum_value)

    return total


# ---------------------------------------------------------
# RUN ALL FIVE PROGRAMS
# ---------------------------------------------------------

def run_all() -> None:
    print("\n========== PROGRAM 21 ==========")
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    capacity = 7

    print("Weights:", weights)
    print("Values:", values)
    print("Capacity:", capacity)
    print("Maximum value:", knapsack_01(weights, values, capacity))

    print("\n========== PROGRAM 22 ==========")
    numbers = [3, 34, 4, 12, 5, 2]
    target = 9

    print("Array:", numbers)
    print("Target:", target)
    print("Subset exists:", subset_sum(numbers, target))

    print("\n========== PROGRAM 23 ==========")
    numbers = [1, 5, 11, 5]

    print("Array:", numbers)
    print("Can partition equally:", can_partition_equal_subset(numbers))

    print("\n========== PROGRAM 24 ==========")
    numbers = [1, 2, 3, 3]
    target = 6

    print("Array:", numbers)
    print("Target:", target)
    print("Number of subsets:", count_subsets_with_sum(numbers, target))

    print("\n========== PROGRAM 25 ==========")
    numbers = [1, 6, 11, 5]

    print("Array:", numbers)
    print(
        "Minimum subset sum difference:",
        minimum_subset_sum_difference(numbers)
    )


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def main() -> None:
    while True:
        print("\n======================================")
        print(" MONTH 12 - DAY 5: KNAPSACK DP")
        print("======================================")
        print("21. 0/1 Knapsack")
        print("22. Subset Sum")
        print("23. Partition Equal Subset Sum")
        print("24. Count Subsets with Sum K")
        print("25. Minimum Subset Sum Difference")
        print("26. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "21":
            weights = [1, 3, 4, 5]
            values = [1, 4, 5, 7]
            capacity = 7
            print("Weights:", weights)
            print("Values:", values)
            print("Capacity:", capacity)
            print("Maximum value:", knapsack_01(weights, values, capacity))

        elif choice == "22":
            numbers = [3, 34, 4, 12, 5, 2]
            target = 9
            print("Array:", numbers)
            print("Target:", target)
            print("Subset exists:", subset_sum(numbers, target))

        elif choice == "23":
            numbers = [1, 5, 11, 5]
            print("Array:", numbers)
            print("Can partition equally:", can_partition_equal_subset(numbers))

        elif choice == "24":
            numbers = [1, 2, 3, 3]
            target = 6
            print("Array:", numbers)
            print("Target:", target)
            print("Number of subsets:", count_subsets_with_sum(numbers, target))

        elif choice == "25":
            numbers = [1, 6, 11, 5]
            print("Array:", numbers)
            print(
                "Minimum subset sum difference:",
                minimum_subset_sum_difference(numbers)
            )

        elif choice == "26":
            run_all()

        elif choice == "0":
            print("Exiting Day 5. Keep practising!")
            break

        else:
            print("Invalid choice. Please enter 21–26 or 0.")


if __name__ == "__main__":
    main()
