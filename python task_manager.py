import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks):
    title = input("Enter task title: ").strip()
    description = input("Enter task description: ").strip()

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for task in tasks:
        print(
            f"\nID: {task['id']}"
            f"\nTitle: {task['title']}"
            f"\nDescription: {task['description']}"
            f"\nStatus: {task['status']}"
        )


def update_task(tasks):
    task_id = input("Enter task ID to update: ")

    for task in tasks:
        if str(task["id"]) == task_id:
            task["status"] = "Completed"
            save_tasks(tasks)
            print("Task marked as completed.")
            return

    print("Task not found.")


def delete_task(tasks):
    task_id = input("Enter task ID to delete: ")

    for task in tasks:
        if str(task["id"]) == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted.")
            return

    print("Task not found.")


def search_tasks(tasks):
    keyword = input("Enter keyword to search: ").lower()
    results = [task for task in tasks if keyword in task["title"].lower()]

    if not results:
        print("No matching tasks found.")
        return

    for task in results:
        print(f"\nID: {task['id']} | Title: {task['title']} | Status: {task['status']}")


def main():
    tasks = load_tasks()

    while True:
        print("\n--- Task Management System ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Search Task")
        print("6. Exit")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            search_tasks(tasks)
        elif choice == "6":
            print("Exiting application.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
