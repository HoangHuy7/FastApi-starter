import asyncio

from app.core.logger_config import get_logger
from app.initial import component
from app.services.base_service import BaseService
logger = get_logger(__name__)


@component("realmA")
class ServiceA(BaseService):
    """A concrete implementation of BaseService, registered as 'realmA'.

    This service is registered with a specific name ("realmA") so it can be
    looked up by other services, like ServiceB. It represents a basic,
    independent service.
    """
    async def do(self) -> str:
        """Performs the primary action of ServiceA.

        This method includes a short delay and then returns a completion message.

        Returns:
            The string "A done" to indicate completion.
        """
        await asyncio.sleep(0.1)
        return "A done"


