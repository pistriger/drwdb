from abc import ABC, ABCMeta, abstractmethod
import typing

from application.registry import BackendRegistry

__all__ = ['IBackend']


class BackendType(ABCMeta):

    def __init__(cls, name, bases, attrs):

        if cls.__name__ != 'IBackend' and issubclass(cls, IBackend):
            register_as = getattr(cls, '__register_as__', None)

            if not register_as:
                raise TypeError(f'Class {cls} must define __register_as__ class attribute')

            if BackendRegistry.exists(register_as):
                raise TypeError(f'Backend {register_as} already exists as class {BackendRegistry.get(register_as)}')

            BackendRegistry.register(register_as, cls)

        super(BackendType, cls).__init__(name, bases, attrs)


class IBackend(ABC, metaclass=BackendType):
    """Abstract base class for backends.
    :var __register_as__: class variable, important for registration in registry
    """

    __register_as__ : typing.ClassVar[str]

    @abstractmethod
    def get(self, key:str) -> typing.Any:
        """"""

    @abstractmethod
    def set(self, key:str, value:typing.Any) -> None:
        """"""

    @abstractmethod
    def unset(self, key:str) -> None:
        """"""

    @abstractmethod
    def counts(self, value:typing.Any) -> int:
        """"""

    @abstractmethod
    def find(self, value:typing.Any) -> tuple[str, ...]:
        """"""

    @abstractmethod
    def begin(self) -> None:
        """"""

    @abstractmethod
    def rollback(self) -> None:
        """"""

    @abstractmethod
    def commit(self) -> None:
        """"""
