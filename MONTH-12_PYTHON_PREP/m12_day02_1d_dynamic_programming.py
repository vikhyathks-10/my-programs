
# ---------------------------------------------------------
# PROGRAM 6: HOUSE ROBBER
# ---------------------------------------------------------

def house_robber(houses: list[int]) -> int:
    """
    Find the maximum money that can be robbed
    without robbing two adjacent houses.

    The empty selection is allowed.
    """

    previous_two = 0
    previous_one = 0

    for money in houses:
        current = max(
            previous_one,
            previous_two + money
        )

        previous_two = previous_one
        previous_one = current

    return previous_one


def run_6() -> None:
    print("\nPROGRAM 6: HOUSE ROBBER")

    houses = [2, 7, 9, 3, 1]
    answer = house_robber(houses)

    print("House values:", houses)
    print("Maximum amount:", answer)


# ---------------------------------------------------------
# PROGRAM 7: HOUSE ROBBER II
# ---------------------------------------------------------

def house_robber_ii(houses: list[int]) -> int:
    """
    Houses are arranged in a circle.

    The first and last houses are adjacent.
    Therefore, they cannot both be robbed.
    """

    def rob_linear(values: list[int]) -> int:
        previous_two = 0
        previous_one = 0

        for money in values:
            current = max(
                previous_one,
                previous_two + money
            )

            previous_two = previous_one
            previous_one = current

        return previous_one

    n = len(houses)

    if n == 0:
        return 0

    if n == 1:
        return max(0, houses[0])

    # Case 1: Exclude the last house.
    case_one = rob_linear(houses[:-1])

    # Case 2: Exclude the first house.
    case_two = rob_linear(houses[1:])

    return max(case_one, case_two)


def run_7() -> None:
    print("\nPROGRAM 7: HOUSE ROBBER II")

    houses = [2, 3, 2]
    answer = house_robber_ii(houses)

    print("Circular house values:", houses)
    print("Maximum amount:", answer)


# ---------------------------------------------------------
# PROGRAM 8: FROG JUMP
# ---------------------------------------------------------

def frog_jump(heights: list[int]) -> int:
    """
    Find minimum energy required to reach the last stair.

    The frog can jump either 1 or 2 stairs.

    Energy for a jump = absolute height difference.
    """

    n = len(heights)

    if n <= 1:
        return 0

    previous_two = 0
    previous_one = 0

    for i in range(1, n):
        one_step = (
            previous_one
            + abs(heights[i] - heights[i - 1])
        )

        two_steps = float("inf")

        if i >= 2:
            two_steps = (
                previous_two
                + abs(heights[i] - heights[i - 2])
            )

        current = min(one_step, two_steps)

        previous_two = previous_one
        previous_one = int(current)

    return previous_one


def run_8() -> None:
    print("\nPROGRAM 8: FROG JUMP")

    heights = [10, 20, 30, 10]
    answer = frog_jump(heights)

    print("Stair heights:", heights)
    print("Minimum energy required:", answer)


# ---------------------------------------------------------
# PROGRAM 9: FROG JUMP WITH K DISTANCES
# ---------------------------------------------------------

def frog_jump_k(heights: list[int], k: int) -> int:
    """
    Find minimum energy required to reach the last stair.

    The frog can jump 1 to K stairs at a time.
    """

    if k <= 0:
        raise ValueError("K must be positive.")

    n = len(heights)

    if n <= 1:
        return 0

    dp = [float("inf")] * n
    dp[0] = 0

    for i in range(1, n):
        for jump in range(1, min(k, i) + 1):
            previous = i - jump

            energy = (
                dp[previous]
                + abs(heights[i] - heights[previous])
            )

            dp[i] = min(dp[i], energy)

    return int(dp[-1])


def run_9() -> None:
    print("\nPROGRAM 9: FROG JUMP WITH K DISTANCES")

    heights = [10, 30, 40, 50, 20]
    k = 3

    answer = frog_jump_k(heights, k)

    print("Stair heights:", heights)
    print("Maximum jump distance K:", k)
    print("Minimum energy required:", answer)


# ---------------------------------------------------------
# PROGRAM 10: MAXIMUM ALTERNATING SUBSEQUENCE SUM
# ---------------------------------------------------------

def maximum_alternating_sum(numbers: list[int]) -> int:
    """
    Find the maximum alternating sum of a subsequence.

    Alternating sum:
    first selected element
    - second selected element
    + third selected element
    - fourth selected element ...

    The empty subsequence is allowed.
    """

    even_sum = 0
    odd_sum = 0

    for number in numbers:
        new_even = max(
            even_sum,
            odd_sum + number
        )

        new_odd = max(
            odd_sum,
            even_sum - number
        )

        even_sum = new_even
        odd_sum = new_odd

    return even_sum


def run_10() -> None:
    print("\nPROGRAM 10: MAXIMUM ALTERNATING SUBSEQUENCE SUM")

    numbers = [4, 2, 5, 3]
    answer = maximum_alternating_sum(numbers)

    print("Array:", numbers)
    print("Maximum alternating subsequence sum:", answer)


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------

def main() -> None:
    programs = {
        6: run_6,
        7: run_7,
        8: run_8,
        9: run_9,
        10: run_10
    }

    while True:
        print("\n" + "=" * 55)
        print("MONTH 12 - DAY 2: 1D DYNAMIC PROGRAMMING")
        print("=" * 55)

        print("6. House Robber")
        print("7. House Robber II")
        print("8. Frog Jump")
        print("9. Frog Jump with K Distances")
        print("10. Maximum Alternating Subsequence Sum")
        print("11. Run All Programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            print("Exiting Day 2 programs. Goodbye!")
            break

        if choice == 11:
            for program in programs.values():
                program()
        elif choice in programs:
            programs[choice]()
        else:
            print("Invalid choice. Please select 6-11 or 0.")


if __name__ == "__main__":
    main()
