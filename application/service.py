import typing
from application.interfaces.command import ICommand, CommandResult

class ApplicationService(object):
    """
    Middleware service between port and repository.
    """
    def __init__(self, repository_class):
        self.repository = repository_class()

    def execute_command(self, command: ICommand) -> CommandResult:
        return command.execute(self)

    def get(self, key: str) -> typing.Any:
        return self.repository.get(key)

    def set(self, key: str, value: typing.Any) -> None:
        self.repository.set(key, value)

    def unset(self, key: str) -> None:
        self.repository.unset(key)

    def counts(self, value: typing.Any) -> int:
        return self.repository.counts(value)

    def find(self, value: typing.Any) -> tuple[str, ...]:
        return self.repository.find(value)

    def begin(self):
        return self.repository.begin()

    def rollback(self):
        return self.repository.rollback()

    def commit(self):
        return self.repository.commit()

    def end(self):
        raise KeyboardInterrupt()
