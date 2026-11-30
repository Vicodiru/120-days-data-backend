"""Day 5: Control Flow (Python Foundations)"""

def grade(score):
    if score >= 70:
        return "A"
    elif score >= 50:
        return "B"
    return "C"


for s in (85, 60, 20):
    print(s, grade(s))
