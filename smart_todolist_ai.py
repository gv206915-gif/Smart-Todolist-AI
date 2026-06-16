import json

TASK_FILE = "tasks.json"


# Load tasks from file
def load_tasks():
    try:
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    except:
        return []


# Save tasks to file
def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


# AI Assistant for priority suggestion
def suggest_priority(task):
    task = task.lower()

    if any(word in task for word in ["exam", "project", "assignment", "interview"]):
        return "High"

    elif any(word in task for word in ["shopping", "clean", "call", "email"]):
        return "Medium"

    else:
        return "Low"


# Add task
def add_task(tasks):
    title = input("Enter task: ")

    priority = suggest_priority(title)

    tasks.append({
        "title": title,
        "priority": priority,
        "completed": False
    })

    save_tasks(tasks)

    print(f"\nAI Assistant: Suggested Priority = {priority}")
    print("Task added successfully.\n")


# View tasks
def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.\n")
        return

    print("\n===== TO-DO LIST =====")

    for index, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else "✗"

        print(
            f"{index}. {task['title']} | "
            f"Priority: {task['priority']} | "
            f"Completed: {status}"
        )

    print()


# Mark task completed
def complete_task(tasks):
    view_tasks(tasks)

    try:
        num = int(input("Enter task number to complete: "))

        tasks[num - 1]["completed"] = True

        save_tasks(tasks)

        print("Task completed.\n")

    except:
        print("Invalid task number.\n")


# Delete task
def delete_task(tasks):
    view_tasks(tasks)

    try:
        num = int(input("Enter task number to delete: "))

        removed = tasks.pop(num - 1)

        save_tasks(tasks)

        print(f"Deleted: {removed['title']}\n")

    except:
        print("Invalid task number.\n")


# Main Program
def main():
    tasks = load_tasks()

    while True:

        print("===== SMART TO-DO LIST =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Thank You")
            break

        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()