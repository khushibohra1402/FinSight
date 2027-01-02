from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal
from typing import Any
from uuid import uuid4

import pytest

from finsight.core.money import InvalidAmountError
from finsight.modules.transactions.domain import (
    InvalidTransactionError,
    Transaction,
    TransactionType,
)

IST = timezone(timedelta(hours=5, minutes=30))


def make(**overrides: Any) -> Transaction:
    details: dict[str, Any] = {
        "account_id": uuid4(),
        "type": TransactionType.EXPENSE,
        "amount": "500",
        "currency": "inr",
        "occurred_at": datetime(2026, 12, 27, 10, 0, tzinfo=IST),
        "description": "Old Description",
    }
    return Transaction(**(details | overrides))


def test_stores_time_in_utc() -> None:
    assert make().occurred_at == datetime(2026, 12, 27, 4, 30, tzinfo=UTC)
    assert make().occurred_at.tzinfo is UTC


@pytest.mark.parametrize(
    "overrides",
    [
        {"account_id": "abc"},
        {"type": "expense"},
        {"currency": "XYZ"},
        {"occurred_at": datetime(2026, 12, 27)},
        {"currency": None},
        {"description": None},
    ],
)
def test_rejects_invalid_details(overrides: dict) -> None:
    with pytest.raises(InvalidTransactionError):
        make(**overrides)


def test_change_amount_keeps_identity() -> None:
    tx = make()
    original_id = tx.id
    tx.change_amount("50")
    assert (tx.id, tx.amount) == (original_id, Decimal("50.00"))


def test_invalid_change_leaves_amount_untouched() -> None:
    tx = make()
    with pytest.raises(InvalidAmountError):
        tx.change_amount("-50")
    assert tx.amount == Decimal("500.00")


def test_invalid_change_leaves_desc_untouched() -> None:
    tx = make()
    with pytest.raises(InvalidTransactionError):
        tx.change_description(None)  # type: ignore[arg-type]
    assert tx.description == "Old Description"


@pytest.mark.parametrize("name", ["id", "amount"])
def test_attributes_cannot_be_assigned(name: str) -> None:
    with pytest.raises(AttributeError):
        setattr(make(), name, "1")


def test_equality_uses_id() -> None:
    tx = make()
    assert tx == tx
    assert make() != make()


def test_change_description_trims_spaces() -> None:
    tx = make()
    tx.change_description("  Groceries  ")
    assert tx.description == "Groceries"


@pytest.mark.parametrize("raw", ["inr", "Inr"])
def test_currency_is_stored_in_uppercase(raw: str) -> None:
    assert make(currency=raw).currency == "INR"
