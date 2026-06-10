from datetime import datetime

# Import validation functions
from validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []

# Implement add_task function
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

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")
    return True, "Task added successfully!"

# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        return False, "Invalid task index."

    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True, "Task marked as complete!"

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [task for task in tasks if not task["completed"]]
    
    if not pending:
        print("No pending tasks.")
        return []

    for task in pending:
        print(f"{task['title']} - Due: {task['due_date']}")

    return pending

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0
        return progress

    completed = len([task for task in tasks if task["completed"]])
    progress = (completed / len(tasks)) * 100

    return progress