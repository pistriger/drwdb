__all__ = ['PortsRegistry', 'BackendRegistry']

from inspect import isclass
import typing

if typing.TYPE_CHECKING:
    from application.interfaces.port import IPort
    from application.interfaces.backend import IBackend


def get_instance(cls):
    if isclass(cls):
        instance = cls()
    else:
        instance = cls
    return instance


ModuleType = typing.TypeVar('ModuleType', bound=type)

class RegistryPrototype(typing.Generic[ModuleType]):
    """Base class for registry."""
    def __new__(cls, *args, **kwargs):
        if not hasattr(cls, '_instance'):
            instance = super(RegistryPrototype, cls).__new__(cls)
            instance.__init_once__()
            cls._instance = instance
        return getattr(cls, '_instance')

    @classmethod
    def register(cls, key: str, value: ModuleType) -> None:
        instance = get_instance(cls)
        instance.__instance_register__(key, value)

    @classmethod
    def get(cls, key: str, default=None) -> ModuleType | None:
        instance = get_instance(cls)
        return instance.__instance_get__(key, default)

    @classmethod
    def exists(cls, key: str) -> bool:
        instance = get_instance(cls)
        return instance.__instance_exists__(key)

    def __init_once__(self):
        self._items = dict()

    def __instance_register__(self, key: str, value: ModuleType):
        if key in self._items:
            raise KeyError(f'Module {key} already registered in '
                           f'{self.__class__.__name__} registry as {self._items[key]} class')
        self._items[key] = value

    def __instance_get__(self, key: str, default) -> ModuleType | None:
        try:
            return self._items[key]
        except KeyError:
            return default

    def __instance_exists__(self, key: str) -> bool:
        return key in self._items


class PortsRegistry(RegistryPrototype[typing.Type['IPort']]):
    """Registry for ports modules. Use inheritance from IPort for register."""

class BackendRegistry(RegistryPrototype[typing.Type['IBackend']]):
    """Registry for backends modules. Use inheritance from IBackend for register."""
