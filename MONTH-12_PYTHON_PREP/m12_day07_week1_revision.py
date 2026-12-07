
from typing import List


# --------------------------------------------------
# 31. PERFECT SQUARES
# --------------------------------------------------

def perfect_squares(n: int) -> int:
    if n < 0:
        raise ValueError("N must be non-negative.")

    dp = [0] + [float("inf")] * n

    for number in range(1, n + 1):
        square = 1

        while square * square <= number:
            dp[number] = min(
                dp[number],
                1 + dp[number - square * square]
            )
            square += 1

    return int(dp[n])


# --------------------------------------------------
# 32. INTEGER BREAK
# --------------------------------------------------

def integer_break(n: int) -> int:
    if n < 2:
        raise ValueError("N must be at least 2.")

    dp = [0] * (n + 1)

    for number in range(2, n + 1):
        for first_part in range(1, number):
            remaining = number - first_part

            dp[number] = max(
                dp[number],
                first_part * remaining,
                first_part * dp[remaining]
            )

    return dp[n]


# --------------------------------------------------
# 33. DELETE AND EARN
# --------------------------------------------------

def delete_and_earn(numbers: List[int]) -> int:
    if any(number < 0 for number in numbers):
        raise ValueError("Numbers must be non-negative.")

    if not numbers:
        return 0

    points = [0] * (max(numbers) + 1)

    for number in numbers:
        points[number] += number

    previous_two = 0
    previous_one = 0

    for current_points in points:
        current = max(
            previous_one,
            previous_two + current_points
        )

        previous_two = previous_one
        previous_one = current

    return previous_one


# --------------------------------------------------
# 34. MAXIMUM PRODUCT SUBARRAY
# --------------------------------------------------

def maximum_product_subarray(numbers: List[int]) -> int:
    if not numbers:
        raise ValueError("Input list cannot be empty.")

    maximum_product = numbers[0]
    minimum_product = numbers[0]
    answer = numbers[0]

    for number in numbers[1:]:
        previous_maximum = maximum_product
        previous_minimum = minimum_product

        maximum_product = max(
            number,
            number * previous_maximum,
            number * previous_minimum
        )

        minimum_product = min(
            number,
            number * previous_maximum,
            number * previous_minimum
        )

        answer = max(answer, maximum_product)

    return answer


# --------------------------------------------------
# 35. DECODE WAYS
# --------------------------------------------------

def decode_ways(digits: str) -> int:
    if not digits:
        return 0

    if not digits.isdigit():
        raise ValueError("Input must contain only digits.")

    if digits[0] == "0":
        return 0

    two_steps_back = 1
    one_step_back = 1

    for index in range(1, len(digits)):
        current = 0

        # Check one-digit decoding.
        if digits[index] != "0":
            current += one_step_back

        # Check two-digit decoding.
        two_digit_number = int(digits[index - 1:index + 1])

        if 10 <= two_digit_number <= 26:
            current += two_steps_back

        two_steps_back = one_step_back
        one_step_back = current

    return one_step_back


# --------------------------------------------------
# RUN ALL FIVE PROGRAMS
# --------------------------------------------------

def run_all() -> None:
    print("\n31. Perfect Squares")
    print("Input: 12")
    print("Output:", perfect_squares(12))

    print("\n32. Integer Break")
    print("Input: 10")
    print("Output:", integer_break(10))

    print("\n33. Delete and Earn")
    print("Input: [2, 2, 3, 3, 3, 4]")
    print("Output:", delete_and_earn([2, 2, 3, 3, 3, 4]))

    print("\n34. Maximum Product Subarray")
    print("Input: [-2, 3, -4]")
    print("Output:", maximum_product_subarray([-2, 3, -4]))

    print("\n35. Decode Ways")
    print('Input: "226"')
    print("Output:", decode_ways("226"))


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main() -> None:
    while True:
        print("\n========== MONTH 12 DAY 7 ==========")
        print("31. Perfect Squares")
        print("32. Integer Break")
        print("33. Delete and Earn")
        print("34. Maximum Product Subarray")
        print("35. Decode Ways")
        print("36. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "31":
            n = int(input("Enter N: "))
            print("Minimum perfect squares:", perfect_squares(n))

        elif choice == "32":
            n = int(input("Enter N (at least 2): "))
            print("Maximum product:", integer_break(n))

        elif choice == "33":
            numbers = list(map(
                int,
                input("Enter numbers separated by spaces: ").split()
            ))
            print("Maximum points:", delete_and_earn(numbers))

        elif choice == "34":
            numbers = list(map(
                int,
                input("Enter numbers separated by spaces: ").split()
            ))
            print("Maximum product:", maximum_product_subarray(numbers))

        elif choice == "35":
            digits = input("Enter digit string: ").strip()
            print("Number of decoding ways:", decode_ways(digits))

        elif choice == "36":
            run_all()

        elif choice == "0":
            print("Exiting Month 12 Day 7. Keep practising!")
            break

        else:
            print("Invalid choice. Please select 0 or 31–36.")


if __name__ == "__main__":
    main()
