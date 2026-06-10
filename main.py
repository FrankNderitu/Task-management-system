from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress
)

def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            title = input("Title: ")
            description = input("Description: ")
            due_date = input("Due Date (YYYY-MM-DD): ")

            success, message = add_task(title, description, due_date)
            print(message)

        elif choice == "2":
            index = int(input("Task index: "))
            success, message = mark_task_as_complete(index)
            print(message)

        elif choice == "3":
            pending = view_pending_tasks()
            if not pending:
                print("No pending tasks.")
            else:
                for t in pending:
                    print(f"{t['title']} - Due: {t['due_date']}")

        elif choice == "4":
            progress = calculate_progress()
            print(f"Progress: {progress:.1f}%")

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()