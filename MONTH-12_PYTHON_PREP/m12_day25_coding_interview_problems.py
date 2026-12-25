
from collections import defaultdict
import heapq
from functools import lru_cache
from typing import Dict, List, Set, Tuple


# =========================================================
# PROGRAM 121: MEDIAN OF A DATA STREAM
# =========================================================

class MedianFinder:
    """
    Maintains the median of a continuously growing data stream.

    Uses two heaps:
        lower_half: Max heap
        upper_half: Min heap

    addNum(): O(log N)
    findMedian(): O(1)
    """

    def __init__(self) -> None:

        self.lower_half: List[int] = []
        self.upper_half: List[int] = []

    def addNum(self, number: int) -> None:

        # Insert into the max heap (using negative values).
        heapq.heappush(self.lower_half, -number)

        # Move the largest element of the lower half
        # into the upper half.
        largest_lower = -heapq.heappop(self.lower_half)

        heapq.heappush(
            self.upper_half,
            largest_lower
        )

        # Keep lower_half equal in size or one element larger.
        if len(self.upper_half) > len(self.lower_half):

            smallest_upper = heapq.heappop(self.upper_half)

            heapq.heappush(
                self.lower_half,
                -smallest_upper
            )

    def findMedian(self) -> float:

        if not self.lower_half:
            raise ValueError("No numbers available.")

        if len(self.lower_half) > len(self.upper_half):

            return float(-self.lower_half[0])

        return (
            -self.lower_half[0] + self.upper_half[0]
        ) / 2.0


# =========================================================
# PROGRAM 122: WORD BREAK II
# =========================================================

def word_break_ii(
    text: str,
    dictionary: List[str]
) -> List[str]:
    """
    Return all possible sentences formed by splitting
    the string into dictionary words.

    Uses DFS + Memoization.

    Let N = string length.
    The number of returned sentences can be exponential.

    Time: Output-dependent; memoized states avoid
          recomputing the same suffix.
    Space: O(N) recursion depth, excluding output.
    """

    if not text:
        return []

    word_set: Set[str] = set(dictionary)

    if not word_set:
        return []

    # Avoid testing words longer than the longest
    # dictionary entry.
    max_word_length = max(map(len, word_set))

    @lru_cache(maxsize=None)
    def solve(start: int) -> Tuple[str, ...]:

        if start == len(text):
            return ("",)

        sentences: List[str] = []

        end_limit = min(
            len(text),
            start + max_word_length
        )

        for end in range(start + 1, end_limit + 1):

            word = text[start:end]

            if word not in word_set:
                continue

            remaining_sentences = solve(end)

            for remaining in remaining_sentences:

                if remaining:
                    sentences.append(word + " " + remaining)

                else:
                    sentences.append(word)

        return tuple(sentences)

    return list(solve(0))


# =========================================================
# PROGRAM 123: REGULAR EXPRESSION MATCHING
# =========================================================

def regex_match(text: str, pattern: str) -> bool:
    """
    Full-string matching supporting:

        .  Matches any single character.
        *  Matches zero or more occurrences
           of the preceding character.

    Uses 2D Dynamic Programming.

    Time: O(M * N)
    Space: O(M * N)

    M = length of text
    N = length of pattern
    """

    m = len(text)
    n = len(pattern)

    # dp[i][j] means:
    # First i text characters match first j pattern characters.
    dp = [
        [False] * (n + 1)
        for _ in range(m + 1)
    ]

    dp[0][0] = True

    # Empty text can match patterns such as a*, a*b*.
    for j in range(2, n + 1):

        if pattern[j - 1] == "*":

            dp[0][j] = dp[0][j - 2]

    for i in range(1, m + 1):

        for j in range(1, n + 1):

            pattern_char = pattern[j - 1]

            if pattern_char == "*":

                # Zero occurrences of the preceding character.
                dp[i][j] = dp[i][j - 2]

                # One or more occurrences.
                previous_char = pattern[j - 2]

                if (
                    previous_char == "."
                    or previous_char == text[i - 1]
                ):

                    dp[i][j] = (
                        dp[i][j]
                        or dp[i - 1][j]
                    )

            elif (
                pattern_char == "."
                or pattern_char == text[i - 1]
            ):

                dp[i][j] = dp[i - 1][j - 1]

    return dp[m][n]


# =========================================================
# PROGRAM 124: PALINDROME PAIRS
# =========================================================

def is_palindrome(text: str) -> bool:
    """
    Check whether a string is a palindrome.
    """

    return text == text[::-1]


def palindrome_pairs(words: List[str]) -> List[List[int]]:
    """
    Find all index pairs (i, j) such that:

        i != j
        words[i] + words[j] is a palindrome.

    Uses:
        Hash Map + String Splitting + Palindrome Checking.

    Handles empty strings and duplicate-safe indexing.
    The problem normally assumes unique words.

    Time: O(N * L^2) approximately, where L is
          the maximum word length.
    Space: O(N * L) for the word map, excluding output.
    """

    word_to_index: Dict[str, int] = {
        word: index
        for index, word in enumerate(words)
    }

    result: List[List[int]] = []

    for index, word in enumerate(words):

        length = len(word)

        for split in range(length + 1):

            prefix = word[:split]
            suffix = word[split:]

            # Case 1:
            # If the suffix is a palindrome,
            # find a word that can be placed before it.
            if is_palindrome(suffix):

                required_word = prefix[::-1]

                if required_word in word_to_index:

                    other_index = word_to_index[required_word]

                    if other_index != index:

                        result.append([
                            index,
                            other_index
                        ])

            # Case 2:
            # If the prefix is a palindrome,
            # find a word that can be placed before this word.
            #
            # Exclude split == length because that case
            # was already handled by Case 1.
            if (
                split != length
                and is_palindrome(prefix)
            ):

                required_word = suffix[::-1]

                if required_word in word_to_index:

                    other_index = word_to_index[required_word]

                    if other_index != index:

                        result.append([
                            other_index,
                            index
                        ])

    return result


# =========================================================
# PROGRAM 125: LONGEST VALID PARENTHESES
# =========================================================

def longest_valid_parentheses(text: str) -> int:
    """
    Find the length of the longest valid parentheses substring.

    Uses Stack of indices.

    Time: O(N)
    Space: O(N)
    """

    stack: List[int] = [-1]

    maximum_length = 0

    for index, character in enumerate(text):

        if character == "(":

            stack.append(index)

        elif character == ")":

            stack.pop()

            if not stack:

                # Current closing bracket becomes
                # the new invalid boundary.
                stack.append(index)

            else:

                current_length = index - stack[-1]

                maximum_length = max(
                    maximum_length,
                    current_length
                )

        else:

            raise ValueError(
                "Input must contain only '(' and ')'."
            )

    return maximum_length


# =========================================================
# PROGRAM 121 DEMO: MEDIAN OF A DATA STREAM
# =========================================================

def run_median_finder_demo() -> None:

    finder = MedianFinder()

    numbers = [5, 15, 1, 3]

    print("Numbers:", numbers)

    for number in numbers:

        finder.addNum(number)

        print(
            "Inserted:",
            number,
            "| Median:",
            finder.findMedian()
        )

    print("Expected final median: 4.0")


# =========================================================
# PROGRAM 122 DEMO: WORD BREAK II
# =========================================================

def run_word_break_demo() -> None:

    text = "catsanddog"

    dictionary = [
        "cat",
        "cats",
        "and",
        "sand",
        "dog"
    ]

    print("String:", text)
    print("Dictionary:", dictionary)

    result = word_break_ii(text, dictionary)

    print("Possible sentences:")

    for sentence in result:
        print(sentence)

    print(
        "Expected:",
        ["cat sand dog", "cats and dog"]
    )


# =========================================================
# PROGRAM 123 DEMO: REGULAR EXPRESSION MATCHING
# =========================================================

def run_regex_demo() -> None:

    text = "aab"
    pattern = "c*a*b"

    print("Text:", text)
    print("Pattern:", pattern)

    result = regex_match(text, pattern)

    print("Match:", result)
    print("Expected: True")


# =========================================================
# PROGRAM 124 DEMO: PALINDROME PAIRS
# =========================================================

def run_palindrome_pairs_demo() -> None:

    words = [
        "abcd",
        "dcba",
        "lls",
        "s",
        "sssll"
    ]

    print("Words:", words)

    result = palindrome_pairs(words)

    print("Palindrome pairs:")

    for pair in result:
        print(pair)

    print(
        "Expected pairs:",
        [[0, 1], [1, 0], [2, 4], [3, 2]]
    )


# =========================================================
# PROGRAM 125 DEMO: LONGEST VALID PARENTHESES
# =========================================================

def run_longest_parentheses_demo() -> None:

    text = ")()())"

    print("Input:", text)

    result = longest_valid_parentheses(text)

    print("Longest valid length:", result)
    print("Expected: 4")


# =========================================================
# RUN ALL FIVE PROGRAMS
# =========================================================

def run_all() -> None:

    print("\nPROGRAM 121: MEDIAN OF A DATA STREAM")
    run_median_finder_demo()

    print("\nPROGRAM 122: WORD BREAK II")
    run_word_break_demo()

    print("\nPROGRAM 123: REGULAR EXPRESSION MATCHING")
    run_regex_demo()

    print("\nPROGRAM 124: PALINDROME PAIRS")
    run_palindrome_pairs_demo()

    print("\nPROGRAM 125: LONGEST VALID PARENTHESES")
    run_longest_parentheses_demo()


# =========================================================
# MAIN MENU
# =========================================================

def main() -> None:

    programs = {
        121: ("Median of a Data Stream", run_median_finder_demo),
        122: ("Word Break II", run_word_break_demo),
        123: ("Regular Expression Matching", run_regex_demo),
        124: ("Palindrome Pairs", run_palindrome_pairs_demo),
        125: ("Longest Valid Parentheses", run_longest_parentheses_demo)
    }

    while True:

        print("\n========== MONTH 12 DAY 25 ==========")

        for number, (name, _) in programs.items():

            print(f"{number}. {name}")

        print("126. Run all programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("Exiting program.")
                break

            elif choice == 126:

                run_all()

            elif choice in programs:

                name, function = programs[choice]

                print(f"\nRunning: {name}\n")

                function()

            else:

                print("Invalid choice. Enter 121 to 126 or 0.")

        except ValueError as error:

            print("Invalid input:", error)


if __name__ == "__main__":
    main()
