from abc import ABC, abstractmethod
from datetime import datetime

class Transaction(ABC):
    """Abstract base transaction class: encapsulates common transaction data."""

    def __init__(self, amount: float, category: str, date: str, note: str = ""):
        # Encapsulated attributes
        self._amount = float(amount)
        self._category = category
        self._date = datetime.fromisoformat(date).date()
        self._note = note

    @property
    def amount(self):
        return self._amount

    @property
    def category(self):
        return self._category

    @property
    def date(self):
        return self._date

    @property
    def note(self):
        return self._note

    @abstractmethod
    def apply(self, account):
        """Apply the transaction to an account (polymorphic)."""
        pass

    def to_dict(self):
        return {
            "amount": self._amount,
            "category": self._category,
            "date": self._date.isoformat(),
            "note": self._note,
            "type": self.__class__.__name__,
        }
