
from task_service import TaskService


def main():
    service = TaskService()

    task1 = service.create_task("Learn Python")
    task2 = service.create_task("Learn FastAPI")
    task3 = service.create_task("Learn Generative AI")

    service.complete_task(task1.id)

    print("All Tasks:")

    for task in service.get_all_tasks():
        status = "Completed" if task.completed else "Pending"

        print(f"{task.id}. {task.title} - {status}")

    print(f"\nProgress: {service.get_progress()}%")

    service.update_task(task2.id, "Master FastAPI")

    service.delete_task(task3.id)

    print("\nUpdated Tasks:")

    for task in service.get_all_tasks():
        print(task)

    print(f"\nProgress: {service.get_progress()}%")


if __name__ == "__main__":
    main()
