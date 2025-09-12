import asyncio

from app.core.logger_config import get_logger
from app.initial import component
from app.services.base_service import BaseService
logger = get_logger(__name__)


@component("realmA")
class ServiceA(BaseService):
    async def do(self):
        await asyncio.sleep(0.1)
        return "A done"


