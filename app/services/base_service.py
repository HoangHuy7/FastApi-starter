import asyncio
from abc import ABC, abstractmethod
from app.initial import component, get_service

# Base service / interface
class BaseService(ABC):
    """An abstract base class for defining service interfaces.

    This class uses Python's `abc` module to define an abstract base class.
    Subclasses are expected to implement the `do` method. This pattern helps
    enforce a common interface across different service implementations,
    facilitating dependency injection and a modular architecture.
    """
    @abstractmethod
    async def do(self) -> str:
        """Abstract method that must be implemented by subclasses.

        This method defines the core action that a service should perform.

        Returns:
            A string result from the service's operation.
        """
        pass