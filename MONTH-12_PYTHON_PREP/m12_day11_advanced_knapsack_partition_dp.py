
from typing import List


MOD = 10**9 + 7


# --------------------------------------------------
# 51. TARGET SUM
# --------------------------------------------------

def target_sum(numbers: List[int], target: int) -> int:

    if any(number < 0 for number in numbers):
        raise ValueError("Numbers must be non-negative.")

    total = sum(numbers)

    # The target must be achievable.
    if abs(target) > total:
        return 0

    # Convert Target Sum into Subset Sum.
    required_sum = total + target

    if required_sum % 2 != 0:
        return 0

    required_sum //= 2

    # dp[s] = number of subsets with sum s.
    dp = [0] * (required_sum + 1)
    dp[0] = 1

    for number in numbers:

        # Backward iteration ensures each element
        # is used at most once.
        for current_sum in range(required_sum, number - 1, -1):

            dp[current_sum] += dp[current_sum - number]

    return dp[required_sum]


# --------------------------------------------------
# 52. ONES AND ZEROES
# --------------------------------------------------

def find_max_form(
    strings: List[str],
    m: int,
    n: int
) -> int:

    if m < 0 or n < 0:
        raise ValueError("Zero and one limits must be non-negative.")

    # dp[zeroes][ones] = maximum number of strings.
    dp = [
        [0] * (n + 1)
        for _ in range(m + 1)
    ]

    for binary_string in strings:

        zeroes = binary_string.count("0")
        ones = binary_string.count("1")

        if any(character not in "01" for character in binary_string):
            raise ValueError("Strings must contain only 0 and 1.")

        # Backward iteration in both dimensions.
        for available_zeroes in range(m, zeroes - 1, -1):

            for available_ones in range(n, ones - 1, -1):

                dp[available_zeroes][available_ones] = max(
                    dp[available_zeroes][available_ones],

                    1 + dp[
                        available_zeroes - zeroes
                    ][
                        available_ones - ones
                    ]
                )

    return dp[m][n]


# --------------------------------------------------
# 53. LAST STONE WEIGHT II
# --------------------------------------------------

def last_stone_weight_ii(stones: List[int]) -> int:

    if any(stone < 0 for stone in stones):
        raise ValueError("Stone weights must be non-negative.")

    total = sum(stones)

    target = total // 2

    # dp[s] tells whether a subset with sum s is possible.
    dp = [False] * (target + 1)
    dp[0] = True

    for stone in stones:

        for current_sum in range(target, stone - 1, -1):

            dp[current_sum] = (
                dp[current_sum]
                or dp[current_sum - stone]
            )

    # Find the largest achievable subset sum
    # not exceeding half of the total.
    for subset_sum in range(target, -1, -1):

        if dp[subset_sum]:
            return total - 2 * subset_sum

    return total


# --------------------------------------------------
# 54. PROFITABLE SCHEMES
# --------------------------------------------------

def profitable_schemes(
    n: int,
    min_profit: int,
    group: List[int],
    profit: List[int]
) -> int:

    if n < 0 or min_profit < 0:
        raise ValueError("Member count and minimum profit must be non-negative.")

    if len(group) != len(profit):
        raise ValueError("Group and profit lists must have equal lengths.")

    if any(members <= 0 for members in group):
        raise ValueError("Every crime must require at least one member.")

    if any(earnings < 0 for earnings in profit):
        raise ValueError("Crime profits must be non-negative.")

    # dp[members][earned_profit]
    # Profit is capped at min_profit.
    dp = [
        [0] * (min_profit + 1)
        for _ in range(n + 1)
    ]

    # One way to earn at least zero profit using zero members:
    # select no crimes.
    dp[0][0] = 1

    for members, earnings in zip(group, profit):

        # Backward iteration prevents selecting
        # the same crime more than once.
        for available_members in range(n, members - 1, -1):

            for current_profit in range(min_profit, -1, -1):

                previous_profit = max(
                    0,
                    current_profit - earnings
                )

                dp[available_members][current_profit] += (
                    dp[available_members - members][previous_profit]
                )

                dp[available_members][current_profit] %= MOD

    # Count schemes using at most n members
    # that achieve at least min_profit.
    answer = sum(
        dp[members][min_profit]
        for members in range(n + 1)
    ) % MOD

    return answer


# --------------------------------------------------
# 55. NUMBER OF WAYS TO REACH A POSITION
# AFTER EXACTLY K STEPS
# --------------------------------------------------

def number_of_ways(start: int, target: int, k: int) -> int:

    if k < 0:
        raise ValueError("Number of steps cannot be negative.")

    distance = abs(target - start)

    # Cannot reach the target if the distance exceeds k.
    if distance > k:
        return 0

    # The parity of the distance and number of steps
    # must be the same.
    if (k - distance) % 2 != 0:
        return 0

    # Use an offset so that negative positions
    # can be represented with non-negative indices.
    offset = k

    # dp[index] = ways to reach this position
    # after the previous number of steps.
    dp = [0] * (2 * k + 1)

    # Starting position is represented by index k.
    dp[offset] = 1

    for _ in range(k):

        next_dp = [0] * (2 * k + 1)

        for index in range(2 * k + 1):

            if dp[index] == 0:
                continue

            # Move one position to the left.
            if index - 1 >= 0:
                next_dp[index - 1] = (
                    next_dp[index - 1] + dp[index]
                ) % MOD

            # Move one position to the right.
            if index + 1 <= 2 * k:
                next_dp[index + 1] = (
                    next_dp[index + 1] + dp[index]
                ) % MOD

        dp = next_dp

    target_index = offset + (target - start)

    return dp[target_index]


# --------------------------------------------------
# RUN ALL FIVE PROGRAMS
# --------------------------------------------------

def run_all() -> None:

    print("\n51. Target Sum")
    numbers = [1, 1, 1, 1, 1]
    target = 3

    print("Numbers:", numbers)
    print("Target:", target)
    print("Number of Ways:", target_sum(numbers, target))

    print("\n52. Ones and Zeroes")
    strings = ["10", "0001", "111001", "1", "0"]
    m = 5
    n = 3

    print("Strings:", strings)
    print("Maximum Zeroes:", m)
    print("Maximum Ones:", n)
    print("Maximum Strings:", find_max_form(strings, m, n))

    print("\n53. Last Stone Weight II")
    stones = [2, 7, 4, 1, 8, 1]

    print("Stones:", stones)
    print("Minimum Remaining Weight:", last_stone_weight_ii(stones))

    print("\n54. Profitable Schemes")
    members = 5
    minimum_profit = 3
    group = [2, 2]
    profit = [2, 3]

    print("Available Members:", members)
    print("Minimum Profit:", minimum_profit)
    print("Group:", group)
    print("Profit:", profit)
    print(
        "Number of Profitable Schemes:",
        profitable_schemes(members, minimum_profit, group, profit)
    )

    print("\n55. Number of Ways to Reach a Position")
    start = 1
    target = 2
    steps = 3

    print("Start:", start)
    print("Target:", target)
    print("Steps:", steps)
    print("Number of Ways:", number_of_ways(start, target, steps))


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main() -> None:

    while True:

        print("\n========== MONTH 12 DAY 11 ==========")
        print("51. Target Sum")
        print("52. Ones and Zeroes")
        print("53. Last Stone Weight II")
        print("54. Profitable Schemes")
        print("55. Number of Ways to Reach a Position")
        print("56. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "51":

            numbers = list(map(
                int,
                input("Enter numbers separated by spaces: ").split()
            ))

            target = int(input("Enter target sum: "))

            print("Number of Ways:", target_sum(numbers, target))

        elif choice == "52":

            strings = input(
                "Enter binary strings separated by spaces: "
            ).split()

            m = int(input("Enter maximum number of zeroes: "))
            n = int(input("Enter maximum number of ones: "))

            print("Maximum Strings:", find_max_form(strings, m, n))

        elif choice == "53":

            stones = list(map(
                int,
                input("Enter stone weights separated by spaces: ").split()
            ))

            print(
                "Minimum Remaining Weight:",
                last_stone_weight_ii(stones)
            )

        elif choice == "54":

            n = int(input("Enter available members: "))
            min_profit = int(input("Enter minimum required profit: "))

            group = list(map(
                int,
                input("Enter group sizes separated by spaces: ").split()
            ))

            profit = list(map(
                int,
                input("Enter profits separated by spaces: ").split()
            ))

            print(
                "Number of Profitable Schemes:",
                profitable_schemes(n, min_profit, group, profit)
            )

        elif choice == "55":

            start = int(input("Enter starting position: "))
            target = int(input("Enter target position: "))
            k = int(input("Enter exact number of steps: "))

            print(
                "Number of Ways:",
                number_of_ways(start, target, k)
            )

        elif choice == "56":
            run_all()

        elif choice == "0":
            print("Exiting Month 12 Day 11. Keep practising!")
            break

        else:
            print("Invalid choice. Please select 0 or 51–56.")


if __name__ == "__main__":
    main()
