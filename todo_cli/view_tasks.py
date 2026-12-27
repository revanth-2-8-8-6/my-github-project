def view_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return

    for number, description in enumerate(tasks, start=1):
        print(f"{number}. {description}")
