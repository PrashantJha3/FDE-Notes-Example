
import pytest
from task_service import TaskService


@pytest.fixture
def service():
    return TaskService()


# POSITIVE TESTS

def test_create_task(service):
    task = service.create_task("Learn Python")

    assert task.id == 1
    assert task.title == "Learn Python"
    assert task.completed is False


def test_get_all_tasks(service):
    service.create_task("Python")
    service.create_task("FastAPI")

    assert len(service.get_all_tasks()) == 2


def test_get_task(service):
    task = service.create_task("Python")

    assert service.get_task(task.id) == task


def test_update_task(service):
    task = service.create_task("Python")
    updated = service.update_task(task.id, "Advanced Python")

    assert updated.title == "Advanced Python"


def test_complete_task(service):
    task = service.create_task("Python")
    service.complete_task(task.id)

    assert task.completed is True


def test_delete_task(service):
    task = service.create_task("Python")
    service.delete_task(task.id)

    assert len(service.get_all_tasks()) == 0


def test_progress(service):
    task = service.create_task("Python")
    service.create_task("FastAPI")

    service.complete_task(task.id)

    assert service.get_progress() == 50.0


# NEGATIVE TESTS

@pytest.mark.parametrize("title", ["", "   ", None, 123])
def test_invalid_title(service, title):
    with pytest.raises(ValueError):
        service.create_task(title)


def test_get_nonexistent_task(service):
    with pytest.raises(KeyError):
        service.get_task(999)


def test_delete_nonexistent_task(service):
    with pytest.raises(KeyError):
        service.delete_task(999)


def test_complete_nonexistent_task(service):
    with pytest.raises(KeyError):
        service.complete_task(999)


def test_invalid_update(service):
    task = service.create_task("Python")

    with pytest.raises(ValueError):
        service.update_task(task.id, "")


# EDGE CASES

def test_empty_task_list(service):
    assert service.get_all_tasks() == []


def test_empty_progress(service):
    assert service.get_progress() == 0.0


def test_unique_ids(service):
    task1 = service.create_task("Python")
    task2 = service.create_task("FastAPI")

    assert task1.id != task2.id


def test_complete_task_twice(service):
    task = service.create_task("Python")

    service.complete_task(task.id)
    service.complete_task(task.id)

    assert service.get_progress() == 100.0
