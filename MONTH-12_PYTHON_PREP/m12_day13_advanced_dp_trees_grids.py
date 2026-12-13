
from __future__ import annotations

from typing import List, Optional


# --------------------------------------------------
# TREE NODE CLASS
# --------------------------------------------------

class TreeNode:

    def __init__(
        self,
        value: int,
        left: Optional[TreeNode] = None,
        right: Optional[TreeNode] = None
    ) -> None:

        self.val = value
        self.left = left
        self.right = right


# --------------------------------------------------
# 61. UNIQUE BINARY SEARCH TREES
# COUNT STRUCTURALLY UNIQUE BSTs
# --------------------------------------------------

def num_trees(n: int) -> int:

    if n < 0:
        raise ValueError("Number of nodes cannot be negative.")

    # dp[i] = number of unique BSTs using i nodes.
    dp = [0] * (n + 1)

    # Empty tree has one possible structure.
    dp[0] = 1

    for nodes in range(1, n + 1):

        for root in range(1, nodes + 1):

            left_nodes = root - 1
            right_nodes = nodes - root

            dp[nodes] += (
                dp[left_nodes] * dp[right_nodes]
            )

    return dp[n]


# --------------------------------------------------
# 62. UNIQUE BINARY SEARCH TREES II
# GENERATE ALL UNIQUE BSTs
# --------------------------------------------------

def generate_trees(n: int) -> List[Optional[TreeNode]]:

    if n <= 0:
        return []

    def build_trees(
        start: int,
        end: int
    ) -> List[Optional[TreeNode]]:

        if start > end:
            return [None]

        result: List[Optional[TreeNode]] = []

        # Try every value as the root.
        for root_value in range(start, end + 1):

            left_trees = build_trees(
                start,
                root_value - 1
            )

            right_trees = build_trees(
                root_value + 1,
                end
            )

            # Combine every possible left and right subtree.
            for left_tree in left_trees:

                for right_tree in right_trees:

                    root = TreeNode(
                        root_value,
                        left_tree,
                        right_tree
                    )

                    result.append(root)

        return result

    return build_trees(1, n)


def serialize_tree(root: Optional[TreeNode]) -> List[Optional[int]]:
    """
    Convert a tree into level-order representation.
    Missing children are represented by None.
    """

    if root is None:
        return []

    result: List[Optional[int]] = []
    queue: List[Optional[TreeNode]] = [root]

    index = 0

    while index < len(queue):

        node = queue[index]
        index += 1

        if node is None:
            result.append(None)
            continue

        result.append(node.val)

        queue.append(node.left)
        queue.append(node.right)

    # Remove unnecessary trailing None values.
    while result and result[-1] is None:
        result.pop()

    return result


# --------------------------------------------------
# 63. BINARY TREE MAXIMUM PATH SUM
# --------------------------------------------------

def max_path_sum(root: Optional[TreeNode]) -> int:

    if root is None:
        raise ValueError("Tree must contain at least one node.")

    # A very small initial value handles all-negative trees.
    maximum_sum = -(10**30)

    def calculate_gain(node: Optional[TreeNode]) -> int:

        nonlocal maximum_sum

        if node is None:
            return 0

        # Ignore negative contributions from child paths.
        left_gain = max(
            0,
            calculate_gain(node.left)
        )

        right_gain = max(
            0,
            calculate_gain(node.right)
        )

        # Best path passing through the current node.
        current_path_sum = (
            node.val + left_gain + right_gain
        )

        maximum_sum = max(
            maximum_sum,
            current_path_sum
        )

        # Return only one branch to the parent.
        return node.val + max(
            left_gain,
            right_gain
        )

    calculate_gain(root)

    return maximum_sum


# --------------------------------------------------
# 64. DUNGEON GAME
# MINIMUM INITIAL HEALTH
# --------------------------------------------------

def calculate_minimum_health(
    dungeon: List[List[int]]
) -> int:

    if not dungeon or not dungeon[0]:
        raise ValueError("Dungeon grid cannot be empty.")

    rows = len(dungeon)
    cols = len(dungeon[0])

    if any(len(row) != cols for row in dungeon):
        raise ValueError("Dungeon must be rectangular.")

    # dp[i][j] = minimum health needed before entering cell (i, j).
    dp = [
        [0] * (cols + 1)
        for _ in range(rows + 1)
    ]

    INF = 10**30

    # Set impossible boundary cells to infinity.
    for i in range(rows + 1):
        dp[i][cols] = INF

    for j in range(cols + 1):
        dp[rows][j] = INF

    # Destination requires at least 1 health after entering it.
    dp[rows - 1][cols] = 1
    dp[rows][cols - 1] = 1

    # Process the dungeon backwards.
    for i in range(rows - 1, -1, -1):

        for j in range(cols - 1, -1, -1):

            next_health = min(
                dp[i + 1][j],
                dp[i][j + 1]
            )

            required_health = (
                next_health - dungeon[i][j]
            )

            dp[i][j] = max(
                1,
                required_health
            )

    return dp[0][0]


# --------------------------------------------------
# 65. CHERRY PICKUP
# TWO COORDINATED TRIPS
# --------------------------------------------------

def cherry_pickup(grid: List[List[int]]) -> int:

    if not grid or not grid[0]:
        raise ValueError("Grid cannot be empty.")

    rows = len(grid)
    cols = len(grid[0])

    if any(len(row) != cols for row in grid):
        raise ValueError("Grid must be rectangular.")

    if any(
        cell not in (-1, 0, 1)
        for row in grid
        for cell in row
    ):
        raise ValueError("Grid cells must be -1, 0 or 1.")

    # If the starting or ending cell is blocked,
    # no valid trip is possible.
    if grid[0][0] == -1 or grid[rows - 1][cols - 1] == -1:
        return 0

    NEG_INF = -(10**30)

    # Both travellers move simultaneously.
    # At each step, their column is determined by:
    # column = step - row.
    #
    # dp[row1][row2] = maximum cherries collected
    # when both travellers are at their respective rows
    # at the current shared step.

    dp = [
        [NEG_INF] * rows
        for _ in range(rows)
    ]

    dp[0][0] = grid[0][0]

    total_steps = rows + cols - 2

    for step in range(1, total_steps + 1):

        current_dp = [
            [NEG_INF] * rows
            for _ in range(rows)
        ]

        # Valid row positions at this step.
        min_row = max(0, step - (cols - 1))
        max_row = min(rows - 1, step)

        for row1 in range(min_row, max_row + 1):

            col1 = step - row1

            if grid[row1][col1] == -1:
                continue

            for row2 in range(min_row, max_row + 1):

                col2 = step - row2

                if grid[row2][col2] == -1:
                    continue

                # Each traveller could have moved:
                # Down (previous row = current row - 1)
                # or Right (previous row = current row).

                best_previous = NEG_INF

                for previous_row1 in (
                    row1 - 1,
                    row1
                ):

                    for previous_row2 in (
                        row2 - 1,
                        row2
                    ):

                        if (
                            0 <= previous_row1 < rows
                            and 0 <= previous_row2 < rows
                        ):

                            best_previous = max(
                                best_previous,
                                dp[previous_row1][previous_row2]
                            )

                if best_previous == NEG_INF:
                    continue

                cherries = best_previous + grid[row1][col1]

                # Do not count the same cell twice.
                if row1 != row2:
                    cherries += grid[row2][col2]

                current_dp[row1][row2] = max(
                    current_dp[row1][row2],
                    cherries
                )

        dp = current_dp

    return max(0, dp[rows - 1][rows - 1])


# --------------------------------------------------
# RUN ALL FIVE PROGRAMS
# --------------------------------------------------

def run_all() -> None:

    print("\n61. Unique Binary Search Trees")

    n = 3

    print("Number of Nodes:", n)
    print("Number of Unique BSTs:", num_trees(n))

    print("\n62. Unique Binary Search Trees II")

    n = 3
    trees = generate_trees(n)

    print("Number of Nodes:", n)
    print("Generated BSTs:", len(trees))

    for index, tree in enumerate(trees, start=1):
        print(
            f"Tree {index}:",
            serialize_tree(tree)
        )

    print("\n63. Binary Tree Maximum Path Sum")

    root = TreeNode(-10)

    root.left = TreeNode(9)
    root.right = TreeNode(20)

    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    print("Maximum Path Sum:", max_path_sum(root))

    print("\n64. Dungeon Game")

    dungeon = [
        [-2, -3, 3],
        [-5, -10, 1],
        [10, 30, -5]
    ]

    print("Dungeon:")

    for row in dungeon:
        print(row)

    print(
        "Minimum Initial Health:",
        calculate_minimum_health(dungeon)
    )

    print("\n65. Cherry Pickup")

    grid = [
        [0, 1, -1],
        [1, 0, -1],
        [1, 1, 1]
    ]

    print("Grid:")

    for row in grid:
        print(row)

    print(
        "Maximum Cherries:",
        cherry_pickup(grid)
    )


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main() -> None:

    while True:

        print("\n========== MONTH 12 DAY 13 ==========")
        print("61. Unique Binary Search Trees")
        print("62. Generate Unique Binary Search Trees")
        print("63. Binary Tree Maximum Path Sum")
        print("64. Dungeon Game")
        print("65. Cherry Pickup")
        print("66. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "61":

            n = int(input("Enter number of nodes: "))

            print(
                "Number of Unique BSTs:",
                num_trees(n)
            )

        elif choice == "62":

            n = int(input("Enter number of nodes: "))

            trees = generate_trees(n)

            print("Total Unique BSTs:", len(trees))

            for index, tree in enumerate(trees, start=1):

                print(
                    f"Tree {index}:",
                    serialize_tree(tree)
                )

        elif choice == "63":

            print("Create the binary tree.")

            root_value = int(input("Enter root value: "))
            root = TreeNode(root_value)

            left_value = input(
                "Enter left child value (or x for None): "
            ).strip()

            right_value = input(
                "Enter right child value (or x for None): "
            ).strip()

            if left_value.lower() != "x":
                root.left = TreeNode(int(left_value))

            if right_value.lower() != "x":
                root.right = TreeNode(int(right_value))

            print(
                "Maximum Path Sum:",
                max_path_sum(root)
            )

            print(
                "Note: Interactive input creates a root "
                "with up to two children. Use the function "
                "directly for larger trees."
            )

        elif choice == "64":

            rows = int(input("Enter number of rows: "))
            cols = int(input("Enter number of columns: "))

            print("Enter dungeon rows:")

            dungeon = []

            for _ in range(rows):

                row = list(map(
                    int,
                    input().split()
                ))

                if len(row) != cols:
                    raise ValueError("Incorrect number of columns.")

                dungeon.append(row)

            print(
                "Minimum Initial Health:",
                calculate_minimum_health(dungeon)
            )

        elif choice == "65":

            rows = int(input("Enter number of rows: "))
            cols = int(input("Enter number of columns: "))

            print("Enter grid rows (-1, 0 or 1):")

            grid = []

            for _ in range(rows):

                row = list(map(
                    int,
                    input().split()
                ))

                if len(row) != cols:
                    raise ValueError("Incorrect number of columns.")

                grid.append(row)

            print(
                "Maximum Cherries:",
                cherry_pickup(grid)
            )

        elif choice == "66":
            run_all()

        elif choice == "0":
            print("Exiting Month 12 Day 13. Keep practising!")
            break

        else:
            print("Invalid choice. Please select 0 or 61–66.")


if __name__ == "__main__":
    main()
