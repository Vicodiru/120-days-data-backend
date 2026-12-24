"""Day 28: Sorting with key Functions (Python Foundations)"""

people = [("Ada", 36), ("Alan", 41), ("Grace", 36)]
print(sorted(people, key=lambda p: (-p[1], p[0])))
print(max(people, key=lambda p: p[1]), sorted("banana"))
