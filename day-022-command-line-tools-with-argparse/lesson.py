"""Day 22: Command-Line Tools with argparse (Python Foundations)"""

import argparse

parser = argparse.ArgumentParser(description="Greeter")
parser.add_argument("name")
parser.add_argument("--shout", action="store_true")
args = parser.parse_args(["Ada", "--shout"])
print(args.name.upper() if args.shout else args.name)
