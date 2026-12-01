"""Day 6: Loops and Comprehensions (Python Foundations)"""

squares = [n * n for n in range(1, 6)]
evens = [n for n in range(10) if n % 2 == 0]
lookup = {w: len(w) for w in ["sql", "python", "api"]}
print(squares, evens, lookup)
i = 0
while i < 3:
    print("tick", i)
    i += 1
