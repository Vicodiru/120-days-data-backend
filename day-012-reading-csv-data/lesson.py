"""Day 12: Reading CSV Data (Python Foundations)"""

import csv
import io

raw = "name,score\nAda,90\nAlan,85\n"
rows = list(csv.DictReader(io.StringIO(raw)))
print(rows)
print(sum(int(r["score"]) for r in rows) / len(rows))
