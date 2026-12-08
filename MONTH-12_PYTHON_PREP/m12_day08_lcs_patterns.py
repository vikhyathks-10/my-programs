
from typing import List


# --------------------------------------------------
# SHARED FUNCTION: BUILD LCS TABLE
# --------------------------------------------------

def build_lcs_table(text1: str, text2: str) -> List[List[int]]:
    rows = len(text1)
    cols = len(text2)

    dp = [[0] * (cols + 1) for _ in range(rows + 1)]

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]

            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    return dp


# --------------------------------------------------
# 36. LONGEST COMMON SUBSEQUENCE
# --------------------------------------------------

def longest_common_subsequence(text1: str, text2: str) -> int:
    dp = build_lcs_table(text1, text2)

    return dp[len(text1)][len(text2)]


# --------------------------------------------------
# 37. PRINT LONGEST COMMON SUBSEQUENCE
# --------------------------------------------------

def print_longest_common_subsequence(
    text1: str,
    text2: str
) -> str:

    dp = build_lcs_table(text1, text2)

    i = len(text1)
    j = len(text2)

    result = []

    while i > 0 and j > 0:

        if text1[i - 1] == text2[j - 1]:
            result.append(text1[i - 1])
            i -= 1
            j -= 1

        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1

        else:
            j -= 1

    return "".join(reversed(result))


# --------------------------------------------------
# 38. LONGEST COMMON SUBSTRING
# --------------------------------------------------

def longest_common_substring(text1: str, text2: str) -> int:
    rows = len(text1)
    cols = len(text2)

    dp = [[0] * (cols + 1) for _ in range(rows + 1)]

    maximum_length = 0

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            if text1[i - 1] == text2[j - 1]:

                dp[i][j] = 1 + dp[i - 1][j - 1]

                maximum_length = max(
                    maximum_length,
                    dp[i][j]
                )

            else:
                dp[i][j] = 0

    return maximum_length


# --------------------------------------------------
# 39. SHORTEST COMMON SUPERSEQUENCE
# --------------------------------------------------

def shortest_common_supersequence(
    text1: str,
    text2: str
) -> str:

    dp = build_lcs_table(text1, text2)

    i = len(text1)
    j = len(text2)

    result = []

    while i > 0 and j > 0:

        if text1[i - 1] == text2[j - 1]:

            result.append(text1[i - 1])
            i -= 1
            j -= 1

        elif dp[i - 1][j] >= dp[i][j - 1]:

            result.append(text1[i - 1])
            i -= 1

        else:

            result.append(text2[j - 1])
            j -= 1

    # Add remaining characters from text1.
    while i > 0:
        result.append(text1[i - 1])
        i -= 1

    # Add remaining characters from text2.
    while j > 0:
        result.append(text2[j - 1])
        j -= 1

    return "".join(reversed(result))


# --------------------------------------------------
# 40. MINIMUM INSERTIONS AND DELETIONS
# --------------------------------------------------

def minimum_insertions_deletions(
    source: str,
    target: str
) -> tuple[int, int]:

    lcs_length = longest_common_subsequence(source, target)

    deletions = len(source) - lcs_length
    insertions = len(target) - lcs_length

    return insertions, deletions


# --------------------------------------------------
# RUN ALL FIVE PROGRAMS
# --------------------------------------------------

def run_all() -> None:

    print("\n36. Longest Common Subsequence")
    text1 = "abcde"
    text2 = "ace"

    print("Text 1:", text1)
    print("Text 2:", text2)
    print(
        "LCS Length:",
        longest_common_subsequence(text1, text2)
    )

    print("\n37. Print Longest Common Subsequence")
    print(
        "LCS:",
        print_longest_common_subsequence(text1, text2)
    )

    print("\n38. Longest Common Substring")
    text1 = "abcjklp"
    text2 = "acjkp"

    print("Text 1:", text1)
    print("Text 2:", text2)
    print(
        "Longest Common Substring Length:",
        longest_common_substring(text1, text2)
    )

    print("\n39. Shortest Common Supersequence")
    text1 = "abac"
    text2 = "cab"

    print("Text 1:", text1)
    print("Text 2:", text2)
    print(
        "Shortest Common Supersequence:",
        shortest_common_supersequence(text1, text2)
    )

    print("\n40. Minimum Insertions and Deletions")
    source = "heap"
    target = "pea"

    insertions, deletions = minimum_insertions_deletions(
        source,
        target
    )

    print("Source:", source)
    print("Target:", target)
    print("Insertions:", insertions)
    print("Deletions:", deletions)
    print("Total Operations:", insertions + deletions)


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main() -> None:

    while True:

        print("\n========== MONTH 12 DAY 8 ==========")
        print("36. Longest Common Subsequence")
        print("37. Print Longest Common Subsequence")
        print("38. Longest Common Substring")
        print("39. Shortest Common Supersequence")
        print("40. Minimum Insertions and Deletions")
        print("41. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "36":

            text1 = input("Enter first string: ")
            text2 = input("Enter second string: ")

            print(
                "LCS Length:",
                longest_common_subsequence(text1, text2)
            )

        elif choice == "37":

            text1 = input("Enter first string: ")
            text2 = input("Enter second string: ")

            print(
                "LCS:",
                print_longest_common_subsequence(text1, text2)
            )

        elif choice == "38":

            text1 = input("Enter first string: ")
            text2 = input("Enter second string: ")

            print(
                "Longest Common Substring Length:",
                longest_common_substring(text1, text2)
            )

        elif choice == "39":

            text1 = input("Enter first string: ")
            text2 = input("Enter second string: ")

            print(
                "Shortest Common Supersequence:",
                shortest_common_supersequence(text1, text2)
            )

        elif choice == "40":

            source = input("Enter source string: ")
            target = input("Enter target string: ")

            insertions, deletions = minimum_insertions_deletions(
                source,
                target
            )

            print("Insertions:", insertions)
            print("Deletions:", deletions)
            print("Total Operations:", insertions + deletions)

        elif choice == "41":
            run_all()

        elif choice == "0":
            print("Exiting Month 12 Day 8. Keep practising!")
            break

        else:
            print("Invalid choice. Please select 0 or 36–41.")


if __name__ == "__main__":
    main()
