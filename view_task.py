def view_tasks(tasks):
    if not tasks:
        print("No tasks available")
        return

    print("\n===== YOUR TASKS =====")
    print(f"Total tasks: {len(tasks)}")

    for i, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{i}. {task['name']} [{status}]")