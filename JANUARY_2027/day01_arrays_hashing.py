
"""
DAY 1 - ARRAYS & HASHING
PROGRAMS 156-160

156. Two Sum
157. Contains Duplicate
158. Product of Array Except Self
159. Top K Frequent Elements
160. Group Anagrams

161. Run All Programs
0. Exit

Python 3.13 compatible.
"""

import heapq
from collections import Counter, defaultdict


# ============================================================
# PROGRAM 156: TWO SUM
# ============================================================

def two_sum(nums: list[int], target: int) -> list[int]:
    """
    Find two indices whose values add up to target.

    Approach: Hash Map

    Time: O(N) average
    Space: O(N)
    """

    seen: dict[int, int] = {}

    for index, num in enumerate(nums):

        complement = target - num

        if complement in seen:
            return [seen[complement], index]

        seen[num] = index

    return []


def program_156() -> None:

    print("\n--- PROGRAM 156: TWO SUM ---")

    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([1, 2, 3], 10, []),
        ([-3, 4, 3, 90], 0, [0, 2])
    ]

    for nums, target, expected in test_cases:

        result = two_sum(nums, target)

        print("Array:", nums)
        print("Target:", target)
        print("Indices:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 157: CONTAINS DUPLICATE
# ============================================================

def contains_duplicate(nums: list[int]) -> bool:
    """
    Determine whether an array contains duplicates.

    Approach: Hash Set

    Time: O(N) average
    Space: O(N)
    """

    seen: set[int] = set()

    for num in nums:

        if num in seen:
            return True

        seen.add(num)

    return False


def program_157() -> None:

    print("\n--- PROGRAM 157: CONTAINS DUPLICATE ---")

    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 1], True),
        ([], False),
        ([0, -1, 2, -1], True)
    ]

    for nums, expected in test_cases:

        result = contains_duplicate(nums)

        print("Array:", nums)
        print("Contains duplicate:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 158: PRODUCT OF ARRAY EXCEPT SELF
# ============================================================

def product_except_self(nums: list[int]) -> list[int]:
    """
    Calculate product of all elements except current element.

    Does not use division.

    Approach: Prefix and Suffix Products

    Time: O(N)
    Auxiliary space: O(1), excluding output.
    """

    n = len(nums)

    result = [1] * n

    # Calculate prefix products.
    prefix = 1

    for i in range(n):

        result[i] = prefix

        prefix *= nums[i]

    # Multiply by suffix products.
    suffix = 1

    for i in range(n - 1, -1, -1):

        result[i] *= suffix

        suffix *= nums[i]

    return result


def program_158() -> None:

    print(
        "\n--- PROGRAM 158: PRODUCT OF ARRAY EXCEPT SELF ---"
    )

    test_cases = [
        ([1, 2, 3, 4], [24, 12, 8, 6]),
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
        ([2, 3], [3, 2]),
        ([0, 0], [0, 0]),
        ([1], [1])
    ]

    for nums, expected in test_cases:

        result = product_except_self(nums)

        print("Array:", nums)
        print("Result:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 159: TOP K FREQUENT ELEMENTS
# ============================================================

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """
    Find K most frequent elements.

    Approach: Counter + Min Heap

    Time: O(N + U log K)
    Space: O(U + K)

    U = number of unique elements.
    """

    if k < 0 or k > len(set(nums)):
        raise ValueError("K must be between 0 and unique element count.")

    if k == 0:
        return []

    frequency = Counter(nums)

    # Keep K most frequent elements.
    min_heap: list[tuple[int, int]] = []

    for num, count in frequency.items():

        heapq.heappush(
            min_heap,
            (count, num)
        )

        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return [num for count, num in min_heap]


def program_159() -> None:

    print("\n--- PROGRAM 159: TOP K FREQUENT ELEMENTS ---")

    test_cases = [
        ([1, 1, 1, 2, 2, 3], 2),
        ([1], 1),
        ([4, 4, 4, 2, 2, 3, 3, 3], 2),
        ([1, 2, 3, 4], 2),
        ([5, 5, 6, 6, 6], 0)
    ]

    for nums, k in test_cases:

        result = top_k_frequent(nums, k)

        print("Array:", nums)
        print("K:", k)
        print("Top K frequent:", result)
        print()


# ============================================================
# PROGRAM 160: GROUP ANAGRAMS
# ============================================================

def group_anagrams(strs: list[str]) -> list[list[str]]:
    """
    Group strings containing the same characters.

    Approach: Character Frequency Hashing

    Time: O(N * L)
    Space: O(N * L)

    N = number of strings.
    L = maximum string length.
    """

    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)

    for word in strs:

        frequency = [0] * 26

        for char in word:

            if not ("a" <= char <= "z"):
                raise ValueError(
                    "This implementation accepts lowercase English letters only."
                )

            frequency[ord(char) - ord("a")] += 1

        key = tuple(frequency)

        groups[key].append(word)

    return list(groups.values())


def program_160() -> None:

    print("\n--- PROGRAM 160: GROUP ANAGRAMS ---")

    test_cases = [
        ["eat", "tea", "tan", "ate", "nat", "bat"],
        [""],
        ["a"],
        ["abc", "bca", "cab", "xyz"],
        ["listen", "silent", "enlist"]
    ]

    for words in test_cases:

        result = group_anagrams(words)

        print("Input:", words)
        print("Grouped anagrams:", result)
        print()


# ============================================================
# RUN ALL PROGRAMS
# ============================================================

def run_all() -> None:

    program_156()
    program_157()
    program_158()
    program_159()
    program_160()


# ============================================================
# MAIN MENU
# ============================================================

def main() -> None:

    while True:

        print("\n" + "=" * 60)
        print("DAY 1 - ARRAYS & HASHING")
        print("=" * 60)

        print("156. Two Sum")
        print("157. Contains Duplicate")
        print("158. Product of Array Except Self")
        print("159. Top K Frequent Elements")
        print("160. Group Anagrams")
        print("161. Run All Programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("Day 1 completed!")
                break

            elif choice == 156:
                program_156()

            elif choice == 157:
                program_157()

            elif choice == 158:
                program_158()

            elif choice == 159:
                program_159()

            elif choice == 160:
                program_160()

            elif choice == 161:
                run_all()

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:

            print("Input error:", error)


if __name__ == "__main__":
    main()
