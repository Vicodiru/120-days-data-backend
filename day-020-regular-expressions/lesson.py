"""Day 20: Regular Expressions (Python Foundations)"""

import re

text = "Contact: ada@example.com, alan@test.org"
print(re.findall(r"[\w.]+@[\w.]+\.\w+", text))
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Due 2026-12-01")
print(m.groups())
