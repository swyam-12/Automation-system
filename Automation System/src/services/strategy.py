from abc import ABC, abstractmethod
import asyncio

class ProcessingStrategy(ABC):
    @abstractmethod
    async def process(self, name):
        pass

class FastStrategy(ProcessingStrategy):
    async def process(self, name):
        await asyncio.sleep(1)
        return f"{name} fast processed"

class SlowStrategy(ProcessingStrategy):
    async def process(self, name):
        await asyncio.sleep(3)
        return f"{name} slow processed"