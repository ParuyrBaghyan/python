import time
from functools import total_ordering
import math
from abc import ABC, abstractmethod
import logging
from collections import Counter, defaultdict
from functools import lru_cache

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

# def longest(s:str) -> str:
#     left = 0
#     last_seen = {}
#     max_length = 0
#     for right, char in enumerate(s):
#         if char in last_seen and last_seen[char] >= left:
#             left = last_seen[char] + 1

#         last_seen[char] = right

#     max_length = max(max_length, right - left +1)
#     return max_length

# Compress a string ("aahhnnuuuuabcc" → "a3b1c2"). Loop with a counter, or use itertools.groupby.

# def compress_string(s:str) -> str:
#     compressed_string = ""
#     for char, count in Counter(s).items():
#         compressed_string = compressed_string + char + str(count)
#     return compressed_string

# logging.info(compress_string("aahhabccuuuuuu"))

# 2. Lists and arrays
# Two Sum: find indexes of two numbers that add up to a target. Use a dict of value → index for one pass in O(n). This is probably the most-asked question of all.

# def target(l:list[int],t:int) -> tuple[int]:
#     if not len(l):
#         raise ValueError("Invalid input")

#     seen_dict = {}
#     for i, num in enumerate(l):
#         if seen_dict.get(t - num):
#             return  (i,seen_dict.get(t - num))
#         seen_dict[num] = i
#     return (-1,-1)

# logging.info(target([11,12,13,14,15,16],2))


# Remove duplicates while keeping order. list(dict.fromkeys(lst)). Know why set() loses the order.

# def unique_items(l:list[int]) -> list[int]:
#     return list(dict.fromkeys(l))

# logging.info(unique_items([1,2,3,4,5,6,5,4,3,5,6,7,4]))

# Find the second largest number without sorting: one pass that tracks two variables.

# def second_largest(l:list[int]) -> int:
#     if not len(l):
#         raise ValueError("Invalid unput")

#     largest = 0
#     second_largest = 0

#     for num in l:
#         if largest < num:
#             second_largest , largest = largest , num
#         if largest > num and second_largest < num:
#             second_largest = num

#     return second_largest

# logging.info(second_largest([1,2,3,66,4,5,6,7,88,9]))


# Find the missing number in 1..n. n*(n+1)//2 - sum(lst), or XOR.

# def find_missing(l:list[int]) -> int:
#     last_num = l[-1]
#     return  last_num * (last_num + 1) //2 - sum(l)

# logging.info(find_missing([1,2,4,5]))

# def find_missing(nums:list[int]) -> int:
#     n = len(nums) + 1  # one number is missing, so the full range is 1..len(nums)+1
#     result = 0
#     for i in range(1, n + 1):
#         result ^= i

#     for num in nums:
#         result ^= num

#     return result

# logging.info(find_missing([1,2,4,5,6]))


# Rotate a list by k positions. lst[-k:] + lst[:-k], and remember to handle k % len(lst).

# def rotate_list(l:list[int],k:int) -> list[int]:
#     return l[-k:] + l[:-k]

# logging.info(rotate_list([1,2,3,4,5,6,7,8,9],5))


# Merge two sorted lists. The two-pointer technique, which is also the core of merge sort.

# def merger_list(list1:list[int], list2:list[int]) -> list[int]:
#     merged_list = []
#     i = j = 0

#     while i < len(list1) and j < len(list2):
#         if list1[i] <= list2[j]:
#             merged_list.append(list1)
#             i += 1
#         else:
#             merged_list.append(list2[j])
#             j += 1

#     merged_list.extend(list1[i:])
#     merged_list.extend(list2[j:])
#     return merged_list

# logging.info(merger_list([1,3,5,7,9],[2,4,6,8,10,11,12,13]))


# Flatten a nested list ([1, [2, [3, 4]], 5]). Recursion, or a generator using yield from.

# def flatten_nested_list(lst,flatten_list= None):
#     flatten_list = []
#     for item in lst:
#         if type(item) == list:
#             flatten_list.extend(flatten_nested_list(item,flatten_list=None))
#         else:
#             flatten_list.append(item)

#     return flatten_list

# logging.info(flatten_nested_list([1, [2, [3, 4]], 5, [3,4,[44,55],5,6]]))


# Maximum subarray sum. Kadane's algorithm, O(n).

# def max_subarray(lst:list[int]) -> int:
#     best = current = lst[0]
#     for x in lst[1:]:
#         current = max(x,current + x)
#         best = max(best,current)
#     return best

# logging.info(max_subarray([3, -2, 5, -1]))

# Move all zeros to the end in place, keeping the order: two pointers.

# def move_zeros(lst:list[int]) -> list[int]:
#     zeros_list = []
#     clear_list = []
#     for num in lst:
#         if num == 0:
#             zeros_list.append(num)
#             continue
#         if num != 0:
#             clear_list.append(num)

#     return clear_list + zeros_list

# logging.info(move_zeros([1,2,0,3,0,4,5,6,0,0,7,8,9]))

# 3. Dicts and data processing (very common for backend and data roles)
# Group a list of words into anagram groups. defaultdict(list) keyed by "".join(sorted(word)).

# def list_of_word(lst:list[str]):
#     groups = defaultdict(list)

#     for word in lst:
#         groups["".join(sorted(word))].append(word)

#     return groups

# logging.info(list_of_word(["asdf","fdsa","sdaf","dafs","qwer","erwq","er","re"]))

# Group a list of dicts by a key, for example orders by customer, and sum the amounts. defaultdict(int).

# orders = [
#     {"order_id": 1,  "customer": "alice", "amount": 120},
#     {"order_id": 2,  "customer": "bob",   "amount": 45},
#     {"order_id": 3,  "customer": "alice", "amount": 30},
#     {"order_id": 4,  "customer": "carol", "amount": 200},
#     {"order_id": 5,  "customer": "bob",   "amount": 15},
#     {"order_id": 6,  "customer": "dave",  "amount": 0},
#     {"order_id": 7,  "customer": "alice", "amount": 50},
#     {"order_id": 8,  "customer": "carol", "amount": 75},
#     {"order_id": 9,  "customer": "erin",  "amount": 999},
#     {"order_id": 10, "customer": "bob",   "amount": 40},
# ]

# def customer_orders_sum(lst):
#     data = defaultdict(int)
#     for customer in lst:
#         name = customer["customer"]
#         data[name] += customer["amount"]
#     return data

# logging.info(customer_orders_sum(orders))


# Merge two dicts, summing the values of shared keys. Counter(a) + Counter(b), or a loop.

# a = {"apple": 3, "banana": 5, "cherry": 2, "kiwi": 0}
# b = {"banana": 4, "cherry": 6, "date": 7, "fig": -2}

# def merge_dicts(dict1,dict2):
#     return Counter(dict1) + Counter(dict2)

# logging.info(merge_dicts(a,b))


# Invert a dict (values become keys), and handle duplicate values.

# grades = {
#     "alice": "A",
#     "bob":   "B",
#     "carol": "A",
#     "dave":  "C",
#     "erin":  "B",
#     "frank": "A",
# }

# def invert_dict(di):
#     data = defaultdict(list)
#     for key,value in di.items():
#         data[value].append(key)
#     return data

# logging.info(invert_dict(grades))

# 4. Classic algorithms
# Fibonacci three ways: recursive, memoized (@lru_cache), and iterative. Explain the time complexity of each.
# def fib_rec(n:int):
#     if n < 2:
#         return n
#     return fib_rec(n-1) + fib_rec(n-2)

# logging.info(fib_rec(7))

# def fib_memo(n:int, memo: dict[int,int] | None = None) -> int:
#     if memo is None:
#         memo = {}
#     if n < 2:
#         return n
#     if n not in memo:
#         memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
#     return memo[n]

# logging.info(fib_memo(7))

# @lru_cache(maxsize=None)
# def fib_with_lru(n):
#     if n < 2:
#         return n
#     return fib_with_lru(n - 1) + fib_with_lru(n - 2)

# logging.info(fib_with_lru(7))

# Binary search, written by hand. Watch the off-by-one boundaries.

# def bin_search(lst:list[int], target:int) -> int:
#     if not lst:
#         return -1
#     mid = len(lst) // 2
#     if target > lst[mid]:
#         result = bin_search(lst[mid + 1:],target)
#         return -1 if result == -1 else mid + 1 + result
#     if target < lst[mid]:
#         return bin_search(lst[:mid],target)

#     return mid

# logging.info(bin_search([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],13))


# Valid parentheses ("({[]})"). Use a stack, which is a list, plus a dict of matching pairs.

# def valid_pairs(s: str) -> bool:
#     stack = []
#     pairs = {")": "(", "]": "[", "}": "{"}
#     for ch in s:
#         if ch in pairs:                      # closer: must match the top
#             if not stack or stack.pop() != pairs[ch]:
#                 return False
#         else:                                # opener: remember it
#             stack.append(ch)
#     return not stack

# logging.info(valid_pairs("(]"))
# logging.info(valid_pairs("()"))


# 5. Python-specific: shows you actually know the language

# Write a decorator that times a function or logs its calls. Use functools.wraps.

# import time, functools

# def timer(func):
#     @functools.wraps(func)
#     def wrapper(*args,**kwargs):
#         start = time.perf_counter()
#         result = func(*args,**kwargs)
#         end = time.perf_counter()
#         elapsed = end - start

#         print(f"{func.__name__} took {elapsed:.6f} seconds")

#         return result


#     return wrapper

# @timer
# def slow_add(a,b):
#     """Adds two numbers."""
#     return a + b

# print(slow_add(2,3))
# print(slow_add.__name__)
# print(slow_add.__doc__)


# Write a generator that reads a huge file line by line, or yields Fibonacci numbers lazily.

# def fib_gen():
#     a, b = 0, 1
#     while True:
#         yield a
#         a,b = b, a + b

#     yield 0

# g = fib_gen()
# for _ in range(10):
#     print(next(g), end=" ")


# with open("big.txt", "w") as f:
#     for i in range(1_000_000):
#         f.write(f"line {i}\n")

# def read_lines(path):
#     with open(path,"r") as f:
#         for line in f:
#             yield line.rstrip("\n")

# for line in read_lines("big.txt"):
#     if line.endswith("999999"):
#         print(line)

# import sys
# lines_list = open("big.txt").readlines()       # everything in memory at once
# gen = read_lines("big.txt")                     # nothing read yet
# print(sys.getsizeof(lines_list))               # several MB just for the list itself
# print(sys.getsizeof(gen))                      # ~200 bytes, whatever the file size


# Write a context manager, both as a class (__enter__/__exit__) and with @contextmanager.

# import time

# class Timer():
#     def __enter__(self):
#         self.start = time.perf_counter()
#         return self

#     def __exit__(self,exc_type,exc_value,traceback):
#         self.elaphsed = time.perf_counter() - self.start
#         print(exc_type,"--------------")
#         print(f"Execution duration is {time.perf_counter() - self.start}")


# with Timer() as t:
#     time.sleep(0.5)
#     raise ValueError("boom shakalaka")
# print(t.elaphsed)


# from contextlib import contextmanager

# @contextmanager
# def timer_cm():
#     start = time.perf_counter()
#     yield "hello"
#     print(f"Elapsed {time.perf_counter() - start}")

# with timer_cm() as x:
#     print(x)
#     time.sleep(0.5)

# Implement an LRU cache. Use OrderedDict with move_to_end and popitem(last=False). A favorite for mid-level roles.

# from collections import OrderedDict

# class lru_cache():
#     def __init__(self,capacity):
#         self.capacity = capacity
#         self.cache = OrderedDict()

#     def get(self,key):
#         if key not in self.cache:
#             return -1

#         self.cache.move_to_end(key)
#         return self.cache.get(key)

#     def put(self,key,value):
#         if key in self.cache:
#             self.cache.move_to_end(key)
#         self.cache[key] = value
#         if len(self.cache) > self.capacity:
#             self.cache.popitem(last=False)


# Class basics
# 1 BankAccount class. It has deposit, withdraw, and balance. Raise an exception on overdraft or a negative amount, and make balance a read-only @property. Checks: encapsulation, validation, and raising errors properly.

# class BankAccount:
#     def __init__(self, balance = 0):
#         if balance > 0:
#             self._balance = balance

#     def deposit(self,amount):
#         if amount < 0:
#             raise ValueError("Invalid amount")
#         self._balance += amount

#     def withdraw(self,amount):
#         if amount < 0:
#             raise ValueError("Invalid amount")
#         if amount > self.balance:
#              raise ValueError(f"Insufficient funds: balance is {self._balance}, tried to withdraw {amount}")
#         self._balance -= amount

#     @property
#     def balance(self):
#         return self._balance

# acc = BankAccount(100)
# print(acc.balance)        # 100

# acc.deposit(50)
# acc.withdraw(30)
# print(acc.balance)        # 120

# for bad in [lambda: acc.deposit(-5),
#             lambda: acc.withdraw(0),
#             lambda: acc.withdraw(1000),
#             lambda: BankAccount(-10)]:
#     try:
#         bad()
#         print("no error ❌")
#     except ValueError as e:
#         print("ValueError:", e)

# try:
#     acc.balance = 999
#     print("assignment worked ❌")
# except AttributeError:
#     print("read-only ✅")


# 2 Rectangle / Circle with area() and perimeter(). Add __repr__, __str__, and __eq__. Checks: dunder methods and the difference between repr and str.

# import math
# class Shape:
#     def __init__(self,name):
#         self.name = name

#     def __eq__(self, other):
#         if not isinstance(other, Shape):
#             return NotImplemented
#         return type(self) == type(other) and vars(self) == vars(other)

#     def area(self):
#         raise NotImplementedError

#     def perimeter(self):
#         raise NotImplementedError

# class Rectangle(Shape):
#     def __init__(self,width,height):
#         super().__init__("Rectangle")
#         self.width = width
#         self.height = height

#     def __str__(self):
#         return f"This Rectangle has {self.width!r} width and {self.height!r} height"

#     def __repr__(self):
#         return f"Rectangle(width={self.width!r}, height={self.height!r})"

#     def area(self):
#         return self.width * self.height

#     def perimeter(self):
#         return 2 * (self.height + self.width)

# class Circle(Shape):
#     def __init__(self,radius):
#         super().__init__("Circle")
#         self.radius = radius

#     def __str__(self):
#         return f"This Circle radius is {self.radius!r}"

#     def __repr__(self):
#         return f"Circle(radius={self.radius!r})"

#     def area(self):
#         return math.pi * math.pow(self.radius,2)

#     def perimeter(self):
#         return 2 * math.pi * self.radius


# r1, r2, r3 = Rectangle(3, 4), Rectangle(3, 4), Rectangle(5, 2)
# c = Circle(1)

# print(r1.area(), r1.perimeter())        # 12 14
# print(round(c.area(), 2))               # 3.14
# print(round(c.perimeter(), 2))          # 6.28

# print(r1 == r2)                          # True
# print(r1 == r3)                          # False
# print(r1 == c)                           # False
# print(r1 == "hello")                     # False

# print(str(r1))                           # your friendly text
# print(repr(r1))                          # Rectangle(width=3, height=4)
# print([r1, c])                           # [Rectangle(width=3, height=4), Circle(radius=1)]


# 3 Count how many instances of a class have been created. Checks: class vs instance attributes, @classmethod.

# class Robot:
#     count = 0

#     def __init__(self, name):
#         self.name = name
#         Robot.count += + 1

#     @classmethod
#     def how_many(cls):
#         return cls.count

# class SuperBot(Robot):
#     pass

# print(Robot.how_many())   # 0
# sb = SuperBot("SB")
# r1 = Robot("A")
# r2 = Robot("B")
# r3 = Robot("C")
# print(Robot.how_many())   # 3
# print(r1.how_many())      # 3: you can call it on an object too
# print(Robot.count)        # 3
# print(r1.name, r2.name)   # A B: each object has its own name


# 4 Temperature class with celsius and a computed fahrenheit property, plus a setter with validation. Checks: @property getters and setters.

# class Temperature:
#     def __init__(self, celsius=0):
#         self.celsius = celsius

#     @property
#     def celsius(self):
#         return self._celsius

#     @celsius.setter
#     def celsius(self, value):
#         if value < -273.15:
#             raise ValueError("Invalid input")
#         self._celsius = value

#     @property
#     def fahrenheit(self):
#         return self._celsius * 9/5 + 32

#     @fahrenheit.setter
#     def fahrenheit(self, value):
#         self.celsius = (value - 32) * 5/9


# t = Temperature(25)
# print(t.celsius)      # 25
# print(t.fahrenheit)   # 77.0

# t.celsius = 100
# print(t.fahrenheit)   # 212.0

# t.fahrenheit = 32
# print(t.celsius)      # 0.0

# print(t.__dict__)     # {'_celsius': 0.0}: only Celsius is stored

# for bad in [lambda: Temperature(-300),
#             lambda: setattr(t, "celsius", -500),
#             lambda: setattr(t, "fahrenheit", -1000)]:
#     try:
#         bad()
#     except ValueError as e:
#         print("error:", e)   # should print 3 times


# 5 Alternative constructors. For example, Date.from_string("2026-12-04") or Employee.from_dict(...). Checks: @classmethod vs @staticmethod, and when to use each.

# class Date:
#     def __init__(self, year, month, day):
#         self.year = year
#         self.month = month
#         self.day = day

#     def __repr__(self):
#         return f"{self.year}-{self.month}-{self.day}"

#     @staticmethod
#     def is_valid(text):
#         text = text.split("-")
#         if len(text) != 3:
#             return False
#         for item in text:
#             if not item.isdigit():
#                 return False
#         return True

#     @classmethod
#     def from_string(cls, text):
#         if not cls.is_valid(text):
#             raise ValueError("Invalid date format")
#         text = text.split("-")
#         year, month, day = map(int, text)
#         return cls(year, month, day)

#     @classmethod
#     def from_dict(cls, data):
#         return cls(**data)


# d1 = Date(2026, 12, 4)
# d2 = Date.from_string("2026-12-04")
# d3 = Date.from_dict({"year": 2026, "month": 12, "day": 4})
# print(d1, d2, d3)                 # Date(2026, 12, 4) three times

# print(Date.is_valid("2026-12-04"))   # True
# print(Date.is_valid("hello"))        # False

# try:
#     Date.from_string("12/04/2026")
# except ValueError as e:
#     print("error:", e)


# class MyDate(Date):
#     pass

# m = MyDate.from_string("2026-12-04")
# print(type(m).__name__)           # MyDate, not Date

# Inheritance and polymorphism
# 6 Shape abstract base class with an abstract area(), and subclasses Circle, Square, and Triangle. Loop through a list of shapes and call area() on each. Checks: abc.ABC, @abstractmethod, and polymorphism.


# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass


# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def __repr__(self):
#         return f"ClassName(field={self.radius!r})"

#     def area(self):
#         return math.pi * math.pow(self.radius, 2)


# class Square(Shape):
#     def __init__(self, side):
#         self.side = side

#     def area(self):
#         return math.pow(self.side, 2)


# class Triangle(Shape):
#     def __init__(self, base, height):
#         self.base = base
#         self.height = height

#     def area(self):
#         return self.base * self.height / 2


# shapes = [Circle(2), Square(3), Triangle(4, 5)]

# for shape in shapes:
#     print(shape, "→", round(shape.area(), 2))
# # Circle(radius=2) → 12.57
# # Square(side=3) → 9
# # Triangle(base=4, height=5) → 10.0

# print(sum(s.area() for s in shapes))    # total area, about 31.57

# try:
#     Shape()
# except TypeError as e:
#     print("error:", e)                  # can't create a Shape directly

# class Bad(Shape):
#     pass                                # forgot area()

# try:
#     Bad()
# except TypeError as e:
#     print("error:", e)                  # Python refuses


# 7 Employee → Manager / Developer. Override calculate_salary() and use super().__init__(). A manager also holds a list of employees. Checks: inheritance, super(), and method overriding.

# class Employee:
#     def __init__(self, name, base_salary):
#         self.name = name
#         self.base_salary = base_salary

#     def calculate_salary(self):
#         return self.base_salary

#     def __repr__(self):
#         return f"{type(self).__name__}(name={self.name!r})"


# class Manager(Employee):
#     def __init__(self, name, base_salary, team=None):
#         super().__init__(name, base_salary)
#         if team is None:
#             self.team = []
#         else:
#             self.team = team

#     def calculate_salary(self):
#         return self.base_salary + 1000

#     def add_employee(self, name):
#         self.team.append(name)


# class Developer(Employee):
#     def __init__(self, name, base_salary, language):
#         super().__init__(name, base_salary)
#         self.language = language

#     def calculate_salary(self):
#         return self.base_salary + 500


# d1 = Developer("Ann", 3000, "Python")
# d2 = Developer("Bob", 3200, "Go")
# m = Manager("Kate", 5000)
# m.add_employee(d1)
# m.add_employee(d2)

# staff = [Employee("Tom", 2000), d1, d2, m]
# for person in staff:
#     print(person, person.calculate_salary())
# # Employee(name='Tom') 2000
# # Developer(name='Ann') 3500
# # Developer(name='Bob') 3700
# # Manager(name='Kate') 7000

# print(d1.name, d1.language)            # Ann Python
# print(m.team)                          # [Developer(name='Ann'), Developer(name='Bob')]

# m2 = Manager("Leo", 4000)
# print(m2.team)                         # []  ← not shared with Kate
# print(isinstance(m, Employee))         # True


# 8 Animal → Dog, Cat with speak(). Then answer the follow-up: "How would you do this with duck typing instead of inheritance?"

# 9 Diamond inheritance. Classes A, B(A), C(A), and D(B, C). Predict the output and explain D.__mro__. Checks: the MRO and cooperative super().

# class A:
#     def __init__(self, name="A"):
#         self.name = name

#     def hello(self):
#         print(self.name)


# class B(A):
#     def __init__(self, name="B"):
#         self.name = name

#     def hello(self):
#         print(self.name)
#         super().hello()


# class C(A):
#     def __init__(self, name="C"):
#         self.name = name

#     def hello(self):
#         print(self.name)
#         super().hello()


# class D(C,B):
#     def __init__(self, name="D"):
#         self.name = name

#     def hello(self):
#         print(self.name)
#         super().hello()


# D().hello()

# Dunder methods / making objects "Pythonic"
# 10 Vector class that supports v1 + v2, v * 3, abs(v), ==, and len(). Checks: operator overloading with __add__, __mul__, __rmul__, and __abs__.

# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __repr__(self):
#         return f"Vector({self.x}, {self.y})"

#     def __add__(self, other):
#         return Vector(self.x + other.x, self.y + other.y)

#     def __mul__(self, scalar):
#         return Vector(self.x * scalar, self.y * scalar)

#     def __rmul__(self, scalar):
#         return self.__mul__(scalar)

#     def __abs__(self):
#         return math.sqrt(math.pow(self.x, 2) + math.pow(self.y, 2))

#     def __eq__(self,other):
#         if not isinstance(other,Vector):
#             return NotImplemented
#         return self.x == other.x and self.y == other.y

#     def __len__(self):
#         return 2

# v1 = Vector(3, 4)
# v2 = Vector(1, 2)
# print(v1 + v2)            # Vector(4, 6)
# print(v1 * 3)             # Vector(9, 12)
# print(3 * v1)             # Vector(9, 12)
# print(abs(v1))            # 5.0
# print(v1 == Vector(3, 4)) # True
# print(len(v1))            # 2


# 11 Money class that you can sort, compare, and use as a dict key. Checks: __lt__, @total_ordering, __hash__, and why defining __eq__ without __hash__ makes an object unhashable.


# @total_ordering
# class Money:
#     def __init__(self, amount, currency):
#         self.amount = amount
#         self.currency = currency

#     def __repr__(self):
#         return f"Money({self.amount}, {self.currency})"

#     def __eq__(self, other):
#         if not isinstance(other, Money):
#             return NotImplemented

#         if self.amount == other.amount and self.currency == other.currency:
#             return True
#         return False

#     def __lt__(self, other):
#         if not isinstance(other, Money):
#             return NotImplemented

#         if self.currency != other.currency:
#             raise ValueError("Cannot compare different currencies")

#         return self.amount < other.amount

#     def __hash__(self):
#         return hash((self.amount, self.currency))


# a = Money(5, "USD")
# b = Money(10, "USD")
# c = Money(5, "USD")

# print(a < b)                  # True
# print(a >= c)                 # True  (provided by @total_ordering)
# print(a == c)                 # True
# # [Money(5, 'USD'), Money(5, 'USD'), Money(10, 'USD')]
# print(sorted([b, a, c]))

# prices = {a: "cheap"}
# # "cheap": c is equal to a, so it finds the same key
# print(prices[c])
# print(len({a, b, c}))         # 2: a and c count as one


# 12 Custom iterable like Countdown(5), or a Playlist you can loop over and index into. Checks: __iter__/__next__ vs __getitem__/__len__.

# class Countdown:
#     def __init__(self, start):
#         self.number = start

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.number <= 0:
#             raise StopIteration
#         value = self.number
#         self.number -= 1
#         return value


# class Playlist:
#     def __init__(self, songs):
#         self.songs = songs

#     def __getitem__(self, index):
#         return self.songs[index]

#     def __len__(self):
#         return len(self.songs)

#     def __repr__(self):
#         return f"Vector({self.songs} songs)"


# for n in Countdown(5):
#     print(n)                # 5 4 3 2 1

# p = Playlist(["Song A", "Song B", "Song C"])
# print(p[0])                 # Song A
# print(p[-1])                # Song C: negative indexes come free from the list
# print(len(p))               # 3
# for song in p:
#     print(song)             # works with no __iter__ defined
# print("Song B" in p)        # True: `in` also works through __getitem__
# print(p[0:2])               # slicing: what you get depends on your __getitem__


# 13 A class usable in a with statement, for example a timer or a DB connection that closes itself. Checks: __enter__/__exit__ and exception handling inside __exit__.


# class Timer:
#     def __enter__(self):
#         self.start = time.perf_counter()
#         return self

#     def __exit__(self, exc_type, exc_value, traceback):
#         end = time.perf_counter()
#         self.elapsed = end - self.start
#         print(f"Elapsed time: {self.elapsed:.4f} seconds")


# class DBConnection:
#     def __init__(self, name):
#         self.is_open = False
#         self.name = name

#     def __enter__(self):
#         self.is_open = True
#         print("Opening connection")
#         return self

#     def __exit__(self, exc_type, exc_value, traceback):
#         self.is_open = False

#         if exc_type is not None:
#             print(f"Error happened: {exc_value}")

#         print("Closing connection")
#         return exc_type is ValueError


# # 1. Timer, normal case
# with Timer() as t:
#     sum(range(10_000_000))
# print(t.elapsed)              # works because __enter__ returned self

# # 2. DB, no error
# with DBConnection("mydb") as db:
#     print("Using", db.name)
# # Opening → Using mydb → Closing

# # 3. DB, with an error: cleanup must STILL run
# try:
#     with DBConnection("mydb") as db:
#         raise RuntimeError("query failed")
# except RuntimeError:
#     print("Caught outside")
# print(db.is_open)             # False: closed even though it crashed

# # 4. Suppression (if you did the bonus)
# with DBConnection("mydb"):
#     raise ValueError("bad value")
# # reached only if __exit__ returned True for ValueError
# print("Program continues")


# Data structures with classes (very common)
# 14 Stack and Queue classes with push/pop/peek/is_empty. Follow-up: why use collections.deque for the queue?

# class Stack:
#     def __init__(self, items=None):
#         if items is None:
#             self.items = []
#         else:
#             self.items = items

#     def push(self, item):
#         self.items.append(item)

#     def pop(self):
#         if not len(self.items):
#             raise ValueError("Empty list")
#         return self.items.pop()

#     def peek(self):
#         return self.items[-1]

#     def is_empty(self):
#         return not bool(len(self.items))

#     def __repr__(self):
#         return f"Stack: {self.items}"

#     def __len__(self):
#         return len(self.items)


# class Queue:
#     def __init__(self, items=None):
#         if items is None:
#             self.items = []
#         else:
#             self.items = items

#     def push(self, item):
#         self.items.append(item)

#     def pop(self):
#         if not len(self.items):
#             raise ValueError("Empty list")
#         first = self.items[:1]
#         self.items = self.items[1:]
#         return first

#     def peek(self):
#         return self.items[:1]

#     def is_empty(self):
#         return bool(len(self.items))


# s = Stack()
# print(s.is_empty())   # True
# s.push(1); s.push(2); s.push(3)
# print(s.peek())       # 3
# print(s.pop())        # 3
# print(s.pop())        # 2
# print(s.is_empty())   # False

# q = Queue()
# q.push("a"); q.push("b"); q.push("c")
# print(q.peek())       # a
# print(q.pop())        # a
# print(q.pop())        # b

# Stack().pop()         # should raise YOUR clear error message


# 15 Linked list. Write a Node class and a LinkedList with append, delete, reverse, and __iter__. Reversing it is a classic follow-up.

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def delete(self, value):
        if self.head is None:
            raise ValueError(f"{value} not in list")

        # Case: the head is the target
        if self.head.value == value:
            self.head = self.head.next
            return

        # Case: look one step ahead
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next   # skip over it
                return
            current = current.next

        raise ValueError(f"{value} not in list")

    def reverse(self):
        prev = None
        current = self.head

        while current is not None:
            next_node = current.next   # 1. save
            current.next = prev        # 2. flip
            prev = current             # 3. move prev forward
            current = next_node        # 4. move current forward

        self.head = prev

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __len__(self):
        count = 0
        for _ in self:
            count += 1
        return count

    def __repr__(self):
        return " -> ".join(str(v) for v in self) or "empty"


# ---- Tests ----
ll = LinkedList()
for v in [1, 2, 3, 4]:
    ll.append(v)
print(ll)            # 1 -> 2 -> 3 -> 4
print(len(ll))       # 4

ll.delete(1)         # head
print(ll)            # 2 -> 3 -> 4
ll.delete(3)         # middle
print(ll)            # 2 -> 4
ll.delete(4)         # last
print(ll)            # 2

ll.append(5)
ll.append(6)
ll.reverse()
print(ll)            # 6 -> 5 -> 2
print(list(ll))      # [6, 5, 2]

empty = LinkedList()
empty.reverse()
print(empty)         # empty

one = LinkedList()
one.append(1)
one.reverse()
print(one)           # 1

try:
    ll.delete(99)
except ValueError as e:
    print("Error:", e)   # Error: 99 not in list

# 16 LRU cache class with get and put, both O(1). Use OrderedDict, or a dict plus a doubly linked list for the harder version.

# Design problems (mid and senior level)
# 17. Parking lot. ParkingLot, Level, Spot (in sizes), Vehicle → Car/Bike/Truck, and a Ticket. This is the most famous OOP design question.
# 18. Library management system. Book, Member, Library, borrowing and returning, due dates, and fines.
# 19. Shopping cart with discounts. Product, Cart, CartItem, and pluggable discount rules. Checks: the Strategy pattern and the open/closed principle.
# 20. Vending machine or elevator. Checks: modeling state, either as a state machine or with the State pattern.
# 21. Notification system (email, SMS, push). Checks: designing to an interface and the Factory pattern, so that adding a new channel doesn't change existing code.
