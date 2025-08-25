import typing

from application.exceptions import CommandValidationError
from application.interfaces.port import IPort
from application.interfaces.command import ICommand, CommandResult

__all__ = [
    'ICommand','CommandResult',
    'GetCommand','SetCommand','UnsetCommand','CountsCommand','FindCommand',
    'BeginCommand','RollbackCommand','CommitCommand','EndCommand',
]

class GetCommand(ICommand):

    def __init__(self, key:str):
        self.key = key

    @classmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]:
        if len(args) != 1:
            raise CommandValidationError("Only 1 argument expected")
        return args[:]

    def execute(self, service) -> CommandResult:
        value = service.get(self.key)
        return CommandResult(
            success=True,
            message="",
            value=value,
        )


class SetCommand(ICommand):

    def __init__(self, key:str, value: typing.Any):
        self.key = key
        self.value = value

    @classmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]:
        if len(args) != 2:
            raise CommandValidationError("Expected 2 arguments")
        return args[:]

    def execute(self, service) -> CommandResult:
        service.set(self.key, self.value)
        return CommandResult(
            success=True,
            message="Success",
            value="",
        )


class UnsetCommand(ICommand):

    def __init__(self, key:str):
        self.key = key

    @classmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]:
        if len(args) != 1:
            raise CommandValidationError("Only 1 argument expected")
        return args[:]

    def execute(self, service) -> CommandResult:
        service.unset(self.key)
        return CommandResult(
            success=True,
            message="",
            value="",
        )


class CountsCommand(ICommand):

    def __init__(self, key:str):
        self.key = key

    @classmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]:
        if len(args) != 1:
            raise CommandValidationError("Only 1 argument expected")
        return args[:]

    def execute(self, service) -> CommandResult:
        value = service.counts(self.key)
        return CommandResult(
            success=True,
            message="",
            value=value,
        )


class FindCommand(ICommand):

    def __init__(self, key:str):
        self.key = key

    @classmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]:
        if len(args) != 1:
            raise CommandValidationError("Only 1 argument expected")
        return args[:]

    def execute(self, service) -> CommandResult:
        value = service.find(self.key)
        return CommandResult(
            success=True,
            message="",
            value=value,
        )


class BeginCommand(ICommand):

    @classmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]:
        if len(args):
            raise CommandValidationError("Does not accept any arguments")
        return args[:]

    def execute(self, service) -> CommandResult:
        service.begin()
        return CommandResult(
            success=True,
            message="",
            value="",
        )


class RollbackCommand(ICommand):

    @classmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]:
        if len(args):
            raise CommandValidationError("Does not accept any arguments")
        return args[:]

    def execute(self, service) -> CommandResult:
        service.rollback()
        return CommandResult(
            success=True,
            message="",
            value="",
        )


class CommitCommand(ICommand):

    @classmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]:
        if len(args):
            raise CommandValidationError("Does not accept any arguments")
        return args[:]

    def execute(self, service) -> CommandResult:
        service.commit()
        return CommandResult(
            success=True,
            message="",
            value="",
        )

class EndCommand(ICommand):

    @classmethod
    def validate(cls, *args) -> tuple[typing.Any, ...]:
        if len(args):
            raise CommandValidationError("Does not accept any arguments")
        return args[:]

    def execute(self, service) -> CommandResult:
        service.end()
        return CommandResult(
            success=True,
            message="",
            value="",
        )

