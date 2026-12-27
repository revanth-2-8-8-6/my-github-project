def view_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return

    for number, task in enumerate(tasks, start=1):
        status = "Done" if task["complete"] else "To do"
        print(f"{number}. {task['description']} - {status}")
