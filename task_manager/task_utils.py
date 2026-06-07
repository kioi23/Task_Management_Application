from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

# In-memory task store
tasks = []

# Add a new task to the task list after validating the input
def add_task(title, description, due_date, tasks=tasks):
    title_value = title.strip() if isinstance(title, str) else ""
    description_value = description.strip() if isinstance(description, str) else ""
    due_date_value = due_date.strip() if isinstance(due_date, str) else ""

    errors = []
    if not validate_task_title(title_value):
        errors.append("Title must be at least 1 character.")
    if not validate_task_description(description_value):
        errors.append("Description must be at least 10 characters.")
    if not validate_due_date(due_date_value):
        errors.append("Due date must be in YYYY-MM-DD format and a valid date.")

    if errors:
        raise ValueError(" ".join(errors))

    task = {
        "title": title_value,
        "description": description_value,
        "due_date": due_date_value,
        "completed": False,
    }
    tasks.append(task)
    return task

# Mark a task as complete by index
def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int):
        raise TypeError("Task index must be an integer.")
    if index < 0 or index >= len(tasks):
        raise IndexError("Task index out of range.")

    task = tasks[index]
    if task["completed"]:
        return False

    task["completed"] = True
    return True

# Return pending tasks only
def view_pending_tasks(tasks=tasks):
    return [task for task in tasks if not task["completed"]]

# Calculate completed task progress as a percentage
def calculate_progress(tasks=tasks):
    total = len(tasks)
    if total == 0:
        return 0
    completed = sum(1 for task in tasks if task.get("completed"))
    progress = round((completed / total) * 100)
    return progress
