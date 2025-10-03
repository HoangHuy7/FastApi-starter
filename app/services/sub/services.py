import asyncio

from app.core.logger_config import get_logger
from app.initial import component, get_service
from app.services.base_service import BaseService

logger = get_logger(__name__)

@component("sub")
class ServiceSubB(BaseService):
    """A service located in a subpackage, registered as 'sub'.

    This class demonstrates that the component scanning mechanism can discover
    and register services from subpackages.
    """
    async def do(self) -> str:
        """Performs the primary action of ServiceSubB.

        This method includes a short delay, logs a message, and returns a
        completion string.

        Returns:
            The string "ServiceSubB" to indicate completion.
        """
        await asyncio.sleep(0.1)
        logger.info(f"ServiceSubB %s", "ServiceSubB")
        return "ServiceSubB"
