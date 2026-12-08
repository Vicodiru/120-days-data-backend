"""Day 13: Counter and defaultdict (Python Foundations)"""

from collections import Counter, defaultdict

words = "to be or not to be".split()
print(Counter(words).most_common(2))
groups = defaultdict(list)
for w in words:
    groups[len(w)].append(w)
print(dict(groups))
