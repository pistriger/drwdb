from abc import ABC, abstractmethod
from dataclasses import dataclass
import typing

if typing.TYPE_CHECKING:
    from application.service import ApplicationService

__all__ = ['ICommand', 'CommandResult']


@dataclass(frozen=True)
class CommandResult:
    success: bool
    message: str
    value: typing.Any


class ICommand(ABC):
    """Command interface and base class."""
    @classmethod
    @abstractmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]: ...

    @abstractmethod
    def execute(self, service: 'ApplicationService') -> CommandResult:...
