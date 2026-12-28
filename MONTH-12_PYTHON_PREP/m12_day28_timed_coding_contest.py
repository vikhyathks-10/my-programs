
"""
MONTH 12 - DAY 28
TIMED CODING CONTEST

Programs 136-140

136. Longest Consecutive Sequence
137. Subarray Sum Equals K
138. Course Schedule II
139. Coin Change
140. Kth Largest Element in an Array

Menu:
136-140: Run individual programs
141: Run all programs
0: Exit
"""

from collections import defaultdict, deque
import random


# ============================================================
# PROGRAM 136: LONGEST CONSECUTIVE SEQUENCE
# ============================================================

def longest_consecutive(nums: list[int]) -> int:
    """
    Find the length of the longest consecutive sequence.

    Time Complexity: O(N) average
    Space Complexity: O(N)
    """

    num_set = set(nums)
    longest = 0

    for num in num_set:

        # Start only when num is the beginning of a sequence.
        if num - 1 not in num_set:

            current_num = num
            current_length = 1

            while current_num + 1 in num_set:
                current_num += 1
                current_length += 1

            longest = max(longest, current_length)

    return longest


def program_136() -> None:
    print("\n--- PROGRAM 136: LONGEST CONSECUTIVE SEQUENCE ---")

    nums = [100, 4, 200, 1, 3, 2]

    result = longest_consecutive(nums)

    print("Array:", nums)
    print("Longest consecutive sequence:", result)
    print("Expected output: 4")
    print("Time Complexity: O(N) average")
    print("Space Complexity: O(N)")


# ============================================================
# PROGRAM 137: SUBARRAY SUM EQUALS K
# ============================================================

def subarray_sum(nums: list[int], k: int) -> int:
    """
    Count continuous subarrays whose sum equals K.

    Time Complexity: O(N) average
    Space Complexity: O(N)
    """

    prefix_frequency: dict[int, int] = defaultdict(int)

    prefix_frequency[0] = 1

    prefix_sum = 0
    count = 0

    for num in nums:

        prefix_sum += num

        required_sum = prefix_sum - k

        count += prefix_frequency[required_sum]

        prefix_frequency[prefix_sum] += 1

    return count


def program_137() -> None:
    print("\n--- PROGRAM 137: SUBARRAY SUM EQUALS K ---")

    nums = [1, 1, 1]
    k = 2

    result = subarray_sum(nums, k)

    print("Array:", nums)
    print("K:", k)
    print("Number of subarrays:", result)
    print("Expected output: 2")
    print("Time Complexity: O(N) average")
    print("Space Complexity: O(N)")


# ============================================================
# PROGRAM 138: COURSE SCHEDULE II
# ============================================================

def find_order(
    num_courses: int,
    prerequisites: list[list[int]]
) -> list[int]:
    """
    Return a valid course ordering.

    Uses Kahn's Topological Sorting Algorithm.

    Time Complexity: O(V + E)
    Space Complexity: O(V + E)
    """

    graph: dict[int, list[int]] = defaultdict(list)
    indegree = [0] * num_courses

    # Build directed graph.
    for course, prerequisite in prerequisites:

        graph[prerequisite].append(course)
        indegree[course] += 1

    # Add all courses with no prerequisites.
    queue: deque[int] = deque()

    for course in range(num_courses):

        if indegree[course] == 0:
            queue.append(course)

    ordering: list[int] = []

    while queue:

        current = queue.popleft()

        ordering.append(current)

        # Reduce indegree of dependent courses.
        for neighbour in graph[current]:

            indegree[neighbour] -= 1

            if indegree[neighbour] == 0:
                queue.append(neighbour)

    # If not all courses were processed, a cycle exists.
    if len(ordering) != num_courses:
        return []

    return ordering


def program_138() -> None:
    print("\n--- PROGRAM 138: COURSE SCHEDULE II ---")

    num_courses = 4

    prerequisites = [
        [1, 0],
        [2, 0],
        [3, 1],
        [3, 2]
    ]

    result = find_order(num_courses, prerequisites)

    print("Number of courses:", num_courses)
    print("Prerequisites:", prerequisites)
    print("Valid course ordering:", result)
    print("One valid output: [0, 1, 2, 3]")
    print("Time Complexity: O(V + E)")
    print("Space Complexity: O(V + E)")


# ============================================================
# PROGRAM 139: COIN CHANGE
# ============================================================

def coin_change(coins: list[int], amount: int) -> int:
    """
    Find the minimum number of coins required.

    Unlimited coins of each denomination are available.

    Return -1 if the amount cannot be formed.

    Time Complexity: O(Amount * Number of Coins)
    Space Complexity: O(Amount)
    """

    if amount < 0:
        return -1

    if amount == 0:
        return 0

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive.")

    # dp[x] = minimum coins needed to make amount x.
    infinity = amount + 1

    dp = [infinity] * (amount + 1)

    dp[0] = 0

    for current_amount in range(1, amount + 1):

        for coin in coins:

            if coin <= current_amount:

                dp[current_amount] = min(
                    dp[current_amount],
                    dp[current_amount - coin] + 1
                )

    if dp[amount] == infinity:
        return -1

    return dp[amount]


def program_139() -> None:
    print("\n--- PROGRAM 139: COIN CHANGE ---")

    coins = [1, 2, 5]
    amount = 11

    result = coin_change(coins, amount)

    print("Coins:", coins)
    print("Amount:", amount)
    print("Minimum coins required:", result)
    print("Expected output: 3")
    print("Time Complexity: O(Amount * Number of Coins)")
    print("Space Complexity: O(Amount)")


# ============================================================
# PROGRAM 140: KTH LARGEST ELEMENT IN AN ARRAY
# ============================================================

def find_kth_largest(nums: list[int], k: int) -> int:
    """
    Find the Kth largest element using Quickselect.

    Does not completely sort the array.

    Average Time Complexity: O(N)
    Worst-case Time Complexity: O(N^2)
    Space Complexity: O(1) auxiliary space,
                      excluding the input copy.
    """

    if not 1 <= k <= len(nums):
        raise ValueError("K must be between 1 and array length.")

    # Work on a copy so the original array is unchanged.
    arr = nums.copy()

    # Kth largest = element at index N-K in ascending order.
    target = len(arr) - k

    left = 0
    right = len(arr) - 1

    while left <= right:

        # Random pivot helps avoid consistently bad partitions.
        pivot_index = random.randint(left, right)
        pivot_value = arr[pivot_index]

        # Move pivot to the end.
        arr[pivot_index], arr[right] = (
            arr[right],
            arr[pivot_index]
        )

        store_index = left

        # Partition elements smaller than pivot.
        for i in range(left, right):

            if arr[i] < pivot_value:

                arr[store_index], arr[i] = (
                    arr[i],
                    arr[store_index]
                )

                store_index += 1

        # Place pivot in its final position.
        arr[store_index], arr[right] = (
            arr[right],
            arr[store_index]
        )

        if store_index == target:
            return arr[store_index]

        elif store_index < target:
            left = store_index + 1

        else:
            right = store_index - 1

    raise RuntimeError("Quickselect could not find the element.")


def program_140() -> None:
    print("\n--- PROGRAM 140: KTH LARGEST ELEMENT ---")

    nums = [3, 2, 1, 5, 6, 4]
    k = 2

    result = find_kth_largest(nums, k)

    print("Array:", nums)
    print("K:", k)
    print("Kth largest element:", result)
    print("Expected output: 5")
    print("Average Time Complexity: O(N)")
    print("Worst-case Time Complexity: O(N^2)")
    print("Auxiliary Space Complexity: O(1)")


# ============================================================
# RUN ALL PROGRAMS
# ============================================================

def run_all() -> None:
    program_136()
    program_137()
    program_138()
    program_139()
    program_140()


# ============================================================
# MAIN MENU
# ============================================================

def main() -> None:

    while True:

        print("\n" + "=" * 55)
        print("MONTH 12 - DAY 28: TIMED CODING CONTEST")
        print("=" * 55)

        print("136. Longest Consecutive Sequence")
        print("137. Subarray Sum Equals K")
        print("138. Course Schedule II")
        print("139. Coin Change")
        print("140. Kth Largest Element")
        print("141. Run All Programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("Contest completed. Keep practicing!")
                break

            elif choice == 136:
                program_136()

            elif choice == 137:
                program_137()

            elif choice == 138:
                program_138()

            elif choice == 139:
                program_139()

            elif choice == 140:
                program_140()

            elif choice == 141:
                run_all()

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    main()
