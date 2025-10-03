import asyncio

from app.core.logger_config import get_logger
from app.initial import component, get_service
from app.services.base_service import BaseService

logger = get_logger(__name__)

@component()
class ServiceB(BaseService):
    """A concrete implementation of the BaseService.

    This service is registered as a component for dependency injection. It
    demonstrates a service that depends on another service ("realmA") to
    perform its task.
    """
    async def do(self) -> str:
        """Performs the primary action of ServiceB.

        This method includes a short delay, retrieves and calls another service
        named "realmA", logs the result from that service, and then returns a
        completion message.

        Returns:
            The string "B done" to indicate completion.
        """
        await asyncio.sleep(0.1)
        service_a:BaseService = get_service("realmA")
        rsa = await service_a.do()
        logger.info(f"rsa %s",rsa)
        return "B done"
