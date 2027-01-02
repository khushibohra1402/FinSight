"""What the application needs from transaction storage."""

from abc import ABC, abstractmethod
from uuid import UUID

from finsight.modules.transactions.domain import Transaction


class TransactionRepository(ABC):
    @abstractmethod
    def add(self, transaction: Transaction) -> None:
        """Store a new transaction."""

    @abstractmethod
    def get(self, transaction_id: UUID, *, account_id: UUID) -> Transaction | None:
        """Return the transaction only if it is in this account."""

    @abstractmethod
    def list_for_account(self, account_id: UUID) -> list[Transaction]:
        """Return the account's transactions, oldest first."""
