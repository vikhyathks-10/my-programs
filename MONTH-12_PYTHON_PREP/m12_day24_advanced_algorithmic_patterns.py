
from collections import deque
from bisect import bisect_left
from typing import Dict, List, Optional


# =========================================================
# PROGRAM 116: MAXIMUM XOR OF TWO NUMBERS IN AN ARRAY
# =========================================================

class TrieNode:

    def __init__(self) -> None:
        self.children: Dict[int, "TrieNode"] = {}


class BinaryTrie:
    """
    Binary Trie for maximum XOR queries.

    Insert and query: O(B)
    B = number of bits.
    """

    def __init__(self, max_bits: int) -> None:

        self.root = TrieNode()
        self.max_bits = max_bits

    def insert(self, number: int) -> None:

        current = self.root

        for bit_position in range(self.max_bits, -1, -1):

            bit = (number >> bit_position) & 1

            if bit not in current.children:
                current.children[bit] = TrieNode()

            current = current.children[bit]

    def get_maximum_xor(self, number: int) -> int:

        current = self.root
        maximum_xor = 0

        for bit_position in range(self.max_bits, -1, -1):

            bit = (number >> bit_position) & 1

            opposite_bit = 1 - bit

            if opposite_bit in current.children:

                maximum_xor |= (1 << bit_position)

                current = current.children[opposite_bit]

            else:

                current = current.children[bit]

        return maximum_xor


def maximum_xor(numbers: List[int]) -> int:
    """
    Find the maximum XOR of two distinct array elements.

    Uses Binary Trie.

    Time: O(N * B)
    Space: O(N * B)

    Assumes all numbers are nonnegative integers.
    """

    if any(number < 0 for number in numbers):
        raise ValueError("Numbers must be nonnegative.")

    if len(numbers) < 2:
        return 0

    max_bits = max(numbers).bit_length() - 1

    trie = BinaryTrie(max_bits)

    trie.insert(numbers[0])

    answer = 0

    for number in numbers[1:]:

        answer = max(
            answer,
            trie.get_maximum_xor(number)
        )

        trie.insert(number)

    return answer


# =========================================================
# PROGRAM 117: COUNT SMALLER NUMBERS AFTER SELF
# =========================================================

class FenwickTree:
    """
    Binary Indexed Tree.

    Supports:
        update(index, value)
        query(index)

    Both operations take O(log N).
    """

    def __init__(self, size: int) -> None:

        self.size = size
        self.tree = [0] * (size + 1)

    def update(self, index: int, value: int) -> None:

        while index <= self.size:

            self.tree[index] += value

            index += index & -index

    def query(self, index: int) -> int:

        result = 0

        while index > 0:

            result += self.tree[index]

            index -= index & -index

        return result


def count_smaller_after_self(numbers: List[int]) -> List[int]:
    """
    For every element, count strictly smaller elements
    to its right.

    Uses coordinate compression + Fenwick Tree.

    Time: O(N log N)
    Space: O(N)
    """

    n = len(numbers)

    if n == 0:
        return []

    sorted_values = sorted(set(numbers))

    fenwick = FenwickTree(len(sorted_values))

    result = [0] * n

    # Process from right to left.
    for i in range(n - 1, -1, -1):

        rank = bisect_left(sorted_values, numbers[i]) + 1

        # Query ranks strictly smaller than current rank.
        result[i] = fenwick.query(rank - 1)

        # Insert current element.
        fenwick.update(rank, 1)

    return result


# =========================================================
# PROGRAM 118: REVERSE PAIRS
# =========================================================

def reverse_pairs(numbers: List[int]) -> int:
    """
    Count pairs (i, j) satisfying:

        i < j
        numbers[i] > 2 * numbers[j]

    Uses modified Merge Sort.

    Time: O(N log N)
    Space: O(N)
    """

    n = len(numbers)

    if n < 2:
        return 0

    temporary = [0] * n

    def merge_sort(left: int, right: int) -> int:

        if left >= right:
            return 0

        middle = (left + right) // 2

        count = merge_sort(left, middle)
        count += merge_sort(middle + 1, right)

        # Count reverse pairs across the two sorted halves.
        j = middle + 1

        for i in range(left, middle + 1):

            while (
                j <= right
                and numbers[i] > 2 * numbers[j]
            ):
                j += 1

            count += j - (middle + 1)

        # Merge both sorted halves.
        i = left
        j = middle + 1
        position = left

        while i <= middle and j <= right:

            if numbers[i] <= numbers[j]:

                temporary[position] = numbers[i]
                i += 1

            else:

                temporary[position] = numbers[j]
                j += 1

            position += 1

        while i <= middle:

            temporary[position] = numbers[i]
            i += 1
            position += 1

        while j <= right:

            temporary[position] = numbers[j]
            j += 1
            position += 1

        # Copy merged elements back.
        for position in range(left, right + 1):

            numbers[position] = temporary[position]

        return count

    return merge_sort(0, n - 1)


# =========================================================
# PROGRAM 119: MAXIMUM SUM OF 3 NON-OVERLAPPING SUBARRAYS
# =========================================================

def max_sum_three_subarrays(
    numbers: List[int],
    k: int
) -> List[int]:
    """
    Find three non-overlapping subarrays of length K
    with maximum combined sum.

    Returns their starting indices in lexicographically
    smallest order when multiple answers have equal sums.

    Time: O(N)
    Space: O(N)
    """

    n = len(numbers)

    if k <= 0:
        raise ValueError("K must be positive.")

    if n < 3 * k:
        raise ValueError(
            "Array must contain at least 3*K elements."
        )

    # Calculate prefix sums.
    prefix = [0] * (n + 1)

    for i in range(n):

        prefix[i + 1] = prefix[i] + numbers[i]

    # Calculate every length-K subarray sum.
    window_count = n - k + 1

    window_sums = [0] * window_count

    for i in range(window_count):

        window_sums[i] = prefix[i + k] - prefix[i]

    # left_best[i] = best starting index at or before i.
    left_best = [0] * window_count

    best_index = 0

    for i in range(window_count):

        if window_sums[i] > window_sums[best_index]:
            best_index = i

        left_best[i] = best_index

    # right_best[i] = best starting index at or after i.
    right_best = [0] * window_count

    best_index = window_count - 1

    for i in range(window_count - 1, -1, -1):

        if window_sums[i] >= window_sums[best_index]:
            best_index = i

        right_best[i] = best_index

    maximum_sum = -(10**30)

    answer = [0, 0, 0]

    # The middle window must leave enough room
    # for one window on its left and one on its right.
    for middle in range(k, window_count - k):

        first = left_best[middle - k]

        third = right_best[middle + k]

        current_sum = (
            window_sums[first]
            + window_sums[middle]
            + window_sums[third]
        )

        if current_sum > maximum_sum:

            maximum_sum = current_sum

            answer = [
                first,
                middle,
                third
            ]

    return answer


# =========================================================
# PROGRAM 120: SHORTEST SUBARRAY WITH SUM AT LEAST K
# =========================================================

def shortest_subarray_at_least_k(
    numbers: List[int],
    k: int
) -> int:
    """
    Find the shortest non-empty subarray whose sum >= K.

    Negative numbers are allowed.

    Uses Prefix Sum + Monotonic Deque.

    Time: O(N)
    Space: O(N)

    Returns -1 if no valid subarray exists.
    """

    n = len(numbers)

    # Prefix sum array.
    prefix = [0] * (n + 1)

    for i in range(n):

        prefix[i + 1] = prefix[i] + numbers[i]

    candidates = deque()

    shortest_length = n + 1

    for i in range(n + 1):

        # Check whether the current prefix sum
        # creates a valid subarray with the front.
        while (
            candidates
            and prefix[i] - prefix[candidates[0]] >= k
        ):

            previous_index = candidates.popleft()

            shortest_length = min(
                shortest_length,
                i - previous_index
            )

        # Maintain increasing prefix sums.
        while (
            candidates
            and prefix[i] <= prefix[candidates[-1]]
        ):

            candidates.pop()

        candidates.append(i)

    if shortest_length == n + 1:
        return -1

    return shortest_length


# =========================================================
# PROGRAM 116 DEMO: MAXIMUM XOR
# =========================================================

def run_maximum_xor_demo() -> None:

    numbers = [3, 10, 5, 25, 2, 8]

    print("Array:", numbers)

    print("Maximum XOR:", maximum_xor(numbers))

    print("Expected: 28")


# =========================================================
# PROGRAM 117 DEMO: COUNT SMALLER AFTER SELF
# =========================================================

def run_count_smaller_demo() -> None:

    numbers = [5, 2, 6, 1]

    print("Array:", numbers)

    print(
        "Count smaller after self:",
        count_smaller_after_self(numbers)
    )

    print("Expected: [2, 1, 1, 0]")


# =========================================================
# PROGRAM 118 DEMO: REVERSE PAIRS
# =========================================================

def run_reverse_pairs_demo() -> None:

    numbers = [1, 3, 2, 3, 1]

    print("Array:", numbers)

    print("Reverse pairs:", reverse_pairs(numbers))

    print("Expected: 2")


# =========================================================
# PROGRAM 119 DEMO: THREE NON-OVERLAPPING SUBARRAYS
# =========================================================

def run_three_subarrays_demo() -> None:

    numbers = [
        1, 2, 1, 2, 6, 7, 5, 1
    ]

    k = 2

    print("Array:", numbers)
    print("Subarray length:", k)

    print(
        "Starting indices:",
        max_sum_three_subarrays(numbers, k)
    )

    print("Expected: [0, 3, 5]")


# =========================================================
# PROGRAM 120 DEMO: SHORTEST SUBARRAY WITH SUM >= K
# =========================================================

def run_shortest_subarray_demo() -> None:

    numbers = [2, -1, 2]

    k = 3

    print("Array:", numbers)
    print("Target:", k)

    print(
        "Shortest length:",
        shortest_subarray_at_least_k(numbers, k)
    )

    print("Expected: 3")


# =========================================================
# RUN ALL FIVE PROGRAMS
# =========================================================

def run_all() -> None:

    print("\nPROGRAM 116: MAXIMUM XOR")
    run_maximum_xor_demo()

    print("\nPROGRAM 117: COUNT SMALLER AFTER SELF")
    run_count_smaller_demo()

    print("\nPROGRAM 118: REVERSE PAIRS")
    run_reverse_pairs_demo()

    print("\nPROGRAM 119: MAXIMUM SUM OF THREE SUBARRAYS")
    run_three_subarrays_demo()

    print("\nPROGRAM 120: SHORTEST SUBARRAY WITH SUM AT LEAST K")
    run_shortest_subarray_demo()


# =========================================================
# MAIN MENU
# =========================================================

def main() -> None:

    programs = {
        116: ("Maximum XOR of Two Numbers", run_maximum_xor_demo),
        117: ("Count Smaller Numbers After Self", run_count_smaller_demo),
        118: ("Reverse Pairs", run_reverse_pairs_demo),
        119: ("Maximum Sum of 3 Non-Overlapping Subarrays", run_three_subarrays_demo),
        120: ("Shortest Subarray with Sum at Least K", run_shortest_subarray_demo)
    }

    while True:

        print("\n========== MONTH 12 DAY 24 ==========")

        for number, (name, _) in programs.items():

            print(f"{number}. {name}")

        print("121. Run all programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("Exiting program.")
                break

            elif choice == 121:

                run_all()

            elif choice in programs:

                name, function = programs[choice]

                print(f"\nRunning: {name}\n")

                function()

            else:

                print("Invalid choice. Enter 116 to 121 or 0.")

        except ValueError as error:

            print("Invalid input:", error)


if __name__ == "__main__":
    main()
