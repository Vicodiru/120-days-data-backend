"""Day 25: Classes and Objects (Python Foundations)"""

class Account:
    def __init__(self, owner, balance=0):
        self.owner, self.balance = owner, balance

    def deposit(self, amt):
        if amt <= 0:
            raise ValueError("amount must be positive")
        self.balance += amt
        return self

    def __repr__(self):
        return f"Account({self.owner!r}, {self.balance})"


print(Account("Ada").deposit(100).deposit(50))
