from abc import ABC, ABCMeta, abstractmethod
import typing

from application.registry import PortsRegistry
from application.interfaces.service import ServiceProtocol

__all__ = ['IPort']

class PortType(ABCMeta):

    def __init__(cls, name, bases, attrs):

        if cls.__name__ != 'IPort' and issubclass(cls, IPort):
            register_as = getattr(cls, '__register_as__', None)

            if not register_as:
                raise TypeError(f'Class {cls} must define __register_as__ class attribute')

            if PortsRegistry.exists(register_as):
                raise TypeError(f'Port {register_as} already exists as class {PortsRegistry.get(register_as)}')

            PortsRegistry.register(register_as, cls)

        super(PortType, cls).__init__(name, bases, attrs)


class IPort(ABC, metaclass=PortType):
    """Abstract base class for ports.
    :var __register_as__: class variable, important for registration in registry
    """
    __register_as__: typing.ClassVar[str]

    @abstractmethod
    def serve(self, application_service: ServiceProtocol):...
