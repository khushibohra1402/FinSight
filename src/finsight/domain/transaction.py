"""The Transaction entity."""

from datetime import UTC, datetime
from decimal import Decimal
from enum import StrEnum
from uuid import UUID, uuid4

from finsight.domain.money import parse_amount

# Only two-decimal currencies, because parse_amount assumes two places.
SUPPORTED_CURRENCIES = frozenset({"INR", "USD", "EUR", "GBP"})


class TransactionType(StrEnum):
    INCOME = "income"
    EXPENSE = "expense"


class InvalidTransactionError(ValueError):
    """Raised when transaction details break a business rule."""


class Transaction:
    """Money moving into or out of an account. Identity is the id."""

    def __init__(
        self,
        *,
        account_id: UUID,
        type: TransactionType,
        amount: str | Decimal,
        currency: str,
        occurred_at: datetime,
        category_id: UUID | None = None,
        description: str | None = "",
    ) -> None:
        if not isinstance(description,str):
                        raise InvalidTransactionError("Description was not changed. Provide the description in correct format")
        if not isinstance(account_id, UUID):
            raise InvalidTransactionError("account_id must be a UUID")
        if not isinstance(type, TransactionType):
            raise InvalidTransactionError("type must be a TransactionType")
        if not isinstance(currency,str):
            raise InvalidTransactionError("currency must be a string input")
        currency = currency if currency.isupper() else currency.upper()
        if currency not in SUPPORTED_CURRENCIES:
            raise InvalidTransactionError(f"unsupported currency: {currency!r}")
        if occurred_at.utcoffset() is None:
            raise InvalidTransactionError("occurred_at must include a timezone")

        self._id = uuid4()
        self._account_id = account_id
        self._type = type
        self._amount = parse_amount(amount)
        self._currency = currency
        self._occurred_at = occurred_at.astimezone(UTC)
        self._category_id = category_id
        self._description = description.strip()

    @property
    def id(self) -> UUID:
        return self._id

    @property
    def account_id(self) -> UUID:
        return self._account_id

    @property
    def type(self) -> TransactionType:
        return self._type

    @property
    def amount(self) -> Decimal:
        return self._amount

    @property
    def currency(self) -> str:
        return self._currency

    @property
    def occurred_at(self) -> datetime:
        return self._occurred_at

    @property
    def category_id(self) -> UUID | None:
        return self._category_id

    @property
    def description(self) -> str:
        return self._description

    def change_amount(self, new_amount: str | Decimal) -> None:
        """Correct the amount. On invalid input nothing changes."""
        self._amount = parse_amount(new_amount)

    def change_description(self, new_desc: str) -> None:
            """Correct the description. On invalid input nothing changes."""
            if not isinstance(new_desc,str):
                raise InvalidTransactionError("Description was not changed. Provide the description in correct format")
            self._description=new_desc.strip()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Transaction):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)