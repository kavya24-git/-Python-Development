import json
import os

FILENAME = "tasks.json"

def load_tasks():
    if not os.path.exists(FILENAME):
        return []
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(title):
    tasks = load_tasks()
    new_task = {
        "id": len(tasks) + 1,
        "title": title,
        "status": "Pending"
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task '{title}' added successfully!")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print("\n--- YOUR TASKS ---")
    for t in tasks:
        print(f"[{t['id']}] {t['title']} - Status: {t['status']}")
    print("------------------\n")

def main():
    while True:
        print("\n=== CLI TASK MANAGER ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Exit")
        choice = input("Enter choice (1-3): ").strip()

        if choice == "1":
            view_tasks()
        elif choice == "2":
            title = input("Enter task title: ").strip()
            if title:
                add_task(title)
            else:
                print("Task title cannot be empty.")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()