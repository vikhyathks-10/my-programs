
"""
MONTH 12 - DAY 30
FINAL MASTER CHALLENGE

146. Median of Two Sorted Arrays
147. Burst Balloons
148. Word Ladder II
149. Minimum Cost to Connect All Points
150. Regular Expression Matching

151. Run All Programs
0. Exit
"""

from collections import defaultdict, deque
from typing import Optional


# ============================================================
# PROGRAM 146: MEDIAN OF TWO SORTED ARRAYS
# ============================================================

def find_median_sorted_arrays(
    nums1: list[int],
    nums2: list[int]
) -> float:
    """
    Binary Search on Partition.

    Time: O(log(min(N, M)))
    Space: O(1)
    """

    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    n = len(nums1)
    m = len(nums2)

    if n + m == 0:
        raise ValueError("Both arrays cannot be empty.")

    left = 0
    right = n
    half = (n + m + 1) // 2

    while left <= right:

        partition1 = (left + right) // 2
        partition2 = half - partition1

        max_left1 = (
            float("-inf")
            if partition1 == 0
            else nums1[partition1 - 1]
        )

        min_right1 = (
            float("inf")
            if partition1 == n
            else nums1[partition1]
        )

        max_left2 = (
            float("-inf")
            if partition2 == 0
            else nums2[partition2 - 1]
        )

        min_right2 = (
            float("inf")
            if partition2 == m
            else nums2[partition2]
        )

        if max_left1 <= min_right2 and max_left2 <= min_right1:

            if (n + m) % 2 == 1:
                return float(max(max_left1, max_left2))

            left_max = max(max_left1, max_left2)
            right_min = min(min_right1, min_right2)

            return (left_max + right_min) / 2.0

        elif max_left1 > min_right2:
            right = partition1 - 1

        else:
            left = partition1 + 1

    raise ValueError("Input arrays must be sorted.")


def program_146() -> None:
    print("\n--- PROGRAM 146: MEDIAN OF TWO SORTED ARRAYS ---")

    test_cases = [
        ([1, 3], [2], 2.0),
        ([1, 2], [3, 4], 2.5),
        ([], [1], 1.0),
        ([0, 0], [0, 0], 0.0),
        ([2], [], 2.0)
    ]

    for nums1, nums2, expected in test_cases:
        result = find_median_sorted_arrays(nums1, nums2)

        print("Array 1:", nums1)
        print("Array 2:", nums2)
        print("Median:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 147: BURST BALLOONS
# ============================================================

def max_coins(nums: list[int]) -> int:
    """
    Interval Dynamic Programming.

    Time: O(N^3)
    Space: O(N^2)
    """

    if not nums:
        return 0

    if any(value < 0 for value in nums):
        raise ValueError("Balloon values must be non-negative.")

    balloons = [1] + nums + [1]

    n = len(balloons)

    dp = [[0] * n for _ in range(n)]

    for length in range(1, n - 1):

        for left in range(1, n - length):

            right = left + length - 1

            best = 0

            for last in range(left, right + 1):

                coins = (
                    balloons[left - 1]
                    * balloons[last]
                    * balloons[right + 1]
                )

                coins += dp[left][last - 1]
                coins += dp[last + 1][right]

                best = max(best, coins)

            dp[left][right] = best

    return dp[1][n - 2]


def program_147() -> None:
    print("\n--- PROGRAM 147: BURST BALLOONS ---")

    test_cases = [
        ([3, 1, 5, 8], 167),
        ([1, 5], 10),
        ([], 0),
        ([7], 7),
        ([1, 1, 1], 3)
    ]

    for nums, expected in test_cases:
        result = max_coins(nums)

        print("Balloons:", nums)
        print("Maximum coins:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 148: WORD LADDER II
# ============================================================

def find_ladders(
    begin_word: str,
    end_word: str,
    word_list: list[str]
) -> list[list[str]]:
    """
    BFS + Parent Tracking + Backtracking.

    Finds every shortest transformation sequence.

    Time: Depends on dictionary size and number of shortest paths.
    Space: O(V * L + E), excluding output.
    """

    if begin_word == end_word:
        return [[begin_word]]

    if len(begin_word) != len(end_word):
        return []

    word_set = {
        word for word in word_list
        if len(word) == len(begin_word)
    }

    if end_word not in word_set:
        return []

    word_set.add(begin_word)

    parents: dict[str, list[str]] = defaultdict(list)

    distance = {begin_word: 0}

    queue = deque([begin_word])

    target_distance: Optional[int] = None

    while queue:

        current_word = queue.popleft()
        current_distance = distance[current_word]

        if (
            target_distance is not None
            and current_distance >= target_distance
        ):
            continue

        for index in range(len(current_word)):

            for char_code in range(ord("a"), ord("z") + 1):

                char = chr(char_code)

                if char == current_word[index]:
                    continue

                next_word = (
                    current_word[:index]
                    + char
                    + current_word[index + 1:]
                )

                if next_word not in word_set:
                    continue

                next_distance = current_distance + 1

                if next_word not in distance:

                    distance[next_word] = next_distance

                    parents[next_word].append(current_word)

                    queue.append(next_word)

                    if next_word == end_word:
                        target_distance = next_distance

                elif distance[next_word] == next_distance:

                    parents[next_word].append(current_word)

    if end_word not in distance:
        return []

    result: list[list[str]] = []

    path = [end_word]

    def backtrack(word: str) -> None:

        if word == begin_word:
            result.append(path[::-1])
            return

        for parent in parents[word]:

            path.append(parent)

            backtrack(parent)

            path.pop()

    backtrack(end_word)

    return result


def program_148() -> None:
    print("\n--- PROGRAM 148: WORD LADDER II ---")

    begin_word = "hit"
    end_word = "cog"

    word_list = [
        "hot",
        "dot",
        "dog",
        "lot",
        "log",
        "cog"
    ]

    result = find_ladders(
        begin_word,
        end_word,
        word_list
    )

    print("Beginning word:", begin_word)
    print("Ending word:", end_word)
    print("Dictionary:", word_list)

    print("\nShortest transformation sequences:")

    for sequence in result:
        print(" -> ".join(sequence))

    print("\nNumber of shortest sequences:", len(result))

    print("\nEnding word missing:")

    print(
        find_ladders(
            "hit",
            "cog",
            ["hot", "dot", "dog"]
        )
    )


# ============================================================
# PROGRAM 149: MINIMUM COST TO CONNECT ALL POINTS
# ============================================================

def min_cost_connect_points(
    points: list[list[int]]
) -> int:
    """
    Prim's Minimum Spanning Tree Algorithm.

    Uses Manhattan distance.

    Time: O(N^2)
    Space: O(N)
    """

    n = len(points)

    if n <= 1:
        return 0

    # FIX: Use integer infinity instead of float("inf").
    min_distance = [10**30] * n

    visited = [False] * n

    min_distance[0] = 0

    total_cost = 0

    for _ in range(n):

        current = -1

        # Find the unvisited point with minimum connection cost.
        for i in range(n):

            if not visited[i]:

                if (
                    current == -1
                    or min_distance[i] < min_distance[current]
                ):
                    current = i

        visited[current] = True

        total_cost += min_distance[current]

        x1, y1 = points[current]

        # Update distances to unvisited points.
        for next_point in range(n):

            if not visited[next_point]:

                x2, y2 = points[next_point]

                distance = (
                    abs(x1 - x2)
                    + abs(y1 - y2)
                )

                if distance < min_distance[next_point]:
                    min_distance[next_point] = distance

    return total_cost


def program_149() -> None:
    print(
        "\n--- PROGRAM 149: MINIMUM COST TO CONNECT ALL POINTS ---"
    )

    test_cases = [
        (
            [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]],
            20
        ),
        (
            [[3, 12], [-2, 5], [-4, 1]],
            18
        ),
        (
            [[0, 0]],
            0
        ),
        (
            [[0, 0], [1, 1], [1, 0], [-1, 1]],
            4
        )
    ]

    for points, expected in test_cases:

        result = min_cost_connect_points(points)

        print("Points:", points)
        print("Minimum connection cost:", result)
        print("Expected:", expected)
        print()


# ============================================================
# PROGRAM 150: REGULAR EXPRESSION MATCHING
# ============================================================

def is_match(text: str, pattern: str) -> bool:
    """
    Two-dimensional Dynamic Programming.

    . = matches any single character
    * = zero or more occurrences of previous element

    Time: O(N * M)
    Space: O(N * M)
    """

    n = len(text)
    m = len(pattern)

    dp = [
        [False] * (m + 1)
        for _ in range(n + 1)
    ]

    dp[0][0] = True

    # Handle patterns such as a*, a*b*, a*b*c*.
    for j in range(2, m + 1):

        if pattern[j - 1] == "*":
            dp[0][j] = dp[0][j - 2]

    for i in range(1, n + 1):

        for j in range(1, m + 1):

            current_pattern = pattern[j - 1]

            if (
                current_pattern == "."
                or current_pattern == text[i - 1]
            ):

                dp[i][j] = dp[i - 1][j - 1]

            elif current_pattern == "*":

                # Zero occurrences of previous element.
                dp[i][j] = dp[i][j - 2]

                previous_pattern = pattern[j - 2]

                # One or more occurrences.
                if (
                    previous_pattern == "."
                    or previous_pattern == text[i - 1]
                ):

                    dp[i][j] = (
                        dp[i][j]
                        or dp[i - 1][j]
                    )

    return dp[n][m]


def program_150() -> None:
    print("\n--- PROGRAM 150: REGULAR EXPRESSION MATCHING ---")

    test_cases = [
        ("aa", "a", False),
        ("aa", "a*", True),
        ("ab", ".*", True),
        ("aab", "c*a*b", True),
        ("mississippi", "mis*is*p*.", False),
        ("", "a*", True),
        ("", "", True),
        ("abc", "abc", True)
    ]

    for text, pattern, expected in test_cases:

        result = is_match(text, pattern)

        print("Text:", repr(text))
        print("Pattern:", repr(pattern))
        print("Match:", result)
        print("Expected:", expected)
        print()


# ============================================================
# RUN ALL PROGRAMS
# ============================================================

def run_all() -> None:
    program_146()
    program_147()
    program_148()
    program_149()
    program_150()


# ============================================================
# MAIN MENU
# ============================================================

def main() -> None:

    while True:

        print("\n" + "=" * 60)
        print("MONTH 12 - DAY 30: FINAL MASTER CHALLENGE")
        print("=" * 60)

        print("146. Median of Two Sorted Arrays")
        print("147. Burst Balloons")
        print("148. Word Ladder II")
        print("149. Minimum Cost to Connect All Points")
        print("150. Regular Expression Matching")
        print("151. Run All Programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("\nCongratulations!")
                print("You have completed the 12-month DSA journey.")
                break

            elif choice == 146:
                program_146()

            elif choice == 147:
                program_147()

            elif choice == 148:
                program_148()

            elif choice == 149:
                program_149()

            elif choice == 150:
                program_150()

            elif choice == 151:
                run_all()

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    main()
