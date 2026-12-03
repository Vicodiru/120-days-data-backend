"""Day 8: *args and **kwargs (Python Foundations)"""

def summarize(*values, **opts):
    total = sum(values)
    return round(total, opts.get("digits", 0))


print(summarize(1.234, 2.345, digits=2))
print(summarize(*[1, 2, 3]))
