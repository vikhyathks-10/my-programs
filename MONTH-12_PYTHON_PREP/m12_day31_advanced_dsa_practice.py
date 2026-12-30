
"""
MONTH 12 - DAY 31
ADVANCED DSA PRACTICE

151. Longest Consecutive Sequence
152. Subarray Sum Equals K
153. Course Schedule II
154. Coin Change
155. Kth Largest Element in an Array

156. Run All Programs
0. Exit
"""

import heapq
from collections import defaultdict, deque


# ============================================================
# PROGRAM 151: LONGEST CONSECUTIVE SEQUENCE
# ============================================================

def longest_consecutive(nums: list[int]) -> int:
    """
    Hash Set approach.

    Time: O(N) average
    Space: O(N)
    """

    num_set = set(nums)
    longest = 0

    for num in num_set:

        # Start only at the beginning of a sequence.
        if num - 1 not in num_set:

            current_num = num
            current_length = 1

            while current_num + 1 in num_set:
                current_num += 1
                current_length += 1

            longest = max(longest, current_length)

    return longest


def program_151() -> None:

    print("\n--- PROGRAM 151: LONGEST CONSECUTIVE SEQUENCE ---")

    test_cases = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([], 0),
        ([10], 1),
        ([1, 2, 0, 1], 3),
        ([-3, -2, -1, 0, 1], 5)
    ]

    for nums, expected in test_cases:

        result = longest_consecutive(nums)

        print("Input:", nums)
        print("Longest consecutive length:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 152: SUBARRAY SUM EQUALS K
# ============================================================

def subarray_sum(nums: list[int], k: int) -> int:
    """
    Prefix Sum + Hash Map.

    Time: O(N) average
    Space: O(N)
    """

    prefix_frequency = defaultdict(int)

    # Empty prefix has sum zero.
    prefix_frequency[0] = 1

    prefix_sum = 0
    count = 0

    for num in nums:

        prefix_sum += num

        required = prefix_sum - k

        count += prefix_frequency[required]

        prefix_frequency[prefix_sum] += 1

    return count


def program_152() -> None:

    print("\n--- PROGRAM 152: SUBARRAY SUM EQUALS K ---")

    test_cases = [
        ([1, 1, 1], 2, 2),
        ([1, 2, 3], 3, 2),
        ([1, -1, 0], 0, 3),
        ([], 0, 0),
        ([0, 0, 0], 0, 6),
        ([-1, -1, 1], 0, 1)
    ]

    for nums, k, expected in test_cases:

        result = subarray_sum(nums, k)

        print("Array:", nums)
        print("K:", k)
        print("Number of subarrays:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 153: COURSE SCHEDULE II
# ============================================================

def find_order(
    num_courses: int,
    prerequisites: list[list[int]]
) -> list[int]:
    """
    Kahn's Topological Sorting Algorithm.

    prerequisite [course, prerequisite] means
    prerequisite must be completed before course.

    Time: O(V + E)
    Space: O(V + E)
    """

    if num_courses < 0:
        raise ValueError("Number of courses cannot be negative.")

    graph: list[list[int]] = [
        [] for _ in range(num_courses)
    ]

    indegree = [0] * num_courses

    for course, prerequisite in prerequisites:

        if not (
            0 <= course < num_courses
            and 0 <= prerequisite < num_courses
        ):
            raise ValueError("Invalid course number.")

        graph[prerequisite].append(course)

        indegree[course] += 1

    # Start with courses having no prerequisites.
    queue = deque(
        course
        for course in range(num_courses)
        if indegree[course] == 0
    )

    order: list[int] = []

    while queue:

        current = queue.popleft()

        order.append(current)

        for neighbour in graph[current]:

            indegree[neighbour] -= 1

            if indegree[neighbour] == 0:
                queue.append(neighbour)

    # If some courses remain, a cycle exists.
    if len(order) != num_courses:
        return []

    return order


def program_153() -> None:

    print("\n--- PROGRAM 153: COURSE SCHEDULE II ---")

    test_cases = [
        (
            4,
            [[1, 0], [2, 0], [3, 1], [3, 2]]
        ),
        (
            2,
            [[1, 0]]
        ),
        (
            2,
            [[1, 0], [0, 1]]
        ),
        (
            3,
            []
        ),
        (
            1,
            []
        )
    ]

    for num_courses, prerequisites in test_cases:

        result = find_order(num_courses, prerequisites)

        print("Number of courses:", num_courses)
        print("Prerequisites:", prerequisites)
        print("Course order:", result)
        print()


# ============================================================
# PROGRAM 154: COIN CHANGE
# ============================================================

def coin_change(coins: list[int], amount: int) -> int:
    """
    Dynamic Programming - Unbounded Knapsack.

    Time: O(Amount * Number of coins)
    Space: O(Amount)
    """

    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive.")

    if amount == 0:
        return 0

    # Remove duplicate denominations.
    coins = list(set(coins))

    # Integer infinity.
    INF = amount + 1

    dp = [INF] * (amount + 1)

    # Zero coins are needed to make amount zero.
    dp[0] = 0

    for current_amount in range(1, amount + 1):

        for coin in coins:

            if coin <= current_amount:

                dp[current_amount] = min(
                    dp[current_amount],
                    1 + dp[current_amount - coin]
                )

    if dp[amount] == INF:
        return -1

    return dp[amount]


def program_154() -> None:

    print("\n--- PROGRAM 154: COIN CHANGE ---")

    test_cases = [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1], 0, 0),
        ([1], 2, 2),
        ([2, 5, 10, 1], 27, 4),
        ([186, 419, 83, 408], 6249, 20)
    ]

    for coins, amount, expected in test_cases:

        result = coin_change(coins, amount)

        print("Coins:", coins)
        print("Amount:", amount)
        print("Minimum coins:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 155: KTH LARGEST ELEMENT IN AN ARRAY
# ============================================================

def find_kth_largest(nums: list[int], k: int) -> int:
    """
    Min Heap of Size K.

    Time: O(N log K)
    Space: O(K)
    """

    if not 1 <= k <= len(nums):
        raise ValueError("K must be between 1 and array length.")

    min_heap: list[int] = []

    for num in nums:

        heapq.heappush(min_heap, num)

        # Keep only the K largest values.
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return min_heap[0]


def program_155() -> None:

    print(
        "\n--- PROGRAM 155: KTH LARGEST ELEMENT IN AN ARRAY ---"
    )

    test_cases = [
        ([3, 2, 1, 5, 6, 4], 2, 5),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
        ([1], 1, 1),
        ([7, 7, 7, 7], 2, 7),
        ([-1, -2, -3, -4], 2, -2)
    ]

    for nums, k, expected in test_cases:

        result = find_kth_largest(nums, k)

        print("Array:", nums)
        print("K:", k)
        print("Kth largest:", result)
        print("Expected:", expected)
        print()


# ============================================================
# RUN ALL PROGRAMS
# ============================================================

def run_all() -> None:

    program_151()
    program_152()
    program_153()
    program_154()
    program_155()


# ============================================================
# MAIN MENU
# ============================================================

def main() -> None:

    while True:

        print("\n" + "=" * 60)
        print("MONTH 12 - DAY 31: ADVANCED DSA PRACTICE")
        print("=" * 60)

        print("151. Longest Consecutive Sequence")
        print("152. Subarray Sum Equals K")
        print("153. Course Schedule II")
        print("154. Coin Change")
        print("155. Kth Largest Element in an Array")
        print("156. Run All Programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("Practice session completed!")
                break

            elif choice == 151:
                program_151()

            elif choice == 152:
                program_152()

            elif choice == 153:
                program_153()

            elif choice == 154:
                program_154()

            elif choice == 155:
                program_155()

            elif choice == 156:
                run_all()

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:

            print("Invalid input:", error)


if __name__ == "__main__":
    main()
