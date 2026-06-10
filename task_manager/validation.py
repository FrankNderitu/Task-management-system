from datetime import datetime

def validate_task_title(title):
    if not title or len(title.strip()) == 0:
        return False, "Title cannot be empty."
    if len(title) < 3:
        return False, "Title must be at least 3 characters long."
    return True, ""

def validate_task_description(description):
    if not description or len(description.strip()) == 0:
        return False, "Description cannot be empty."
    if len(description) < 5:
        return False, "Description must be at least 5 characters long."
    if len(description) > 500:
        return False, "Description too long."
    return True, ""

def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True, ""
    except ValueError:
        return False, "Due date must be in YYYY-MM-DD format."