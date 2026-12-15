"""Day 19: Dates and Times (Python Foundations)"""

from datetime import datetime, timedelta

d = datetime(2026, 11, 26, 9, 30)
print(d.strftime("%A, %d %B %Y"), d + timedelta(days=30))
parsed = datetime.strptime("2026-01-15", "%Y-%m-%d")
print((d - parsed).days, "days apart")
