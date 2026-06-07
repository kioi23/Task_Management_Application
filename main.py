from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    tasks,
    view_pending_tasks,
)


def display_tasks(task_list):
    if not task_list:
        print("No tasks available.")
        return

    for index, task in enumerate(task_list, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(
            f"{index}. {task['title']} - Due: {task['due_date']} - {status}\n"
            f"   Description: {task['description']}"
        )


def display_pending_tasks(pending_tasks):
    if not pending_tasks:
        print("No pending tasks. Great job!")
        return

    print("Pending Tasks:")
    for index, task in enumerate(pending_tasks, start=1):
        print(
            f"{index}. {task['title']} - Due: {task['due_date']}\n"
            f"   Description: {task['description']}"
        )


def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            try:
                add_task(title, description, due_date)
                print("Task added successfully!")
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            if not tasks:
                print("No tasks to mark as complete.")
                continue
            display_tasks(tasks)
            selection = input("Enter the task number to mark as complete: ").strip()
            try:
                task_index = int(selection) - 1
                completed = mark_task_as_complete(task_index)
                if completed:
                    print("Task marked as complete!")
                else:
                    print("That task is already completed.")
            except ValueError:
                print("Please enter a valid number.")
            except IndexError:
                print("Invalid task number.")

        elif choice == "3":
            pending = view_pending_tasks(tasks)
            display_pending_tasks(pending)

        elif choice == "4":
            progress = calculate_progress(tasks)
            print(f"Progress: {progress}% of tasks completed.")

        elif choice == "5":
            print("Exiting the program...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
