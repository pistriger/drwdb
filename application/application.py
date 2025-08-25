import os
import typing
import pkgutil
import importlib
from pathlib import Path
from application.exceptions import ApplicationError
from application.registry import PortsRegistry, BackendRegistry
from application.service import ApplicationService

__all__ = ['Application',]


class Application(object):

    def __init__(self, port: str, backend: str):
        """
        Main application class. Its instance selects port and backend modules,
        instantiates ApplicationService as controller and run port for listening.

        :param port: Port name from __register_as__ class value of module
        :param backend: Backend name from __register_as__ class value of module
        """
        self.application_root = str(Path(__file__).parent.parent.absolute())
        load_modules(self.application_root, 'ports')
        load_modules(self.application_root, 'backends')

        port_class = PortsRegistry.get(port)
        backend_class = BackendRegistry.get(backend)

        if port_class is None:
            raise ApplicationError(f"Port '{port}' not found in modules")
        if backend_class is None:
            raise ApplicationError(f"Backend '{backend}' not found in modules")

        self.port_class = port_class
        self.backend_class = backend_class
        self.application_service = ApplicationService(self.backend_class)

    def run(self):
        """Run the application."""
        port = self.port_class()
        port.serve(self.application_service)


MODULES_TYPE = typing.Literal['backends', 'ports']

def load_modules(application_root: str, modules_type: MODULES_TYPE):
    """Loads modules for registering in registry."""
    modules_path = os.path.join(application_root, modules_type)

    for loader, module_name, is_pkg in pkgutil.walk_packages([modules_path, ], f'{modules_type}.'):
        importlib.import_module(module_name)
