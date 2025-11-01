# To-Do List (CLI-based) with File Storage

import os

FILE_NAME = "tasks.txt"

# Load existing tasks from file if it exists
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as f:
        tasks = [line.strip() for line in f.readlines()]
else:
    tasks = []


def save_tasks():
    """Save tasks to a text file"""
    with open(FILE_NAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")


def show_menu():
    """Display the menu options"""
    print("\n=== TO-DO LIST MENU ===")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")


while True:
    show_menu()
    choice = input("Enter choice (1-4): ")

    # Option 1: View tasks
    if choice == "1":
        if not tasks:
            print("No tasks yet!")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")

    # Option 2: Add a new task
    elif choice == "2":
        task = input("Enter new task: ").strip()
        if task:
            tasks.append(task)
            save_tasks()
            print("Task added successfully!")
        else:
            print("Task cannot be empty.")

    # Option 3: Remove a task
    elif choice == "3":
        if not tasks:
            print("No tasks to remove.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            try:
                idx = int(input("Enter task number to remove: ")) - 1
                if 0 <= idx < len(tasks):
                    removed = tasks.pop(idx)
                    save_tasks()
                    print(f"Removed: {removed}")
                else:
                    print("Invalid number!")
            except ValueError:
                print("Please enter a valid number.")

    # Option 4: Exit program
    elif choice == "4":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice, please try again.")
