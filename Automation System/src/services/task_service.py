import asyncio
import time
from functools import lru_cache
from services.strategy import FastStrategy
from utils.logger import setup_logger

logger = setup_logger()

class TaskService:
    def __init__(self):
        self.tasks = []
        self.strategy = FastStrategy()

    def add_task(self, name):
        self.tasks.append(name)
        logger.info(f"Task added: {name}")

    def set_strategy(self, strategy):
        self.strategy = strategy
        logger.info("Strategy changed")

    @lru_cache(maxsize=10)
    def cached_task(self, name):
        return f"{name} cached"

    async def run_task(self, name):
        try:
            start = time.time()

            logger.info(f"Starting task: {name}")
            print(f"[START] {name}")

            result = await self.strategy.process(name)

            cache_result = self.cached_task(name)

            end = time.time()

            logger.info(f"Completed task: {name} in {round(end - start, 2)} sec")

            print(f"[END] {result}")
            print(f"[CACHE] {cache_result}")
            print(f"[TIME] {round(end - start, 2)} sec\n")

        except Exception as e:
            logger.error(f"Error in task {name}: {str(e)}")
            print(f"[ERROR] {name}")

    async def run_all(self):
        tasks = [self.run_task(task) for task in self.tasks]
        await asyncio.gather(*tasks)