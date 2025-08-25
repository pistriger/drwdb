import sys
from application.commands import *
from application.interfaces.port import IPort
from application.interfaces.service import ServiceProtocol
from application.exceptions import CommandValidationError

OPERATORS = ('GET', 'SET', 'UNSET', 'COUNTS', 'FIND', 'END', 'BEGIN', 'ROLLBACK', 'COMMIT', 'HELP')

def standard_writer(out, result: CommandResult):
    if result.success:
        value = result.value
        if value is None:
            value = "NULL"
        out.write(f'{value}\n')
    else:
        out.write(f'{result.message}\n')


class ConsolePort(IPort):

    __register_as__ = 'console'

    def __init__(self):
        self.out = sys.stdout
        self.err = sys.stderr

    def serve(self, application_service: ServiceProtocol):

        while True:
            try:
                line = input('> ')
                input_command, *input_arguments = line.rstrip().split(' ')

                command_class: type[ICommand] | None
                result_formatter = None

                match input_command.upper():
                    case 'GET':
                        command_class = GetCommand
                        result_formatter = standard_writer
                    case 'SET':
                        command_class = SetCommand
                    case 'UNSET':
                        command_class = UnsetCommand
                    case 'COUNTS':
                        command_class = CountsCommand
                        result_formatter = standard_writer
                    case 'FIND':
                        command_class = FindCommand
                        result_formatter = standard_writer
                    case 'END':
                        command_class = EndCommand
                    case 'BEGIN':
                        command_class = BeginCommand
                    case 'ROLLBACK':
                        command_class = RollbackCommand
                    case 'COMMIT':
                        command_class = CommitCommand
                    case 'END':
                        command_class = EndCommand
                    case _:
                        self.out.write(f"Use operators from list: {OPERATORS}\n"
                                       f"No more help, sorry\n")
                        continue

                try:
                    prepared_arguments = command_class.validate(*input_arguments)
                except CommandValidationError as e:
                    self.out.write(f"Arguments error on command {input_command}: {e.msg}\n")
                    continue

                command = command_class(*prepared_arguments)
                result = application_service.execute_command(command)
                if result_formatter:
                    result_formatter(self.out, result)

            except EOFError:
                break
            except KeyboardInterrupt:
                break
