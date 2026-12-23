
import heapq
import random
from collections import OrderedDict, defaultdict
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set


# =========================================================
# PROGRAM 111: LFU CACHE
# =========================================================

class LFUCache:
    """
    Least Frequently Used Cache.

    get() and put(): O(1) average time.

    Eviction:
    1. Lowest frequency.
    2. Least recently used among equal frequencies.
    """

    def __init__(self, capacity: int) -> None:

        if capacity < 0:
            raise ValueError("Capacity cannot be negative.")

        self.capacity = capacity

        self.values: Dict[int, int] = {}
        self.frequencies: Dict[int, int] = {}

        self.frequency_keys: Dict[
            int, OrderedDict[int, None]
        ] = defaultdict(OrderedDict)

        self.minimum_frequency = 0

    def get(self, key: int) -> int:

        if key not in self.values:
            return -1

        self._increase_frequency(key)

        return self.values[key]

    def put(self, key: int, value: int) -> None:

        if self.capacity == 0:
            return

        if key in self.values:

            self.values[key] = value
            self._increase_frequency(key)
            return

        if len(self.values) >= self.capacity:

            keys = self.frequency_keys[self.minimum_frequency]

            evicted_key, _ = keys.popitem(last=False)

            del self.values[evicted_key]
            del self.frequencies[evicted_key]

        self.values[key] = value
        self.frequencies[key] = 1

        self.frequency_keys[1][key] = None
        self.minimum_frequency = 1

    def _increase_frequency(self, key: int) -> None:

        old_frequency = self.frequencies[key]

        old_keys = self.frequency_keys[old_frequency]

        del old_keys[key]

        if (
            old_frequency == self.minimum_frequency
            and not old_keys
        ):
            self.minimum_frequency += 1

        new_frequency = old_frequency + 1

        self.frequencies[key] = new_frequency

        self.frequency_keys[new_frequency][key] = None


# =========================================================
# PROGRAM 112: ALL O(1) DATA STRUCTURE
# =========================================================

@dataclass
class FrequencyBucket:

    frequency: int

    keys: OrderedDict[str, None] = field(
        default_factory=OrderedDict
    )

    previous: Optional["FrequencyBucket"] = None
    next: Optional["FrequencyBucket"] = None


class AllOne:
    """
    Supports:
        inc(key)
        dec(key)
        getMaxKey()
        getMinKey()

    O(1) average time per operation.
    """

    def __init__(self) -> None:

        self.head = FrequencyBucket(0)
        self.tail = FrequencyBucket(0)

        self.head.next = self.tail
        self.tail.previous = self.head

        self.key_bucket: Dict[str, FrequencyBucket] = {}

    def _insert_after(
        self,
        previous: FrequencyBucket,
        bucket: FrequencyBucket
    ) -> None:

        following = previous.next

        bucket.previous = previous
        bucket.next = following

        previous.next = bucket

        if following is not None:
            following.previous = bucket

    def _remove_bucket(
        self,
        bucket: FrequencyBucket
    ) -> None:

        previous = bucket.previous
        following = bucket.next

        if previous is not None:
            previous.next = following

        if following is not None:
            following.previous = previous

        bucket.previous = None
        bucket.next = None

    def _get_or_create_next(
        self,
        current: FrequencyBucket
    ) -> FrequencyBucket:

        following = current.next

        if (
            following is not None
            and following is not self.tail
            and following.frequency == current.frequency + 1
        ):
            return following

        new_bucket = FrequencyBucket(current.frequency + 1)

        self._insert_after(current, new_bucket)

        return new_bucket

    def inc(self, key: str) -> None:

        if key not in self.key_bucket:

            first = self.head.next

            if (
                first is not None
                and first is not self.tail
                and first.frequency == 1
            ):
                bucket = first

            else:
                bucket = FrequencyBucket(1)
                self._insert_after(self.head, bucket)

            bucket.keys[key] = None
            self.key_bucket[key] = bucket

            return

        current = self.key_bucket[key]

        next_bucket = self._get_or_create_next(current)

        del current.keys[key]

        next_bucket.keys[key] = None
        self.key_bucket[key] = next_bucket

        if not current.keys:
            self._remove_bucket(current)

    def dec(self, key: str) -> None:

        if key not in self.key_bucket:
            return

        current = self.key_bucket[key]

        new_frequency = current.frequency - 1

        if new_frequency == 0:

            del current.keys[key]
            del self.key_bucket[key]

        else:

            previous = current.previous

            if previous is None:
                raise RuntimeError("Invalid bucket structure.")

            if (
                previous is not self.head
                and previous.frequency == new_frequency
            ):
                target_bucket = previous

            else:
                target_bucket = FrequencyBucket(new_frequency)

                self._insert_after(previous, target_bucket)

            del current.keys[key]

            target_bucket.keys[key] = None
            self.key_bucket[key] = target_bucket

        if not current.keys:
            self._remove_bucket(current)

    def getMaxKey(self) -> str:

        bucket = self.tail.previous

        if bucket is None or bucket is self.head:
            return ""

        return next(iter(bucket.keys))

    def getMinKey(self) -> str:

        bucket = self.head.next

        if bucket is None or bucket is self.tail:
            return ""

        return next(iter(bucket.keys))


# =========================================================
# PROGRAM 113: DESIGN TWITTER
# =========================================================

class Twitter:
    """
    Simplified Twitter.

    postTweet: O(1)
    follow: O(1) average
    unfollow: O(1) average
    getNewsFeed: O((F + 10) log F)
    """

    def __init__(self) -> None:

        self.time = 0

        self.tweets: Dict[
            int, List[tuple[int, int]]
        ] = defaultdict(list)

        self.following: Dict[int, Set[int]] = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:

        self.time += 1

        self.tweets[userId].append(
            (self.time, tweetId)
        )

    def getNewsFeed(self, userId: int) -> List[int]:

        users = set(self.following[userId])
        users.add(userId)

        max_heap: List[tuple[int, int, int, int]] = []

        # Insert the newest tweet of every followed user.
        for user in users:

            user_tweets = self.tweets[user]

            if user_tweets:

                index = len(user_tweets) - 1

                timestamp, tweet_id = user_tweets[index]

                heapq.heappush(
                    max_heap,
                    (-timestamp, user, index, tweet_id)
                )

        result: List[int] = []

        while max_heap and len(result) < 10:

            _, user, index, tweet_id = heapq.heappop(max_heap)

            result.append(tweet_id)

            # Insert the next older tweet from this user.
            next_index = index - 1

            if next_index >= 0:

                timestamp, next_tweet_id = (
                    self.tweets[user][next_index]
                )

                heapq.heappush(
                    max_heap,
                    (
                        -timestamp,
                        user,
                        next_index,
                        next_tweet_id
                    )
                )

        return result

    def follow(
        self,
        followerId: int,
        followeeId: int
    ) -> None:

        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(
        self,
        followerId: int,
        followeeId: int
    ) -> None:

        self.following[followerId].discard(followeeId)


# =========================================================
# PROGRAM 114: FIND MEDIAN FROM DATA STREAM
# =========================================================

class MedianFinder:
    """
    Two heap implementation.

    addNum(): O(log N)
    findMedian(): O(1)
    """

    def __init__(self) -> None:

        # Max heap for the lower half.
        self.lower_half: List[int] = []

        # Min heap for the upper half.
        self.upper_half: List[int] = []

    def addNum(self, number: int) -> None:

        heapq.heappush(self.lower_half, -number)

        largest_lower = -heapq.heappop(self.lower_half)

        heapq.heappush(
            self.upper_half,
            largest_lower
        )

        # Lower half may contain one extra element.
        if len(self.upper_half) > len(self.lower_half):

            smallest_upper = heapq.heappop(self.upper_half)

            heapq.heappush(
                self.lower_half,
                -smallest_upper
            )

    def findMedian(self) -> float:

        if not self.lower_half:
            raise ValueError("No numbers have been inserted.")

        if len(self.lower_half) > len(self.upper_half):

            return float(-self.lower_half[0])

        return (
            -self.lower_half[0] + self.upper_half[0]
        ) / 2.0


# =========================================================
# PROGRAM 115: DESIGN SKIPLIST
# =========================================================

class SkipNode:

    def __init__(
        self,
        value: Optional[int],
        level: int
    ) -> None:

        self.value = value

        self.forward: List[Optional["SkipNode"]] = [
            None
        ] * (level + 1)


class Skiplist:
    """
    Randomized Skiplist.

    Average:
        Search: O(log N)
        Add:    O(log N)
        Erase:  O(log N)

    The header node uses None as its sentinel value.
    """

    MAX_LEVEL = 16
    PROBABILITY = 0.5

    def __init__(self) -> None:

        self.level = 0

        self.header = SkipNode(
            None,
            self.MAX_LEVEL
        )

    def _random_level(self) -> int:

        level = 0

        while (
            random.random() < self.PROBABILITY
            and level < self.MAX_LEVEL
        ):
            level += 1

        return level

    def search(self, target: int) -> bool:

        current = self.header

        for i in range(self.level, -1, -1):

            while True:

                next_node = current.forward[i]

                if (
                    next_node is None
                    or next_node.value is None
                    or next_node.value >= target
                ):
                    break

                current = next_node

        candidate = current.forward[0]

        return (
            candidate is not None
            and candidate.value == target
        )

    def add(self, number: int) -> None:

        update: List[SkipNode] = [
            self.header
        ] * (self.MAX_LEVEL + 1)

        current = self.header

        # Find predecessor at each level.
        for i in range(self.level, -1, -1):

            while True:

                next_node = current.forward[i]

                if (
                    next_node is None
                    or next_node.value is None
                    or next_node.value >= number
                ):
                    break

                current = next_node

            update[i] = current

        new_level = self._random_level()

        if new_level > self.level:

            for i in range(self.level + 1, new_level + 1):
                update[i] = self.header

            self.level = new_level

        new_node = SkipNode(number, new_level)

        # Connect the new node at each level.
        for i in range(new_level + 1):

            new_node.forward[i] = update[i].forward[i]
            update[i].forward[i] = new_node

    def erase(self, number: int) -> bool:

        update: List[SkipNode] = [
            self.header
        ] * (self.MAX_LEVEL + 1)

        current = self.header

        # Find predecessor at each level.
        for i in range(self.level, -1, -1):

            while True:

                next_node = current.forward[i]

                if (
                    next_node is None
                    or next_node.value is None
                    or next_node.value >= number
                ):
                    break

                current = next_node

            update[i] = current

        target = current.forward[0]

        if target is None or target.value != number:
            return False

        # Remove target from all its levels.
        for i in range(self.level + 1):

            if update[i].forward[i] is target:
                update[i].forward[i] = target.forward[i]

        # Reduce the current maximum level if necessary.
        while (
            self.level > 0
            and self.header.forward[self.level] is None
        ):
            self.level -= 1

        return True


# =========================================================
# PROGRAM 111 DEMO: LFU CACHE
# =========================================================

def run_lfu_demo() -> None:

    cache = LFUCache(2)

    cache.put(1, 10)
    cache.put(2, 20)

    print("get(1):", cache.get(1))

    cache.put(3, 30)

    print("get(2):", cache.get(2))
    print("get(3):", cache.get(3))

    print("Expected: 10, -1, 30")


# =========================================================
# PROGRAM 112 DEMO: ALL O(1)
# =========================================================

def run_all_one_demo() -> None:

    structure = AllOne()

    structure.inc("apple")
    structure.inc("apple")
    structure.inc("banana")

    print("Minimum key:", structure.getMinKey())
    print("Maximum key:", structure.getMaxKey())

    structure.dec("apple")

    print("After decrement:")
    print("Minimum key:", structure.getMinKey())
    print("Maximum key:", structure.getMaxKey())


# =========================================================
# PROGRAM 113 DEMO: TWITTER
# =========================================================

def run_twitter_demo() -> None:

    twitter = Twitter()

    twitter.postTweet(1, 101)
    twitter.postTweet(1, 102)

    twitter.follow(2, 1)

    twitter.postTweet(2, 201)

    print("User 2 news feed:", twitter.getNewsFeed(2))
    print("Expected: [201, 102, 101]")

    twitter.unfollow(2, 1)

    print("After unfollow:", twitter.getNewsFeed(2))
    print("Expected: [201]")


# =========================================================
# PROGRAM 114 DEMO: MEDIAN FINDER
# =========================================================

def run_median_demo() -> None:

    finder = MedianFinder()

    for number in [5, 15, 1, 3]:

        finder.addNum(number)

        print(
            "Inserted:", number,
            "| Current median:", finder.findMedian()
        )

    print("Expected final median: 4.0")

    finder.addNum(8)

    print("After adding 8:", finder.findMedian())
    print("Expected: 5.0")


# =========================================================
# PROGRAM 115 DEMO: SKIPLIST
# =========================================================

def run_skiplist_demo() -> None:

    skiplist = Skiplist()

    for number in [1, 2, 3, 4, 5]:
        skiplist.add(number)

    print("Search 3:", skiplist.search(3))
    print("Search 8:", skiplist.search(8))

    print("Erase 3:", skiplist.erase(3))
    print("Search 3 after erase:", skiplist.search(3))

    skiplist.add(-10)

    print("Search -10:", skiplist.search(-10))

    print("Expected: True, False, True, False, True")


# =========================================================
# RUN ALL FIVE PROGRAMS
# =========================================================

def run_all() -> None:

    print("\nPROGRAM 111: LFU CACHE")
    run_lfu_demo()

    print("\nPROGRAM 112: ALL O(1) DATA STRUCTURE")
    run_all_one_demo()

    print("\nPROGRAM 113: DESIGN TWITTER")
    run_twitter_demo()

    print("\nPROGRAM 114: MEDIAN FROM DATA STREAM")
    run_median_demo()

    print("\nPROGRAM 115: DESIGN SKIPLIST")
    run_skiplist_demo()


# =========================================================
# MAIN MENU
# =========================================================

def main() -> None:

    programs = {
        111: ("LFU Cache", run_lfu_demo),
        112: ("All O(1) Data Structure", run_all_one_demo),
        113: ("Design Twitter", run_twitter_demo),
        114: ("Find Median from Data Stream", run_median_demo),
        115: ("Design Skiplist", run_skiplist_demo)
    }

    while True:

        print("\n========== MONTH 12 DAY 23 ==========")

        for number, (name, _) in programs.items():
            print(f"{number}. {name}")

        print("116. Run all programs")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 0:

                print("Exiting program.")
                break

            elif choice == 116:

                run_all()

            elif choice in programs:

                name, function = programs[choice]

                print(f"\nRunning: {name}\n")

                function()

            else:

                print("Invalid choice. Enter 111 to 116 or 0.")

        except ValueError as error:

            print("Invalid input:", error)


if __name__ == "__main__":
    main()
