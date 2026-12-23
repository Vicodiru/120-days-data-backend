"""Day 27: Files and Folders (Python Foundations)"""

from pathlib import Path
import tempfile

root = Path(tempfile.mkdtemp())
(root / "data").mkdir()
for n in ("a.csv", "b.csv", "c.txt"):
    (root / "data" / n).write_text("x")
print(sorted(p.name for p in (root / "data").glob("*.csv")))
print((root / "data" / "a.csv").suffix, (root / "data").exists())
