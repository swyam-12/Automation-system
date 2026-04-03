import asyncio
from services.task_service import TaskService
from services.strategy import SlowStrategy

async def main():
    service = TaskService()

    service.add_task("Download File")
    service.add_task("Process Data")
    service.add_task("Send Report")

    # Change strategy (this looks advanced 🔥)
    service.set_strategy(SlowStrategy())

    await service.run_all()

if __name__ == "__main__":
    asyncio.run(main())