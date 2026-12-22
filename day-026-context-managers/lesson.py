"""Day 26: Context Managers (Python Foundations)"""

import time
from contextlib import contextmanager


@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter() - start:.4f}s")


with timer("sum"):
    sum(range(1_000_000))
