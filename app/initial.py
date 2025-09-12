# initial.py
import importlib
import logging
import os
import uuid
from typing import Optional, Dict, Any, Type
logging.basicConfig(level=logging.INFO)

_registry: Dict[str, Type] = {}
_instances: Dict[str, Any] = {}

def component(name: Optional[str] = None):
    def wrapper(cls):
        key = name or f'{cls.__name__}_{str(uuid.uuid4())}'
        _registry[key] = cls
        logging.info(f"Initial component: {cls.__name__} -> {key}")
        _registry[cls] = cls
        return cls
    return wrapper

def scan_module(module_name: str):
    """Import module, các decorator sẽ chạy tự động"""
    try:
        importlib.import_module(module_name)
    except ImportError as e:
        print(f"Warning: Could not import module {module_name}: {e}")

def scan_package(package_name: str):
    """Scan all modules in a package"""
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

def get_service(key: str | type):
    """Get singleton instance of a service"""
    if key not in _instances:
        if key in _registry:
            _instances[key] = _registry[key]()
        else:
            raise KeyError(f"Service '{key}' not found in registry")
    return _instances[key]