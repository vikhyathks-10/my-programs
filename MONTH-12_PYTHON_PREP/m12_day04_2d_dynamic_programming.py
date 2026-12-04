
from typing import List


# ---------------------------------------------------------
# PROGRAM 16: UNIQUE PATHS
# ---------------------------------------------------------

def unique_paths(rows: int, cols: int) -> int:
    """
    Counts paths from top-left to bottom-right.
    Allowed movements: right and down.
    """
    if rows <= 0 or cols <= 0:
        return 0

    dp = [[0] * cols for _ in range(rows)]

    # First row and first column have exactly one path.
    for i in range(rows):
        dp[i][0] = 1

    for j in range(cols):
        dp[0][j] = 1

    for i in range(1, rows):
        for j in range(1, cols):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    return dp[rows - 1][cols - 1]


# ---------------------------------------------------------
# PROGRAM 17: UNIQUE PATHS II (WITH OBSTACLES)
# ---------------------------------------------------------

def unique_paths_with_obstacles(grid: List[List[int]]) -> int:
    """
    Counts valid paths in a grid containing obstacles.

    0 = free cell
    1 = obstacle
    """
    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    if any(len(row) != cols for row in grid):
        raise ValueError("Grid must be rectangular.")

    if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
        return 0

    dp = [[0] * cols for _ in range(rows)]
    dp[0][0] = 1

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1:
                dp[i][j] = 0
                continue

            if i > 0:
                dp[i][j] += dp[i - 1][j]

            if j > 0:
                dp[i][j] += dp[i][j - 1]

    return dp[rows - 1][cols - 1]


# ---------------------------------------------------------
# PROGRAM 18: MINIMUM PATH SUM
# ---------------------------------------------------------

def minimum_path_sum(grid: List[List[int]]) -> int:
    """
    Finds the minimum path sum from top-left to bottom-right.
    Allowed movements: right and down.
    """
    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    if any(len(row) != cols for row in grid):
        raise ValueError("Grid must be rectangular.")

    dp = [[0] * cols for _ in range(rows)]
    dp[0][0] = grid[0][0]

    # First column: only movement down is possible.
    for i in range(1, rows):
        dp[i][0] = dp[i - 1][0] + grid[i][0]

    # First row: only movement right is possible.
    for j in range(1, cols):
        dp[0][j] = dp[0][j - 1] + grid[0][j]

    for i in range(1, rows):
        for j in range(1, cols):
            dp[i][j] = grid[i][j] + min(
                dp[i - 1][j],
                dp[i][j - 1]
            )

    return dp[rows - 1][cols - 1]


# ---------------------------------------------------------
# PROGRAM 19: TRIANGLE MINIMUM PATH SUM
# ---------------------------------------------------------

def triangle_minimum_path_sum(triangle: List[List[int]]) -> int:
    """
    Finds the minimum path sum from the top to the bottom
    of a triangular array.

    From position j in a row, the next position can be
    j or j + 1 in the following row.
    """
    if not triangle:
        return 0

    for i, row in enumerate(triangle):
        if len(row) != i + 1:
            raise ValueError("Invalid triangular array.")

    # Start with the last row.
    dp = triangle[-1].copy()

    # Work upwards, choosing the cheaper child.
    for i in range(len(triangle) - 2, -1, -1):
        for j in range(len(triangle[i])):
            dp[j] = triangle[i][j] + min(
                dp[j],
                dp[j + 1]
            )

    return dp[0]


# ---------------------------------------------------------
# PROGRAM 20: MAXIMUM FALLING PATH SUM
# ---------------------------------------------------------

def maximum_falling_path_sum(matrix: List[List[int]]) -> int:
    """
    Finds the maximum falling path sum from the first row
    to the last row.

    Allowed movements from (i, j):
        1. Down       -> (i + 1, j)
        2. Down-left  -> (i + 1, j - 1)
        3. Down-right -> (i + 1, j + 1)
    """
    if not matrix or not matrix[0]:
        return 0

    rows = len(matrix)
    cols = len(matrix[0])

    if any(len(row) != cols for row in matrix):
        raise ValueError("Matrix must be rectangular.")

    # Initially, each cell in the first row is a path.
    dp = matrix[0].copy()

    for i in range(1, rows):
        current = [0] * cols

        for j in range(cols):
            best_previous = dp[j]

            if j > 0:
                best_previous = max(
                    best_previous,
                    dp[j - 1]
                )

            if j < cols - 1:
                best_previous = max(
                    best_previous,
                    dp[j + 1]
                )

            current[j] = matrix[i][j] + best_previous

        dp = current

    return max(dp)


# ---------------------------------------------------------
# RUN ALL FIVE PROGRAMS
# ---------------------------------------------------------

def run_all() -> None:
    print("\n========== PROGRAM 16 ==========")
    print("Grid size: 3 x 3")
    print("Unique paths:", unique_paths(3, 3))

    print("\n========== PROGRAM 17 ==========")
    obstacle_grid = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]
    print("Obstacle grid:")
    for row in obstacle_grid:
        print(row)
    print("Unique valid paths:", unique_paths_with_obstacles(obstacle_grid))

    print("\n========== PROGRAM 18 ==========")
    cost_grid = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1]
    ]
    print("Cost grid:")
    for row in cost_grid:
        print(row)
    print("Minimum path sum:", minimum_path_sum(cost_grid))

    print("\n========== PROGRAM 19 ==========")
    triangle = [
        [2],
        [3, 4],
        [6, 5, 7],
        [4, 1, 8, 3]
    ]
    print("Triangle:")
    for row in triangle:
        print(row)
    print("Triangle minimum path sum:", triangle_minimum_path_sum(triangle))

    print("\n========== PROGRAM 20 ==========")
    matrix = [
        [1, 2, 10, 4],
        [100, 3, 2, 1],
        [1, 1, 20, 2],
        [1, 2, 3, 4]
    ]
    print("Matrix:")
    for row in matrix:
        print(row)
    print("Maximum falling path sum:", maximum_falling_path_sum(matrix))


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def main() -> None:
    while True:
        print("\n======================================")
        print(" MONTH 12 - DAY 4: 2D DYNAMIC PROGRAMMING")
        print("======================================")
        print("16. Unique Paths")
        print("17. Unique Paths II")
        print("18. Minimum Path Sum")
        print("19. Triangle Minimum Path Sum")
        print("20. Maximum Falling Path Sum")
        print("21. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "16":
            print("Grid: 3 x 3")
            print("Unique paths:", unique_paths(3, 3))

        elif choice == "17":
            grid = [
                [0, 0, 0],
                [0, 1, 0],
                [0, 0, 0]
            ]
            print("Grid:")
            for row in grid:
                print(row)
            print("Unique paths:", unique_paths_with_obstacles(grid))

        elif choice == "18":
            grid = [
                [1, 3, 1],
                [1, 5, 1],
                [4, 2, 1]
            ]
            print("Grid:")
            for row in grid:
                print(row)
            print("Minimum path sum:", minimum_path_sum(grid))

        elif choice == "19":
            triangle = [
                [2],
                [3, 4],
                [6, 5, 7],
                [4, 1, 8, 3]
            ]
            print("Triangle:")
            for row in triangle:
                print(row)
            print("Minimum path sum:", triangle_minimum_path_sum(triangle))

        elif choice == "20":
            matrix = [
                [1, 2, 10, 4],
                [100, 3, 2, 1],
                [1, 1, 20, 2],
                [1, 2, 3, 4]
            ]
            print("Matrix:")
            for row in matrix:
                print(row)
            print("Maximum falling path sum:", maximum_falling_path_sum(matrix))

        elif choice == "21":
            run_all()

        elif choice == "0":
            print("Exiting Day 4. Keep practising!")
            break

        else:
            print("Invalid choice. Please enter 16–21 or 0.")


if __name__ == "__main__":
    main()
