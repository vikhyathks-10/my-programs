
import heapq
from collections import defaultdict
from typing import Optional


# ---------------------------------------------------------
# PROGRAM 141: NUMBER OF WAYS TO ARRIVE AT DESTINATION
# ---------------------------------------------------------

def count_shortest_paths(
    vertices: int,
    roads: list[tuple[int, int, int]],
    source: int,
    destination: int
) -> int:
    """
    Count the number of shortest paths in an undirected
    weighted graph.

    Edge format: (u, v, weight).
    Assumes strictly positive edge weights.

    Returns the answer modulo 1_000_000_007.
    """

    if vertices <= 0:
        raise ValueError("Number of vertices must be positive.")

    if not (0 <= source < vertices and 0 <= destination < vertices):
        raise ValueError("Invalid source or destination.")

    adjacency: list[list[tuple[int, int]]] = [
        [] for _ in range(vertices)
    ]

    for u, v, weight in roads:
        if not (0 <= u < vertices and 0 <= v < vertices):
            raise ValueError("Edge contains an invalid vertex.")

        if weight <= 0:
            raise ValueError("Edge weights must be positive.")

        adjacency[u].append((v, weight))
        adjacency[v].append((u, weight))

    MOD = 1_000_000_007

    distances: list[float] = [float("inf")] * vertices
    ways = [0] * vertices

    distances[source] = 0
    ways[source] = 1

    min_heap: list[tuple[float, int]] = [(0, source)]

    while min_heap:
        current_distance, node = heapq.heappop(min_heap)

        if current_distance > distances[node]:
            continue

        for neighbour, weight in adjacency[node]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                ways[neighbour] = ways[node]

                heapq.heappush(
                    min_heap,
                    (new_distance, neighbour)
                )

            elif new_distance == distances[neighbour]:
                ways[neighbour] = (
                    ways[neighbour] + ways[node]
                ) % MOD

    return ways[destination]


def run_141() -> None:
    print("\nPROGRAM 141: NUMBER OF WAYS TO ARRIVE AT DESTINATION")

    vertices = 7

    roads = [
        (0, 6, 7),
        (0, 1, 2),
        (1, 2, 3),
        (1, 3, 3),
        (6, 3, 3),
        (3, 5, 1),
        (6, 5, 1),
        (2, 5, 1),
        (0, 4, 5),
        (4, 6, 2)
    ]

    source = 0
    destination = 6

    answer = count_shortest_paths(
        vertices,
        roads,
        source,
        destination
    )

    print("Source:", source)
    print("Destination:", destination)
    print("Number of shortest paths:", answer)


# ---------------------------------------------------------
# PROGRAM 142: MINIMUM COST TO CONNECT ALL POINTS
# ---------------------------------------------------------

def manhattan_distance(
    first: tuple[int, int],
    second: tuple[int, int]
) -> int:
    """Calculate Manhattan distance between two points."""

    return (
        abs(first[0] - second[0])
        + abs(first[1] - second[1])
    )


def min_cost_connect_points(
    points: list[tuple[int, int]]
) -> int:
    """
    Find minimum cost to connect all points.

    Uses Prim's algorithm with Manhattan distances.
    """

    vertices = len(points)

    if vertices <= 1:
        return 0

    visited = [False] * vertices
    min_cost = [float("inf")] * vertices

    min_cost[0] = 0
    total_cost = 0

    for _ in range(vertices):
        current = -1

        # Find the unvisited point with minimum connection cost.
        for vertex in range(vertices):
            if not visited[vertex]:
                if (
                    current == -1
                    or min_cost[vertex] < min_cost[current]
                ):
                    current = vertex

        if current == -1:
            break

        visited[current] = True
        total_cost += int(min_cost[current])

        # Update costs of connecting remaining points.
        for neighbour in range(vertices):
            if not visited[neighbour]:
                distance = manhattan_distance(
                    points[current],
                    points[neighbour]
                )

                min_cost[neighbour] = min(
                    min_cost[neighbour],
                    distance
                )

    return total_cost


def run_142() -> None:
    print("\nPROGRAM 142: MINIMUM COST TO CONNECT ALL POINTS")

    points = [
        (0, 0),
        (2, 2),
        (3, 10),
        (5, 2),
        (7, 0)
    ]

    answer = min_cost_connect_points(points)

    print("Points:", points)
    print("Minimum connection cost:", answer)


# ---------------------------------------------------------
# PROGRAM 143: SWIM IN RISING WATER
# ---------------------------------------------------------

def swim_in_rising_water(
    grid: list[list[int]]
) -> int:
    """
    Find the minimum water level needed to travel
    from the top-left to bottom-right cell.

    Path cost = maximum elevation on the path.
    """

    if not grid or not grid[0]:
        raise ValueError("Grid cannot be empty.")

    rows = len(grid)
    cols = len(grid[0])

    if any(len(row) != cols for row in grid):
        raise ValueError("Grid must be rectangular.")

    distances: list[list[float]] = [
        [float("inf")] * cols for _ in range(rows)
    ]

    distances[0][0] = grid[0][0]

    min_heap: list[tuple[int, int, int]] = [
        (grid[0][0], 0, 0)
    ]

    directions = [
        (0, 1),
        (1, 0),
        (0, -1),
        (-1, 0)
    ]

    while min_heap:
        water_level, row, col = heapq.heappop(min_heap)

        if water_level > distances[row][col]:
            continue

        if row == rows - 1 and col == cols - 1:
            return water_level

        for row_change, col_change in directions:
            new_row = row + row_change
            new_col = col + col_change

            if (
                0 <= new_row < rows
                and 0 <= new_col < cols
            ):
                new_level = max(
                    water_level,
                    grid[new_row][new_col]
                )

                if new_level < distances[new_row][new_col]:
                    distances[new_row][new_col] = new_level

                    heapq.heappush(
                        min_heap,
                        (new_level, new_row, new_col)
                    )

    return -1


def run_143() -> None:
    print("\nPROGRAM 143: SWIM IN RISING WATER")

    grid = [
        [0, 2],
        [1, 3]
    ]

    answer = swim_in_rising_water(grid)

    print("Elevation grid:")

    for row in grid:
        print(row)

    print("Minimum required water level:", answer)


# ---------------------------------------------------------
# PROGRAM 144: PATH WITH MINIMUM EFFORT
# ---------------------------------------------------------

def minimum_effort_path(
    heights: list[list[int]]
) -> int:
    """
    Find a path minimizing the maximum absolute height
    difference between adjacent cells.

    Uses Dijkstra's algorithm with minimax path cost.
    """

    if not heights or not heights[0]:
        raise ValueError("Grid cannot be empty.")

    rows = len(heights)
    cols = len(heights[0])

    if any(len(row) != cols for row in heights):
        raise ValueError("Grid must be rectangular.")

    efforts: list[list[float]] = [
        [float("inf")] * cols for _ in range(rows)
    ]

    efforts[0][0] = 0

    min_heap: list[tuple[int, int, int]] = [
        (0, 0, 0)
    ]

    directions = [
        (0, 1),
        (1, 0),
        (0, -1),
        (-1, 0)
    ]

    while min_heap:
        current_effort, row, col = heapq.heappop(min_heap)

        if current_effort > efforts[row][col]:
            continue

        if row == rows - 1 and col == cols - 1:
            return current_effort

        for row_change, col_change in directions:
            new_row = row + row_change
            new_col = col + col_change

            if (
                0 <= new_row < rows
                and 0 <= new_col < cols
            ):
                difference = abs(
                    heights[row][col]
                    - heights[new_row][new_col]
                )

                new_effort = max(
                    current_effort,
                    difference
                )

                if new_effort < efforts[new_row][new_col]:
                    efforts[new_row][new_col] = new_effort

                    heapq.heappush(
                        min_heap,
                        (new_effort, new_row, new_col)
                    )

    return -1


def run_144() -> None:
    print("\nPROGRAM 144: PATH WITH MINIMUM EFFORT")

    heights = [
        [1, 2, 2],
        [3, 8, 2],
        [5, 3, 5]
    ]

    answer = minimum_effort_path(heights)

    print("Height grid:")

    for row in heights:
        print(row)

    print("Minimum effort:", answer)


# ---------------------------------------------------------
# PROGRAM 145: RECONSTRUCT ITINERARY
# ---------------------------------------------------------

def reconstruct_itinerary(
    tickets: list[tuple[str, str]],
    start: str = "JFK"
) -> Optional[list[str]]:
    """
    Reconstruct the lexicographically smallest itinerary
    using every ticket exactly once.

    Uses Hierholzer's algorithm.

    Returns None if all tickets cannot be used in one
    itinerary starting from the given airport.
    """

    adjacency: dict[str, list[str]] = defaultdict(list)

    for departure, arrival in tickets:
        adjacency[departure].append(arrival)

    # Reverse sorting allows the smallest destination
    # to be removed efficiently using pop().
    for airport in adjacency:
        adjacency[airport].sort(reverse=True)

    stack = [start]
    itinerary: list[str] = []

    while stack:
        airport = stack[-1]

        if adjacency[airport]:
            next_airport = adjacency[airport].pop()
            stack.append(next_airport)
        else:
            itinerary.append(stack.pop())

    itinerary.reverse()

    # A valid itinerary must use every ticket.
    if len(itinerary) != len(tickets) + 1:
        return None

    return itinerary


def run_145() -> None:
    print("\nPROGRAM 145: RECONSTRUCT ITINERARY")

    tickets = [
        ("JFK", "SFO"),
        ("JFK", "ATL"),
        ("SFO", "ATL"),
        ("ATL", "JFK"),
        ("ATL", "SFO")
    ]

    start = "JFK"

    answer = reconstruct_itinerary(tickets, start)

    print("Tickets:")

    for departure, arrival in tickets:
        print(f"{departure} -> {arrival}")

    print("Starting airport:", start)

    if answer is None:
        print("No valid itinerary exists.")
    else:
        print("Lexicographically smallest itinerary:")
        print(" -> ".join(answer))


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------

def main() -> None:
    programs = {
        141: run_141,
        142: run_142,
        143: run_143,
        144: run_144,
        145: run_145
    }

    while True:
        print("\n" + "=" * 60)
        print("MONTH 11 - DAY 29: ADVANCED MIXED GRAPH CHALLENGES")
        print("=" * 60)

        print("141. Number of Ways to Arrive at Destination")
        print("142. Minimum Cost to Connect All Points")
        print("143. Swim in Rising Water")
        print("144. Path with Minimum Effort")
        print("145. Reconstruct Itinerary")
        print("146. Run All Programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            print("Exiting Day 29 programs. Goodbye!")
            break

        if choice == 146:
            for program in programs.values():
                program()
        elif choice in programs:
            programs[choice]()
        else:
            print("Invalid choice. Please select 141-146 or 0.")


if __name__ == "__main__":
    main()
