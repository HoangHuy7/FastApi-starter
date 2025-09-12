import asyncio

from app.core.logger_config import get_logger
from app.initial import component, get_service
from app.services.base_service import BaseService

logger = get_logger(__name__)

@component("sub")
class ServiceSubB(BaseService):
    async def do(self):
        await asyncio.sleep(0.1)
        logger.info(f"ServiceSubB %s","ServiceSubB")
        return "ServiceSubB"
