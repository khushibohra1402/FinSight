"""In-memory repositories. Data is lost when the program exits."""

from uuid import UUID

from finsight.core.errors import DuplicateEntityError
from finsight.modules.accounts.domain import Account
from finsight.modules.accounts.repository import AccountRepository
from finsight.modules.transactions.domain import Transaction
from finsight.modules.transactions.repository import TransactionRepository
from finsight.modules.users.domain import User
from finsight.modules.users.repository import UserRepository


class InMemoryUserRepository(UserRepository):
    def __init__(self) -> None:
        self._users: dict[UUID, User] = {}

    def add(self, user: User) -> None:
        if user.id in self._users or self.get_by_email(user.email):
            raise DuplicateEntityError("user already exists")
        self._users[user.id] = user

    def get(self, user_id: UUID) -> User | None:
        return self._users.get(user_id)

    def get_by_email(self, email: str) -> User | None:
        wanted = email.strip().lower()
        return next((u for u in self._users.values() if u.email == wanted), None)


class InMemoryAccountRepository(AccountRepository):
    def __init__(self) -> None:
        self._accounts: dict[UUID, Account] = {}

    def add(self, account: Account) -> None:
        if account.id in self._accounts:
            raise DuplicateEntityError("account already exists")
        self._accounts[account.id] = account

    def get(self, account_id: UUID, *, user_id: UUID) -> Account | None:
        account = self._accounts.get(account_id)
        if account is None or account.user_id != user_id:
            return None
        return account

    def list_for_user(self, user_id: UUID) -> list[Account]:
        return [a for a in self._accounts.values() if a.user_id == user_id]


class InMemoryTransactionRepository(TransactionRepository):
    def __init__(self) -> None:
        self._transactions: dict[UUID, Transaction] = {}

    def add(self, transaction: Transaction) -> None:
        if transaction.id in self._transactions:
            raise DuplicateEntityError("transaction already exists")
        self._transactions[transaction.id] = transaction

    def get(self, transaction_id: UUID, *, account_id: UUID) -> Transaction | None:
        transaction = self._transactions.get(transaction_id)
        if transaction is None or transaction.account_id != account_id:
            return None
        return transaction

    def list_for_account(self, account_id: UUID) -> list[Transaction]:
        matches = (t for t in self._transactions.values() if t.account_id == account_id)
        return sorted(matches, key=lambda t: t.occurred_at)
