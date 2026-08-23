class BankAccount:
    """An account that will not let itself go negative."""

    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("opening balance cannot be negative")

        self._owner = owner
        self._balance = balance

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be positive")

        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdraw amount must be positive")

        if amount > self._balance:
            raise ValueError("insufficient balance")

        self._balance -= amount

    def __str__(self):
        return f"{self._owner}: {self._balance:.2f}"