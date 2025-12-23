"""
This module provides a command-line interface for the To-Do application.
"""

from todo_manager import TodoManager

def print_menu():
    """Prints the main menu options to the console."""
    print("\n--- To-Do Menu ---")
    print("1. Add Task")
    print("2. Delete Task")
    print("3. Update Task")
    print("4. List All Tasks")
    print("5. Mark Task as Complete")
    print("6. Mark Task as Incomplete")
    print("7. Exit")
    print("--------------------")

def get_task_id_input():
    """Gets and validates a task ID from the user."""
    while True:
        try:
            task_id = int(input("Enter Task ID: "))
            return task_id
        except ValueError:
            print("Invalid input. Please enter a valid integer for the Task ID.")

def main():
    """
    The main function and entry point for the CLI application.
    It handles user interaction and calls the appropriate manager methods.
    """
    todo_manager = TodoManager()

    # Add some initial tasks for demonstration
    todo_manager.add_task("Buy groceries", "Milk, eggs, bread")
    todo_manager.add_task("Finish report", "Complete the Q4 financial report")
    todo_manager.mark_complete(1)


    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            title = input("Enter Title: ")
            while not title:
                print("Title cannot be empty.")
                title = input("Enter Title: ")
            description = input("Enter Description: ")
            task = todo_manager.add_task(title, description)
            print(f"Task {task.id} added.")

        elif choice == '2':
            task_id = get_task_id_input()
            if todo_manager.delete_task(task_id):
                print(f"Task {task_id} deleted.")
            else:
                print(f"Error: Task with ID {task_id} not found.")

        elif choice == '3':
            task_id = get_task_id_input()
            task = todo_manager.get_task(task_id)
            if task:
                new_title = input(f"Enter new title (current: {task.title}): ") or task.title
                new_description = input(f"Enter new description (current: {task.description}): ") or task.description
                todo_manager.update_task(task_id, new_title, new_description)
                print(f"Task {task_id} updated.")
            else:
                print(f"Error: Task with ID {task_id} not found.")

        elif choice == '4':
            tasks = todo_manager.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\n--- All Tasks ---")
                for task in tasks:
                    print(task)
                print("-------------------")

        elif choice == '5':
            task_id = get_task_id_input()
            if todo_manager.mark_complete(task_id):
                print(f"Task {task_id} marked as complete.")
            else:
                print(f"Error: Task with ID {task_id} not found.")

        elif choice == '6':
            task_id = get_task_id_input()
            if todo_manager.mark_incomplete(task_id):
                print(f"Task {task_id} marked as incomplete.")
            else:
                print(f"Error: Task with ID {task_id} not found.")

        elif choice == '7':
            print("Exiting the To-Do application. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a number from 1 to 7.")

if __name__ == "__main__":
    main()
