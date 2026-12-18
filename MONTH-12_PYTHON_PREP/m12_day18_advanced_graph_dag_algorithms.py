
from collections import deque
from typing import List, Optional, Tuple


# ---------------------------------------------------------
# PROGRAM 86: LONGEST PATH IN A DIRECTED ACYCLIC GRAPH
# ---------------------------------------------------------

def longest_path_dag(
    n: int,
    edges: List[Tuple[int, int, int]],
    source: int
) -> List[Optional[int]]:

    if n <= 0 or not 0 <= source < n:
        raise ValueError("Invalid number of vertices or source.")

    graph: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
    indegree = [0] * n

    for u, v, weight in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

        graph[u].append((v, weight))
        indegree[v] += 1

    # Topological sorting using Kahn's algorithm.
    queue = deque(
        vertex for vertex in range(n)
        if indegree[vertex] == 0
    )

    topological_order: List[int] = []

    while queue:
        u = queue.popleft()
        topological_order.append(u)

        for v, _ in graph[u]:
            indegree[v] -= 1

            if indegree[v] == 0:
                queue.append(v)

    if len(topological_order) != n:
        raise ValueError("Graph contains a cycle; it is not a DAG.")

    # Initialize distances.
    distance: List[Optional[int]] = [None] * n
    distance[source] = 0

    # Dynamic programming over topological order.
    for u in topological_order:
        current_distance = distance[u]

        if current_distance is None:
            continue

        for v, weight in graph[u]:
            new_distance = current_distance + weight
            existing_distance = distance[v]

            if (
                existing_distance is None
                or new_distance > existing_distance
            ):
                distance[v] = new_distance

    return distance


# ---------------------------------------------------------
# PROGRAM 87: PARALLEL COURSES
# ---------------------------------------------------------

def minimum_semesters(
    n: int,
    relations: List[Tuple[int, int]]
) -> int:

    if n < 0:
        raise ValueError("Number of courses cannot be negative.")

    graph: List[List[int]] = [[] for _ in range(n + 1)]
    indegree = [0] * (n + 1)

    for u, v in relations:
        if not (1 <= u <= n and 1 <= v <= n):
            raise ValueError("Invalid course number.")

        graph[u].append(v)
        indegree[v] += 1

    queue = deque(
        course for course in range(1, n + 1)
        if indegree[course] == 0
    )

    semesters = 0
    completed = 0

    while queue:
        semester_size = len(queue)
        semesters += 1

        # Process all courses available this semester.
        for _ in range(semester_size):
            course = queue.popleft()
            completed += 1

            for next_course in graph[course]:
                indegree[next_course] -= 1

                if indegree[next_course] == 0:
                    queue.append(next_course)

    if completed != n:
        return -1

    return semesters


# ---------------------------------------------------------
# PROGRAM 88: SORT ITEMS BY GROUPS RESPECTING DEPENDENCIES
# ---------------------------------------------------------

def sort_items_by_groups(
    n: int,
    m: int,
    group: List[int],
    before_items: List[List[int]]
) -> List[int]:

    if n < 0 or m < 0:
        raise ValueError("Invalid item or group count.")

    if len(group) != n or len(before_items) != n:
        raise ValueError("Input lengths must match n.")

    # Assign a unique group to every ungrouped item.
    groups = group[:]
    next_group = m

    for i in range(n):
        if groups[i] == -1:
            groups[i] = next_group
            next_group += 1
        elif not 0 <= groups[i] < m:
            raise ValueError("Invalid group number.")

    total_groups = next_group

    item_graph: List[List[int]] = [[] for _ in range(n)]
    group_graph: List[List[int]] = [[] for _ in range(total_groups)]

    item_indegree = [0] * n
    group_indegree = [0] * total_groups

    for item in range(n):
        for prerequisite in before_items[item]:

            if not 0 <= prerequisite < n:
                raise ValueError("Invalid prerequisite item.")

            # Item dependency: prerequisite -> current item.
            item_graph[prerequisite].append(item)
            item_indegree[item] += 1

            prerequisite_group = groups[prerequisite]
            current_group = groups[item]

            # Add group dependency only when groups differ.
            if prerequisite_group != current_group:
                group_graph[prerequisite_group].append(current_group)
                group_indegree[current_group] += 1

    def topological_sort(
        graph: List[List[int]],
        indegrees: List[int]
    ) -> List[int]:

        queue = deque(
            i for i in range(len(graph))
            if indegrees[i] == 0
        )

        order: List[int] = []

        while queue:
            u = queue.popleft()
            order.append(u)

            for v in graph[u]:
                indegrees[v] -= 1

                if indegrees[v] == 0:
                    queue.append(v)

        return order

    # Sort groups and items separately.
    group_order = topological_sort(group_graph, group_indegree)
    item_order = topological_sort(item_graph, item_indegree)

    if len(group_order) != total_groups:
        return []

    if len(item_order) != n:
        return []

    # Collect items by their groups.
    items_by_group: List[List[int]] = [[] for _ in range(total_groups)]

    for item in item_order:
        items_by_group[groups[item]].append(item)

    answer: List[int] = []

    for current_group in group_order:
        answer.extend(items_by_group[current_group])

    return answer


# ---------------------------------------------------------
# PROGRAM 89: ALL ANCESTORS OF A NODE IN A DAG
# ---------------------------------------------------------

def get_ancestors(
    n: int,
    edges: List[Tuple[int, int]]
) -> List[List[int]]:

    if n < 0:
        raise ValueError("Number of vertices cannot be negative.")

    graph: List[List[int]] = [[] for _ in range(n)]
    indegree = [0] * n

    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex in edge.")

        graph[u].append(v)
        indegree[v] += 1

    queue = deque(
        vertex for vertex in range(n)
        if indegree[vertex] == 0
    )

    ancestors: List[set[int]] = [set() for _ in range(n)]
    processed = 0

    while queue:
        u = queue.popleft()
        processed += 1

        for v in graph[u]:

            # Add direct ancestor.
            ancestors[v].add(u)

            # Add all ancestors of u.
            ancestors[v].update(ancestors[u])

            indegree[v] -= 1

            if indegree[v] == 0:
                queue.append(v)

    if processed != n:
        raise ValueError("Graph contains a cycle; it is not a DAG.")

    return [
        sorted(ancestor_set)
        for ancestor_set in ancestors
    ]


# ---------------------------------------------------------
# PROGRAM 90: MAXIMUM EMPLOYEES TO BE INVITED TO A MEETING
# ---------------------------------------------------------

def maximum_invitations(favorite: List[int]) -> int:

    n = len(favorite)

    if n == 0:
        return 0

    if any(not 0 <= person < n for person in favorite):
        raise ValueError("Invalid favorite-person index.")

    indegree = [0] * n

    for person in range(n):
        indegree[favorite[person]] += 1

    # Longest incoming chain ending at each employee.
    longest_chain = [1] * n

    queue = deque(
        person for person in range(n)
        if indegree[person] == 0
    )

    # Remove nodes that are not part of cycles.
    while queue:
        u = queue.popleft()
        v = favorite[u]

        longest_chain[v] = max(
            longest_chain[v],
            longest_chain[u] + 1
        )

        indegree[v] -= 1

        if indegree[v] == 0:
            queue.append(v)

    # Find the largest cycle of length >= 3.
    largest_cycle = 0

    # Sum all mutual pairs and their incoming chains.
    mutual_pair_total = 0

    visited = [False] * n

    for start in range(n):

        if indegree[start] == 0 or visited[start]:
            continue

        cycle: List[int] = []
        current = start

        while not visited[current]:
            visited[current] = True
            cycle.append(current)
            current = favorite[current]

        cycle_length = len(cycle)

        if cycle_length == 2:
            a, b = cycle

            mutual_pair_total += (
                longest_chain[a] + longest_chain[b]
            )
        else:
            largest_cycle = max(
                largest_cycle,
                cycle_length
            )

    return max(largest_cycle, mutual_pair_total)


# ---------------------------------------------------------
# SAMPLE TESTS - RUN ALL PROGRAMS
# ---------------------------------------------------------

def run_all() -> None:

    print("\nPROGRAM 86: LONGEST PATH IN DAG")

    edges_86 = [
        (0, 1, 5),
        (0, 2, 3),
        (1, 3, 6),
        (2, 3, 4),
        (1, 2, 2),
        (2, 4, 2),
        (3, 4, 1)
    ]

    print("Longest distances:", longest_path_dag(5, edges_86, 0))
    print("Expected: [0, 5, 7, 11, 12]")

    print("\nPROGRAM 87: PARALLEL COURSES")

    relations_87 = [
        (1, 3),
        (2, 3),
        (3, 4)
    ]

    print("Minimum semesters:", minimum_semesters(4, relations_87))
    print("Expected: 3")

    print("\nPROGRAM 88: SORT ITEMS BY GROUPS")

    group_88 = [-1, -1, 1, 0, 0, 1, 0, -1]

    before_88 = [
        [],
        [6],
        [5],
        [6],
        [3, 6],
        [],
        [],
        []
    ]

    result_88 = sort_items_by_groups(
        8, 2, group_88, before_88
    )

    print("Sorted items:", result_88)
    print("Expected: a valid ordering respecting all dependencies.")

    print("\nPROGRAM 89: ALL ANCESTORS")

    edges_89 = [
        (0, 3),
        (0, 4),
        (1, 3),
        (2, 4),
        (2, 7),
        (3, 5),
        (3, 6),
        (3, 7),
        (4, 6)
    ]

    print("Ancestors:", get_ancestors(8, edges_89))

    print(
        "Expected:",
        [
            [],
            [],
            [],
            [0, 1],
            [0, 2],
            [0, 1, 3],
            [0, 1, 2, 3, 4],
            [0, 1, 2, 3]
        ]
    )

    print("\nPROGRAM 90: MAXIMUM EMPLOYEES")

    favorite_90 = [2, 2, 1, 2]

    print("Maximum invitations:", maximum_invitations(favorite_90))
    print("Expected: 3")


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def main() -> None:

    programs = {
        86: (
            "Longest Path in DAG",
            lambda: print(
                longest_path_dag(
                    5,
                    [
                        (0, 1, 5),
                        (0, 2, 3),
                        (1, 3, 6),
                        (2, 3, 4),
                        (1, 2, 2),
                        (2, 4, 2),
                        (3, 4, 1)
                    ],
                    0
                )
            )
        ),

        87: (
            "Parallel Courses",
            lambda: print(
                minimum_semesters(
                    4,
                    [(1, 3), (2, 3), (3, 4)]
                )
            )
        ),

        88: (
            "Sort Items by Groups",
            lambda: print(
                sort_items_by_groups(
                    8,
                    2,
                    [-1, -1, 1, 0, 0, 1, 0, -1],
                    [[], [6], [5], [6], [3, 6], [], [], []]
                )
            )
        ),

        89: (
            "All Ancestors in DAG",
            lambda: print(
                get_ancestors(
                    8,
                    [
                        (0, 3),
                        (0, 4),
                        (1, 3),
                        (2, 4),
                        (2, 7),
                        (3, 5),
                        (3, 6),
                        (3, 7),
                        (4, 6)
                    ]
                )
            )
        ),

        90: (
            "Maximum Employees",
            lambda: print(
                maximum_invitations([2, 2, 1, 2])
            )
        )
    }

    while True:

        print("\n========== MONTH 12 DAY 18 ==========")

        for number, (name, _) in programs.items():
            print(f"{number}. {name}")

        print("91. Run all programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 0:
                print("Exiting program.")
                break

            elif choice == 91:
                run_all()

            elif choice in programs:
                print(f"\nRunning: {programs[choice][0]}")
                programs[choice][1]()

            else:
                print("Invalid choice. Enter 86 to 91 or 0.")

        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    main()
