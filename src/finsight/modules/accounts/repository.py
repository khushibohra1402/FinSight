"""What the application needs from account storage."""

from abc import ABC, abstractmethod
from uuid import UUID

from finsight.modules.accounts.domain import Account


class AccountRepository(ABC):
    @abstractmethod
    def add(self, account: Account) -> None:
        """Store a new account."""

    @abstractmethod
    def get(self, account_id: UUID, *, user_id: UUID) -> Account | None:
        """Return the account only if this user owns it."""

    @abstractmethod
    def list_for_user(self, user_id: UUID) -> list[Account]: ...
