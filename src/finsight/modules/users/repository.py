"""What the application needs from user storage."""

from abc import ABC, abstractmethod
from uuid import UUID

from finsight.modules.users.domain import User


class UserRepository(ABC):
    @abstractmethod
    def add(self, user: User) -> None:
        """Store a new user. Reject a repeated id or email."""

    @abstractmethod
    def get(self, user_id: UUID) -> User | None: ...

    @abstractmethod
    def get_by_email(self, email: str) -> User | None: ...
