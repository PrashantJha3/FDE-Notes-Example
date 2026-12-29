
from models import Task
from task_tracker import calculate_progress


class TaskService:

    def __init__(self):
        self.tasks: dict[int, Task] = {}
        self.next_id = 1

    # CREATE
    def create_task(self, title: str) -> Task:
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            id=self.next_id,
            title=title.strip()
        )

        self.tasks[task.id] = task
        self.next_id += 1

        return task

    # READ ALL
    def get_all_tasks(self) -> list[Task]:
        return list(self.tasks.values())

    # READ SINGLE
    def get_task(self, task_id: int) -> Task:
        if task_id not in self.tasks:
            raise KeyError("Task not found")

        return self.tasks[task_id]

    # UPDATE
    def update_task(self, task_id: int, title: str) -> Task:
        task = self.get_task(task_id)

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title cannot be empty")

        task.title = title.strip()

        return task

    # COMPLETE
    def complete_task(self, task_id: int) -> Task:
        task = self.get_task(task_id)
        task.completed = True

        return task

    # DELETE
    def delete_task(self, task_id: int) -> bool:
        self.get_task(task_id)
        del self.tasks[task_id]

        return True

    # PROGRESS
    def get_progress(self) -> float:
        total = len(self.tasks)

        if total == 0:
            return 0.0

        completed = sum(
            task.completed
            for task in self.tasks.values()
        )

        return calculate_progress(completed, total)
