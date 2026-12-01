
from functools import lru_cache


# ---------------------------------------------------------
# PROGRAM 1: FIBONACCI USING MEMOIZATION
# ---------------------------------------------------------

def fibonacci_memoization(n: int) -> int:
    """
    Calculate the Nth Fibonacci number using recursion
    and memoization.
    """

    if n < 0:
        raise ValueError("N must be non-negative.")

    @lru_cache(maxsize=None)
    def solve(number: int) -> int:
        if number == 0:
            return 0

        if number == 1:
            return 1

        return solve(number - 1) + solve(number - 2)

    return solve(n)


def run_1() -> None:
    print("\nPROGRAM 1: FIBONACCI USING MEMOIZATION")

    n = 10
    answer = fibonacci_memoization(n)

    print("N:", n)
    print("Nth Fibonacci number:", answer)


# ---------------------------------------------------------
# PROGRAM 2: FIBONACCI USING TABULATION
# ---------------------------------------------------------

def fibonacci_tabulation(n: int) -> int:
    """
    Calculate the Nth Fibonacci number using
    bottom-up dynamic programming.
    """

    if n < 0:
        raise ValueError("N must be non-negative.")

    if n <= 1:
        return n

    dp = [0] * (n + 1)

    dp[0] = 0
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def run_2() -> None:
    print("\nPROGRAM 2: FIBONACCI USING TABULATION")

    n = 10
    answer = fibonacci_tabulation(n)

    print("N:", n)
    print("Nth Fibonacci number:", answer)


# ---------------------------------------------------------
# PROGRAM 3: CLIMBING STAIRS
# ---------------------------------------------------------

def climbing_stairs(n: int) -> int:
    """
    Count the distinct ways to reach stair N.

    Allowed moves: 1 step or 2 steps.
    """

    if n < 0:
        raise ValueError("N must be non-negative.")

    if n <= 1:
        return 1

    previous_two = 1
    previous_one = 1

    for _ in range(2, n + 1):
        current = previous_one + previous_two

        previous_two = previous_one
        previous_one = current

    return previous_one


def run_3() -> None:
    print("\nPROGRAM 3: CLIMBING STAIRS")

    n = 5
    answer = climbing_stairs(n)

    print("Number of stairs:", n)
    print("Number of distinct ways:", answer)


# ---------------------------------------------------------
# PROGRAM 4: MIN COST CLIMBING STAIRS
# ---------------------------------------------------------

def min_cost_climbing_stairs(cost: list[int]) -> int:
    """
    Find the minimum cost to reach the top.

    You may start at step 0 or step 1.
    From a step, you may climb 1 or 2 steps.
    The top is just beyond the final array index.
    """

    if any(value < 0 for value in cost):
        raise ValueError("Step costs must be non-negative.")

    n = len(cost)

    if n <= 1:
        return 0

    previous_two = 0
    previous_one = 0

    for i in range(2, n + 1):
        one_step = previous_one + cost[i - 1]
        two_steps = previous_two + cost[i - 2]

        current = min(one_step, two_steps)

        previous_two = previous_one
        previous_one = current

    return previous_one


def run_4() -> None:
    print("\nPROGRAM 4: MIN COST CLIMBING STAIRS")

    cost = [10, 15, 20]
    answer = min_cost_climbing_stairs(cost)

    print("Step costs:", cost)
    print("Minimum cost to reach the top:", answer)


# ---------------------------------------------------------
# PROGRAM 5: MAXIMUM SUM OF NON-ADJACENT ELEMENTS
# ---------------------------------------------------------

def maximum_non_adjacent_sum(numbers: list[int]) -> int:
    """
    Find the maximum sum without selecting adjacent elements.

    The empty selection is allowed, so the answer is at
    least zero.
    """

    previous_two = 0
    previous_one = 0

    for number in numbers:
        current = max(
            previous_one,
            previous_two + number
        )

        previous_two = previous_one
        previous_one = current

    return previous_one


def run_5() -> None:
    print("\nPROGRAM 5: MAXIMUM SUM OF NON-ADJACENT ELEMENTS")

    numbers = [2, 1, 4, 9]
    answer = maximum_non_adjacent_sum(numbers)

    print("Array:", numbers)
    print("Maximum non-adjacent sum:", answer)


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------

def main() -> None:
    programs = {
        1: run_1,
        2: run_2,
        3: run_3,
        4: run_4,
        5: run_5
    }

    while True:
        print("\n" + "=" * 55)
        print("MONTH 12 - DAY 1: INTRODUCTION TO DYNAMIC PROGRAMMING")
        print("=" * 55)

        print("1. Fibonacci Using Memoization")
        print("2. Fibonacci Using Tabulation")
        print("3. Climbing Stairs")
        print("4. Min Cost Climbing Stairs")
        print("5. Maximum Sum of Non-Adjacent Elements")
        print("6. Run All Programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            print("Exiting Day 1 programs. Goodbye!")
            break

        if choice == 6:
            for program in programs.values():
                program()
        elif choice in programs:
            programs[choice]()
        else:
            print("Invalid choice. Please select 1-6 or 0.")


if __name__ == "__main__":
    main()
