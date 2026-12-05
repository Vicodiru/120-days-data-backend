"""Day 10: File I/O with pathlib (Python Foundations)"""

from pathlib import Path
import tempfile

path = Path(tempfile.mkdtemp()) / "notes.txt"
path.write_text("line one\nline two\n")
with path.open() as f:
    for line in f:
        print(line.strip().upper())
