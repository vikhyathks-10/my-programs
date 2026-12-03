
from typing import List


# ---------------------------------------------------------
# PROGRAM 11: LONGEST INCREASING SUBSEQUENCE - O(N^2)
# ---------------------------------------------------------

def longest_increasing_subsequence(numbers: List[int]) -> int:
    """
    Returns the length of the longest strictly increasing
    subsequence using dynamic programming.
    """
    n = len(numbers)

    if n == 0:
        return 0

    dp = [1] * n

    for i in range(n):
        for j in range(i):
            if numbers[j] < numbers[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)


# ---------------------------------------------------------
# PROGRAM 12: LONGEST INCREASING SUBSEQUENCE - O(N LOG N)
# ---------------------------------------------------------

def longest_increasing_subsequence_binary_search(
    numbers: List[int]
) -> int:
    """
    Returns LIS length using binary search and a tails array.

    tails[i] stores the smallest possible ending value
    of an increasing subsequence of length i + 1.
    """
    tails: List[int] = []

    for number in numbers:
        left = 0
        right = len(tails)

        while left < right:
            mid = (left + right) // 2

            if tails[mid] < number:
                left = mid + 1
            else:
                right = mid

        if left == len(tails):
            tails.append(number)
        else:
            tails[left] = number

    return len(tails)


# ---------------------------------------------------------
# PROGRAM 13: LARGEST DIVISIBLE SUBSET
# ---------------------------------------------------------

def largest_divisible_subset(numbers: List[int]) -> List[int]:
    """
    Returns one largest divisible subset.

    For every pair a, b in the result, either a divides b
    or b divides a.

    Assumes all input numbers are positive integers.
    """
    if not numbers:
        return []

    if any(number <= 0 for number in numbers):
        raise ValueError("All numbers must be positive integers.")

    numbers = sorted(numbers)
    n = len(numbers)

    dp = [1] * n
    parent = [-1] * n

    for i in range(n):
        for j in range(i):
            if numbers[i] % numbers[j] == 0:
                if dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
                    parent[i] = j

    max_index = max(range(n), key=lambda index: dp[index])

    result: List[int] = []
    current = max_index

    while current != -1:
        result.append(numbers[current])
        current = parent[current]

    result.reverse()
    return result


# ---------------------------------------------------------
# PROGRAM 14: LONGEST STRING CHAIN
# ---------------------------------------------------------

def longest_string_chain(words: List[str]) -> int:
    """
    Returns the length of the longest string chain.

    A word is a predecessor if removing exactly one
    character from the longer word produces the shorter word.
    """
    if not words:
        return 0

    words = sorted(words, key=len)

    dp = {}
    answer = 1

    for word in words:
        dp[word] = 1

        for i in range(len(word)):
            predecessor = word[:i] + word[i + 1:]

            if predecessor in dp:
                dp[word] = max(dp[word], dp[predecessor] + 1)

        answer = max(answer, dp[word])

    return answer


# ---------------------------------------------------------
# PROGRAM 15: LONGEST BITONIC SUBSEQUENCE
# ---------------------------------------------------------

def longest_bitonic_subsequence(numbers: List[int]) -> int:
    """
    Returns the length of the longest subsequence that
    strictly increases and then strictly decreases.

    Both increasing and decreasing parts must be non-empty.
    A purely increasing or purely decreasing sequence
    is not considered bitonic.
    """
    n = len(numbers)

    if n < 3:
        return 0

    increasing = [1] * n
    decreasing = [1] * n

    # Longest increasing subsequence ending at each index.
    for i in range(n):
        for j in range(i):
            if numbers[j] < numbers[i]:
                increasing[i] = max(
                    increasing[i],
                    increasing[j] + 1
                )

    # Longest decreasing subsequence starting at each index.
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if numbers[j] < numbers[i]:
                decreasing[i] = max(
                    decreasing[i],
                    decreasing[j] + 1
                )

    answer = 0

    # Combine both parts, counting the peak only once.
    for i in range(n):
        if increasing[i] > 1 and decreasing[i] > 1:
            answer = max(
                answer,
                increasing[i] + decreasing[i] - 1
            )

    return answer


# ---------------------------------------------------------
# SAMPLE EXECUTION FOR ALL FIVE PROGRAMS
# ---------------------------------------------------------

def run_all() -> None:
    print("\n========== PROGRAM 11 ==========")
    numbers = [10, 9, 2, 5, 3, 7, 101, 18]
    print("Array:", numbers)
    print("LIS length:", longest_increasing_subsequence(numbers))

    print("\n========== PROGRAM 12 ==========")
    print("Array:", numbers)
    print(
        "LIS length using Binary Search:",
        longest_increasing_subsequence_binary_search(numbers)
    )

    print("\n========== PROGRAM 13 ==========")
    numbers = [1, 2, 4, 8]
    print("Array:", numbers)
    print("Largest Divisible Subset:", largest_divisible_subset(numbers))

    print("\n========== PROGRAM 14 ==========")
    words = ["a", "b", "ba", "bca", "bda", "bdca"]
    print("Words:", words)
    print("Longest String Chain:", longest_string_chain(words))

    print("\n========== PROGRAM 15 ==========")
    numbers = [1, 11, 2, 10, 4, 5, 2, 1]
    print("Array:", numbers)
    print(
        "Longest Bitonic Subsequence:",
        longest_bitonic_subsequence(numbers)
    )


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def main() -> None:
    while True:
        print("\n======================================")
        print(" MONTH 12 - DAY 3: SUBSEQUENCE DP")
        print("======================================")
        print("11. Longest Increasing Subsequence")
        print("12. LIS using Binary Search")
        print("13. Largest Divisible Subset")
        print("14. Longest String Chain")
        print("15. Longest Bitonic Subsequence")
        print("16. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "11":
            numbers = [10, 9, 2, 5, 3, 7, 101, 18]
            print("Array:", numbers)
            print("LIS length:", longest_increasing_subsequence(numbers))

        elif choice == "12":
            numbers = [10, 9, 2, 5, 3, 7, 101, 18]
            print("Array:", numbers)
            print(
                "LIS length:",
                longest_increasing_subsequence_binary_search(numbers)
            )

        elif choice == "13":
            numbers = [1, 2, 4, 8]
            print("Array:", numbers)
            print("Largest Divisible Subset:", largest_divisible_subset(numbers))

        elif choice == "14":
            words = ["a", "b", "ba", "bca", "bda", "bdca"]
            print("Words:", words)
            print("Longest String Chain:", longest_string_chain(words))

        elif choice == "15":
            numbers = [1, 11, 2, 10, 4, 5, 2, 1]
            print("Array:", numbers)
            print(
                "Longest Bitonic Subsequence:",
                longest_bitonic_subsequence(numbers)
            )

        elif choice == "16":
            run_all()

        elif choice == "0":
            print("Exiting Day 3. Keep practising!")
            break

        else:
            print("Invalid choice. Please enter 11–16 or 0.")


if __name__ == "__main__":
    main()
