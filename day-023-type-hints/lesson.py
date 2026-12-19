"""Day 23: Type Hints (Python Foundations)"""

from typing import Optional


def find_user(users: dict[int, str], uid: int) -> Optional[str]:
    return users.get(uid)


print(find_user({1: "Ada"}, 1), find_user({1: "Ada"}, 2))
