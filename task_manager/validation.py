from datetime import datetime

# Validate task title by ensuring it is a non-empty string
def validate_task_title(title):
    return isinstance(title, str) and len(title.strip()) > 0

# Validate task description by ensuring it is a non-empty string of sufficient length
def validate_task_description(description):
    return isinstance(description, str) and len(description.strip()) >= 10

# Validate due date using the expected YYYY-MM-DD format
def validate_due_date(due_date):
    if not isinstance(due_date, str) or len(due_date.strip()) == 0:
        return False
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False
