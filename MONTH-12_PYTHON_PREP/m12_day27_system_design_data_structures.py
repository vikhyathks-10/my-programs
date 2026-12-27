
"""
MONTH 12 - DAY 27
SYSTEM DESIGN AND DATA STRUCTURE IMPLEMENTATION

Programs:
131. Implement LRU Cache
132. Implement LFU Cache
133. Design a File System
134. Design a Search Autocomplete System
135. Design a Task Scheduler

Menu:
131-135: Run individual programs
136: Run all programs
0: Exit
"""

import heapq
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
from typing import Optional


# ============================================================
# PROGRAM 131: IMPLEMENT LRU CACHE
# ============================================================

class LRUNode:
    def __init__(self, key: int = 0, value: int = 0) -> None:
        self.key = key
        self.value = value
        self.prev: Optional["LRUNode"] = None
        self.next: Optional["LRUNode"] = None


class LRUCache:
    """
    Least Recently Used Cache.

    get() and put() operate in O(1) average time.
    """

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.cache: dict[int, LRUNode] = {}

        self.head = LRUNode()
        self.tail = LRUNode()

        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: LRUNode) -> None:
        previous = node.prev
        following = node.next

        if previous is not None and following is not None:
            previous.next = following
            following.prev = previous

    def _insert_after_head(self, node: LRUNode) -> None:
        node.prev = self.head
        node.next = self.head.next

        if self.head.next is not None:
            self.head.next.prev = node

        self.head.next = node

    def _move_to_front(self, node: LRUNode) -> None:
        self._remove(node)
        self._insert_after_head(node)

    def _remove_lru(self) -> None:
        lru_node = self.tail.prev

        if lru_node is not None and lru_node is not self.head:
            self._remove(lru_node)
            self.cache.pop(lru_node.key, None)

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self._move_to_front(node)

        return node.value

    def put(self, key: int, value: int) -> None:
        if self.capacity <= 0:
            return

        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self._move_to_front(node)
            return

        if len(self.cache) >= self.capacity:
            self._remove_lru()

        node = LRUNode(key, value)
        self.cache[key] = node
        self._insert_after_head(node)


def program_131() -> None:
    print("\n--- PROGRAM 131: LRU CACHE ---")

    cache = LRUCache(2)

    cache.put(1, 10)
    cache.put(2, 20)

    print("get(1):", cache.get(1))

    cache.put(3, 30)

    print("get(2):", cache.get(2))

    cache.put(4, 40)

    print("get(1):", cache.get(1))
    print("get(3):", cache.get(3))
    print("get(4):", cache.get(4))


# ============================================================
# PROGRAM 132: IMPLEMENT LFU CACHE
# ============================================================

class LFUCache:
    """
    Least Frequently Used Cache.

    If frequencies are equal, the least recently used key
    is removed first.

    get() and put() operate in O(1) average time.
    """

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity

        self.values: dict[int, int] = {}
        self.frequencies: dict[int, int] = {}

        # Each frequency contains keys in LRU order.
        self.frequency_keys: dict[int, dict[int, None]] = defaultdict(dict)

        self.minimum_frequency = 0

    def _increase_frequency(self, key: int) -> None:
        old_frequency = self.frequencies[key]

        del self.frequency_keys[old_frequency][key]

        if not self.frequency_keys[old_frequency]:
            del self.frequency_keys[old_frequency]

            if self.minimum_frequency == old_frequency:
                self.minimum_frequency += 1

        new_frequency = old_frequency + 1

        self.frequencies[key] = new_frequency
        self.frequency_keys[new_frequency][key] = None

    def get(self, key: int) -> int:
        if key not in self.values:
            return -1

        self._increase_frequency(key)

        return self.values[key]

    def put(self, key: int, value: int) -> None:
        if self.capacity <= 0:
            return

        if key in self.values:
            self.values[key] = value
            self._increase_frequency(key)
            return

        if len(self.values) >= self.capacity:
            lru_key = next(iter(
                self.frequency_keys[self.minimum_frequency]
            ))

            del self.frequency_keys[self.minimum_frequency][lru_key]

            if not self.frequency_keys[self.minimum_frequency]:
                del self.frequency_keys[self.minimum_frequency]

            del self.values[lru_key]
            del self.frequencies[lru_key]

        self.values[key] = value
        self.frequencies[key] = 1
        self.frequency_keys[1][key] = None

        self.minimum_frequency = 1


def program_132() -> None:
    print("\n--- PROGRAM 132: LFU CACHE ---")

    cache = LFUCache(2)

    cache.put(1, 10)
    cache.put(2, 20)

    print("get(1):", cache.get(1))

    cache.put(3, 30)

    print("get(2):", cache.get(2))
    print("get(3):", cache.get(3))

    cache.put(4, 40)

    print("get(1):", cache.get(1))
    print("get(3):", cache.get(3))
    print("get(4):", cache.get(4))


# ============================================================
# PROGRAM 133: DESIGN A FILE SYSTEM
# ============================================================

@dataclass
class FileNode:
    is_file: bool = False
    content: str = ""
    children: dict[str, "FileNode"] = field(default_factory=dict)


class FileSystem:
    """
    In-memory file system.

    Supports:
    - mkdir
    - addContentToFile
    - readContentFromFile
    - ls
    """

    def __init__(self) -> None:
        self.root = FileNode()

    def _get_node(
        self,
        path: str,
        create_directories: bool = False
    ) -> FileNode:

        current = self.root

        parts = [part for part in path.split("/") if part]

        for part in parts:
            if current.is_file:
                raise NotADirectoryError(path)

            if part not in current.children:
                if not create_directories:
                    raise FileNotFoundError(path)

                current.children[part] = FileNode()

            current = current.children[part]

        return current

    def mkdir(self, path: str) -> None:
        self._get_node(path, create_directories=True)

    def addContentToFile(self, filePath: str, content: str) -> None:
        parts = [part for part in filePath.split("/") if part]

        if not parts:
            raise ValueError("A file path is required.")

        file_name = parts[-1]
        parent_path = "/" + "/".join(parts[:-1])

        parent = self._get_node(
            parent_path,
            create_directories=True
        )

        if parent.is_file:
            raise NotADirectoryError(parent_path)

        if file_name not in parent.children:
            parent.children[file_name] = FileNode(is_file=True)

        file_node = parent.children[file_name]

        if not file_node.is_file:
            raise IsADirectoryError(filePath)

        file_node.content += content

    def readContentFromFile(self, filePath: str) -> str:
        node = self._get_node(filePath)

        if not node.is_file:
            raise IsADirectoryError(filePath)

        return node.content

    def ls(self, path: str) -> list[str]:
        node = self._get_node(path)

        if node.is_file:
            return [path.rstrip("/").split("/")[-1]]

        return sorted(node.children.keys())


def program_133() -> None:
    print("\n--- PROGRAM 133: FILE SYSTEM ---")

    fs = FileSystem()

    fs.mkdir("/projects/python")

    fs.addContentToFile(
        "/projects/python/readme.txt",
        "Hello "
    )

    fs.addContentToFile(
        "/projects/python/readme.txt",
        "World!"
    )

    print("Root:", fs.ls("/"))
    print("Projects:", fs.ls("/projects"))
    print("Python:", fs.ls("/projects/python"))

    print(
        "File content:",
        fs.readContentFromFile(
            "/projects/python/readme.txt"
        )
    )


# ============================================================
# PROGRAM 134: DESIGN SEARCH AUTOCOMPLETE SYSTEM
# ============================================================

class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.sentences: set[str] = set()


class AutocompleteSystem:
    """
    Search Autocomplete System.

    Returns the top three matching sentences based on:
    1. Highest frequency
    2. Lexicographically smaller sentence
    """

    def __init__(
        self,
        sentences: list[str],
        times: list[int]
    ) -> None:

        self.root = TrieNode()
        self.frequency: dict[str, int] = {}

        self.current_prefix = ""

        for sentence, count in zip(sentences, times):
            self._insert(sentence)
            self.frequency[sentence] = (
                self.frequency.get(sentence, 0) + count
            )

    def _insert(self, sentence: str) -> None:
        node = self.root

        for character in sentence:
            if character not in node.children:
                node.children[character] = TrieNode()

            node = node.children[character]
            node.sentences.add(sentence)

    def input(self, character: str) -> list[str]:
        if character == "#":
            if self.current_prefix:
                sentence = self.current_prefix

                self.frequency[sentence] = (
                    self.frequency.get(sentence, 0) + 1
                )

                self._insert(sentence)

            self.current_prefix = ""
            return []

        self.current_prefix += character

        node = self.root

        for char in self.current_prefix:
            if char not in node.children:
                return []

            node = node.children[char]

        suggestions = sorted(
            node.sentences,
            key=lambda sentence: (
                -self.frequency.get(sentence, 0),
                sentence
            )
        )

        return suggestions[:3]


def program_134() -> None:
    print("\n--- PROGRAM 134: AUTOCOMPLETE SYSTEM ---")

    sentences = [
        "i love you",
        "island",
        "ironman",
        "i love leetcode"
    ]

    times = [5, 3, 2, 2]

    system = AutocompleteSystem(sentences, times)

    print("Input: i")
    print("Suggestions:", system.input("i"))

    print("Input: space")
    print("Suggestions:", system.input(" "))

    print("Input: a")
    print("Suggestions:", system.input("a"))

    print("Input: #")
    print("Suggestions:", system.input("#"))


# ============================================================
# PROGRAM 135: DESIGN A TASK SCHEDULER
# ============================================================

def least_interval(tasks: list[str], n: int) -> int:
    """
    Returns the minimum CPU intervals required to complete
    all tasks with cooldown n between identical tasks.
    """

    if not tasks:
        return 0

    if n < 0:
        raise ValueError("Cooldown cannot be negative.")

    frequencies = Counter(tasks)

    # Max heap represented using negative frequencies.
    max_heap = [
        -frequency
        for frequency in frequencies.values()
    ]

    heapq.heapify(max_heap)

    # Stores (time_when_available, remaining_negative_frequency).
    waiting_queue: deque[tuple[int, int]] = deque()

    current_time = 0

    while max_heap or waiting_queue:

        current_time += 1

        # Release tasks whose cooldown has finished.
        while waiting_queue and waiting_queue[0][0] <= current_time:
            available_time, remaining = waiting_queue.popleft()
            heapq.heappush(max_heap, remaining)

        if max_heap:
            remaining = heapq.heappop(max_heap)
            remaining += 1

            if remaining < 0:
                available_time = current_time + n + 1
                waiting_queue.append((available_time, remaining))

    return current_time


def program_135() -> None:
    print("\n--- PROGRAM 135: TASK SCHEDULER ---")

    tasks = ["A", "A", "A", "B", "B", "B"]
    cooldown = 2

    result = least_interval(tasks, cooldown)

    print("Tasks:", tasks)
    print("Cooldown:", cooldown)
    print("Minimum intervals:", result)


# ============================================================
# RUN ALL PROGRAMS
# ============================================================

def run_all() -> None:
    program_131()
    program_132()
    program_133()
    program_134()
    program_135()


# ============================================================
# MAIN MENU
# ============================================================

def main() -> None:
    while True:
        print("\n" + "=" * 55)
        print("MONTH 12 - DAY 27: SYSTEM DESIGN")
        print("=" * 55)

        print("131. Implement LRU Cache")
        print("132. Implement LFU Cache")
        print("133. Design a File System")
        print("134. Design Search Autocomplete System")
        print("135. Design a Task Scheduler")
        print("136. Run All Programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 0:
                print("Exiting Month 12 Day 27.")
                break

            elif choice == 131:
                program_131()

            elif choice == 132:
                program_132()

            elif choice == 133:
                program_133()

            elif choice == 134:
                program_134()

            elif choice == 135:
                program_135()

            elif choice == 136:
                run_all()

            else:
                print("Invalid choice. Enter a number from 0 to 136.")

        except ValueError:
            print("Please enter a valid integer.")

        except (FileNotFoundError, NotADirectoryError, IsADirectoryError) as error:
            print("File system error:", error)


if __name__ == "__main__":
    main()
