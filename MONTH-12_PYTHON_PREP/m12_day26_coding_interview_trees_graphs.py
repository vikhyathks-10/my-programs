
from collections import defaultdict, deque
from typing import Dict, List, Optional, Set, Tuple


# =========================================================
# TREE NODE DEFINITION
# =========================================================

class TreeNode:

    def __init__(
        self,
        value: int,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None
    ) -> None:

        self.value = value
        self.left = left
        self.right = right


# =========================================================
# PROGRAM 126: SERIALIZE AND DESERIALIZE BINARY TREE
# =========================================================

class Codec:
    """
    Serialize:
        Convert a binary tree into a string.

    Deserialize:
        Reconstruct the original binary tree.

    Uses level-order traversal (BFS).

    Time: O(N) for both operations.
    Space: O(N).
    """

    def serialize(self, root: Optional[TreeNode]) -> str:

        if root is None:
            return "[]"

        result: List[str] = []

        queue: deque[Optional[TreeNode]] = deque([root])

        while queue:

            node = queue.popleft()

            if node is None:

                result.append("null")

            else:

                result.append(str(node.value))

                queue.append(node.left)
                queue.append(node.right)

        # Remove unnecessary trailing null values.
        while result and result[-1] == "null":
            result.pop()

        return "[" + ",".join(result) + "]"

    def deserialize(self, data: str) -> Optional[TreeNode]:

        data = data.strip()

        if data == "[]" or not data:
            return None

        if not data.startswith("[") or not data.endswith("]"):
            raise ValueError("Invalid serialized tree format.")

        content = data[1:-1].strip()

        if not content:
            return None

        values = [
            value.strip()
            for value in content.split(",")
        ]

        if values[0] == "null":
            raise ValueError("Root node cannot be null.")

        root = TreeNode(int(values[0]))

        queue: deque[TreeNode] = deque([root])

        index = 1

        while queue and index < len(values):

            current = queue.popleft()

            # Process left child.
            if index < len(values):

                if values[index] != "null":

                    current.left = TreeNode(
                        int(values[index])
                    )

                    queue.append(current.left)

                index += 1

            # Process right child.
            if index < len(values):

                if values[index] != "null":

                    current.right = TreeNode(
                        int(values[index])
                    )

                    queue.append(current.right)

                index += 1

        if index < len(values):
            raise ValueError("Invalid serialized tree structure.")

        return root


def print_tree_level_order(
    root: Optional[TreeNode]
) -> List[Optional[int]]:
    """
    Display the tree in level-order form.
    """

    if root is None:
        return []

    result: List[Optional[int]] = []

    queue: deque[Optional[TreeNode]] = deque([root])

    while queue:

        node = queue.popleft()

        if node is None:

            result.append(None)

        else:

            result.append(node.value)

            queue.append(node.left)
            queue.append(node.right)

    while result and result[-1] is None:
        result.pop()

    return result


# =========================================================
# PROGRAM 127: BINARY TREE MAXIMUM PATH SUM
# =========================================================

def binary_tree_max_path_sum(
    root: Optional[TreeNode]
) -> int:
    """
    Find the maximum sum of any non-empty path.

    A path can start and end at any nodes.
    It does not have to pass through the root.

    Uses postorder DFS.

    Time: O(N).
    Space: O(H), recursion stack.
    """

    if root is None:
        raise ValueError("Tree must contain at least one node.")

    maximum_sum = -(10**30)

    def maximum_gain(node: Optional[TreeNode]) -> int:

        nonlocal maximum_sum

        if node is None:
            return 0

        # Ignore negative contributions.
        left_gain = max(
            0,
            maximum_gain(node.left)
        )

        right_gain = max(
            0,
            maximum_gain(node.right)
        )

        # A path passing through this node
        # may use both left and right branches.
        current_path_sum = (
            node.value
            + left_gain
            + right_gain
        )

        maximum_sum = max(
            maximum_sum,
            current_path_sum
        )

        # Return only one branch to the parent.
        return node.value + max(
            left_gain,
            right_gain
        )

    maximum_gain(root)

    return maximum_sum


# =========================================================
# PROGRAM 128: WORD LADDER II
# =========================================================

def word_ladder_ii(
    begin_word: str,
    end_word: str,
    word_list: List[str]
) -> List[List[str]]:
    """
    Find all shortest transformation sequences.

    Every transformation changes exactly one character.
    Every intermediate word must belong to the dictionary.

    Uses:
        BFS to discover shortest paths.
        Parent tracking to preserve all shortest paths.
        DFS backtracking to reconstruct sequences.

    Let N = number of words.
    Let L = word length.
    Output can be exponential.

    BFS complexity: O(N * L * 26) approximately.
    Reconstruction: output-dependent.
    """

    if len(begin_word) != len(end_word):
        return []

    if begin_word == end_word:
        return [[begin_word]]

    word_set: Set[str] = {
        word
        for word in word_list
        if len(word) == len(begin_word)
    }

    if end_word not in word_set:
        return []

    word_set.add(begin_word)

    parents: Dict[str, List[str]] = defaultdict(list)

    queue: deque[str] = deque([begin_word])

    visited: Set[str] = {begin_word}

    found_end = False

    word_length = len(begin_word)

    # BFS level by level.
    while queue and not found_end:

        level_size = len(queue)

        # Words visited in this level are marked
        # after the entire level has been processed.
        level_visited: Set[str] = set()

        for _ in range(level_size):

            current = queue.popleft()

            characters = list(current)

            for position in range(word_length):

                original_character = characters[position]

                for character_code in range(26):

                    replacement = chr(
                        ord("a") + character_code
                    )

                    if replacement == original_character:
                        continue

                    characters[position] = replacement

                    next_word = "".join(characters)

                    if next_word not in word_set:
                        continue

                    if next_word not in visited:

                        if next_word not in level_visited:

                            level_visited.add(next_word)
                            queue.append(next_word)

                        parents[next_word].append(current)

                        if next_word == end_word:
                            found_end = True

                    elif next_word in level_visited:

                        # Another shortest parent may reach
                        # the same word in the current BFS level.
                        if current not in parents[next_word]:
                            parents[next_word].append(current)

                characters[position] = original_character

        visited.update(level_visited)

    if not found_end:
        return []

    # Reconstruct every shortest sequence.
    result: List[List[str]] = []

    path: List[str] = [end_word]

    def backtrack(word: str) -> None:

        if word == begin_word:

            result.append(path[::-1])
            return

        for parent in parents[word]:

            path.append(parent)

            backtrack(parent)

            path.pop()

    backtrack(end_word)

    return result


# =========================================================
# PROGRAM 129: SHORTEST PATH VISITING ALL NODES
# =========================================================

def shortest_path_visiting_all_nodes(
    graph: List[List[int]]
) -> int:
    """
    Find the minimum number of edges required
    to visit every node.

    The path may start at any node.
    Nodes and edges may be visited more than once.

    Uses multi-source BFS + bitmask.

    Time: O(N * 2^N + E * 2^N).
    Space: O(N * 2^N).

    Practical for small graphs, typically N <= 20.
    """

    n = len(graph)

    if n == 0 or n == 1:
        return 0

    if n > 20:
        raise ValueError(
            "Bitmask BFS is intended for graphs with at most 20 nodes."
        )

    target_mask = (1 << n) - 1

    queue: deque[Tuple[int, int, int]] = deque()

    visited: Set[Tuple[int, int]] = set()

    # Start BFS simultaneously from every node.
    for node in range(n):

        mask = 1 << node

        queue.append((node, mask, 0))

        visited.add((node, mask))

    while queue:

        node, mask, distance = queue.popleft()

        if mask == target_mask:
            return distance

        for neighbour in graph[node]:

            new_mask = mask | (1 << neighbour)

            state = (neighbour, new_mask)

            if state not in visited:

                visited.add(state)

                queue.append(
                    (
                        neighbour,
                        new_mask,
                        distance + 1
                    )
                )

    return -1


# =========================================================
# PROGRAM 130: CRITICAL CONNECTIONS IN A NETWORK
# =========================================================

def critical_connections(
    n: int,
    connections: List[List[int]]
) -> List[List[int]]:
    """
    Find all bridges in an undirected graph.

    A bridge is an edge whose removal increases
    the number of connected components.

    Uses Tarjan's DFS algorithm.

    discovery[node] = discovery time of node.
    low[node] = earliest reachable discovery time.

    An edge (u, v) is a bridge if:

        low[v] > discovery[u]

    Time: O(V + E).
    Space: O(V + E).
    """

    if n < 0:
        raise ValueError("Number of nodes cannot be negative.")

    if n == 0:
        return []

    adjacency: List[List[Tuple[int, int]]] = [
        [] for _ in range(n)
    ]

    for edge_id, edge in enumerate(connections):

        if len(edge) != 2:
            raise ValueError("Each edge must contain two vertices.")

        u, v = edge

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Edge contains an invalid vertex.")

        if u == v:
            continue

        # Edge ID distinguishes parallel edges.
        adjacency[u].append((v, edge_id))
        adjacency[v].append((u, edge_id))

    discovery = [-1] * n
    low = [0] * n

    timer = 0

    bridges: List[List[int]] = []

    def dfs(node: int, parent_edge: int) -> None:

        nonlocal timer

        discovery[node] = timer
        low[node] = timer

        timer += 1

        for neighbour, edge_id in adjacency[node]:

            # Skip only the exact edge used to enter
            # this node, not every edge to its parent.
            if edge_id == parent_edge:
                continue

            if discovery[neighbour] == -1:

                dfs(neighbour, edge_id)

                low[node] = min(
                    low[node],
                    low[neighbour]
                )

                # Bridge condition.
                if low[neighbour] > discovery[node]:

                    bridges.append([
                        node,
                        neighbour
                    ])

            else:

                # Back edge to an already discovered vertex.
                low[node] = min(
                    low[node],
                    discovery[neighbour]
                )

    # Support disconnected graphs.
    for node in range(n):

        if discovery[node] == -1:
            dfs(node, -1)

    return bridges


# =========================================================
# PROGRAM 126 DEMO: SERIALIZE AND DESERIALIZE
# =========================================================

def run_serialize_demo() -> None:

    # Construct the following tree:
    #
    #          1
    #         / \
    #        2   3
    #           / \
    #          4   5

    root = TreeNode(
        1,
        TreeNode(2),
        TreeNode(
            3,
            TreeNode(4),
            TreeNode(5)
        )
    )

    codec = Codec()

    serialized = codec.serialize(root)

    print("Original tree:")
    print(print_tree_level_order(root))

    print("\nSerialized tree:")
    print(serialized)

    reconstructed = codec.deserialize(serialized)

    print("\nDeserialized tree:")
    print(print_tree_level_order(reconstructed))

    print("\nExpected serialization: [1,2,3,null,null,4,5]")


# =========================================================
# PROGRAM 127 DEMO: MAXIMUM PATH SUM
# =========================================================

def run_max_path_sum_demo() -> None:

    #          -10
    #          / \
    #         9   20
    #            / \
    #           15  7

    root = TreeNode(
        -10,
        TreeNode(9),
        TreeNode(
            20,
            TreeNode(15),
            TreeNode(7)
        )
    )

    print("Maximum path sum:")

    result = binary_tree_max_path_sum(root)

    print(result)
    print("Expected: 42")


# =========================================================
# PROGRAM 128 DEMO: WORD LADDER II
# =========================================================

def run_word_ladder_demo() -> None:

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

    print("Begin word:", begin_word)
    print("End word:", end_word)

    print("Dictionary:", word_list)

    result = word_ladder_ii(
        begin_word,
        end_word,
        word_list
    )

    print("\nShortest transformation sequences:")

    for sequence in result:
        print(" -> ".join(sequence))

    print("\nExpected: 2 shortest sequences")


# =========================================================
# PROGRAM 129 DEMO: SHORTEST PATH VISITING ALL NODES
# =========================================================

def run_shortest_path_demo() -> None:

    graph = [
        [1, 2, 3],
        [0],
        [0],
        [0]
    ]

    print("Graph adjacency list:")
    print(graph)

    result = shortest_path_visiting_all_nodes(graph)

    print("Minimum number of edges:", result)

    print("Expected: 4")


# =========================================================
# PROGRAM 130 DEMO: CRITICAL CONNECTIONS
# =========================================================

def run_critical_connections_demo() -> None:

    n = 4

    connections = [
        [0, 1],
        [1, 2],
        [2, 0],
        [1, 3]
    ]

    print("Number of nodes:", n)
    print("Connections:", connections)

    result = critical_connections(
        n,
        connections
    )

    print("Critical connections:", result)

    print("Expected: [[1, 3]]")


# =========================================================
# RUN ALL FIVE PROGRAMS
# =========================================================

def run_all() -> None:

    print("\nPROGRAM 126: SERIALIZE AND DESERIALIZE")
    run_serialize_demo()

    print("\nPROGRAM 127: BINARY TREE MAXIMUM PATH SUM")
    run_max_path_sum_demo()

    print("\nPROGRAM 128: WORD LADDER II")
    run_word_ladder_demo()

    print("\nPROGRAM 129: SHORTEST PATH VISITING ALL NODES")
    run_shortest_path_demo()

    print("\nPROGRAM 130: CRITICAL CONNECTIONS")
    run_critical_connections_demo()


# =========================================================
# MAIN MENU
# =========================================================

def main() -> None:

    programs = {
        126: (
            "Serialize and Deserialize Binary Tree",
            run_serialize_demo
        ),
        127: (
            "Binary Tree Maximum Path Sum",
            run_max_path_sum_demo
        ),
        128: (
            "Word Ladder II",
            run_word_ladder_demo
        ),
        129: (
            "Shortest Path Visiting All Nodes",
            run_shortest_path_demo
        ),
        130: (
            "Critical Connections in a Network",
            run_critical_connections_demo
        )
    }

    while True:

        print("\n========== MONTH 12 DAY 26 ==========")

        for number, (name, _) in programs.items():

            print(f"{number}. {name}")

        print("131. Run all programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("Exiting program.")
                break

            elif choice == 131:

                run_all()

            elif choice in programs:

                name, function = programs[choice]

                print(f"\nRunning: {name}\n")

                function()

            else:

                print("Invalid choice. Enter 126 to 131 or 0.")

        except ValueError as error:

            print("Invalid input:", error)


if __name__ == "__main__":
    main()
