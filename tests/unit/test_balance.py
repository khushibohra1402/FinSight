from datetime import UTC, datetime
from decimal import Decimal
from uuid import UUID, uuid4

import pytest

from finsight.modules.accounts.domain import Account, AccountType, InvalidAccountError
from finsight.modules.analytics.domain import (
    BalanceError,
    calculate_balance,
    total_expenses,
)
from finsight.modules.transactions.domain import Transaction, TransactionType


@pytest.fixture
def account() -> Account:
    return Account(
        user_id=uuid4(), name="Salary", type=AccountType.SAVINGS, currency="INR"
    )


def make_tx(
    account_id: UUID,
    kind: TransactionType,
    amount: str,
    currency: str = "INR",
) -> Transaction:
    return Transaction(
        account_id=account_id,
        type=kind,
        amount=amount,
        currency=currency,
        occurred_at=datetime(2026, 12, 28, tzinfo=UTC),
    )


def test_empty_account_has_zero_balance(account: Account) -> None:
    assert calculate_balance(account, []) == Decimal("0.00")


def test_income_minus_expenses_can_be_negative(account: Account) -> None:
    txs = [
        make_tx(account.id, TransactionType.INCOME, "100"),
        make_tx(account.id, TransactionType.EXPENSE, "150.50"),
    ]
    assert calculate_balance(account, txs) == Decimal("-50.50")


def test_rejects_other_account(account: Account) -> None:
    tx = make_tx(uuid4(), TransactionType.INCOME, "1")
    with pytest.raises(BalanceError):
        calculate_balance(account, [tx])


def test_rejects_other_currency(account: Account) -> None:
    tx = make_tx(account.id, TransactionType.INCOME, "1", currency="USD")
    with pytest.raises(BalanceError):
        calculate_balance(account, [tx])


def test_rejects_same_transaction_twice(account: Account) -> None:
    tx = make_tx(account.id, TransactionType.INCOME, "1")
    with pytest.raises(BalanceError):
        calculate_balance(account, [tx, tx])


def test_rejects_blank_name() -> None:
    with pytest.raises(InvalidAccountError):
        Account(user_id=uuid4(), name="  ", type=AccountType.CASH, currency="INR")


def test_total_expenses_ignores_income(account: Account) -> None:
    txs = [
        make_tx(account.id, TransactionType.INCOME, "100"),
        make_tx(account.id, TransactionType.EXPENSE, "40"),
    ]
    assert total_expenses(account, (tx for tx in txs)) == Decimal("40.00")


def test_total_expenses_rejects_foreign_income(account: Account) -> None:
    tx = make_tx(uuid4(), TransactionType.INCOME, "1")
    with pytest.raises(BalanceError):
        total_expenses(account, [tx])
