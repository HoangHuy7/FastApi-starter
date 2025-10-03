# initial.py
import importlib
import logging
import os
import uuid
from typing import Optional, Dict, Any, Type
logging.basicConfig(level=logging.INFO)

_registry: Dict[str, Type] = {}
_instances: Dict[str, Any] = {}

def component(name: Optional[str] = None) -> callable:
    """A decorator to register a class as a component.

    This decorator adds the decorated class to a global registry, making it
    discoverable for dependency injection or service location.

    Args:
        name: An optional name to register the component with. If not provided,
              a unique name based on the class name will be generated.

    Returns:
        A wrapper function that registers the class.
    """
    def wrapper(cls: Type) -> Type:
        """The actual wrapper that performs registration."""
        key = name or f'{cls.__name__}_{str(uuid.uuid4())}'
        _registry[key] = cls
        logging.info(f"Initial component: {cls.__name__} -> {key}")
        # Also register with the class type itself for direct lookup
        _registry[cls] = cls
        return cls
    return wrapper

def scan_module(module_name: str) -> None:
    """Imports a module to trigger component registration.

    This function attempts to import a module by its name. This is used to
    ensure that any decorators like `@component` within the module are executed,
    registering their respective classes.

    Args:
        module_name: The full name of the module to import.
    """
    try:
        importlib.import_module(module_name)
    except ImportError as e:
        print(f"Warning: Could not import module {module_name}: {e}")

def scan_package(package_name: str) -> None:
    """Scans all modules in a package to register components.

    This function iterates through all Python files in a given package directory,
    importing each one to ensure that any components within them are registered.

    Args:
        package_name: The name of the package to scan.
    """
    try:
        # Get the package directory
        package = importlib.import_module(package_name)
        if package.__file__ is not None:
            package_dir = os.path.dirname(package.__file__)

            # Iterate through all .py files in the package
            if os.path.exists(package_dir):
                for filename in os.listdir(package_dir):
                    if filename.endswith('.py') and filename != '__init__.py':
                        module_name = filename[:-3]  # Remove .py extension
                        full_module_name = f"{package_name}.{module_name}"
                        scan_module(full_module_name)
    except ImportError as e:
        print(f"Warning: Could not scan package {package_name}: {e}")

def get_service(key: str | Type) -> Any:
    """Retrieves a singleton instance of a registered service.

    This function acts as a service locator. It looks up a service by its key
    (either a string name or the class type) in the registry, creates a
-   singleton instance if one doesn't exist, and returns it.

    Args:
        key: The key used for registration, which can be a string name or the
             class type itself.

    Returns:
        The singleton instance of the requested service.

    Raises:
        KeyError: If the service is not found in the registry.
    """
    if key not in _instances:
        if key in _registry:
            # Instantiate the class and store the instance
            _instances[key] = _registry[key]()
        else:
            raise KeyError(f"Service '{key}' not found in registry")
    return _instances[key]