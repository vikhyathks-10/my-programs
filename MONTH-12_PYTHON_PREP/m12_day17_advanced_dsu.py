
"""
MONTH 12 - DAY 17
ADVANCED DISJOINT SET UNION

81. Accounts Merge Using DSU
82. Smallest String With Swaps
83. Satisfiability of Equality Equations
84. Regions Cut by Slashes
85. Minimize Malware Spread
"""

from collections import defaultdict
from typing import Dict, List, Tuple


# ---------------------------------------------------------
# DISJOINT SET UNION (DSU)
# ---------------------------------------------------------

class DisjointSet:

    def __init__(self, n: int) -> None:
        self.parent: List[int] = list(range(n))
        self.size: List[int] = [1] * n
        self.components = n

    def find(self, node: int) -> int:

        # Path compression.
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])

        return self.parent[node]

    def union(self, first: int, second: int) -> bool:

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


# ---------------------------------------------------------
# PROGRAM 81: ACCOUNTS MERGE USING DSU
# ---------------------------------------------------------

def accounts_merge(accounts: List[List[str]]) -> List[List[str]]:

    n = len(accounts)

    if n == 0:
        return []

    dsu = DisjointSet(n)

    # Maps each email to the first account containing it.
    email_to_account: Dict[str, int] = {}

    for account_index, account in enumerate(accounts):

        if not account:
            raise ValueError("Every account must contain a name.")

        for email in account[1:]:

            if email in email_to_account:

                # Shared email means both accounts belong
                # to the same connected component.
                dsu.union(
                    account_index,
                    email_to_account[email]
                )

            else:
                email_to_account[email] = account_index

    # Group emails according to their DSU root.
    merged_emails: Dict[int, List[str]] = defaultdict(list)

    for email, account_index in email_to_account.items():

        root = dsu.find(account_index)
        merged_emails[root].append(email)

    result: List[List[str]] = []

    # Include accounts that have no email addresses too.
    for account_index, account in enumerate(accounts):

        root = dsu.find(account_index)

        if root in merged_emails:

            emails = sorted(merged_emails[root])

            result.append([accounts[root][0]] + emails)

            del merged_emails[root]

        elif not account[1:]:

            result.append([account[0]])

    return result


# ---------------------------------------------------------
# PROGRAM 82: SMALLEST STRING WITH SWAPS
# ---------------------------------------------------------

def smallest_string_with_swaps(
    text: str,
    pairs: List[Tuple[int, int]]
) -> str:

    n = len(text)

    dsu = DisjointSet(n)

    # Step 1: Connect indices that can be swapped.
    for first, second in pairs:

        if not (0 <= first < n and 0 <= second < n):
            raise ValueError("Swap pair contains an invalid index.")

        dsu.union(first, second)

    # Step 2: Group indices by connected component.
    groups: Dict[int, List[int]] = defaultdict(list)

    for index in range(n):

        root = dsu.find(index)
        groups[root].append(index)

    result = list(text)

    # Step 3: Sort characters inside each component.
    for indices in groups.values():

        characters = sorted(
            text[index]
            for index in indices
        )

        # Indices are collected in ascending order.
        # Assign the smallest character to the smallest index.
        for index, character in zip(indices, characters):
            result[index] = character

    return "".join(result)


# ---------------------------------------------------------
# PROGRAM 83: SATISFIABILITY OF EQUALITY EQUATIONS
# ---------------------------------------------------------

def equations_possible(equations: List[str]) -> bool:

    # There are 26 lowercase English letters.
    dsu = DisjointSet(26)

    def get_index(character: str) -> int:

        if not ("a" <= character <= "z"):
            raise ValueError("Variables must be lowercase letters.")

        return ord(character) - ord("a")

    # Step 1: Process all equality equations.
    for equation in equations:

        if len(equation) != 4 or equation[1:3] not in ("==", "!="):
            raise ValueError(f"Invalid equation: {equation}")

        if equation[1:3] == "==":

            first = get_index(equation[0])
            second = get_index(equation[3])

            dsu.union(first, second)

    # Step 2: Check all inequality equations.
    for equation in equations:

        if equation[1:3] == "!=":

            first = get_index(equation[0])
            second = get_index(equation[3])

            # Contradiction if both variables
            # belong to the same component.
            if dsu.find(first) == dsu.find(second):
                return False

    return True


# ---------------------------------------------------------
# PROGRAM 84: REGIONS CUT BY SLASHES
# ---------------------------------------------------------

def regions_by_slashes(grid: List[str]) -> int:

    n = len(grid)

    if n == 0:
        return 0

    if any(len(row) != n for row in grid):
        raise ValueError("Grid must be square.")

    if any(
        character not in (" ", "/", "\\")
        for row in grid
        for character in row
    ):
        raise ValueError("Grid can contain only space, /, and \\.")

    # Each cell has four triangles:
    # top = 0, right = 1, bottom = 2, left = 3.
    total_triangles = n * n * 4

    dsu = DisjointSet(total_triangles)

    def triangle_id(row: int, column: int, part: int) -> int:
        return (row * n + column) * 4 + part

    # Step 1: Connect triangles inside each cell.
    for row in range(n):
        for column in range(n):

            character = grid[row][column]

            top = triangle_id(row, column, 0)
            right = triangle_id(row, column, 1)
            bottom = triangle_id(row, column, 2)
            left = triangle_id(row, column, 3)

            if character == " ":

                # Blank cell: all four triangles are connected.
                dsu.union(top, right)
                dsu.union(right, bottom)
                dsu.union(bottom, left)

            elif character == "/":

                # Slash: top connects to left.
                # Right connects to bottom.
                dsu.union(top, left)
                dsu.union(right, bottom)

            else:

                # Backslash: top connects to right.
                # Bottom connects to left.
                dsu.union(top, right)
                dsu.union(bottom, left)

            # Step 2: Connect adjacent cells.
            if row + 1 < n:

                bottom_neighbour = triangle_id(
                    row + 1, column, 0
                )

                dsu.union(bottom, bottom_neighbour)

            if column + 1 < n:

                right_neighbour = triangle_id(
                    row, column + 1, 3
                )

                dsu.union(right, right_neighbour)

    # Every remaining DSU component represents one region.
    return dsu.components


# ---------------------------------------------------------
# PROGRAM 85: MINIMIZE MALWARE SPREAD
# ---------------------------------------------------------

def min_malware_spread(
    graph: List[List[int]],
    initial: List[int]
) -> int:

    n = len(graph)

    if n == 0:
        raise ValueError("Graph cannot be empty.")

    if any(len(row) != n for row in graph):
        raise ValueError("Graph must be a square adjacency matrix.")

    if any(
        value not in (0, 1)
        for row in graph
        for value in row
    ):
        raise ValueError("Adjacency matrix must contain 0 or 1.")

    if not initial:
        raise ValueError("At least one initially infected node is required.")

    if any(not 0 <= node < n for node in initial):
        raise ValueError("Initial infection contains an invalid node.")

    if len(set(initial)) != len(initial):
        raise ValueError("Initial infected nodes must be distinct.")

    dsu = DisjointSet(n)

    # Step 1: Build connected components.
    # The graph is undirected.
    for u in range(n):
        for v in range(u + 1, n):

            if graph[u][v] == 1:
                dsu.union(u, v)

    # Step 2: Count infected nodes in each component.
    infected_count: Dict[int, int] = defaultdict(int)

    for node in initial:

        root = dsu.find(node)
        infected_count[root] += 1

    # Step 3: Evaluate how many nodes can be saved
    # by removing each initially infected node.
    best_node = min(initial)
    maximum_saved = -1

    for node in sorted(initial):

        root = dsu.find(node)

        # A component is saved only when this is
        # its sole initially infected node.
        if infected_count[root] == 1:

            saved = dsu.size[root]

        else:
            saved = 0

        if saved > maximum_saved:

            maximum_saved = saved
            best_node = node

    return best_node


# ---------------------------------------------------------
# SAMPLE EXECUTION FUNCTIONS
# ---------------------------------------------------------

def program_81() -> None:

    print("\nPROGRAM 81: ACCOUNTS MERGE USING DSU")

    accounts = [
        ["John", "johnsmith@mail.com", "john_newyork@mail.com"],
        ["John", "johnsmith@mail.com", "john00@mail.com"],
        ["Mary", "mary@mail.com"],
        ["John", "johnnybravo@mail.com"]
    ]

    result = accounts_merge(accounts)

    print("Original accounts:")
    for account in accounts:
        print(account)

    print("\nMerged accounts:")
    for account in result:
        print(account)


def program_82() -> None:

    print("\nPROGRAM 82: SMALLEST STRING WITH SWAPS")

    text = "dcab"

    pairs = [
        (0, 3),
        (1, 2)
    ]

    result = smallest_string_with_swaps(text, pairs)

    print("Original string:", text)
    print("Allowed swaps:", pairs)
    print("Smallest possible string:", result)


def program_83() -> None:

    print("\nPROGRAM 83: SATISFIABILITY OF EQUALITY EQUATIONS")

    equations = [
        "a==b",
        "b!=a"
    ]

    result = equations_possible(equations)

    print("Equations:", equations)
    print("Can all equations be satisfied?", result)


def program_84() -> None:

    print("\nPROGRAM 84: REGIONS CUT BY SLASHES")

    grid = [
        " /",
        "/ "
    ]

    result = regions_by_slashes(grid)

    print("Grid:")
    for row in grid:
        print(repr(row))

    print("Number of regions:", result)


def program_85() -> None:

    print("\nPROGRAM 85: MINIMIZE MALWARE SPREAD")

    graph = [
        [1, 1, 0],
        [1, 1, 0],
        [0, 0, 1]
    ]

    initial = [0, 2]

    result = min_malware_spread(graph, initial)

    print("Adjacency matrix:")
    for row in graph:
        print(row)

    print("Initially infected nodes:", initial)
    print("Node to remove:", result)


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------

def main() -> None:

    programs = {
        81: program_81,
        82: program_82,
        83: program_83,
        84: program_84,
        85: program_85
    }

    while True:

        print("\n" + "=" * 60)
        print("MONTH 12 - DAY 17: ADVANCED DISJOINT SET UNION")
        print("=" * 60)

        print("81. Accounts Merge Using DSU")
        print("82. Smallest String With Swaps")
        print("83. Satisfiability of Equality Equations")
        print("84. Regions Cut by Slashes")
        print("85. Minimize Malware Spread")
        print("86. Run All Programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:

            print("Exiting Day 17 programs. Keep practising!")
            break

        elif choice == 86:

            for program in programs.values():
                program()

        elif choice in programs:

            programs[choice]()

        else:

            print("Invalid choice. Select 81-86 or 0.")


if __name__ == "__main__":
    main()
