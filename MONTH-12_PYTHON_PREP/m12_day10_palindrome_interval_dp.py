
from typing import List


# --------------------------------------------------
# 46. MINIMUM INSERTIONS TO MAKE A STRING PALINDROME
# --------------------------------------------------

def longest_palindromic_subsequence(text: str) -> int:
    n = len(text)
    reversed_text = text[::-1]

    dp = [[0] * (n + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, n + 1):

            if text[i - 1] == reversed_text[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]

            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    return dp[n][n]


def minimum_insertions_palindrome(text: str) -> int:
    lps_length = longest_palindromic_subsequence(text)
    return len(text) - lps_length


# --------------------------------------------------
# 47. MINIMUM CUTS FOR PALINDROME PARTITIONING
# --------------------------------------------------

def minimum_palindrome_cuts(text: str) -> int:
    n = len(text)

    if n <= 1:
        return 0

    # Precompute whether each substring is a palindrome.
    is_palindrome = [
        [False] * n for _ in range(n)
    ]

    for end in range(n):
        for start in range(end + 1):

            if text[start] == text[end]:

                if end - start <= 2:
                    is_palindrome[start][end] = True

                else:
                    is_palindrome[start][end] = (
                        is_palindrome[start + 1][end - 1]
                    )

    # dp[i] = minimum cuts needed for first i characters.
    dp = [0] * (n + 1)

    for end in range(1, n + 1):

        # Worst case: every character is a separate palindrome.
        dp[end] = end - 1

        for start in range(end):

            if is_palindrome[start][end - 1]:
                dp[end] = min(
                    dp[end],
                    dp[start] + 1
                )

    return dp[n]


# --------------------------------------------------
# 48. MATRIX CHAIN MULTIPLICATION
# --------------------------------------------------

def matrix_chain_multiplication(dimensions: List[int]) -> int:

    if len(dimensions) < 2:
        raise ValueError("At least one matrix is required.")

    if any(dimension <= 0 for dimension in dimensions):
        raise ValueError("Matrix dimensions must be positive.")

    n = len(dimensions) - 1

    # Integer infinity avoids Pylance float-to-int errors.
    INF = 10**30

    # dp[i][j] = minimum cost of multiplying matrices i to j.
    dp: List[List[int]] = [
        [0] * (n + 1) for _ in range(n + 1)
    ]

    # Process chains of increasing length.
    for length in range(2, n + 1):

        for i in range(1, n - length + 2):

            j = i + length - 1
            dp[i][j] = INF

            for k in range(i, j):

                cost = (
                    dp[i][k]
                    + dp[k + 1][j]
                    + dimensions[i - 1]
                    * dimensions[k]
                    * dimensions[j]
                )

                dp[i][j] = min(dp[i][j], cost)

    return dp[1][n]


# --------------------------------------------------
# 49. BURST BALLOONS
# --------------------------------------------------

def burst_balloons(balloons: List[int]) -> int:

    if any(balloon < 0 for balloon in balloons):
        raise ValueError("Balloon values must be non-negative.")

    # Add boundary balloons with value 1.
    numbers = [1] + balloons + [1]

    n = len(balloons)

    # dp[left][right] = maximum coins from bursting
    # all balloons strictly between left and right.
    dp: List[List[int]] = [
        [0] * (n + 2) for _ in range(n + 2)
    ]

    # Process intervals of increasing length.
    for length in range(1, n + 1):

        for left in range(1, n - length + 2):

            right = left + length - 1

            for last in range(left, right + 1):

                coins = (
                    dp[left][last - 1]
                    + dp[last + 1][right]
                    + numbers[left - 1]
                    * numbers[last]
                    * numbers[right + 1]
                )

                dp[left][right] = max(
                    dp[left][right],
                    coins
                )

    return dp[1][n]


# --------------------------------------------------
# 50. MINIMUM COST TO CUT A STICK
# --------------------------------------------------

def minimum_cost_to_cut_stick(
    stick_length: int,
    cuts: List[int]
) -> int:

    if stick_length <= 0:
        raise ValueError("Stick length must be positive.")

    if len(set(cuts)) != len(cuts):
        raise ValueError("Cut positions must be unique.")

    if any(cut <= 0 or cut >= stick_length for cut in cuts):
        raise ValueError("Every cut must be inside the stick.")

    # Include the two endpoints.
    positions = [0] + sorted(cuts) + [stick_length]

    n = len(positions)

    # Integer infinity avoids Pylance float-to-int errors.
    INF = 10**30

    # dp[i][j] = minimum cost to perform all cuts
    # between positions[i] and positions[j].
    dp: List[List[int]] = [
        [0] * n for _ in range(n)
    ]

    # Process intervals containing increasing numbers of cuts.
    for length in range(2, n):

        for left in range(n - length):

            right = left + length
            dp[left][right] = INF

            # Try every possible first cut.
            for cut_index in range(left + 1, right):

                cost = (
                    dp[left][cut_index]
                    + dp[cut_index][right]
                    + positions[right]
                    - positions[left]
                )

                dp[left][right] = min(
                    dp[left][right],
                    cost
                )

    return dp[0][n - 1]


# --------------------------------------------------
# RUN ALL FIVE PROGRAMS
# --------------------------------------------------

def run_all() -> None:

    print("\n46. Minimum Insertions to Make a String Palindrome")
    text = "mbadm"
    print("Input:", text)
    print("Minimum Insertions:", minimum_insertions_palindrome(text))

    print("\n47. Minimum Cuts for Palindrome Partitioning")
    text = "aab"
    print("Input:", text)
    print("Minimum Cuts:", minimum_palindrome_cuts(text))

    print("\n48. Matrix Chain Multiplication")
    dimensions = [40, 20, 30, 10, 30]
    print("Dimensions:", dimensions)
    print(
        "Minimum Multiplications:",
        matrix_chain_multiplication(dimensions)
    )

    print("\n49. Burst Balloons")
    balloons = [3, 1, 5, 8]
    print("Input:", balloons)
    print("Maximum Coins:", burst_balloons(balloons))

    print("\n50. Minimum Cost to Cut a Stick")
    stick_length = 7
    cuts = [1, 3, 4, 5]
    print("Stick Length:", stick_length)
    print("Cuts:", cuts)
    print(
        "Minimum Cost:",
        minimum_cost_to_cut_stick(stick_length, cuts)
    )


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main() -> None:

    while True:

        print("\n========== MONTH 12 DAY 10 ==========")
        print("46. Minimum Insertions for Palindrome")
        print("47. Minimum Palindrome Partition Cuts")
        print("48. Matrix Chain Multiplication")
        print("49. Burst Balloons")
        print("50. Minimum Cost to Cut a Stick")
        print("51. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "46":

            text = input("Enter a string: ")

            print(
                "Minimum Insertions:",
                minimum_insertions_palindrome(text)
            )

        elif choice == "47":

            text = input("Enter a string: ")

            print(
                "Minimum Cuts:",
                minimum_palindrome_cuts(text)
            )

        elif choice == "48":

            dimensions = list(map(
                int,
                input(
                    "Enter matrix dimensions separated by spaces: "
                ).split()
            ))

            print(
                "Minimum Multiplications:",
                matrix_chain_multiplication(dimensions)
            )

        elif choice == "49":

            balloons = list(map(
                int,
                input(
                    "Enter balloon values separated by spaces: "
                ).split()
            ))

            print(
                "Maximum Coins:",
                burst_balloons(balloons)
            )

        elif choice == "50":

            stick_length = int(input("Enter stick length: "))

            cuts = list(map(
                int,
                input(
                    "Enter cut positions separated by spaces: "
                ).split()
            ))

            print(
                "Minimum Cutting Cost:",
                minimum_cost_to_cut_stick(stick_length, cuts)
            )

        elif choice == "51":
            run_all()

        elif choice == "0":
            print("Exiting Month 12 Day 10. Keep practising!")
            break

        else:
            print("Invalid choice. Please select 0 or 46–51.")


if __name__ == "__main__":
    main()
