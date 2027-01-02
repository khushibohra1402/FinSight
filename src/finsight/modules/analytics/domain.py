"""Balance calculation."""

from collections.abc import Iterable, Iterator
from decimal import Decimal
from uuid import UUID

from finsight.modules.accounts.domain import Account
from finsight.modules.transactions.domain import Transaction, TransactionType


class BalanceError(ValueError):
    """Raised when transactions cannot be summed for an account."""


def _checked(
    account: Account, transactions: Iterable[Transaction]
) -> Iterator[Transaction]:
    """Yield each transaction after checking it belongs in this account's totals."""
    seen: set[UUID] = set()
    for tx in transactions:
        if tx.account_id != account.id:
            raise BalanceError("transaction belongs to another account")
        if tx.currency != account.currency:
            raise BalanceError("transaction currency differs from the account")
        if tx.id in seen:
            raise BalanceError("same transaction supplied twice")
        seen.add(tx.id)
        yield tx


def calculate_balance(account: Account, transactions: Iterable[Transaction]) -> Decimal:
    """Return income minus expenses. The result may be negative."""
    balance = Decimal("0.00")
    for tx in _checked(account, transactions):
        if tx.type is TransactionType.INCOME:
            balance += tx.amount
        else:
            balance -= tx.amount
    return balance


def total_expenses(account: Account, transactions: Iterable[Transaction]) -> Decimal:
    """Return the sum of expenses as a non-negative amount."""
    return sum(
        (
            tx.amount
            for tx in _checked(account, transactions)
            if tx.type is TransactionType.EXPENSE
        ),
        Decimal("0.00"),
    )
