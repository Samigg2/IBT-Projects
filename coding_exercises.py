"""coding_exercises.py contains solutions to coding exercises from Days 2–8 (Python Fundamentals → DSA II) """

import abc
import math
from collections import Counter

# ==========================================
# Day 2: Python Fundamentals
# ==========================================

def fizzbuzz(n):
    """Q01: Print integers 1 to n with Fizz/Buzz logic."""
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

def count_vowels(s):
    """Q02: Return count of vowels (case-insensitive)."""
    vowels = "aeiou"
    count = 0
    for char in s.lower():
        if char in vowels:
            count += 1
    return count

def is_palindrome(s):
    """Q03: Check if string is palindrome ignoring spaces/case."""
    cleaned = "".join(s.split()).lower()
    return cleaned == cleaned[::-1]

def find_duplicates(lst):
    """Q04: Return list of values appearing more than once."""
    counts = Counter(lst)
    return [val for val, count in counts.items() if count > 1]


# ==========================================
# Day 3: Collections, Files & Errors
# ==========================================

def word_frequency(text):
    """Q05: Return dict of word counts, cleaning punctuation."""
    # Simple punctuation cleaning
    for char in ".,!?":
        text = text.replace(char, "")
    words = text.lower().split()
    return dict(Counter(words))

def group_anagrams(words):
    """Q06: Group words that are anagrams of each other."""
    groups = {}
    for w in words:
        sorted_w = "".join(sorted(w))
        if sorted_w not in groups:
            groups[sorted_w] = []
        groups[sorted_w].append(w)
    return list(groups.values())

def read_numbers(filename):
    """Q07: Read integers from file, skip errors safely."""
    numbers = []
    try:
        with open(filename, 'r') as f:
            for line in f:
                try:
                    numbers.append(int(line.strip()))
                except ValueError:
                    print(f"Warning: Skipping invalid line '{line.strip()}'")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return []
    return numbers


# ==========================================
# Day 4: OOP I — Classes & Encapsulation
# ==========================================

class BankAccount:
    """Q08: Bank account with private balance and validation."""
    def __init__(self, owner, initial_balance=0):
        self.owner = owner
        self._balance = initial_balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount

    def __str__(self):
        return f"BankAccount(owner={self.owner}, balance={self._balance})"


class Student:
    """Q09: Track student grades and stats."""
    def __init__(self, name):
        self.name = name
        self.grades = {}

    def add_grade(self, subject, score):
        self.grades[subject] = score

    def average(self):
        if not self.grades: return 0.0
        return sum(self.grades.values()) / len(self.grades)

    def highest(self):
        if not self.grades: return None
        # Get (subject, score) for the highest score
        subject = max(self.grades, key=self.grades.get)
        return (subject, self.grades[subject])

    def __repr__(self):
        return f"Student(name='{self.name}', grades={len(self.grades)})"


# ==========================================
# Day 5: OOP II — Inheritance & Polymorphism
# ==========================================

class Shape(abc.ABC):
    """Q10: Abstract Shape class."""
    @abc.abstractmethod
    def area(self): pass
    def describe(self):
        print(f"I am a {self.__class__.__name__} with area {self.area():.2f}")

class Circle(Shape):
    def __init__(self, radius): self.radius = radius
    def area(self): return 3.14159 * (self.radius ** 2)

class Rectangle(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h

def total_area(shapes):
    return sum(s.area() for s in shapes)


class Employee(abc.ABC):
    """Q11: Payroll inheritance system."""
    def __init__(self, name, base_salary=0):
        self.name, self.base_salary = name, base_salary
    @abc.abstractmethod
    def pay(self): pass

class FullTimeEmployee(Employee):
    def pay(self): return self.base_salary

class PartTimeEmployee(Employee):
    def __init__(self, name, rate, hours):
        super().__init__(name)
        self.rate, self.hours = rate, hours
    def pay(self): return self.rate * self.hours

def print_payroll(employees):
    for e in employees:
        print(f"{e.name}: ${e.pay():.2f}")


# ==========================================
# Day 6: SOLID Principles & Design Patterns
# ==========================================

class NotificationChannel(abc.ABC):
    """Q12: Open-Closed Principle Interface."""
    @abc.abstractmethod
    def send(self, message): pass

class EmailChannel(NotificationChannel):
    def __init__(self, email): self.email = email
    def send(self, msg): print(f"Email to {self.email}: {msg}")

class SMSChannel(NotificationChannel):
    def __init__(self, phone): self.phone = phone
    def send(self, msg): print(f"SMS to {self.phone}: {msg}")

class NotificationService:
    def __init__(self): self.channels = []
    def add_channel(self, channel): self.channels.append(channel)
    def notify_all(self, message):
        for c in self.channels: c.send(message)


class Logger:
    """Q13: Singleton Pattern."""
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.logs = []
        return cls._instance
    
    def log(self, level, message):
        self.logs.append(f"[{level}] {message}")
    
    def get_logs(self): return self.logs


# ==========================================
# Day 7: DSA I — Linear Structures
# ==========================================

def is_valid(s):
    """Q14: Valid Parentheses using a Stack."""
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}
    for char in s:
        if char in mapping.values():
            stack.append(char)
        elif char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False
    return not stack

def two_sum(nums, target):
    """Q15: Two Sum using a Dictionary - O(n)."""
    seen = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i

class MinStack:
    """Q16: Stack with O(1) min retrieval."""
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self):
        if self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self): return self.stack[-1]
    def get_min(self): return self.min_stack[-1]


# ==========================================
# Day 8: DSA II — Recursion, Search, Sort
# ==========================================

def binary_search(arr, target):
    """Q17: Binary Search - O(log n)."""
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target: return mid
        elif arr[mid] < target: left = mid + 1
        else: right = mid - 1
    return -1

def flatten(lst):
    """Q18: Recursive flattening."""
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def max_water(height):
    """Q19: Container with most water - O(n)."""
    l, r = 0, len(height) - 1
    max_area = 0
    while l < r:
        area = min(height[l], height[r]) * (r - l)
        max_area = max(max_area, area)
        if height[l] < height[r]: l += 1
        else: r -= 1
    return max_area

def longest_unique(s):
    """Q20: Longest Substring Without Repeating Characters."""
    seen = set()
    l = 0
    max_len = 0
    for r in range(len(s)):
        while s[r] in seen:
            seen.remove(s[l])
            l += 1
        seen.add(s[r])
        max_len = max(max_len, r - l + 1)
    return max_len

# ==========================================
# TEST RUN
# ==========================================
if __name__ == "__main__":
    print("--- Q03: Palindrome ---")
    print(is_palindrome("A man a plan a canal Panama")) # True

    print("\n--- Q15: Two Sum ---")
    print(two_sum([2, 7, 11, 15], 9)) # [0, 1]

    print("\n--- Q18: Flatten ---")
    print(flatten([1, [2, [3, 4]], 5])) # [1, 2, 3, 4, 5]