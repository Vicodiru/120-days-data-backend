"""Day 16: Decorators (Python Foundations)"""

import time
from functools import wraps


def timed(fn):
    @wraps(fn)
    def wrapper(*a, **k):
        start = time.perf_counter()
        result = fn(*a, **k)
        print(f"{fn.__name__} took {time.perf_counter() - start:.6f}s")
        return result
    return wrapper


@timed
def work(n):
    return sum(range(n))


print(work(100000))
