
from collections import defaultdict, deque
import heapq
from typing import List, Tuple


# ---------------------------------------------------------
# PROGRAM 101: FIND BRIDGES IN A GRAPH
# ---------------------------------------------------------

def find_bridges(
    n: int,
    edges: List[Tuple[int, int]]
) -> List[Tuple[int, int]]:
    """
    Find all bridges in an undirected graph.

    A bridge is an edge whose removal increases
    the number of connected components.

    Uses Tarjan's DFS algorithm.
    Supports disconnected graphs and parallel edges.
    """

    if n < 0:
        raise ValueError("Number of vertices cannot be negative.")

    graph: List[List[Tuple[int, int]]] = [
        [] for _ in range(n)
    ]

    for edge_id, (u, v) in enumerate(edges):

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

        graph[u].append((v, edge_id))
        graph[v].append((u, edge_id))

    discovery = [-1] * n
    low = [-1] * n

    timer = 0
    bridges: List[Tuple[int, int]] = []

    def dfs(u: int, parent_edge: int) -> None:

        nonlocal timer

        discovery[u] = timer
        low[u] = timer
        timer += 1

        for v, edge_id in graph[u]:

            # Skip only the exact edge used to enter u.
            # This correctly handles parallel edges.
            if edge_id == parent_edge:
                continue

            if discovery[v] == -1:

                dfs(v, edge_id)

                low[u] = min(low[u], low[v])

                # If the child cannot reach u or an ancestor
                # through a back edge, this edge is a bridge.
                if low[v] > discovery[u]:
                    bridges.append((u, v))

            else:

                low[u] = min(low[u], discovery[v])

    # Handle disconnected components.
    for vertex in range(n):

        if discovery[vertex] == -1:
            dfs(vertex, -1)

    return sorted(
        (min(u, v), max(u, v))
        for u, v in bridges
    )


# ---------------------------------------------------------
# PROGRAM 102: FIND ARTICULATION POINTS
# ---------------------------------------------------------

def find_articulation_points(
    n: int,
    edges: List[Tuple[int, int]]
) -> List[int]:
    """
    Find all articulation points in an undirected graph.

    An articulation point is a vertex whose removal
    increases the number of connected components.

    Uses Tarjan's algorithm.
    Supports disconnected graphs and parallel edges.
    """

    if n < 0:
        raise ValueError("Number of vertices cannot be negative.")

    graph: List[List[Tuple[int, int]]] = [
        [] for _ in range(n)
    ]

    for edge_id, (u, v) in enumerate(edges):

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

        graph[u].append((v, edge_id))
        graph[v].append((u, edge_id))

    discovery = [-1] * n
    low = [-1] * n

    timer = 0
    articulation = set()

    def dfs(u: int, parent_edge: int) -> None:

        nonlocal timer

        discovery[u] = timer
        low[u] = timer
        timer += 1

        children = 0

        for v, edge_id in graph[u]:

            if edge_id == parent_edge:
                continue

            if discovery[v] == -1:

                children += 1

                dfs(v, edge_id)

                low[u] = min(low[u], low[v])

                # Non-root articulation point.
                if (
                    parent_edge != -1
                    and low[v] >= discovery[u]
                ):
                    articulation.add(u)

            else:

                low[u] = min(low[u], discovery[v])

        # Root is an articulation point only if it
        # has more than one DFS tree child.
        if parent_edge == -1 and children > 1:
            articulation.add(u)

    # Handle disconnected components.
    for vertex in range(n):

        if discovery[vertex] == -1:
            dfs(vertex, -1)

    return sorted(articulation)


# ---------------------------------------------------------
# PROGRAM 103: STRONGLY CONNECTED COMPONENTS USING TARJAN
# ---------------------------------------------------------

def tarjan_scc(
    n: int,
    edges: List[Tuple[int, int]]
) -> List[List[int]]:
    """
    Find all strongly connected components in a
    directed graph using Tarjan's algorithm.

    Each SCC is a maximal group of vertices where
    every vertex can reach every other vertex.
    """

    if n < 0:
        raise ValueError("Number of vertices cannot be negative.")

    graph: List[List[int]] = [
        [] for _ in range(n)
    ]

    for u, v in edges:

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

        graph[u].append(v)

    discovery = [-1] * n
    low = [-1] * n

    stack: List[int] = []
    on_stack = [False] * n

    timer = 0
    components: List[List[int]] = []

    def dfs(u: int) -> None:

        nonlocal timer

        discovery[u] = timer
        low[u] = timer
        timer += 1

        stack.append(u)
        on_stack[u] = True

        for v in graph[u]:

            if discovery[v] == -1:

                dfs(v)

                low[u] = min(low[u], low[v])

            elif on_stack[v]:

                low[u] = min(low[u], discovery[v])

        # u is the root of an SCC.
        if low[u] == discovery[u]:

            component = []

            while True:

                vertex = stack.pop()
                on_stack[vertex] = False

                component.append(vertex)

                if vertex == u:
                    break

            components.append(sorted(component))

    # Visit every disconnected DFS region.
    for vertex in range(n):

        if discovery[vertex] == -1:
            dfs(vertex)

    return sorted(components, key=lambda component: component[0])


# ---------------------------------------------------------
# PROGRAM 104: MINIMUM EDGE REVERSALS
# ---------------------------------------------------------

def minimum_edge_reversals(
    n: int,
    edges: List[Tuple[int, int]],
    source: int,
    target: int
) -> int:
    """
    Find the minimum number of directed edges to reverse
    so that target becomes reachable from source.

    Original direction: cost 0
    Reverse direction: cost 1

    Uses 0-1 BFS.
    """

    if n <= 0:
        raise ValueError("Number of vertices must be positive.")

    if not (
        0 <= source < n
        and 0 <= target < n
    ):
        raise ValueError("Invalid source or target.")

    if source == target:
        return 0

    # Each adjacency entry contains (neighbour, reversal cost).
    graph: List[List[Tuple[int, int]]] = [
        [] for _ in range(n)
    ]

    for u, v in edges:

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

        # Original edge u -> v costs 0.
        graph[u].append((v, 0))

        # Traversing v -> u requires reversing the edge.
        graph[v].append((u, 1))

    INF = 10**30

    distance = [INF] * n
    distance[source] = 0

    queue = deque([(source, 0)])

    while queue:

        u, current_cost = queue.popleft()

        if current_cost > distance[u]:
            continue

        if u == target:
            return current_cost

        for v, reversal_cost in graph[u]:

            new_cost = current_cost + reversal_cost

            if new_cost < distance[v]:

                distance[v] = new_cost

                if reversal_cost == 0:
                    queue.appendleft((v, new_cost))
                else:
                    queue.append((v, new_cost))

    # No route exists even after considering reversals.
    return -1


# ---------------------------------------------------------
# PROGRAM 105: ALIEN DICTIONARY
# ---------------------------------------------------------

def alien_dictionary(words: List[str]) -> str:
    """
    Determine a valid character order from a sorted
    dictionary of an unknown language.

    Uses graph construction + topological sorting.

    Returns an empty string if the ordering is invalid
    or contains a cycle.
    """

    if not words:
        return ""

    graph = defaultdict(set)
    indegree = {}

    # Include every character, including isolated characters.
    for word in words:

        for char in word:
            indegree[char] = 0

    # Compare adjacent words to discover character order.
    for i in range(len(words) - 1):

        first = words[i]
        second = words[i + 1]

        # Invalid prefix case:
        # "abcd" cannot appear before "ab".
        if (
            len(first) > len(second)
            and first.startswith(second)
        ):
            return ""

        # Find the first differing character.
        for char1, char2 in zip(first, second):

            if char1 != char2:

                if char2 not in graph[char1]:

                    graph[char1].add(char2)
                    indegree[char2] += 1

                break

    # Min-heap gives a deterministic valid ordering
    # when multiple characters have indegree zero.
    min_heap = []

    for char in indegree:

        if indegree[char] == 0:
            heapq.heappush(min_heap, char)

    order = []

    while min_heap:

        char = heapq.heappop(min_heap)
        order.append(char)

        for neighbour in sorted(graph[char]):

            indegree[neighbour] -= 1

            if indegree[neighbour] == 0:
                heapq.heappush(min_heap, neighbour)

    # If not every character was processed, a cycle exists.
    if len(order) != len(indegree):
        return ""

    return "".join(order)


# ---------------------------------------------------------
# SAMPLE TESTS - RUN ALL PROGRAMS
# ---------------------------------------------------------

def run_all() -> None:

    print("\nPROGRAM 101: FIND BRIDGES")

    edges_101 = [
        (0, 1),
        (1, 2),
        (2, 0),
        (1, 3),
        (3, 4)
    ]

    print("Bridges:", find_bridges(5, edges_101))
    print("Expected: [(1, 3), (3, 4)]")

    print("\nPROGRAM 102: FIND ARTICULATION POINTS")

    edges_102 = [
        (0, 1),
        (1, 2),
        (2, 0),
        (1, 3),
        (3, 4)
    ]

    print(
        "Articulation points:",
        find_articulation_points(5, edges_102)
    )
    print("Expected: [1, 3]")

    print("\nPROGRAM 103: TARJAN STRONGLY CONNECTED COMPONENTS")

    edges_103 = [
        (0, 1),
        (1, 2),
        (2, 0),
        (1, 3),
        (3, 4),
        (4, 5),
        (5, 3),
        (5, 6)
    ]

    print("SCCs:", tarjan_scc(7, edges_103))
    print("Expected: [[0, 1, 2], [3, 4, 5], [6]]")

    print("\nPROGRAM 104: MINIMUM EDGE REVERSALS")

    edges_104 = [
        (0, 1),
        (2, 1),
        (2, 3),
        (5, 4),
        (5, 3)
    ]

    print(
        "Minimum reversals:",
        minimum_edge_reversals(
            6,
            edges_104,
            0,
            5
        )
    )
    print("Expected: 2")

    print("\nPROGRAM 105: ALIEN DICTIONARY")

    words_105 = [
        "wrt",
        "wrf",
        "er",
        "ett",
        "rftt"
    ]

    print("Character order:", alien_dictionary(words_105))
    print("Expected: wertf")


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def main() -> None:

    programs = {
        101: (
            "Find Bridges in a Graph",
            lambda: print(
                find_bridges(
                    5,
                    [
                        (0, 1),
                        (1, 2),
                        (2, 0),
                        (1, 3),
                        (3, 4)
                    ]
                )
            )
        ),

        102: (
            "Find Articulation Points",
            lambda: print(
                find_articulation_points(
                    5,
                    [
                        (0, 1),
                        (1, 2),
                        (2, 0),
                        (1, 3),
                        (3, 4)
                    ]
                )
            )
        ),

        103: (
            "Tarjan Strongly Connected Components",
            lambda: print(
                tarjan_scc(
                    7,
                    [
                        (0, 1),
                        (1, 2),
                        (2, 0),
                        (1, 3),
                        (3, 4),
                        (4, 5),
                        (5, 3),
                        (5, 6)
                    ]
                )
            )
        ),

        104: (
            "Minimum Edge Reversals",
            lambda: print(
                minimum_edge_reversals(
                    6,
                    [
                        (0, 1),
                        (2, 1),
                        (2, 3),
                        (5, 4),
                        (5, 3)
                    ],
                    0,
                    5
                )
            )
        ),

        105: (
            "Alien Dictionary",
            lambda: print(
                alien_dictionary(
                    [
                        "wrt",
                        "wrf",
                        "er",
                        "ett",
                        "rftt"
                    ]
                )
            )
        )
    }

    while True:

        print("\n========== MONTH 12 DAY 21 ==========")

        for number, (name, _) in programs.items():
            print(f"{number}. {name}")

        print("106. Run all programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 0:
                print("Exiting program.")
                break

            elif choice == 106:
                run_all()

            elif choice in programs:
                print(f"\nRunning: {programs[choice][0]}")
                programs[choice][1]()

            else:
                print("Invalid choice. Enter 101 to 106 or 0.")

        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    main()
