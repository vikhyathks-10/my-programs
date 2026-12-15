
"""
MONTH 12 - DAY 15
ADVANCED SHORTEST PATH PROBLEMS

71. Cheapest Flights Within K Stops
72. Path with Maximum Probability
73. Minimum Cost to Reach Destination in Time
74. Shortest Path Visiting All Nodes
75. Second Minimum Time to Reach Destination
"""

import heapq
from collections import deque
from typing import List, Tuple


# ---------------------------------------------------------
# PROGRAM 71: CHEAPEST FLIGHTS WITHIN K STOPS
# ---------------------------------------------------------

def find_cheapest_price(
    n: int,
    flights: List[Tuple[int, int, int]],
    source: int,
    destination: int,
    k: int
) -> int:

    if n <= 0:
        raise ValueError("Number of cities must be positive.")

    if not (0 <= source < n and 0 <= destination < n):
        raise ValueError("Invalid source or destination.")

    if k < 0:
        raise ValueError("K must be non-negative.")

    infinity = 10**30

    # Minimum cost to reach each city using
    # at most the number of flights processed.
    distance: List[int] = [infinity] * n
    distance[source] = 0

    # K intermediate stops allow at most K + 1 flights.
    for _ in range(k + 1):

        # Snapshot: this round can use only distances
        # from the previous round.
        new_distance = distance.copy()

        for u, v, price in flights:

            if not (0 <= u < n and 0 <= v < n):
                raise ValueError("Flight contains an invalid city.")

            if price < 0:
                raise ValueError("Flight prices cannot be negative.")

            if distance[u] != infinity:

                new_distance[v] = min(
                    new_distance[v],
                    distance[u] + price
                )

        distance = new_distance

    if distance[destination] == infinity:
        return -1

    return distance[destination]


# ---------------------------------------------------------
# PROGRAM 72: PATH WITH MAXIMUM PROBABILITY
# ---------------------------------------------------------

def max_probability_path(
    n: int,
    edges: List[Tuple[int, int]],
    probabilities: List[float],
    start: int,
    end: int
) -> float:

    if n <= 0:
        raise ValueError("Number of nodes must be positive.")

    if not (0 <= start < n and 0 <= end < n):
        raise ValueError("Invalid start or end node.")

    if len(edges) != len(probabilities):
        raise ValueError("Edges and probabilities must match.")

    # Build an undirected weighted graph.
    graph: List[List[Tuple[int, float]]] = [
        [] for _ in range(n)
    ]

    for (u, v), probability in zip(edges, probabilities):

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Edge contains an invalid node.")

        if not 0.0 <= probability <= 1.0:
            raise ValueError("Probabilities must be between 0 and 1.")

        graph[u].append((v, probability))
        graph[v].append((u, probability))

    # best[node] = highest probability of reaching node.
    best: List[float] = [0.0] * n
    best[start] = 1.0

    # Python has a min-heap, so store negative probabilities.
    priority_queue: List[Tuple[float, int]] = [
        (-1.0, start)
    ]

    while priority_queue:

        negative_probability, node = heapq.heappop(
            priority_queue
        )

        probability = -negative_probability

        # Ignore outdated heap entries.
        if probability < best[node]:
            continue

        if node == end:
            return probability

        for neighbour, edge_probability in graph[node]:

            new_probability = (
                probability * edge_probability
            )

            if new_probability > best[neighbour]:

                best[neighbour] = new_probability

                heapq.heappush(
                    priority_queue,
                    (-new_probability, neighbour)
                )

    return 0.0


# ---------------------------------------------------------
# PROGRAM 73: MINIMUM COST TO REACH DESTINATION IN TIME
# ---------------------------------------------------------

def min_cost_with_time_limit(
    max_time: int,
    edges: List[Tuple[int, int, int]],
    passing_fees: List[int]
) -> int:

    n = len(passing_fees)

    if n == 0:
        raise ValueError("At least one city is required.")

    if max_time < 0:
        raise ValueError("Maximum time cannot be negative.")

    if any(fee < 0 for fee in passing_fees):
        raise ValueError("Passing fees cannot be negative.")

    # Build an undirected graph.
    graph: List[List[Tuple[int, int]]] = [
        [] for _ in range(n)
    ]

    for u, v, travel_time in edges:

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Edge contains an invalid city.")

        if travel_time <= 0:
            raise ValueError("Travel times must be positive.")

        graph[u].append((v, travel_time))
        graph[v].append((u, travel_time))

    infinity = 10**30

    # dp[t][city] = minimum fee to reach city
    # at exactly time t.
    dp: List[List[int]] = [
        [infinity] * n
        for _ in range(max_time + 1)
    ]

    # Pay the starting city's fee.
    dp[0][0] = passing_fees[0]

    for current_time in range(max_time + 1):

        for city in range(n):

            current_cost = dp[current_time][city]

            if current_cost == infinity:
                continue

            for neighbour, travel_time in graph[city]:

                new_time = current_time + travel_time

                if new_time <= max_time:

                    new_cost = (
                        current_cost + passing_fees[neighbour]
                    )

                    dp[new_time][neighbour] = min(
                        dp[new_time][neighbour],
                        new_cost
                    )

    # Destination is the last city (n - 1).
    answer = min(
        dp[time][n - 1]
        for time in range(max_time + 1)
    )

    if answer == infinity:
        return -1

    return answer


# ---------------------------------------------------------
# PROGRAM 74: SHORTEST PATH VISITING ALL NODES
# ---------------------------------------------------------

def shortest_path_visiting_all_nodes(
    graph: List[List[int]]
) -> int:

    n = len(graph)

    if n == 0:
        return 0

    if n > 20:
        raise ValueError(
            "Bitmask BFS is intended for small graphs."
        )

    if n == 1:
        return 0

    full_mask = (1 << n) - 1

    # Queue stores (current_node, visited_mask, distance).
    queue = deque()

    # Visited states: (node, mask).
    visited = set()

    # Start BFS from every node.
    for node in range(n):

        mask = 1 << node

        queue.append((node, mask, 0))
        visited.add((node, mask))

    while queue:

        node, mask, distance = queue.popleft()

        # Every node has been visited.
        if mask == full_mask:
            return distance

        for neighbour in graph[node]:

            new_mask = mask | (1 << neighbour)

            state = (neighbour, new_mask)

            if state not in visited:

                visited.add(state)

                queue.append(
                    (neighbour, new_mask, distance + 1)
                )

    return -1


# ---------------------------------------------------------
# PROGRAM 75: SECOND MINIMUM TIME TO REACH DESTINATION
# ---------------------------------------------------------

def second_minimum_time(
    n: int,
    edges: List[Tuple[int, int]],
    edge_time: int,
    change: int
) -> int:

    if n <= 0:
        raise ValueError("Number of nodes must be positive.")

    if edge_time <= 0 or change <= 0:
        raise ValueError("Edge time and signal change must be positive.")

    # Build an undirected graph.
    graph: List[List[int]] = [
        [] for _ in range(n)
    ]

    for u, v in edges:

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Edge contains an invalid node.")

        graph[u].append(v)
        graph[v].append(u)

    infinity = 10**30

    # first[node]  = earliest arrival time.
    # second[node] = second distinct arrival time.
    first: List[int] = [infinity] * n
    second: List[int] = [infinity] * n

    first[0] = 0

    # Min-heap: (arrival_time, node).
    priority_queue: List[Tuple[int, int]] = [
        (0, 0)
    ]

    while priority_queue:

        current_time, node = heapq.heappop(
            priority_queue
        )

        # Ignore arrivals that are not among the two best.
        if current_time > second[node]:
            continue

        # Find the time at which we can leave this node.
        # All signals are synchronized.
        departure_time = current_time

        signal_phase = departure_time // change

        # Odd phases are red.
        if signal_phase % 2 == 1:

            departure_time = (
                (signal_phase + 1) * change
            )

        arrival_time = departure_time + edge_time

        for neighbour in graph[node]:

            if arrival_time < first[neighbour]:

                # The previous first arrival becomes second.
                second[neighbour] = first[neighbour]
                first[neighbour] = arrival_time

                heapq.heappush(
                    priority_queue,
                    (arrival_time, neighbour)
                )

            elif first[neighbour] < arrival_time < second[neighbour]:

                second[neighbour] = arrival_time

                heapq.heappush(
                    priority_queue,
                    (arrival_time, neighbour)
                )

    if second[n - 1] == infinity:
        return -1

    return second[n - 1]


# ---------------------------------------------------------
# SAMPLE EXECUTION FUNCTIONS
# ---------------------------------------------------------

def program_71() -> None:

    print("\nPROGRAM 71: CHEAPEST FLIGHTS WITHIN K STOPS")

    n = 3
    flights = [
        (0, 1, 100),
        (1, 2, 100),
        (0, 2, 500)
    ]

    source = 0
    destination = 2
    k = 1

    result = find_cheapest_price(
        n, flights, source, destination, k
    )

    print("Flights:", flights)
    print("Source:", source)
    print("Destination:", destination)
    print("Maximum intermediate stops:", k)
    print("Cheapest price:", result)


def program_72() -> None:

    print("\nPROGRAM 72: PATH WITH MAXIMUM PROBABILITY")

    n = 3

    edges = [
        (0, 1),
        (1, 2),
        (0, 2)
    ]

    probabilities = [0.5, 0.5, 0.2]

    result = max_probability_path(
        n, edges, probabilities, 0, 2
    )

    print("Edges:", edges)
    print("Probabilities:", probabilities)
    print("Maximum probability:", result)


def program_73() -> None:

    print("\nPROGRAM 73: MINIMUM COST TO REACH DESTINATION IN TIME")

    max_time = 4

    edges = [
        (0, 1, 1),
        (1, 2, 2),
        (0, 2, 4)
    ]

    passing_fees = [1, 2, 3]

    result = min_cost_with_time_limit(
        max_time, edges, passing_fees
    )

    print("Maximum allowed time:", max_time)
    print("Roads:", edges)
    print("Passing fees:", passing_fees)
    print("Minimum cost:", result)


def program_74() -> None:

    print("\nPROGRAM 74: SHORTEST PATH VISITING ALL NODES")

    graph = [
        [1, 2, 3],
        [0],
        [0],
        [0]
    ]

    result = shortest_path_visiting_all_nodes(graph)

    print("Graph:", graph)
    print("Shortest path length:", result)


def program_75() -> None:

    print("\nPROGRAM 75: SECOND MINIMUM TIME TO REACH DESTINATION")

    n = 5

    edges = [
        (0, 1),
        (0, 2),
        (0, 3),
        (2, 3),
        (3, 4)
    ]

    edge_time = 3
    change = 5

    result = second_minimum_time(
        n, edges, edge_time, change
    )

    print("Number of nodes:", n)
    print("Edges:", edges)
    print("Travel time per edge:", edge_time)
    print("Signal change interval:", change)
    print("Second minimum arrival time:", result)


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------

def main() -> None:

    programs = {
        71: program_71,
        72: program_72,
        73: program_73,
        74: program_74,
        75: program_75
    }

    while True:

        print("\n" + "=" * 60)
        print("MONTH 12 - DAY 15: ADVANCED SHORTEST PATH PROBLEMS")
        print("=" * 60)

        print("71. Cheapest Flights Within K Stops")
        print("72. Path with Maximum Probability")
        print("73. Minimum Cost to Reach Destination in Time")
        print("74. Shortest Path Visiting All Nodes")
        print("75. Second Minimum Time to Reach Destination")
        print("76. Run All Programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            print("Exiting Day 15 programs. Keep practising!")
            break

        elif choice == 76:

            for program in programs.values():
                program()

        elif choice in programs:

            programs[choice]()

        else:
            print("Invalid choice. Select 71-76 or 0.")


if __name__ == "__main__":
    main()

