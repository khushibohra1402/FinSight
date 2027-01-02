from datetime import UTC, datetime
from uuid import UUID, uuid4

import pytest

from finsight.core.errors import DuplicateEntityError
from finsight.infrastructure.memory import (
    InMemoryAccountRepository,
    InMemoryTransactionRepository,
    InMemoryUserRepository,
)
from finsight.modules.accounts.domain import Account, AccountType
from finsight.modules.transactions.domain import Transaction, TransactionType
from finsight.modules.users.domain import InvalidUserError, User


def make_tx(account_id: UUID, day: int) -> Transaction:
    return Transaction(
        account_id=account_id,
        type=TransactionType.EXPENSE,
        amount="10",
        currency="INR",
        occurred_at=datetime(2027, 1, day, tzinfo=UTC),
    )


@pytest.mark.parametrize("email", ["", "abc", "@x.com", "a@", "a@@b", "a b@x.com"])
def test_rejects_bad_email(email: str) -> None:
    with pytest.raises(InvalidUserError):
        User(email=email)


def test_email_is_unique_ignoring_case() -> None:
    repo = InMemoryUserRepository()
    repo.add(User(email="k@example.com"))
    with pytest.raises(DuplicateEntityError):
        repo.add(User(email=" K@Example.com "))


def test_account_is_hidden_from_other_users() -> None:
    repo = InMemoryAccountRepository()
    account = Account(
        user_id=uuid4(), name="Salary", type=AccountType.SAVINGS, currency="INR"
    )
    repo.add(account)
    assert repo.get(account.id, user_id=account.user_id) == account
    assert repo.get(account.id, user_id=uuid4()) is None
    assert repo.list_for_user(uuid4()) == []


def test_transactions_are_scoped_and_ordered() -> None:
    repo = InMemoryTransactionRepository()
    account_id = uuid4()
    later, earlier = make_tx(account_id, 2), make_tx(account_id, 1)
    for tx in (later, earlier, make_tx(uuid4(), 1)):
        repo.add(tx)
    assert repo.list_for_account(account_id) == [earlier, later]
    assert repo.get(later.id, account_id=uuid4()) is None


def test_rejects_same_transaction_twice() -> None:
    repo = InMemoryTransactionRepository()
    tx = make_tx(uuid4(), 1)
    repo.add(tx)
    with pytest.raises(DuplicateEntityError):
        repo.add(tx)
