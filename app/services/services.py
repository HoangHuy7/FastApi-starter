import asyncio

from app.core.logger_config import get_logger
from app.initial import component, get_service
from app.services.base_service import BaseService

logger = get_logger(__name__)

@component()
class ServiceB(BaseService):
    async def do(self):
        await asyncio.sleep(0.1)
        service_a:BaseService = get_service("realmA")
        rsa = await service_a.do()
        logger.info(f"rsa %s",rsa)
        return "B done"
