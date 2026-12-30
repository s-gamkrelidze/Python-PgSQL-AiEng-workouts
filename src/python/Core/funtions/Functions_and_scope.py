

'''
- It creates a local variable count = 0.
- It returns an inner function.
- Every time the inner function runs, increment count.
- Use nonlocal.'''

import datetime
import json

from scalene import sorted_reservoir
from torch import Type
from transformers.image_utils import valid_coco_detection_annotations


def divider_by_2(num=0):
    count_var = num
    def wrps():
        nonlocal count_var
        count_var /= 2        

        return count_var
    return wrps


'''
Task 4 — Recursion
Create a recursive function calculate_factorial(n).

Requirements:
- Return 1 when n == 0.
- Otherwise multiply n by the factorial of n - 1.
'''


def calculate_factorial(n):
    number = n
    if number == 0 :
        return 1

    def wrp():
        nonlocal number
        for c in range(number-1, 1, -1):
            number *= c

        return number
    return wrp()


'''
Task 5 — Lambda and sorting
You have this dataset:
Requirements:
- Sort users by age.
- Sort users by name.
- Use lambda with sorted().
'''

users = [
    {"name": "Alex", "age": 25},
    {"name": "John", "age": 19},
    {"name": "Maria", "age": 32},
    {"name": "David", "age": 22},
]


sorted_users = sorted(users, key=lambda x: x['age'])
# print(sorted_users)


'''
Final project — Refactoring
Level 2 · Practical
Refactor this script into typed function

Requirements:
1. Add type hints.
2. Separate functions logically.
3. Avoid global mutable state.
4. Add a function to sort users by age.
5. Write pytest tests.
6. Test what happens if you use a mutable default argument (users=[]).
How we'll work: Start with Task 1. Send me your code. I'll review it, point out mistakes, and give you the next challenge.
'''




'''
build file importer which detects the bad data
'''
