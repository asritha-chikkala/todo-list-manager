def add_task(tasks):
    name = input("Enter task name: ").strip()

    if not name:
        print("Task name cannot be empty")
        return

    tasks.append({
        "name": name,
        "completed": False
    })

    print("Task added successfully")