from .transaction import Transaction

class Expense(Transaction):
    def apply(self, account):
        account._decrease_balance(self._amount)
        account._add_transaction(self)
