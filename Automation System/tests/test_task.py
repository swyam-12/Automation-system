from src.services.task_service import TaskService

def test_add_task():
    service = TaskService()
    service.add_task("Test Task")

    assert "Test Task" in service.tasks


def test_cache():
    service = TaskService()

    result1 = service.cached_task("A")
    result2 = service.cached_task("A")

    assert result1 == result2