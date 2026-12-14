
"""
MONTH 12 - DAY 14
WEEK 2 REVISION
Programs 66-70

66. Maximum Profit in Job Scheduling
67. Longest Arithmetic Subsequence
68. Number of Longest Increasing Subsequences
69. Russian Doll Envelopes
70. Minimum Difficulty of a Job Schedule
"""

from bisect import bisect_left, bisect_right
from typing import List


# ---------------------------------------------------------
# PROGRAM 66: MAXIMUM PROFIT IN JOB SCHEDULING
# ---------------------------------------------------------

def job_scheduling(
    start_time: List[int],
    end_time: List[int],
    profits: List[int]
) -> int:

    if not (len(start_time) == len(end_time) == len(profits)):
        raise ValueError("All input lists must have equal lengths.")

    jobs = sorted(
        zip(start_time, end_time, profits),
        key=lambda job: job[1]
    )

    if not jobs:
        return 0

    sorted_ends = [job[1] for job in jobs]
    n = len(jobs)

    # dp[i] = maximum profit using the first i jobs.
    dp: List[int] = [0] * (n + 1)

    for i in range(n):
        start, end, profit = jobs[i]

        # Find the number of earlier jobs ending
        # at or before this job's start time.
        compatible_count = bisect_right(
            sorted_ends, start, 0, i
        )

        # Option 1: Skip the current job.
        skip = dp[i]

        # Option 2: Take the current job.
        take = profit + dp[compatible_count]

        dp[i + 1] = max(skip, take)

    return dp[n]


# ---------------------------------------------------------
# PROGRAM 67: LONGEST ARITHMETIC SUBSEQUENCE
# ---------------------------------------------------------

def longest_arithmetic_subsequence(numbers: List[int]) -> int:

    n = len(numbers)

    if n <= 1:
        return n

    # dp[i][difference] = longest arithmetic subsequence
    # ending at index i with the given difference.
    dp: List[dict[int, int]] = [
        {} for _ in range(n)
    ]

    answer = 2

    for i in range(n):
        for j in range(i):

            difference = numbers[i] - numbers[j]

            # Extend a previous subsequence if possible.
            previous_length = dp[j].get(difference, 1)
            current_length = previous_length + 1

            dp[i][difference] = max(
                dp[i].get(difference, 0),
                current_length
            )

            answer = max(answer, current_length)

    return answer


# ---------------------------------------------------------
# PROGRAM 68: NUMBER OF LONGEST INCREASING SUBSEQUENCES
# ---------------------------------------------------------

def find_number_of_lis(numbers: List[int]) -> int:

    n = len(numbers)

    if n == 0:
        return 0

    # length[i] = LIS length ending at index i.
    length: List[int] = [1] * n

    # count[i] = number of LIS sequences ending at i.
    count: List[int] = [1] * n

    for i in range(n):

        for j in range(i):

            if numbers[j] < numbers[i]:

                new_length = length[j] + 1

                if new_length > length[i]:

                    length[i] = new_length
                    count[i] = count[j]

                elif new_length == length[i]:

                    count[i] += count[j]

    longest_length = max(length)

    # Add counts only for subsequences of maximum length.
    return sum(
        count[i]
        for i in range(n)
        if length[i] == longest_length
    )


# ---------------------------------------------------------
# PROGRAM 69: RUSSIAN DOLL ENVELOPES
# ---------------------------------------------------------

def max_envelopes(envelopes: List[List[int]]) -> int:

    if not envelopes:
        return 0

    # Width ascending.
    # For equal widths, height descending.
    sorted_envelopes = sorted(
        envelopes,
        key=lambda envelope: (
            envelope[0],
            -envelope[1]
        )
    )

    # Find LIS on envelope heights.
    tails: List[int] = []

    for width, height in sorted_envelopes:

        position = bisect_left(tails, height)

        if position == len(tails):
            tails.append(height)
        else:
            tails[position] = height

    return len(tails)


# ---------------------------------------------------------
# PROGRAM 70: MINIMUM DIFFICULTY OF A JOB SCHEDULE
# ---------------------------------------------------------

def min_job_schedule_difficulty(
    job_difficulty: List[int],
    days: int
) -> int:

    if days <= 0:
        raise ValueError("Number of days must be positive.")

    if any(difficulty < 0 for difficulty in job_difficulty):
        raise ValueError("Job difficulties cannot be negative.")

    n = len(job_difficulty)

    # Every day must contain at least one job.
    if n < days:
        return -1

    infinity = 10**30

    # dp[d][i] = minimum difficulty for first i jobs
    # completed in exactly d days.
    dp: List[List[int]] = [
        [infinity] * (n + 1)
        for _ in range(days + 1)
    ]

    # Zero jobs can be completed in zero days.
    dp[0][0] = 0

    for day in range(1, days + 1):

        # At least 'day' jobs are needed for 'day' days.
        for i in range(day, n + 1):

            maximum_difficulty = 0

            # Try different starting positions
            # for the final day's jobs.
            for j in range(i - 1, day - 2, -1):

                maximum_difficulty = max(
                    maximum_difficulty,
                    job_difficulty[j]
                )

                previous_cost = dp[day - 1][j]

                if previous_cost != infinity:

                    dp[day][i] = min(
                        dp[day][i],
                        previous_cost + maximum_difficulty
                    )

    return dp[days][n]


# ---------------------------------------------------------
# SAMPLE EXECUTION FUNCTIONS
# ---------------------------------------------------------

def program_66() -> None:

    print("\nPROGRAM 66: MAXIMUM PROFIT IN JOB SCHEDULING")

    start = [1, 2, 3, 3]
    end = [3, 4, 5, 6]
    profit = [50, 10, 40, 70]

    result = job_scheduling(start, end, profit)

    print("Start times:", start)
    print("End times:", end)
    print("Profits:", profit)
    print("Maximum profit:", result)


def program_67() -> None:

    print("\nPROGRAM 67: LONGEST ARITHMETIC SUBSEQUENCE")

    numbers = [3, 6, 9, 12, 15]

    result = longest_arithmetic_subsequence(numbers)

    print("Array:", numbers)
    print("Longest arithmetic subsequence length:", result)


def program_68() -> None:

    print("\nPROGRAM 68: NUMBER OF LONGEST INCREASING SUBSEQUENCES")

    numbers = [1, 3, 5, 4, 7]

    result = find_number_of_lis(numbers)

    print("Array:", numbers)
    print("Number of longest increasing subsequences:", result)


def program_69() -> None:

    print("\nPROGRAM 69: RUSSIAN DOLL ENVELOPES")

    envelopes = [
        [5, 4],
        [6, 4],
        [6, 7],
        [2, 3]
    ]

    result = max_envelopes(envelopes)

    print("Envelopes:", envelopes)
    print("Maximum number of nested envelopes:", result)


def program_70() -> None:

    print("\nPROGRAM 70: MINIMUM DIFFICULTY OF A JOB SCHEDULE")

    difficulties = [6, 5, 4, 3, 2, 1]
    days = 2

    result = min_job_schedule_difficulty(
        difficulties,
        days
    )

    print("Job difficulties:", difficulties)
    print("Number of days:", days)
    print("Minimum schedule difficulty:", result)


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------

def main() -> None:

    programs = {
        66: program_66,
        67: program_67,
        68: program_68,
        69: program_69,
        70: program_70
    }

    while True:

        print("\n" + "=" * 55)
        print("MONTH 12 - DAY 14: WEEK 2 REVISION")
        print("=" * 55)

        print("66. Maximum Profit in Job Scheduling")
        print("67. Longest Arithmetic Subsequence")
        print("68. Number of Longest Increasing Subsequences")
        print("69. Russian Doll Envelopes")
        print("70. Minimum Difficulty of a Job Schedule")
        print("71. Run All Programs")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            print("Exiting Day 14 programs. Keep practising!")
            break

        elif choice == 71:

            for program in programs.values():
                program()

        elif choice in programs:

            programs[choice]()

        else:
            print("Invalid choice. Select 66-71 or 0.")


if __name__ == "__main__":
    main()
