from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []

def add_task(title, description, due_date):
    valid_title, msg1 = validate_task_title(title)
    valid_desc, msg2 = validate_task_description(description)
    valid_date, msg3 = validate_due_date(due_date)

    if not valid_title:
        return False, msg1
    if not valid_desc:
        return False, msg2
    if not valid_date:
        return False, msg3

    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    })

    return True, "Task added successfully!"

def mark_task_as_complete(index, tasks_list=tasks):
    if index < 0 or index >= len(tasks_list):
        return False, "Invalid task index."

    tasks_list[index]["completed"] = True
    return True, "Task marked as complete!"

def view_pending_tasks(tasks_list=tasks):
    return [t for t in tasks_list if not t["completed"]]

def calculate_progress(tasks_list=tasks):
    if len(tasks_list) == 0:
        return 0

    completed = len([t for t in tasks_list if t["completed"]])
    return (completed / len(tasks_list)) * 100