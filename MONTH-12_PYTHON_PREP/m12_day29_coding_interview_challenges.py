
"""
MONTH 12 - DAY 29
CODING INTERVIEW CHALLENGES

Programs:
141. Trapping Rain Water
142. Longest Increasing Subsequence
143. Word Search II
144. Merge K Sorted Lists
145. N-Queens

Menu:
141-145: Individual programs
146: Run all programs
0: Exit
"""

import heapq
from typing import Optional


# ============================================================
# PROGRAM 141: TRAPPING RAIN WATER
# ============================================================

def trap(height: list[int]) -> int:
    """
    Two-pointer optimized solution.

    Time: O(N)
    Space: O(1)
    """

    if len(height) < 3:
        return 0

    left = 0
    right = len(height) - 1

    left_max = 0
    right_max = 0

    water = 0

    while left < right:

        if height[left] < height[right]:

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


def program_141() -> None:
    print("\n--- PROGRAM 141: TRAPPING RAIN WATER ---")

    test_cases = [
        ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
        ([4, 2, 0, 3, 2, 5], 9),
        ([1, 2, 3, 4], 0),
        ([], 0),
        ([3], 0)
    ]

    for height, expected in test_cases:
        result = trap(height)
        print(f"Input: {height}")
        print(f"Water trapped: {result}")
        print(f"Expected: {expected}")
        print()


# ============================================================
# PROGRAM 142: LONGEST INCREASING SUBSEQUENCE
# ============================================================

def length_of_lis(nums: list[int]) -> int:
    """
    Binary Search + Tails.

    Time: O(N log N)
    Space: O(N)
    """

    tails: list[int] = []

    for num in nums:

        left = 0
        right = len(tails)

        # Find first position containing a value >= num.
        while left < right:

            mid = (left + right) // 2

            if tails[mid] < num:
                left = mid + 1
            else:
                right = mid

        if left == len(tails):
            tails.append(num)
        else:
            tails[left] = num

    return len(tails)


def program_142() -> None:
    print("\n--- PROGRAM 142: LONGEST INCREASING SUBSEQUENCE ---")

    test_cases = [
        ([10, 9, 2, 5, 3, 7, 101, 18], 4),
        ([0, 1, 0, 3, 2, 3], 4),
        ([7, 7, 7, 7, 7], 1),
        ([], 0),
        ([1, 2, 3, 4, 5], 5)
    ]

    for nums, expected in test_cases:
        result = length_of_lis(nums)
        print(f"Input: {nums}")
        print(f"LIS length: {result}")
        print(f"Expected: {expected}")
        print()


# ============================================================
# PROGRAM 143: WORD SEARCH II
# ============================================================

class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.word: Optional[str] = None


def find_words(
    board: list[list[str]],
    words: list[str]
) -> list[str]:
    """
    Trie + DFS + Backtracking.

    Finds all dictionary words in the board.
    Each board cell can be used once per word.

    Trie storage: O(total dictionary characters)
    DFS recursion depth: O(maximum word length)
    """

    if not board or not board[0] or not words:
        return []

    rows = len(board)
    cols = len(board[0])

    # Build Trie.
    root = TrieNode()

    for word in set(words):

        if not word:
            continue

        node = root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.word = word

    result: list[str] = []

    def dfs(row: int, col: int, parent: TrieNode) -> None:

        char = board[row][col]

        if char not in parent.children:
            return

        node = parent.children[char]

        # A complete dictionary word is found.
        if node.word is not None:
            result.append(node.word)

            # Prevent duplicate results.
            node.word = None

        # Mark the current cell as visited.
        board[row][col] = "#"

        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            if (
                0 <= new_row < rows
                and 0 <= new_col < cols
                and board[new_row][new_col] != "#"
                and board[new_row][new_col] in node.children
            ):
                dfs(new_row, new_col, node)

        # Restore the original board character.
        board[row][col] = char

        # Remove exhausted Trie branches.
        if not node.children and node.word is None:
            del parent.children[char]

    for row in range(rows):

        for col in range(cols):

            if board[row][col] in root.children:
                dfs(row, col, root)

    return result


def program_143() -> None:
    print("\n--- PROGRAM 143: WORD SEARCH II ---")

    board = [
        ["o", "a", "a", "n"],
        ["e", "t", "a", "e"],
        ["i", "h", "k", "r"],
        ["i", "f", "l", "v"]
    ]

    words = [
        "oath",
        "pea",
        "eat",
        "rain"
    ]

    result = find_words(board, words)

    print("Dictionary:", words)
    print("Found words:", sorted(result))
    print("Expected: ['eat', 'oath']")

    # Edge case: empty board.
    print(
        "Empty board:",
        find_words([], ["hello"])
    )

    # Edge case: no matching word.
    print(
        "No match:",
        find_words([["a", "b"], ["c", "d"]], ["xyz"])
    )


# ============================================================
# PROGRAM 144: MERGE K SORTED LINKED LISTS
# ============================================================

class ListNode:
    def __init__(
        self,
        val: int = 0,
        next_node: Optional["ListNode"] = None
    ) -> None:
        self.val = val
        self.next = next_node


def merge_k_lists(
    lists: list[Optional[ListNode]]
) -> Optional[ListNode]:
    """
    Merge K sorted linked lists using a min heap.

    Time: O(N log K)
    Auxiliary space: O(K)

    A counter prevents Python from comparing ListNode objects
    when two nodes have equal values.
    """

    min_heap: list[tuple[int, int, ListNode]] = []

    counter = 0

    for node in lists:

        if node is not None:
            heapq.heappush(
                min_heap,
                (node.val, counter, node)
            )

            counter += 1

    dummy = ListNode()
    tail = dummy

    while min_heap:

        value, _, node = heapq.heappop(min_heap)

        tail.next = node
        tail = node

        if node.next is not None:

            next_node = node.next

            heapq.heappush(
                min_heap,
                (next_node.val, counter, next_node)
            )

            counter += 1

    tail.next = None

    return dummy.next


def create_linked_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy

    for value in values:
        tail.next = ListNode(value)
        tail = tail.next

    return dummy.next


def linked_list_to_list(
    head: Optional[ListNode]
) -> list[int]:

    result: list[int] = []

    while head is not None:
        result.append(head.val)
        head = head.next

    return result


def program_144() -> None:
    print("\n--- PROGRAM 144: MERGE K SORTED LISTS ---")

    test_cases = [
        [[1, 4, 5], [1, 3, 4], [2, 6]],
        [],
        [[], [1], [0, 2]]
    ]

    for test_case in test_cases:

        linked_lists = [
            create_linked_list(values)
            for values in test_case
        ]

        merged = merge_k_lists(linked_lists)

        print("Input lists:", test_case)
        print("Merged list:", linked_list_to_list(merged))
        print()


# ============================================================
# PROGRAM 145: N-QUEENS
# ============================================================

def solve_n_queens(n: int) -> list[list[str]]:
    """
    Backtracking with column and diagonal tracking.

    Time: O(N!) upper bound
    Auxiliary space: O(N), excluding output.
    """

    if n < 0:
        raise ValueError("N cannot be negative.")

    if n == 0:
        return []

    result: list[list[str]] = []

    board = [["."] * n for _ in range(n)]

    occupied_columns: set[int] = set()
    occupied_main_diagonals: set[int] = set()
    occupied_anti_diagonals: set[int] = set()

    def backtrack(row: int) -> None:

        if row == n:

            arrangement = [
                "".join(board_row)
                for board_row in board
            ]

            result.append(arrangement)
            return

        for col in range(n):

            main_diagonal = row - col
            anti_diagonal = row + col

            if (
                col in occupied_columns
                or main_diagonal in occupied_main_diagonals
                or anti_diagonal in occupied_anti_diagonals
            ):
                continue

            # Place queen.
            board[row][col] = "Q"

            occupied_columns.add(col)
            occupied_main_diagonals.add(main_diagonal)
            occupied_anti_diagonals.add(anti_diagonal)

            backtrack(row + 1)

            # Backtrack: remove queen.
            board[row][col] = "."

            occupied_columns.remove(col)
            occupied_main_diagonals.remove(main_diagonal)
            occupied_anti_diagonals.remove(anti_diagonal)

    backtrack(0)

    return result


def program_145() -> None:
    print("\n--- PROGRAM 145: N-QUEENS ---")

    test_cases = [1, 2, 3, 4]

    for n in test_cases:

        solutions = solve_n_queens(n)

        print(f"\nN = {n}")
        print("Number of solutions:", len(solutions))

        for index, solution in enumerate(solutions, start=1):

            print(f"Solution {index}:")

            for row in solution:
                print(row)

            print()


# ============================================================
# RUN ALL PROGRAMS
# ============================================================

def run_all() -> None:

    program_141()
    program_142()
    program_143()
    program_144()
    program_145()


# ============================================================
# MAIN MENU
# ============================================================

def main() -> None:

    while True:

        print("\n" + "=" * 55)
        print("MONTH 12 - DAY 29: CODING INTERVIEW CHALLENGES")
        print("=" * 55)

        print("141. Trapping Rain Water")
        print("142. Longest Increasing Subsequence")
        print("143. Word Search II")
        print("144. Merge K Sorted Lists")
        print("145. N-Queens")
        print("146. Run All Programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:
                print("Day 29 practice completed!")
                break

            elif choice == 141:
                program_141()

            elif choice == 142:
                program_142()

            elif choice == 143:
                program_143()

            elif choice == 144:
                program_144()

            elif choice == 145:
                program_145()

            elif choice == 146:
                run_all()

            else:
                print("Invalid choice. Try again.")

        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    main()
