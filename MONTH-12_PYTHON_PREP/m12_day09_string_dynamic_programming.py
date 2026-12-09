
from typing import List


# --------------------------------------------------
# 41. EDIT DISTANCE
# --------------------------------------------------

def edit_distance(word1: str, word2: str) -> int:
    rows = len(word1)
    cols = len(word2)

    dp = [[0] * (cols + 1) for _ in range(rows + 1)]

    # Transforming a string into an empty string.
    for i in range(rows + 1):
        dp[i][0] = i

    # Transforming an empty string into another string.
    for j in range(cols + 1):
        dp[0][j] = j

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]

            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],       # Delete
                    dp[i][j - 1],       # Insert
                    dp[i - 1][j - 1]    # Replace
                )

    return dp[rows][cols]


# --------------------------------------------------
# 42. DISTINCT SUBSEQUENCES
# --------------------------------------------------

def distinct_subsequences(source: str, target: str) -> int:
    rows = len(source)
    cols = len(target)

    dp = [[0] * (cols + 1) for _ in range(rows + 1)]

    # Empty target can be formed in exactly one way:
    # by choosing no characters.
    for i in range(rows + 1):
        dp[i][0] = 1

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            # Skip the current source character.
            dp[i][j] = dp[i - 1][j]

            # Use the character if both characters match.
            if source[i - 1] == target[j - 1]:
                dp[i][j] += dp[i - 1][j - 1]

    return dp[rows][cols]


# --------------------------------------------------
# 43. WILDCARD MATCHING
# --------------------------------------------------

def wildcard_matching(text: str, pattern: str) -> bool:
    rows = len(text)
    cols = len(pattern)

    dp = [[False] * (cols + 1) for _ in range(rows + 1)]

    # Empty text matches empty pattern.
    dp[0][0] = True

    # An empty text can match leading '*' characters.
    for j in range(1, cols + 1):
        if pattern[j - 1] == "*":
            dp[0][j] = dp[0][j - 1]

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            current_pattern = pattern[j - 1]

            if current_pattern == "?" or current_pattern == text[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]

            elif current_pattern == "*":

                # '*' matches zero characters.
                match_zero = dp[i][j - 1]

                # '*' matches one or more characters.
                match_one_or_more = dp[i - 1][j]

                dp[i][j] = match_zero or match_one_or_more

    return dp[rows][cols]


# --------------------------------------------------
# 44. REGULAR EXPRESSION MATCHING
# --------------------------------------------------

def regular_expression_matching(text: str, pattern: str) -> bool:
    rows = len(text)
    cols = len(pattern)

    # Reject invalid patterns:
    # '*' cannot appear first or immediately after another '*'.
    for j, character in enumerate(pattern):
        if character == "*":
            if j == 0 or pattern[j - 1] == "*":
                raise ValueError("Invalid regular expression pattern.")

    dp = [[False] * (cols + 1) for _ in range(rows + 1)]

    dp[0][0] = True

    # Handle patterns such as a*, a*b*, a*b*c* matching empty text.
    for j in range(2, cols + 1):
        if pattern[j - 1] == "*":
            dp[0][j] = dp[0][j - 2]

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            current_pattern = pattern[j - 1]

            if current_pattern == "." or current_pattern == text[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]

            elif current_pattern == "*":

                # '*' means zero occurrences of preceding character.
                dp[i][j] = dp[i][j - 2]

                previous_character = pattern[j - 2]

                # '*' means one or more occurrences.
                if previous_character == "." or previous_character == text[i - 1]:
                    dp[i][j] = (
                        dp[i][j] or dp[i - 1][j]
                    )

    return dp[rows][cols]


# --------------------------------------------------
# 45. LONGEST PALINDROMIC SUBSEQUENCE
# --------------------------------------------------

def longest_palindromic_subsequence(text: str) -> int:
    reversed_text = text[::-1]

    rows = len(text)
    cols = len(reversed_text)

    dp = [[0] * (cols + 1) for _ in range(rows + 1)]

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            if text[i - 1] == reversed_text[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]

            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    return dp[rows][cols]


# --------------------------------------------------
# RUN ALL FIVE PROGRAMS
# --------------------------------------------------

def run_all() -> None:

    print("\n41. Edit Distance")
    print('Word 1: "horse"')
    print('Word 2: "ros"')
    print("Minimum Operations:", edit_distance("horse", "ros"))

    print("\n42. Distinct Subsequences")
    print('Source: "rabbbit"')
    print('Target: "rabbit"')
    print(
        "Number of Subsequences:",
        distinct_subsequences("rabbbit", "rabbit")
    )

    print("\n43. Wildcard Matching")
    print('Text: "adceb"')
    print('Pattern: "*a*b"')
    print("Match:", wildcard_matching("adceb", "*a*b"))

    print("\n44. Regular Expression Matching")
    print('Text: "aab"')
    print('Pattern: "c*a*b"')
    print(
        "Match:",
        regular_expression_matching("aab", "c*a*b")
    )

    print("\n45. Longest Palindromic Subsequence")
    print('Text: "bbbab"')
    print(
        "LPS Length:",
        longest_palindromic_subsequence("bbbab")
    )


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main() -> None:

    while True:

        print("\n========== MONTH 12 DAY 9 ==========")
        print("41. Edit Distance")
        print("42. Distinct Subsequences")
        print("43. Wildcard Matching")
        print("44. Regular Expression Matching")
        print("45. Longest Palindromic Subsequence")
        print("46. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "41":

            word1 = input("Enter first string: ")
            word2 = input("Enter second string: ")

            print("Edit Distance:", edit_distance(word1, word2))

        elif choice == "42":

            source = input("Enter source string: ")
            target = input("Enter target string: ")

            print(
                "Distinct Subsequences:",
                distinct_subsequences(source, target)
            )

        elif choice == "43":

            text = input("Enter text: ")
            pattern = input("Enter wildcard pattern: ")

            print(
                "Match:",
                wildcard_matching(text, pattern)
            )

        elif choice == "44":

            text = input("Enter text: ")
            pattern = input("Enter regular expression pattern: ")

            try:
                print(
                    "Match:",
                    regular_expression_matching(text, pattern)
                )
            except ValueError as error:
                print("Error:", error)

        elif choice == "45":

            text = input("Enter string: ")

            print(
                "Longest Palindromic Subsequence Length:",
                longest_palindromic_subsequence(text)
            )

        elif choice == "46":
            run_all()

        elif choice == "0":
            print("Exiting Month 12 Day 9. Keep practising!")
            break

        else:
            print("Invalid choice. Please select 0 or 41–46.")


if __name__ == "__main__":
    main()

