"""The User entity."""

from dataclasses import dataclass, field
from uuid import UUID, uuid4


class InvalidUserError(ValueError):
    """Raised when user details break a business rule."""


@dataclass(frozen=True, kw_only=True, eq=False)
class User:
    email: str
    id: UUID = field(default_factory=uuid4, init=False)

    def __post_init__(self) -> None:
        if not isinstance(self.email, str):
            raise InvalidUserError("email must be a string")
        email = self.email.strip().lower()
        local, at, domain = email.partition("@")
        # A basic shape check. Only a confirmation email proves ownership.
        if not (local and at and domain) or "@" in domain or " " in email:
            raise InvalidUserError("email is not valid")
        object.__setattr__(self, "email", email)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, User):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)
