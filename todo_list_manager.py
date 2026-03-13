# To-Do List Manager

def add_task():
    task = input("Enter task: ")
    with open("todo.txt", "a") as f:
        f.write(task + "\n")
    print("Task added successfully!\n")

def view_tasks():
    try:
        with open("todo.txt", "r") as f:
            tasks = f.readlines()
            if not tasks:
                print("No tasks found.\n")
                return
            print("\n--- To-Do List ---")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}", end="")
            print()
    except FileNotFoundError:
        print("No tasks found.\n")

def delete_task():
    try:
        with open("todo.txt", "r") as f:
            tasks = f.readlines()
            if not tasks:
                print("No tasks to delete.\n")
                return
        
        view_tasks()
        task_num = int(input("Enter task number to delete: "))
        
        if 1 <= task_num <= len(tasks):
            tasks.pop(task_num - 1)
            with open("todo.txt", "w") as f:
                f.writelines(tasks)
            print("Task deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    except FileNotFoundError:
        print("No tasks found.\n")
    except ValueError:
        print("Invalid input.\n")

while True:
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!\n")

