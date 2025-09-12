import asyncio
from initial import component

@component("realmA")
class ServiceA:
    async def do(self):
        await asyncio.sleep(0.1)
        return "A done"


