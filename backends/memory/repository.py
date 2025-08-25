import typing
from copy import deepcopy

from application.interfaces.backend import IBackend

class InMemoryRepository(IBackend):

    __register_as__ = 'memory'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.__storages = list()
        self.__storages.append(dict())
        self.current_storage_index = 0

    @property
    def current_storage(self) -> typing.Dict[str, typing.Any]:
        return self.__storages[self.current_storage_index]

    def get(self, key: str) -> typing.Any:
        return self.current_storage.get(key, None)

    def set(self, key: str, value: typing.Any) -> None:
        self.current_storage[key] = value

    def unset(self, key: str) -> None:
        del self.current_storage[key]

    def counts(self, value: typing.Any) -> int:
        return len([v for v in self.current_storage.values() if v == value])

    def find(self, value: typing.Any) -> tuple[str, ...]:
        return tuple([k for k,v in self.current_storage.items() if v == value])

    def begin(self) -> None:
        self.__storages.append(deepcopy(self.current_storage))
        self.current_storage_index += 1

    def rollback(self) -> None:
        if self.current_storage_index == 0:
            self.__storages[0] = dict()
        else:
            del self.__storages[self.current_storage_index]
            self.current_storage_index -= 1

    def commit(self) -> None:
        if self.current_storage_index > 0:
            self.__storages[self.current_storage_index - 1] = deepcopy(self.current_storage)
            del self.__storages[self.current_storage_index]
            self.current_storage_index -= 1