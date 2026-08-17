class BankAccount:
    """Simple bank account class."""

    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self._owner = owner
        self._balance = balance

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero")

        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero")

        if amount > self._balance:
            raise ValueError("Not enough money in the account")

        self._balance -= amount

    def __str__(self):
        return f"{self._owner}: {self._balance:.2f}"


if _name_ == "_main_":
    print("BankAccount program")
