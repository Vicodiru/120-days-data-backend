"""Day 18: itertools (Python Foundations)"""

from itertools import chain, groupby, islice, product

data = sorted(["apple", "avocado", "banana", "blueberry", "cherry"])
for letter, items in groupby(data, key=lambda w: w[0]):
    print(letter, list(items))
print(list(islice(chain([1, 2], [3, 4]), 3)), list(product("ab", [1, 2])))
