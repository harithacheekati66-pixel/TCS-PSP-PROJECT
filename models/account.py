from typing import List

class Account:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        self.owner = owner
        self._balance = float(initial_balance)
        self._transactions: List = []

    def _increase_balance(self, amount: float):
        self._balance += amount

    def _decrease_balance(self, amount: float):
        self._balance -= amount

    def _add_transaction(self, transaction):
        self._transactions.append(transaction)

    # Public API (abstraction)
    def get_balance(self):
        return self._balance

    def get_transactions(self):
        return list(self._transactions)

    def add_transaction(self, transaction):
        transaction.apply(self)

    def summary_for_month(self, year: int, month: int):
        income = 0.0
        expense = 0.0
        for t in self._transactions:
            if t.date.year == year and t.date.month == month:
                if t.__class__.__name__ == "Income":
                    income += t.amount
                else:
                    expense += t.amount
        return {"income": income, "expense": expense, "net": income - expense}
