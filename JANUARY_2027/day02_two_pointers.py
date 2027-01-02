
"""
DAY 2 - TWO POINTERS
PROGRAMS 161-165

161. Valid Palindrome
162. Two Sum II
163. 3Sum
164. Container With Most Water
165. Trapping Rain Water

166. Run All Programs
0. Exit

Python 3.13 compatible.
"""


# ============================================================
# PROGRAM 161: VALID PALINDROME
# ============================================================

def is_palindrome(text: str) -> bool:
    """
    Check palindrome ignoring spaces, punctuation and case.

    Approach: Two Pointers

    Time: O(N)
    Space: O(1)
    """

    left = 0
    right = len(text) - 1

    while left < right:

        # Skip non-alphanumeric characters.
        while left < right and not text[left].isalnum():
            left += 1

        while left < right and not text[right].isalnum():
            right -= 1

        if text[left].lower() != text[right].lower():
            return False

        left += 1
        right -= 1

    return True


def program_161() -> None:

    print("\n--- PROGRAM 161: VALID PALINDROME ---")

    test_cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("Madam", True),
        ("No lemon, no melon", True),
        ("12321", True),
        ("Hello!", False)
    ]

    for text, expected in test_cases:

        result = is_palindrome(text)

        print("Input:", repr(text))
        print("Is palindrome:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 162: TWO SUM II
# ============================================================

def two_sum_ii(
    numbers: list[int],
    target: int
) -> list[int]:
    """
    Find two numbers in a sorted array.

    Returns 1-based indices.

    Approach: Opposite-direction Two Pointers

    Time: O(N)
    Space: O(1)
    """

    left = 0
    right = len(numbers) - 1

    while left < right:

        current_sum = numbers[left] + numbers[right]

        if current_sum == target:

            return [left + 1, right + 1]

        elif current_sum < target:

            left += 1

        else:

            right -= 1

    return []


def program_162() -> None:

    print("\n--- PROGRAM 162: TWO SUM II ---")

    test_cases = [
        ([2, 7, 11, 15], 9, [1, 2]),
        ([2, 3, 4], 6, [1, 3]),
        ([-1, 0], -1, [1, 2]),
        ([1, 2, 3, 4, 5], 10, [4, 5]),
        ([1, 2, 3], 10, [])
    ]

    for numbers, target, expected in test_cases:

        result = two_sum_ii(numbers, target)

        print("Sorted array:", numbers)
        print("Target:", target)
        print("1-based indices:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 163: 3SUM
# ============================================================

def three_sum(nums: list[int]) -> list[list[int]]:
    """
    Find all unique triplets whose sum is zero.

    Approach: Sorting + Two Pointers

    Time: O(N^2)
    Space: O(N) for sorted copy, excluding output.
    """

    nums = sorted(nums)

    n = len(nums)

    result: list[list[int]] = []

    for i in range(n - 2):

        # Skip duplicate first elements.
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        # No possible zero sum if smallest value is positive.
        if nums[i] > 0:
            break

        left = i + 1
        right = n - 1

        while left < right:

            current_sum = (
                nums[i] + nums[left] + nums[right]
            )

            if current_sum < 0:

                left += 1

            elif current_sum > 0:

                right -= 1

            else:

                result.append([
                    nums[i],
                    nums[left],
                    nums[right]
                ])

                left += 1
                right -= 1

                # Skip duplicate second elements.
                while (
                    left < right
                    and nums[left] == nums[left - 1]
                ):
                    left += 1

                # Skip duplicate third elements.
                while (
                    left < right
                    and nums[right] == nums[right + 1]
                ):
                    right -= 1

    return result


def program_163() -> None:

    print("\n--- PROGRAM 163: 3SUM ---")

    test_cases = [
        (
            [-1, 0, 1, 2, -1, -4],
            [[-1, -1, 2], [-1, 0, 1]]
        ),
        (
            [0, 1, 1],
            []
        ),
        (
            [0, 0, 0],
            [[0, 0, 0]]
        ),
        (
            [-2, 0, 1, 1, 2],
            [[-2, 0, 2], [-2, 1, 1]]
        ),
        (
            [],
            []
        )
    ]

    for nums, expected in test_cases:

        result = three_sum(nums)

        print("Array:", nums)
        print("Unique triplets:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 164: CONTAINER WITH MOST WATER
# ============================================================

def max_area(height: list[int]) -> int:
    """
    Find maximum water container area.

    Approach: Greedy Two Pointers

    Time: O(N)
    Space: O(1)
    """

    if any(value < 0 for value in height):
        raise ValueError("Heights cannot be negative.")

    left = 0
    right = len(height) - 1

    maximum_area = 0

    while left < right:

        width = right - left

        current_height = min(
            height[left],
            height[right]
        )

        area = width * current_height

        maximum_area = max(maximum_area, area)

        # Move the shorter line.
        if height[left] < height[right]:

            left += 1

        else:

            right -= 1

    return maximum_area


def program_164() -> None:

    print("\n--- PROGRAM 164: CONTAINER WITH MOST WATER ---")

    test_cases = [
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
        ([1, 1], 1),
        ([1, 2, 1], 2),
        ([4, 3, 2, 1, 4], 16),
        ([0, 0, 0], 0),
        ([], 0)
    ]

    for height, expected in test_cases:

        result = max_area(height)

        print("Heights:", height)
        print("Maximum area:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 165: TRAPPING RAIN WATER
# ============================================================

def trap_rain_water(height: list[int]) -> int:
    """
    Calculate trapped rainwater.

    Approach: Two Pointers

    Time: O(N)
    Space: O(1)
    """

    if any(value < 0 for value in height):
        raise ValueError("Heights cannot be negative.")

    if len(height) < 3:
        return 0

    left = 0
    right = len(height) - 1

    left_max = 0
    right_max = 0

    water = 0

    while left < right:

        if height[left] <= height[right]:

            if height[left] >= left_max:

                left_max = height[left]

            else:

                water += left_max - height[left]

            left += 1

        else:

            if height[right] >= right_max:

                right_max = height[right]

            else:

                water += right_max - height[right]

            right -= 1

    return water


def program_165() -> None:

    print("\n--- PROGRAM 165: TRAPPING RAIN WATER ---")

    test_cases = [
        (
            [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],
            6
        ),
        (
            [4, 2, 0, 3, 2, 5],
            9
        ),
        (
            [3, 0, 2, 0, 4],
            7
        ),
        (
            [1, 2, 3, 4],
            0
        ),
        (
            [4, 3, 2, 1],
            0
        ),
        (
            [],
            0
        ),
        (
            [5],
            0
        )
    ]

    for height, expected in test_cases:

        result = trap_rain_water(height)

        print("Heights:", height)
        print("Trapped water:", result)
        print("Expected:", expected)
        print()


# ============================================================
# RUN ALL PROGRAMS
# ============================================================

def run_all() -> None:

    program_161()
    program_162()
    program_163()
    program_164()
    program_165()


# ============================================================
# MAIN MENU
# ============================================================

def main() -> None:

    while True:

        print("\n" + "=" * 60)
        print("DAY 2 - TWO POINTERS")
        print("=" * 60)

        print("161. Valid Palindrome")
        print("162. Two Sum II")
        print("163. 3Sum")
        print("164. Container With Most Water")
        print("165. Trapping Rain Water")
        print("166. Run All Programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("Day 2 completed!")
                break

            elif choice == 161:
                program_161()

            elif choice == 162:
                program_162()

            elif choice == 163:
                program_163()

            elif choice == 164:
                program_164()

            elif choice == 165:
                program_165()

            elif choice == 166:
                run_all()

            else:

                print("Invalid choice. Please try again.")

        except ValueError as error:

            print("Input error:", error)


if __name__ == "__main__":
    main()
