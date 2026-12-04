import logging
from collections import Counter

logging.basicConfig(level=logging.INFO)

# 1. Strings (the most common warm-ups)
# Reverse a string / check for a palindrome. s[::-1]. Follow-up: ignore case and non-letters (isalnum()), or use two pointers with no extra memory.


# def RevStr(text: str) -> tuple[str, bool]:
#     if not text.isalnum():
#         raise ValueError("Invalid text")

#     is_palindrome = text == text[::-1]

#     return text[::-1], is_palindrome


# logging.info(RevStr(" "))

# Check if two strings are anagrams. Counter(a) == Counter(b), or sorted(a) == sorted(b). Know that sorting is O(n log n) and Counter is O(n).

# def Anagrams(str1: str, str2: str) -> bool:
#     if not str1.strip() or not str2.strip():
#         raise ValueError("Invalid text")

#     return Counter(str1) == Counter(str2)

# logging.info(Anagrams(" t", " t"))

# Find the first non-repeating character. Count with Counter, then loop through the string a second time to find the first character with count 1.

# def FindUnique(text: str) -> str | None:
#     if not text.strip():
#         raise ValueError("Invalid text")
#     for char, value in Counter(text).items():
#         if value == 1:
#             return char
#     return None

# logging.info(FindUnique(""))

# Count word frequency in a text and return the top k words. Counter(text.lower().split()).most_common(k).

# def WordFreq(text: str, k: int) -> list[tuple[str, int]]:
#     return Counter(text.lower().split()).most_common(k)

# text = "Python is great and Python is powerful and Python is popular"
# print(WordFreq(text, 2))
# # [('python', 3), ('is', 2)]
# print(WordFreq(text, 3))
# # [('python', 3), ('is', 2), ('and', 2)]
# print(WordFreq("hello world hello python hello", 1))
# # [('hello', 3)]

# Longest substring without repeating characters. A sliding window with a dict of last-seen indexes, O(n). This is a very popular one.
    
    
    
    
    # Compress a string ("aaabcc" → "a3b1c2"). Loop with a counter, or use itertools.groupby.

    # 2. Lists and arrays
    # Two Sum: find indexes of two numbers that add up to a target. Use a dict of value → index for one pass in O(n). This is probably the most-asked question of all.
    # Remove duplicates while keeping order. list(dict.fromkeys(lst)). Know why set() loses the order.
    # Find the second largest number without sorting: one pass that tracks two variables.
    # Find the missing number in 1..n. n*(n+1)//2 - sum(lst), or XOR.
    # Rotate a list by k positions. lst[-k:] + lst[:-k], and remember to handle k % len(lst).
    # Merge two sorted lists. The two-pointer technique, which is also the core of merge sort.
    # Flatten a nested list ([1, [2, [3, 4]], 5]). Recursion, or a generator using yield from.
    # Maximum subarray sum. Kadane's algorithm, O(n).
    # Move all zeros to the end in place, keeping the order: two pointers.

    # 3. Dicts and data processing (very common for backend and data roles)
    # Group a list of words into anagram groups. defaultdict(list) keyed by "".join(sorted(word)).
    # Group a list of dicts by a key, for example orders by customer, and sum the amounts. defaultdict(int).
    # Merge two dicts, summing the values of shared keys. Counter(a) + Counter(b), or a loop.
    # Invert a dict (values become keys), and handle duplicate values.

    # 4. Classic algorithms
    # FizzBuzz. Yes, it's still asked. Write it cleanly.
    # Fibonacci three ways: recursive, memoized (@lru_cache), and iterative. Explain the time complexity of each.
    # Binary search, written by hand. Watch the off-by-one boundaries.
    # Valid parentheses ("({[]})"). Use a stack, which is a list, plus a dict of matching pairs.
    # Check if a number is prime or generate primes. Loop up to √n, then the Sieve of Eratosthenes.

    # 5. Python-specific: shows you actually know the language
    # Write a decorator that times a function or logs its calls. Use functools.wraps.
    # Write a generator that reads a huge file line by line, or yields Fibonacci numbers lazily.
    # Write a context manager, both as a class (__enter__/__exit__) and with @contextmanager.
    # Implement an LRU cache. Use OrderedDict with move_to_end and popitem(last=False). A favorite for mid-level roles.
    # Explain the output of the mutable default argument bug: def f(x, lst=[]).
    # Build a simple class, like BankAccount or Stack, with __repr__, __eq__, properties, and validation.
