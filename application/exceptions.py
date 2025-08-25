__all__ = ['ApplicationError', 'CommandError', 'CommandValidationError']

class ApplicationError(Exception):
    """Base exceptions class for application"""
    def __init__(self, message: str) -> None:
        self.msg = message

class CommandError(ApplicationError):
    """Command error base class"""

class CommandValidationError(CommandError):
    """Command arguments validation error"""