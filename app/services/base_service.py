import asyncio
from abc import ABC, abstractmethod
from app.initial import component, get_service

# Base service / interface
class BaseService(ABC):
    @abstractmethod
    async def do(self) -> str:
        """Phải được implement bởi subclass"""
        pass