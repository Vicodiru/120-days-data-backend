"""Day 9: Error Handling (Python Foundations)"""

def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
    finally:
        print("division attempted")


print(safe_div(4, 2), safe_div(1, 0))
try:
    int("abc")
except ValueError as exc:
    print("bad input:", exc)
