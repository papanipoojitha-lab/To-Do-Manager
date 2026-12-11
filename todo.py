import json
import os
from datetime import datetime

FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Warning: File damaged. Starting empty.")
        return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(tasks):
    title = input("Task title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    date = input("Due date (YYYY-MM-DD or blank): ").strip()
    if date:
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date.")
            return
    task = {
        "id": max([t["id"] for t in tasks], default=0) + 1,
        "title": title,
        "due_date": date or None,
        "done": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added!")

def list_tasks(tasks):
    ordered = sorted(tasks, key=lambda t: (
        t["done"], t["due_date"] or "9999-12-31"
    ))
    for t in ordered:
        status = "Done" if t["done"] else "Pending"
        print(f'{t["id"]}. {t["title"]} | {t["due_date"]} | {status}')
    if not tasks:
        print("No tasks found.")

def main():
    tasks = load_tasks()
    while True:
        command = input("\nadd / list / done / delete / quit: ").lower().strip()

        if command == "add":
            add_task(tasks)
        elif command == "list":
            list_tasks(tasks)
        elif command.startswith("done "):
            try:
                task_id = int(command.split()[1])
                task = next((t for t in tasks if t["id"] == task_id), None)
                if task:
                    task["done"] = True
                    save_tasks(tasks)
                    print("Task completed!")
                else:
                    print("Task ID not found.")
            except ValueError:
                print("Enter a valid ID.")
        elif command.startswith("delete "):
            try:
                task_id = int(command.split()[1])
                new_tasks = [t for t in tasks if t["id"] != task_id]
                if len(new_tasks) == len(tasks):
                    print("Task ID not found.")
                else:
                    tasks = new_tasks
                    save_tasks(tasks)
                    print("Task deleted!")
            except ValueError:
                print("Enter a valid ID.")
        elif command == "quit":
            print("Goodbye!")
            break
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()