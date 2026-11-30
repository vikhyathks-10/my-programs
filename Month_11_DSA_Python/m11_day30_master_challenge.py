
import heapq
from collections import defaultdict


# ---------------------------------------------------------
# PROGRAM 146: N-QUEENS II
# ---------------------------------------------------------

def total_n_queens(n: int) -> int:
    """
    Count all distinct valid N-Queens arrangements.

    Uses bit manipulation to track occupied columns
    and diagonals.
    """

    if n < 1:
        raise ValueError("N must be at least 1.")

    full_mask = (1 << n) - 1

    def backtrack(
        columns: int,
        diagonals_left: int,
        diagonals_right: int
    ) -> int:
        # All queens have been placed.
        if columns == full_mask:
            return 1

        available = (
            full_mask
            & ~(columns | diagonals_left | diagonals_right)
        )

        count = 0

        while available:
            # Extract the rightmost available position.
            position = available & -available

            # Remove the selected position.
            available -= position

            count += backtrack(
                columns | position,
                (diagonals_left | position) << 1 & full_mask,
                (diagonals_right | position) >> 1
            )

        return count

    return backtrack(0, 0, 0)


def run_146() -> None:
    print("\nPROGRAM 146: N-QUEENS II")

    n = 4
    answer = total_n_queens(n)

    print("Board size:", n, "x", n)
    print("Total distinct arrangements:", answer)


# ---------------------------------------------------------
# PROGRAM 147: WORD LADDER II
# ---------------------------------------------------------

def find_ladders(
    begin_word: str,
    end_word: str,
    word_list: list[str]
) -> list[list[str]]:
    """
    Find all shortest transformation sequences.

    Each transformation changes exactly one character.
    Every intermediate word must exist in word_list.

    Uses BFS to find shortest paths and records all
    possible parents for backtracking.
    """

    if len(begin_word) != len(end_word):
        return []

    if begin_word == end_word:
        return [[begin_word]]

    word_set = {
        word for word in word_list
        if len(word) == len(begin_word)
    }

    if end_word not in word_set:
        return []

    parents: dict[str, set[str]] = defaultdict(set)

    # BFS starts from the beginning word.
    current_level = {begin_word}
    visited = {begin_word}
    found_end = False

    alphabet = "abcdefghijklmnopqrstuvwxyz"

    while current_level and not found_end:
        next_level: set[str] = set()

        for word in current_level:
            for index in range(len(word)):
                for character in alphabet:
                    if character == word[index]:
                        continue

                    neighbour = (
                        word[:index]
                        + character
                        + word[index + 1:]
                    )

                    if neighbour not in word_set:
                        continue

                    # Do not revisit words from earlier levels.
                    if neighbour not in visited:
                        next_level.add(neighbour)
                        parents[neighbour].add(word)

                        if neighbour == end_word:
                            found_end = True

                    # Keep all parents from the same BFS level.
                    elif neighbour in next_level:
                        parents[neighbour].add(word)

        visited.update(next_level)
        current_level = next_level

    if not found_end:
        return []

    # Reconstruct all shortest paths backwards.
    results: list[list[str]] = []
    path = [end_word]

    def backtrack(word: str) -> None:
        if word == begin_word:
            results.append(path[::-1])
            return

        for parent in sorted(parents[word]):
            path.append(parent)
            backtrack(parent)
            path.pop()

    backtrack(end_word)

    return sorted(results)


def run_147() -> None:
    print("\nPROGRAM 147: WORD LADDER II")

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

    answers = find_ladders(
        begin_word,
        end_word,
        word_list
    )

    print("Beginning word:", begin_word)
    print("Target word:", end_word)
    print("Dictionary:", word_list)

    print("All shortest transformation sequences:")

    if not answers:
        print("No valid transformation sequence found.")
    else:
        for sequence in answers:
            print(" -> ".join(sequence))


# ---------------------------------------------------------
# PROGRAM 148: CRITICAL CONNECTIONS IN A NETWORK
# ---------------------------------------------------------

def critical_connections(
    vertices: int,
    connections: list[tuple[int, int]]
) -> list[tuple[int, int]]:
    """
    Find all bridges in an undirected graph.

    An edge is a bridge if removing it disconnects
    its connected component.

    Uses Tarjan's discovery time and low-link values.
    Edge IDs correctly handle parallel edges.
    """

    if vertices <= 0:
        raise ValueError("Number of vertices must be positive.")

    adjacency: list[list[tuple[int, int]]] = [
        [] for _ in range(vertices)
    ]

    for edge_id, (u, v) in enumerate(connections):
        if not (0 <= u < vertices and 0 <= v < vertices):
            raise ValueError("Edge contains an invalid vertex.")

        adjacency[u].append((v, edge_id))
        adjacency[v].append((u, edge_id))

    discovery = [-1] * vertices
    low = [0] * vertices

    timer = 0
    bridges: list[tuple[int, int]] = []

    def dfs(node: int, parent_edge: int) -> None:
        nonlocal timer

        discovery[node] = timer
        low[node] = timer
        timer += 1

        for neighbour, edge_id in adjacency[node]:
            # Skip only the exact edge used to enter this node.
            if edge_id == parent_edge:
                continue

            if discovery[neighbour] == -1:
                dfs(neighbour, edge_id)

                low[node] = min(
                    low[node],
                    low[neighbour]
                )

                # No back edge can reach node's ancestors.
                if low[neighbour] > discovery[node]:
                    bridges.append(
                        (min(node, neighbour), max(node, neighbour))
                    )

            else:
                low[node] = min(
                    low[node],
                    discovery[neighbour]
                )

    # Start DFS from every unvisited vertex.
    # This also handles disconnected input graphs.
    for vertex in range(vertices):
        if discovery[vertex] == -1:
            dfs(vertex, -1)

    return sorted(bridges)


def run_148() -> None:
    print("\nPROGRAM 148: CRITICAL CONNECTIONS")

    vertices = 4

    connections = [
        (0, 1),
        (1, 2),
        (2, 0),
        (1, 3)
    ]

    bridges = critical_connections(vertices, connections)

    print("Number of vertices:", vertices)
    print("Connections:", connections)
    print("Critical connections:")

    for u, v in bridges:
        print(f"{u} -- {v}")

    print("Total bridges:", len(bridges))


# ---------------------------------------------------------
# PROGRAM 149: NETWORK DELAY TIME
# ---------------------------------------------------------

def network_delay_time(
    times: list[tuple[int, int, int]],
    vertices: int,
    source: int
) -> int:
    """
    Find the time needed for a signal to reach every node.

    Edge format: (u, v, travel_time).
    Vertices are numbered from 1 to N.

    Returns -1 if at least one node is unreachable.
    """

    if vertices <= 0 or not 1 <= source <= vertices:
        raise ValueError("Invalid number of vertices or source.")

    adjacency: list[list[tuple[int, int]]] = [
        [] for _ in range(vertices + 1)
    ]

    for u, v, weight in times:
        if not (1 <= u <= vertices and 1 <= v <= vertices):
            raise ValueError("Edge contains an invalid vertex.")

        if weight < 0:
            raise ValueError("Travel times cannot be negative.")

        adjacency[u].append((v, weight))

    distances: list[float] = [
        float("inf")
    ] * (vertices + 1)

    distances[source] = 0

    min_heap: list[tuple[int, int]] = [(0, source)]

    while min_heap:
        current_distance, node = heapq.heappop(min_heap)

        if current_distance > distances[node]:
            continue

        for neighbour, weight in adjacency[node]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance

                heapq.heappush(
                    min_heap,
                    (new_distance, neighbour)
                )

    # Every node must receive the signal.
    maximum_time = max(distances[1:])

    if maximum_time == float("inf"):
        return -1

    return int(maximum_time)


def run_149() -> None:
    print("\nPROGRAM 149: NETWORK DELAY TIME")

    vertices = 4
    times = [
        (2, 1, 1),
        (2, 3, 1),
        (3, 4, 1)
    ]

    source = 2

    answer = network_delay_time(
        times,
        vertices,
        source
    )

    print("Number of nodes:", vertices)
    print("Signal source:", source)
    print("Transmission edges:", times)
    print("Network delay time:", answer)


# ---------------------------------------------------------
# PROGRAM 150: MINIMUM COST TO CONNECT ALL CITIES
# ---------------------------------------------------------

class DisjointSet:
    def __init__(self, vertices: int) -> None:
        self.parent = list(range(vertices + 1))
        self.size = [1] * (vertices + 1)
        self.components = vertices

    def find(self, node: int) -> int:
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


def minimum_cost_to_connect_cities(
    vertices: int,
    connections: list[tuple[int, int, int]]
) -> int:
    """
    Find minimum cost to connect all cities.

    Edge format: (city1, city2, construction_cost).
    Cities are numbered from 1 to N.

    Uses Kruskal's Minimum Spanning Tree algorithm.
    Returns -1 if the graph is disconnected.
    """

    if vertices <= 0:
        raise ValueError("Number of cities must be positive.")

    for u, v, cost in connections:
        if not (1 <= u <= vertices and 1 <= v <= vertices):
            raise ValueError("Connection contains an invalid city.")

        if cost < 0:
            raise ValueError("Construction costs cannot be negative.")

    if vertices == 1:
        return 0

    sorted_connections = sorted(
        connections,
        key=lambda edge: edge[2]
    )

    dsu = DisjointSet(vertices)
    total_cost = 0
    selected_edges = 0

    for u, v, cost in sorted_connections:
        if dsu.union(u, v):
            total_cost += cost
            selected_edges += 1

            if selected_edges == vertices - 1:
                return total_cost

    return -1


def run_150() -> None:
    print("\nPROGRAM 150: MINIMUM COST TO CONNECT ALL CITIES")

    vertices = 3

    connections = [
        (1, 2, 5),
        (1, 3, 6),
        (2, 3, 1)
    ]

    answer = minimum_cost_to_connect_cities(
        vertices,
        connections
    )

    print("Number of cities:", vertices)
    print("Possible connections:", connections)

    if answer == -1:
        print("It is impossible to connect all cities.")
    else:
        print("Minimum total construction cost:", answer)


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------

def main() -> None:
    programs = {
        146: run_146,
        147: run_147,
        148: run_148,
        149: run_149,
        150: run_150
    }

    while True:
        print("\n" + "=" * 60)
        print("MONTH 11 - DAY 30: MASTER CHALLENGE")
        print("=" * 60)

        print("146. N-Queens II")
        print("147. Word Ladder II")
        print("148. Critical Connections in a Network")
        print("149. Network Delay Time")
        print("150. Minimum Cost to Connect All Cities")
        print("151. Run All Programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            print("Month 11 Master Challenge completed. Goodbye!")
            break

        if choice == 151:
            for program in programs.values():
                program()
        elif choice in programs:
            programs[choice]()
        else:
            print("Invalid choice. Please select 146-151 or 0.")


if __name__ == "__main__":
    main()
