
"""
MONTH 12 - DAY 16
ADVANCED GRAPH CONNECTIVITY

76. Minimum Number of Vertices to Reach All Nodes
77. Redundant Connection II
78. Most Stones Removed with Same Row or Column
79. Making a Large Island
80. Number of Islands II
"""

from typing import Dict, Hashable, List, Set, Tuple


# ---------------------------------------------------------
# DISJOINT SET UNION (DSU) CLASS
# ---------------------------------------------------------

class DisjointSet:

    def __init__(self) -> None:
        self.parent: Dict[Hashable, Hashable] = {}
        self.size: Dict[Hashable, int] = {}
        self.components = 0

    def add(self, node: Hashable) -> None:

        if node not in self.parent:
            self.parent[node] = node
            self.size[node] = 1
            self.components += 1

    def find(self, node: Hashable) -> Hashable:

        if node not in self.parent:
            raise KeyError(f"Node {node} is not in the DSU.")

        # Path compression.
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])

        return self.parent[node]

    def union(self, first: Hashable, second: Hashable) -> bool:

        root_first = self.find(first)
        root_second = self.find(second)

        if root_first == root_second:
            return False

        # Union by size.
        if self.size[root_first] < self.size[root_second]:
            root_first, root_second = root_second, root_first

        self.parent[root_second] = root_first
        self.size[root_first] += self.size[root_second]

        self.components -= 1

        return True

    def get_size(self, node: Hashable) -> int:
        return self.size[self.find(node)]


# ---------------------------------------------------------
# PROGRAM 76:
# MINIMUM NUMBER OF VERTICES TO REACH ALL NODES
# ---------------------------------------------------------

def find_smallest_set_of_vertices(
    n: int,
    edges: List[Tuple[int, int]]
) -> List[int]:

    if n < 0:
        raise ValueError("Number of vertices cannot be negative.")

    # Calculate indegree of every vertex.
    indegree: List[int] = [0] * n

    for u, v in edges:

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Edge contains an invalid vertex.")

        indegree[v] += 1

    # Every vertex with indegree zero must be selected.
    answer = [
        vertex
        for vertex in range(n)
        if indegree[vertex] == 0
    ]

    return answer


# ---------------------------------------------------------
# PROGRAM 77:
# REDUNDANT CONNECTION II
# ---------------------------------------------------------

def redundant_directed_connection(
    edges: List[Tuple[int, int]]
) -> List[int]:

    n = len(edges)

    if n == 0:
        return []

    # The standard problem uses vertices numbered 1 to n.
    # Internally, DSU uses those labels directly.
    parent = list(range(n + 1))

    first_parent_edge = -1
    second_parent_edge = -1

    # Step 1: Detect whether a node has two parents.
    for i, (u, v) in enumerate(edges):

        if not (1 <= u <= n and 1 <= v <= n):
            raise ValueError("Vertices must be numbered from 1 to n.")

        if parent[v] != v:

            first_parent_edge = parent[v]
            second_parent_edge = i

        else:
            parent[v] = u

    # Step 2: DSU cycle detection.
    dsu = DisjointSet()

    for node in range(1, n + 1):
        dsu.add(node)

    for i, (u, v) in enumerate(edges):

        # Temporarily skip the second incoming edge.
        if i == second_parent_edge:
            continue

        # A failed union means adding this edge creates a cycle.
        if not dsu.union(u, v):

            # If there was a two-parent conflict,
            # remove the earlier incoming edge.
            if first_parent_edge != -1:
                return list(edges[first_parent_edge])

            # Otherwise remove the cycle-forming edge.
            return [u, v]

    # No cycle after excluding the second parent edge.
    # Therefore, remove the second incoming edge.
    if second_parent_edge != -1:
        return list(edges[second_parent_edge])

    return []


# ---------------------------------------------------------
# PROGRAM 78:
# MOST STONES REMOVED WITH SAME ROW OR COLUMN
# ---------------------------------------------------------

def remove_stones(stones: List[Tuple[int, int]]) -> int:

    if not stones:
        return 0

    dsu = DisjointSet()

    for row, column in stones:

        # Use separate namespaces for rows and columns.
        row_node = ("row", row)
        column_node = ("column", column)

        dsu.add(row_node)
        dsu.add(column_node)

        dsu.union(row_node, column_node)

    # Every connected component must retain one stone.
    return len(stones) - dsu.components


# ---------------------------------------------------------
# PROGRAM 79:
# MAKING A LARGE ISLAND
# ---------------------------------------------------------

def largest_island(grid: List[List[int]]) -> int:

    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    columns = len(grid[0])

    if any(len(row) != columns for row in grid):
        raise ValueError("Grid must be rectangular.")

    if any(
        cell not in (0, 1)
        for row in grid
        for cell in row
    ):
        raise ValueError("Grid cells must be either 0 or 1.")

    dsu = DisjointSet()

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    # Step 1: Add every land cell to DSU.
    for r in range(rows):
        for c in range(columns):

            if grid[r][c] == 1:
                node = r * columns + c
                dsu.add(node)

    # Step 2: Merge adjacent land cells.
    for r in range(rows):
        for c in range(columns):

            if grid[r][c] == 0:
                continue

            current = r * columns + c

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < columns
                    and grid[nr][nc] == 1
                ):

                    neighbour = nr * columns + nc
                    dsu.union(current, neighbour)

    # Step 3: Find the largest existing island.
    largest = max(
        (dsu.size[root]
         for root in dsu.parent
         if dsu.parent[root] == root),
        default=0
    )

    # Step 4: Try changing each water cell into land.
    for r in range(rows):
        for c in range(columns):

            if grid[r][c] == 1:
                continue

            neighbouring_roots: Set[Hashable] = set()

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < columns
                    and grid[nr][nc] == 1
                ):

                    neighbour = nr * columns + nc

                    neighbouring_roots.add(
                        dsu.find(neighbour)
                    )

            # New island size = one new land cell
            # plus the sizes of distinct neighbouring islands.
            current_size = 1

            for root in neighbouring_roots:
                current_size += dsu.size[root]

            largest = max(largest, current_size)

    # If the grid was entirely land, return its total size.
    return largest


# ---------------------------------------------------------
# PROGRAM 80:
# NUMBER OF ISLANDS II
# ---------------------------------------------------------

def number_of_islands_ii(
    rows: int,
    columns: int,
    positions: List[Tuple[int, int]]
) -> List[int]:

    if rows <= 0 or columns <= 0:
        raise ValueError("Grid dimensions must be positive.")

    dsu = DisjointSet()

    # Track cells that have already become land.
    land: Set[int] = set()

    island_count = 0
    answer: List[int] = []

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for r, c in positions:

        if not (0 <= r < rows and 0 <= c < columns):
            raise ValueError("Land operation is outside the grid.")

        current = r * columns + c

        # If already land, island count does not change.
        if current in land:
            answer.append(island_count)
            continue

        # Step 1: Convert water into land.
        land.add(current)
        dsu.add(current)

        island_count += 1

        # Step 2: Merge with neighbouring land cells.
        for dr, dc in directions:

            nr = r + dr
            nc = c + dc

            if (
                0 <= nr < rows
                and 0 <= nc < columns
            ):

                neighbour = nr * columns + nc

                if neighbour in land:

                    # Decrease island count only when
                    # two separate components are merged.
                    if dsu.union(current, neighbour):
                        island_count -= 1

        answer.append(island_count)

    return answer


# ---------------------------------------------------------
# SAMPLE EXECUTION FUNCTIONS
# ---------------------------------------------------------

def program_76() -> None:

    print("\nPROGRAM 76: MINIMUM NUMBER OF VERTICES")

    n = 6

    edges = [
        (0, 1),
        (0, 2),
        (2, 5),
        (3, 4),
        (4, 2)
    ]

    result = find_smallest_set_of_vertices(n, edges)

    print("Number of vertices:", n)
    print("Directed edges:", edges)
    print("Minimum starting vertices:", result)


def program_77() -> None:

    print("\nPROGRAM 77: REDUNDANT CONNECTION II")

    edges = [
        (1, 2),
        (1, 3),
        (2, 3)
    ]

    result = redundant_directed_connection(edges)

    print("Directed edges:", edges)
    print("Edge to remove:", result)


def program_78() -> None:

    print("\nPROGRAM 78: MOST STONES REMOVED")

    stones = [
        (0, 0),
        (0, 1),
        (1, 0),
        (1, 2),
        (2, 1),
        (2, 2)
    ]

    result = remove_stones(stones)

    print("Stones:", stones)
    print("Maximum stones removable:", result)


def program_79() -> None:

    print("\nPROGRAM 79: MAKING A LARGE ISLAND")

    grid = [
        [1, 0],
        [0, 1]
    ]

    result = largest_island(grid)

    print("Grid:")
    for row in grid:
        print(row)

    print("Largest possible island:", result)


def program_80() -> None:

    print("\nPROGRAM 80: NUMBER OF ISLANDS II")

    rows = 3
    columns = 3

    positions = [
        (0, 0),
        (0, 1),
        (1, 2),
        (2, 1),
        (1, 1)
    ]

    result = number_of_islands_ii(
        rows, columns, positions
    )

    print("Grid dimensions:", rows, "x", columns)
    print("Land additions:", positions)
    print("Island counts after each operation:", result)


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------

def main() -> None:

    programs = {
        76: program_76,
        77: program_77,
        78: program_78,
        79: program_79,
        80: program_80
    }

    while True:

        print("\n" + "=" * 60)
        print("MONTH 12 - DAY 16: ADVANCED GRAPH CONNECTIVITY")
        print("=" * 60)

        print("76. Minimum Number of Vertices to Reach All Nodes")
        print("77. Redundant Connection II")
        print("78. Most Stones Removed with Same Row or Column")
        print("79. Making a Large Island")
        print("80. Number of Islands II")
        print("81. Run All Programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            print("Exiting Day 16 programs. Keep practising!")
            break

        elif choice == 81:

            for program in programs.values():
                program()

        elif choice in programs:

            programs[choice]()

        else:
            print("Invalid choice. Select 76-81 or 0.")


if __name__ == "__main__":
    main()
