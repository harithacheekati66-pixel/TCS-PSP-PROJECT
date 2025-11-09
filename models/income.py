from .transaction import Transaction

class Income(Transaction):
    def apply(self, account):
        account._increase_balance(self._amount)
        account._add_transaction(self)
