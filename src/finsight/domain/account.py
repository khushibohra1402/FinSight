"""The Account entity."""

from dataclasses import dataclass, field
from enum import StrEnum
from uuid import UUID, uuid4

from finsight.domain.transaction import SUPPORTED_CURRENCIES


class AccountType(StrEnum):
    SAVINGS = "savings"
    CURRENT = "current"
    CASH = "cash"


class InvalidAccountError(ValueError):
    """Raised when account details break a business rule."""


@dataclass(frozen=True, kw_only=True, eq=False)
class Account:
    user_id: UUID
    name: str
    type: AccountType
    currency: str
    id: UUID = field(default_factory=uuid4, init=False)

    def __post_init__(self) -> None:
        if not isinstance(self.user_id, UUID):
            raise InvalidAccountError("user_id must be a UUID")
        if not isinstance(self.name, str) or not self.name.strip():
            raise InvalidAccountError("name is required")
        if not isinstance(self.type, AccountType):
            raise InvalidAccountError("type must be an AccountType")
        if (
            not isinstance(self.currency, str)
            or self.currency.upper() not in SUPPORTED_CURRENCIES
        ):
            raise InvalidAccountError(f"unsupported currency: {self.currency!r}")
        # A frozen dataclass blocks normal assignment, even in here.
        object.__setattr__(self, "name", self.name.strip())
        object.__setattr__(self, "currency", self.currency.upper())

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Account):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)