
import heapq
from typing import List, Optional, Tuple


# ---------------------------------------------------------
# PROGRAM 96: NETWORK DELAY TIME
# ---------------------------------------------------------

def network_delay_time(
    n: int,
    times: List[Tuple[int, int, int]],
    source: int
) -> int:
    """
    Find the minimum time required for a signal to reach
    every vertex from the source.

    Edge format: (u, v, weight)
    Vertices are numbered from 1 to n.

    Uses Dijkstra's Algorithm.
    """

    if n <= 0 or not 1 <= source <= n:
        raise ValueError("Invalid number of vertices or source.")

    graph: List[List[Tuple[int, int]]] = [
        [] for _ in range(n + 1)
    ]

    for u, v, weight in times:
        if not (1 <= u <= n and 1 <= v <= n):
            raise ValueError("Invalid vertex in edge.")

        if weight < 0:
            raise ValueError("Dijkstra requires nonnegative weights.")

        graph[u].append((v, weight))

    INF = 10**30

    distance = [INF] * (n + 1)
    distance[source] = 0

    min_heap = [(0, source)]

    while min_heap:

        current_distance, u = heapq.heappop(min_heap)

        if current_distance > distance[u]:
            continue

        for v, weight in graph[u]:

            new_distance = current_distance + weight

            if new_distance < distance[v]:

                distance[v] = new_distance

                heapq.heappush(
                    min_heap,
                    (new_distance, v)
                )

    # If any vertex is unreachable, return -1.
    maximum_distance = max(distance[1:])

    if maximum_distance == INF:
        return -1

    return maximum_distance


# ---------------------------------------------------------
# PROGRAM 97: MINIMUM SPANNING TREE USING PRIM'S ALGORITHM
# ---------------------------------------------------------

def prim_mst(
    n: int,
    edges: List[Tuple[int, int, int]]
) -> Tuple[int, List[Tuple[int, int, int]]]:
    """
    Find the Minimum Spanning Tree using Prim's Algorithm.

    Edge format: (u, v, weight)
    Vertices are numbered from 0 to n - 1.

    Returns:
        (total MST cost, selected edges)
    """

    if n <= 0:
        raise ValueError("Number of vertices must be positive.")

    graph: List[List[Tuple[int, int]]] = [
        [] for _ in range(n)
    ]

    for u, v, weight in edges:

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

        if weight < 0:
            raise ValueError("MST edge weights must be nonnegative.")

        graph[u].append((v, weight))
        graph[v].append((u, weight))

    visited = [False] * n

    # (weight, current vertex, parent vertex)
    min_heap = [(0, 0, -1)]

    total_cost = 0
    selected_edges: List[Tuple[int, int, int]] = []

    while min_heap:

        weight, u, parent = heapq.heappop(min_heap)

        if visited[u]:
            continue

        visited[u] = True
        total_cost += weight

        if parent != -1:
            selected_edges.append((parent, u, weight))

        for v, edge_weight in graph[u]:

            if not visited[v]:

                heapq.heappush(
                    min_heap,
                    (edge_weight, v, u)
                )

    if not all(visited):
        raise ValueError("Graph is disconnected; MST does not exist.")

    return total_cost, selected_edges


# ---------------------------------------------------------
# PROGRAM 98: MINIMUM SPANNING TREE USING KRUSKAL'S ALGORITHM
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


def kruskal_mst(
    n: int,
    edges: List[Tuple[int, int, int]]
) -> Tuple[int, List[Tuple[int, int, int]]]:
    """
    Find the Minimum Spanning Tree using Kruskal's Algorithm.

    Edge format: (u, v, weight)
    Vertices are numbered from 0 to n - 1.

    Returns:
        (total MST cost, selected edges)
    """

    if n <= 0:
        raise ValueError("Number of vertices must be positive.")

    for u, v, _ in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

    sorted_edges = sorted(edges, key=lambda edge: edge[2])

    dsu = DisjointSet(n)

    total_cost = 0
    selected_edges: List[Tuple[int, int, int]] = []

    for u, v, weight in sorted_edges:

        if dsu.union(u, v):

            total_cost += weight
            selected_edges.append((u, v, weight))

            if len(selected_edges) == n - 1:
                break

    if len(selected_edges) != n - 1:
        raise ValueError("Graph is disconnected; MST does not exist.")

    return total_cost, selected_edges


# ---------------------------------------------------------
# PROGRAM 99: FLOYD-WARSHALL WITH PATH RECONSTRUCTION
# ---------------------------------------------------------

def floyd_warshall_with_path(
    n: int,
    edges: List[Tuple[int, int, int]],
    source: int,
    destination: int
) -> Tuple[List[List[Optional[int]]], List[int]]:
    """
    Find all-pairs shortest distances and reconstruct
    the shortest path between source and destination.

    Edge format: (u, v, weight)
    Vertices are numbered from 0 to n - 1.

    This implementation supports directed graphs.
    """

    if n <= 0:
        raise ValueError("Number of vertices must be positive.")

    if not (
        0 <= source < n
        and 0 <= destination < n
    ):
        raise ValueError("Invalid source or destination.")

    INF = 10**30

    distance: List[List[int]] = [
        [INF] * n for _ in range(n)
    ]

    next_node: List[List[Optional[int]]] = [
        [None] * n for _ in range(n)
    ]

    # Distance from a vertex to itself is zero.
    for i in range(n):
        distance[i][i] = 0
        next_node[i][i] = i

    # Initialize direct edges.
    for u, v, weight in edges:

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

        if weight < distance[u][v]:
            distance[u][v] = weight
            next_node[u][v] = v

    # Floyd-Warshall algorithm.
    for k in range(n):
        for i in range(n):
            for j in range(n):

                if distance[i][k] == INF:
                    continue

                if distance[k][j] == INF:
                    continue

                new_distance = distance[i][k] + distance[k][j]

                if new_distance < distance[i][j]:

                    distance[i][j] = new_distance
                    next_node[i][j] = next_node[i][k]

    # Detect negative-weight cycles.
    for i in range(n):
        if distance[i][i] < 0:
            raise ValueError(
                "Graph contains a negative-weight cycle."
            )

    # Reconstruct the requested path.
    path: List[int] = []

    if next_node[source][destination] is not None:

        current: Optional[int] = source
        path.append(source)

        while current != destination:

            current = next_node[current][destination]

            if current is None:
                path = []
                break

            path.append(current)

            if len(path) > n:
                raise ValueError("Path reconstruction failed.")

    # Convert unreachable distances to None.
    result: List[List[Optional[int]]] = [
        [
            None if value == INF else value
            for value in row
        ]
        for row in distance
    ]

    return result, path


# ---------------------------------------------------------
# PROGRAM 100: DETECT NEGATIVE WEIGHT CYCLES
# ---------------------------------------------------------

def has_negative_weight_cycle(
    n: int,
    edges: List[Tuple[int, int, int]]
) -> bool:
    """
    Detect a negative-weight cycle anywhere in a
    directed graph, including disconnected components.

    Uses Bellman-Ford with an implicit super-source.
    """

    if n <= 0:
        raise ValueError("Number of vertices must be positive.")

    for u, v, _ in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

    # Initializing all distances to zero is equivalent
    # to adding a super-source connected to every vertex.
    distance = [0] * n

    # Relax all edges n times.
    for iteration in range(n):

        updated = False

        for u, v, weight in edges:

            new_distance = distance[u] + weight

            if new_distance < distance[v]:

                distance[v] = new_distance
                updated = True

                # An update on the nth iteration means
                # a negative-weight cycle exists.
                if iteration == n - 1:
                    return True

        if not updated:
            return False

    return False


# ---------------------------------------------------------
# SAMPLE TESTS - RUN ALL PROGRAMS
# ---------------------------------------------------------

def run_all() -> None:

    print("\nPROGRAM 96: NETWORK DELAY TIME")

    times_96 = [
        (2, 1, 1),
        (2, 3, 1),
        (3, 4, 1)
    ]

    print(
        "Network delay:",
        network_delay_time(4, times_96, 2)
    )
    print("Expected: 2")

    print("\nPROGRAM 97: PRIM'S MINIMUM SPANNING TREE")

    edges_97 = [
        (0, 1, 10),
        (0, 2, 6),
        (0, 3, 5),
        (1, 3, 15),
        (2, 3, 4)
    ]

    cost_97, selected_97 = prim_mst(4, edges_97)

    print("Selected edges:", selected_97)
    print("Total MST cost:", cost_97)
    print("Expected cost: 19")

    print("\nPROGRAM 98: KRUSKAL'S MINIMUM SPANNING TREE")

    cost_98, selected_98 = kruskal_mst(4, edges_97)

    print("Selected edges:", selected_98)
    print("Total MST cost:", cost_98)
    print("Expected cost: 19")

    print("\nPROGRAM 99: FLOYD-WARSHALL WITH PATH RECONSTRUCTION")

    edges_99 = [
        (0, 1, 3),
        (0, 2, 10),
        (1, 2, 2),
        (1, 3, 6),
        (2, 3, 1),
        (3, 0, 4)
    ]

    distances_99, path_99 = floyd_warshall_with_path(
        4,
        edges_99,
        0,
        3
    )

    print("All-pairs shortest distances:")

    for row in distances_99:
        print(row)

    print("Shortest path from 0 to 3:", path_99)
    print("Expected path: [0, 1, 2, 3]")

    print("\nPROGRAM 100: NEGATIVE WEIGHT CYCLE")

    edges_100 = [
        (0, 1, 1),
        (1, 2, -1),
        (2, 3, -1),
        (3, 1, -1)
    ]

    print(
        "Negative cycle exists:",
        has_negative_weight_cycle(4, edges_100)
    )
    print("Expected: True")

    # Test a negative cycle in a disconnected component.
    disconnected_edges = [
        (0, 1, 5),
        (2, 3, -2),
        (3, 2, -2)
    ]

    print(
        "Disconnected negative cycle:",
        has_negative_weight_cycle(4, disconnected_edges)
    )
    print("Expected: True")


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def main() -> None:

    programs = {
        96: (
            "Network Delay Time",
            lambda: print(
                network_delay_time(
                    4,
                    [(2, 1, 1), (2, 3, 1), (3, 4, 1)],
                    2
                )
            )
        ),

        97: (
            "Prim's Minimum Spanning Tree",
            lambda: print(
                prim_mst(
                    4,
                    [
                        (0, 1, 10),
                        (0, 2, 6),
                        (0, 3, 5),
                        (1, 3, 15),
                        (2, 3, 4)
                    ]
                )
            )
        ),

        98: (
            "Kruskal's Minimum Spanning Tree",
            lambda: print(
                kruskal_mst(
                    4,
                    [
                        (0, 1, 10),
                        (0, 2, 6),
                        (0, 3, 5),
                        (1, 3, 15),
                        (2, 3, 4)
                    ]
                )
            )
        ),

        99: (
            "Floyd-Warshall with Path Reconstruction",
            lambda: print(
                floyd_warshall_with_path(
                    4,
                    [
                        (0, 1, 3),
                        (0, 2, 10),
                        (1, 2, 2),
                        (1, 3, 6),
                        (2, 3, 1),
                        (3, 0, 4)
                    ],
                    0,
                    3
                )
            )
        ),

        100: (
            "Detect Negative Weight Cycles",
            lambda: print(
                has_negative_weight_cycle(
                    4,
                    [
                        (0, 1, 1),
                        (1, 2, -1),
                        (2, 3, -1),
                        (3, 1, -1)
                    ]
                )
            )
        )
    }

    while True:

        print("\n========== MONTH 12 DAY 20 ==========")

        for number, (name, _) in programs.items():
            print(f"{number}. {name}")

        print("101. Run all programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 0:
                print("Exiting program.")
                break

            elif choice == 101:
                run_all()

            elif choice in programs:
                print(f"\nRunning: {programs[choice][0]}")
                programs[choice][1]()

            else:
                print("Invalid choice. Enter 96 to 101 or 0.")

        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    main()
