"""Day 7: Functions and Default Arguments (Python Foundations)"""

def discount(price, pct=10):
    """Return price after a percentage discount."""
    return round(price * (1 - pct / 100), 2)


print(discount(200), discount(200, pct=25))
