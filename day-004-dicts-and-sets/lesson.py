"""Day 4: Dicts and Sets (Python Foundations)"""

user = {"name": "Ada", "role": "analyst"}
user["city"] = "Lagos"
print(user.get("email", "n/a"), list(user))
for k, v in user.items():
    print(k, "->", v)
a, b = {1, 2, 3}, {3, 4}
print(a | b, a & b, a - b)
