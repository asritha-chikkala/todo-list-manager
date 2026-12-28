def add_task(tasks):
    name = input("Enter task name: ")

    if not name.strip():
        print("Task name cannot be empty")
        return

    tasks.append({
        "name": name,
        "completed": False
    })

    print("Task added successfully")