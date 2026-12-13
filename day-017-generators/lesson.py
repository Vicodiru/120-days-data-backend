"""Day 17: Generators (Python Foundations)"""

def read_in_chunks(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]


for chunk in read_in_chunks(list(range(7)), 3):
    print(chunk)
print(sum(x * x for x in range(10)))
