
from collections import Counter, defaultdict
from typing import List


# ---------------------------------------------------------
# PROGRAM 106: TRAPPING RAIN WATER
# ---------------------------------------------------------

def trap_rain_water(heights: List[int]) -> int:
    """
    Calculate the amount of rainwater trapped between bars.

    Uses the Two Pointer technique.
    Time: O(N)
    Space: O(1)
    """

    if any(height < 0 for height in heights):
        raise ValueError("Heights cannot be negative.")

    left = 0
    right = len(heights) - 1

    left_max = 0
    right_max = 0

    water = 0

    while left < right:

        if heights[left] <= heights[right]:

            if heights[left] >= left_max:
                left_max = heights[left]
            else:
                water += left_max - heights[left]

            left += 1

        else:

            if heights[right] >= right_max:
                right_max = heights[right]
            else:
                water += right_max - heights[right]

            right -= 1

    return water


# ---------------------------------------------------------
# PROGRAM 107: FIRST MISSING POSITIVE
# ---------------------------------------------------------

def first_missing_positive(numbers: List[int]) -> int:
    """
    Find the smallest missing positive integer.

    Uses in-place cyclic placement.

    Time: O(N)
    Extra Space: O(1)

    Modifies the input list.
    """

    n = len(numbers)

    # Place each value x at index x - 1,
    # provided x is between 1 and n.
    for i in range(n):

        while (
            1 <= numbers[i] <= n
            and numbers[numbers[i] - 1] != numbers[i]
        ):

            correct_index = numbers[i] - 1

            numbers[i], numbers[correct_index] = (
                numbers[correct_index],
                numbers[i]
            )

    # First position with an incorrect value
    # identifies the missing positive integer.
    for i in range(n):

        if numbers[i] != i + 1:
            return i + 1

    return n + 1


# ---------------------------------------------------------
# PROGRAM 108: MEDIAN OF TWO SORTED ARRAYS
# ---------------------------------------------------------

def median_of_two_sorted_arrays(
    nums1: List[int],
    nums2: List[int]
) -> float:
    """
    Find the median of two sorted arrays.

    Uses Binary Search on the smaller array.

    Time: O(log(min(N, M)))
    Space: O(1)

    Both arrays must be sorted in ascending order.
    """

    if not nums1 and not nums2:
        raise ValueError("Both arrays cannot be empty.")

    # Always binary search on the smaller array.
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m = len(nums1)
    n = len(nums2)

    left = 0
    right = m

    while left <= right:

        partition1 = (left + right) // 2
        partition2 = (m + n + 1) // 2 - partition1

        # Maximum value on the left side.
        max_left1 = (
            float("-inf")
            if partition1 == 0
            else nums1[partition1 - 1]
        )

        max_left2 = (
            float("-inf")
            if partition2 == 0
            else nums2[partition2 - 1]
        )

        # Minimum value on the right side.
        min_right1 = (
            float("inf")
            if partition1 == m
            else nums1[partition1]
        )

        min_right2 = (
            float("inf")
            if partition2 == n
            else nums2[partition2]
        )

        # Correct partition found.
        if max_left1 <= min_right2 and max_left2 <= min_right1:

            if (m + n) % 2 == 1:
                return float(max(max_left1, max_left2))

            left_max = max(max_left1, max_left2)
            right_min = min(min_right1, min_right2)

            return (left_max + right_min) / 2.0

        elif max_left1 > min_right2:

            right = partition1 - 1

        else:

            left = partition1 + 1

    raise ValueError("Input arrays must be sorted in ascending order.")


# ---------------------------------------------------------
# PROGRAM 109: LONGEST SUBSTRING WITH AT MOST K DISTINCT
# ---------------------------------------------------------

def longest_substring_at_most_k_distinct(
    text: str,
    k: int
) -> int:
    """
    Find the length of the longest substring
    containing at most K distinct characters.

    Uses Sliding Window + Hash Map.

    Time: O(N)
    Space: O(min(N, K)) in the active window.
    """

    if k <= 0 or not text:
        return 0

    frequency = defaultdict(int)

    left = 0
    longest = 0

    for right in range(len(text)):

        # Include the new character.
        frequency[text[right]] += 1

        # Shrink the window until distinct count <= K.
        while len(frequency) > k:

            left_char = text[left]
            frequency[left_char] -= 1

            if frequency[left_char] == 0:
                del frequency[left_char]

            left += 1

        # Update the maximum valid window length.
        longest = max(longest, right - left + 1)

    return longest


# ---------------------------------------------------------
# PROGRAM 110: MINIMUM WINDOW SUBSTRING
# ---------------------------------------------------------

def minimum_window_substring(
    text: str,
    pattern: str
) -> str:
    """
    Find the smallest substring of text containing
    all characters of pattern with required frequencies.

    Uses Sliding Window + Frequency Hash Map.

    Time: O(N + M)
    Space: O(U)

    U = number of distinct characters in the pattern.
    """

    if not text or not pattern:
        return ""

    if len(pattern) > len(text):
        return ""

    required = Counter(pattern)

    window = defaultdict(int)

    required_types = len(required)
    formed = 0

    left = 0

    minimum_length = float("inf")
    minimum_start = 0

    for right in range(len(text)):

        right_char = text[right]
        window[right_char] += 1

        # Check whether this character now has
        # its required frequency.
        if (
            right_char in required
            and window[right_char] == required[right_char]
        ):
            formed += 1

        # Try shrinking while the window is valid.
        while formed == required_types:

            current_length = right - left + 1

            if current_length < minimum_length:

                minimum_length = current_length
                minimum_start = left

            left_char = text[left]
            window[left_char] -= 1

            # The window is no longer valid if
            # a required character falls below its count.
            if (
                left_char in required
                and window[left_char] < required[left_char]
            ):
                formed -= 1

            left += 1

    if minimum_length == float("inf"):
        return ""

    return text[
        minimum_start:minimum_start + int(minimum_length)
    ]


# ---------------------------------------------------------
# SAMPLE TESTS - RUN ALL PROGRAMS
# ---------------------------------------------------------

def run_all() -> None:

    print("\nPROGRAM 106: TRAPPING RAIN WATER")

    heights_106 = [
        0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1
    ]

    print("Heights:", heights_106)
    print("Trapped water:", trap_rain_water(heights_106))
    print("Expected: 6")

    print("\nPROGRAM 107: FIRST MISSING POSITIVE")

    numbers_107 = [3, 4, -1, 1]

    print("Original array:", numbers_107)
    print("First missing positive:", first_missing_positive(numbers_107))
    print("Expected: 2")

    print("\nPROGRAM 108: MEDIAN OF TWO SORTED ARRAYS")

    nums1_108 = [1, 3]
    nums2_108 = [2]

    print("First array:", nums1_108)
    print("Second array:", nums2_108)

    print(
        "Median:",
        median_of_two_sorted_arrays(nums1_108, nums2_108)
    )

    print("Expected: 2.0")

    print("\nPROGRAM 109: LONGEST SUBSTRING WITH AT MOST K DISTINCT")

    text_109 = "eceba"
    k_109 = 2

    print("String:", text_109)
    print("K:", k_109)

    print(
        "Longest substring length:",
        longest_substring_at_most_k_distinct(text_109, k_109)
    )

    print("Expected: 3")

    print("\nPROGRAM 110: MINIMUM WINDOW SUBSTRING")

    text_110 = "ADOBECODEBANC"
    pattern_110 = "ABC"

    print("Text:", text_110)
    print("Pattern:", pattern_110)

    print(
        "Minimum window:",
        minimum_window_substring(text_110, pattern_110)
    )

    print("Expected: BANC")


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def main() -> None:

    programs = {
        106: (
            "Trapping Rain Water",
            lambda: print(
                trap_rain_water(
                    [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
                )
            )
        ),

        107: (
            "First Missing Positive",
            lambda: print(
                first_missing_positive([3, 4, -1, 1])
            )
        ),

        108: (
            "Median of Two Sorted Arrays",
            lambda: print(
                median_of_two_sorted_arrays(
                    [1, 3],
                    [2]
                )
            )
        ),

        109: (
            "Longest Substring with At Most K Distinct Characters",
            lambda: print(
                longest_substring_at_most_k_distinct(
                    "eceba",
                    2
                )
            )
        ),

        110: (
            "Minimum Window Substring",
            lambda: print(
                minimum_window_substring(
                    "ADOBECODEBANC",
                    "ABC"
                )
            )
        )
    }

    while True:

        print("\n========== MONTH 12 DAY 22 ==========")

        for number, (name, _) in programs.items():
            print(f"{number}. {name}")

        print("111. Run all programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("Exiting program.")
                break

            elif choice == 111:

                run_all()

            elif choice in programs:

                print(f"\nRunning: {programs[choice][0]}")
                programs[choice][1]()

            else:

                print("Invalid choice. Enter 106 to 111 or 0.")

        except ValueError as error:

            print("Invalid input:", error)


if __name__ == "__main__":
    main()
