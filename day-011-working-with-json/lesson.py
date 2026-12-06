"""Day 11: Working with JSON (Python Foundations)"""

import json

data = {"name": "Ada", "scores": [90, 85], "active": True}
text = json.dumps(data, indent=2)
print(text)
print(json.loads(text)["scores"][0])
