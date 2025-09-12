import asyncio
from initial import component


@component()
class ServiceB:
    async def do(self):
        await asyncio.sleep(0.1)
        return "B done"
