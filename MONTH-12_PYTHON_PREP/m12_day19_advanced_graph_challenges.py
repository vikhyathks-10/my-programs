
from collections import defaultdict, deque
import heapq
from typing import List, Tuple


# Integer infinity sentinel avoids Pylance float warnings.
INF = 10**30


# ---------------------------------------------------------
# REUSABLE DISJOINT SET UNION
# ---------------------------------------------------------

class DisjointSet:

    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

    def find(self, node: int) -> int:
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])

        return self.parent[node]

    def union(self, u: int, v: int) -> bool:
        root_u = self.find(u)
        root_v = self.find(v)

        if root_u == root_v:
            return False

        if self.size[root_u] < self.size[root_v]:
            root_u, root_v = root_v, root_u

        self.parent[root_v] = root_u
        self.size[root_u] += self.size[root_v]
        self.components -= 1

        return True


# ---------------------------------------------------------
# PROGRAM 91: RECONSTRUCT ITINERARY
# ---------------------------------------------------------

def reconstruct_itinerary(
    tickets: List[List[str]],
    start: str = "JFK"
) -> List[str]:

    graph = defaultdict(list)

    for source, destination in tickets:
        graph[source].append(destination)

    # Min-heaps ensure lexicographically smallest choices.
    for airport in graph:
        heapq.heapify(graph[airport])

    route: List[str] = []

    def dfs(airport: str) -> None:

        while graph[airport]:
            next_airport = heapq.heappop(graph[airport])
            dfs(next_airport)

        route.append(airport)

    dfs(start)

    route.reverse()

    # Every ticket must be used exactly once.
    if len(route) != len(tickets) + 1:
        raise ValueError("Cannot construct a valid itinerary.")

    return route


# ---------------------------------------------------------
# PROGRAM 92: MINIMUM DAYS TO DISCONNECT ISLAND
# ---------------------------------------------------------

def min_days_to_disconnect(grid: List[List[int]]) -> int:

    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1)
    ]

    land_count = sum(sum(row) for row in grid)

    if land_count == 0:
        return 0

    def count_islands() -> int:

        visited = [[False] * cols for _ in range(rows)]
        islands = 0

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == 1 and not visited[r][c]:

                    islands += 1
                    queue = deque([(r, c)])
                    visited[r][c] = True

                    while queue:

                        x, y = queue.popleft()

                        for dx, dy in directions:
                            nx = x + dx
                            ny = y + dy

                            if (
                                0 <= nx < rows
                                and 0 <= ny < cols
                                and grid[nx][ny] == 1
                                and not visited[nx][ny]
                            ):
                                visited[nx][ny] = True
                                queue.append((nx, ny))

        return islands

    # Already disconnected.
    if count_islands() != 1:
        return 0

    # A single land cell needs one removal.
    if land_count == 1:
        return 1

    discovery = [[-1] * cols for _ in range(rows)]
    low = [[-1] * cols for _ in range(rows)]

    timer = 0
    articulation_found = False

    def tarjan(
        r: int,
        c: int,
        parent_r: int,
        parent_c: int
    ) -> None:

        nonlocal timer, articulation_found

        discovery[r][c] = timer
        low[r][c] = timer
        timer += 1

        children = 0

        for dx, dy in directions:

            nr = r + dx
            nc = c + dy

            if not (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr][nc] == 1
            ):
                continue

            if discovery[nr][nc] == -1:

                children += 1

                tarjan(nr, nc, r, c)

                low[r][c] = min(
                    low[r][c],
                    low[nr][nc]
                )

                # Non-root articulation point.
                if (
                    parent_r != -1
                    and low[nr][nc] >= discovery[r][c]
                ):
                    articulation_found = True

                # Root articulation point.
                if parent_r == -1 and children > 1:
                    articulation_found = True

            elif (nr, nc) != (parent_r, parent_c):

                low[r][c] = min(
                    low[r][c],
                    discovery[nr][nc]
                )

    # Start DFS from the first land cell.
    found_start = False

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == 1:
                tarjan(r, c, -1, -1)
                found_start = True
                break

        if found_start:
            break

    if articulation_found:
        return 1

    return 2


# ---------------------------------------------------------
# PROGRAM 93: CRITICAL AND PSEUDO-CRITICAL EDGES IN MST
# ---------------------------------------------------------

def find_critical_and_pseudo_critical_edges(
    n: int,
    edges: List[List[int]]
) -> List[List[int]]:

    if n <= 0:
        raise ValueError("Number of vertices must be positive.")

    for u, v, _ in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

    # Preserve original edge indices.
    sorted_edges = sorted(
        [
            (weight, u, v, index)
            for index, (u, v, weight) in enumerate(edges)
        ]
    )

    def kruskal(
        skip_index: int = -1,
        force_index: int = -1
    ) -> int:

        dsu = DisjointSet(n)
        total_weight = 0
        used_edges = 0

        # Force a particular edge first.
        if force_index != -1:

            u, v, weight = edges[force_index]

            if dsu.union(u, v):
                total_weight += weight
                used_edges += 1
            else:
                return INF

        for weight, u, v, index in sorted_edges:

            if index == skip_index or index == force_index:
                continue

            if dsu.union(u, v):

                total_weight += weight
                used_edges += 1

                if used_edges == n - 1:
                    break

        if used_edges != n - 1:
            return INF

        return total_weight

    # Original MST weight.
    minimum_weight = kruskal()

    if minimum_weight == INF:
        raise ValueError("Graph does not have a spanning tree.")

    critical: List[int] = []
    pseudo_critical: List[int] = []

    for index in range(len(edges)):

        # Test by excluding this edge.
        weight_without_edge = kruskal(skip_index=index)

        if weight_without_edge > minimum_weight:

            critical.append(index)

        else:

            # Test by forcing this edge.
            weight_with_edge = kruskal(force_index=index)

            if weight_with_edge == minimum_weight:
                pseudo_critical.append(index)

    return [critical, pseudo_critical]


# ---------------------------------------------------------
# PROGRAM 94: MINIMUM COST TO MAKE A VALID PATH IN A GRID
# ---------------------------------------------------------

def min_cost_valid_path(grid: List[List[int]]) -> int:

    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    directions = [
        (0, 1, 1),    # Right
        (0, -1, 2),   # Left
        (1, 0, 3),    # Down
        (-1, 0, 4)    # Up
    ]

    if any(
        value not in (1, 2, 3, 4)
        for row in grid
        for value in row
    ):
        raise ValueError("Grid directions must be between 1 and 4.")

    distance = [
        [INF] * cols
        for _ in range(rows)
    ]

    distance[0][0] = 0

    queue = deque([(0, 0)])

    while queue:

        r, c = queue.popleft()

        for dr, dc, direction in directions:

            nr = r + dr
            nc = c + dc

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            # Following the current arrow costs 0.
            # Changing the direction costs 1.
            cost = 0 if grid[r][c] == direction else 1

            new_cost = distance[r][c] + cost

            if new_cost < distance[nr][nc]:

                distance[nr][nc] = new_cost

                if cost == 0:
                    queue.appendleft((nr, nc))
                else:
                    queue.append((nr, nc))

    return distance[rows - 1][cols - 1]


# ---------------------------------------------------------
# PROGRAM 95: MAXIMUM SAFENESS FACTOR
# ---------------------------------------------------------

def maximum_safeness_factor(grid: List[List[int]]) -> int:

    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    thieves = deque()

    distance = [
        [-1] * cols
        for _ in range(rows)
    ]

    # STEP 1: Multi-source BFS from all thieves.
    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == 1:
                thieves.append((r, c))
                distance[r][c] = 0

            elif grid[r][c] != 0:
                raise ValueError("Grid cells must be 0 or 1.")

    if not thieves:
        raise ValueError("Grid must contain at least one thief.")

    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1)
    ]

    while thieves:

        r, c = thieves.popleft()

        for dr, dc in directions:

            nr = r + dr
            nc = c + dc

            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and distance[nr][nc] == -1
            ):

                distance[nr][nc] = distance[r][c] + 1
                thieves.append((nr, nc))

    # STEP 2: Maximum bottleneck path.
    best = [
        [-1] * cols
        for _ in range(rows)
    ]

    best[0][0] = distance[0][0]

    # Negative values simulate a maximum heap.
    heap = [
        (-best[0][0], 0, 0)
    ]

    while heap:

        negative_safety, r, c = heapq.heappop(heap)
        safety = -negative_safety

        if safety < best[r][c]:
            continue

        if r == rows - 1 and c == cols - 1:
            return safety

        for dr, dc in directions:

            nr = r + dr
            nc = c + dc

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            new_safety = min(
                safety,
                distance[nr][nc]
            )

            if new_safety > best[nr][nc]:

                best[nr][nc] = new_safety

                heapq.heappush(
                    heap,
                    (-new_safety, nr, nc)
                )

    return 0


# ---------------------------------------------------------
# SAMPLE TESTS - RUN ALL PROGRAMS
# ---------------------------------------------------------

def run_all() -> None:

    print("\nPROGRAM 91: RECONSTRUCT ITINERARY")

    tickets_91 = [
        ["MUC", "LHR"],
        ["JFK", "MUC"],
        ["SFO", "SJC"],
        ["LHR", "SFO"]
    ]

    print("Itinerary:", reconstruct_itinerary(tickets_91))
    print("Expected: ['JFK', 'MUC', 'LHR', 'SFO', 'SJC']")

    print("\nPROGRAM 92: MINIMUM DAYS TO DISCONNECT ISLAND")

    grid_92 = [
        [1, 1],
        [1, 1]
    ]

    print("Minimum days:", min_days_to_disconnect(grid_92))
    print("Expected: 2")

    print("\nPROGRAM 93: CRITICAL AND PSEUDO-CRITICAL EDGES")

    edges_93 = [
        [0, 1, 1],
        [1, 2, 1],
        [2, 3, 2],
        [0, 3, 2],
        [0, 2, 2],
        [1, 3, 2],
        [1, 4, 3],
        [2, 4, 3],
        [3, 4, 3]
    ]

    print(
        "Edge classification:",
        find_critical_and_pseudo_critical_edges(5, edges_93)
    )

    print("Expected: [[0, 1], [2, 3, 4, 5]]")

    print("\nPROGRAM 94: MINIMUM COST VALID PATH")

    grid_94 = [
        [1, 1, 3],
        [3, 2, 2],
        [1, 1, 4]
    ]

    print("Minimum cost:", min_cost_valid_path(grid_94))
    print("Expected: 2")

    print("\nPROGRAM 95: MAXIMUM SAFENESS FACTOR")

    grid_95 = [
        [0, 0, 1],
        [0, 0, 0],
        [0, 0, 0]
    ]

    print("Maximum safeness:", maximum_safeness_factor(grid_95))
    print("Expected: 2")


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def main() -> None:

    programs = {
        91: (
            "Reconstruct Itinerary",
            lambda: print(
                reconstruct_itinerary(
                    [
                        ["MUC", "LHR"],
                        ["JFK", "MUC"],
                        ["SFO", "SJC"],
                        ["LHR", "SFO"]
                    ]
                )
            )
        ),

        92: (
            "Minimum Days to Disconnect Island",
            lambda: print(
                min_days_to_disconnect([[1, 1], [1, 1]])
            )
        ),

        93: (
            "Critical and Pseudo-Critical MST Edges",
            lambda: print(
                find_critical_and_pseudo_critical_edges(
                    5,
                    [
                        [0, 1, 1],
                        [1, 2, 1],
                        [2, 3, 2],
                        [0, 3, 2],
                        [0, 2, 2],
                        [1, 3, 2],
                        [1, 4, 3],
                        [2, 4, 3],
                        [3, 4, 3]
                    ]
                )
            )
        ),

        94: (
            "Minimum Cost Valid Path",
            lambda: print(
                min_cost_valid_path(
                    [
                        [1, 1, 3],
                        [3, 2, 2],
                        [1, 1, 4]
                    ]
                )
            )
        ),

        95: (
            "Maximum Safeness Factor",
            lambda: print(
                maximum_safeness_factor(
                    [
                        [0, 0, 1],
                        [0, 0, 0],
                        [0, 0, 0]
                    ]
                )
            )
        )
    }

    while True:

        print("\n========== MONTH 12 DAY 19 ==========")

        for number, (name, _) in programs.items():
            print(f"{number}. {name}")

        print("96. Run all programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 0:
                print("Exiting program.")
                break

            elif choice == 96:
                run_all()

            elif choice in programs:
                print(f"\nRunning: {programs[choice][0]}")
                programs[choice][1]()

            else:
                print("Invalid choice. Enter 91 to 96 or 0.")

        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    main()
