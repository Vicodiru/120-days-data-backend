"""Day 14: Dataclasses (Python Foundations)"""

from dataclasses import dataclass


@dataclass
class Order:
    id: int
    amount: float
    paid: bool = False


o = Order(1, 49.5)
print(o, o.amount * 2)
