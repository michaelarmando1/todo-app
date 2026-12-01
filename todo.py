tasks = [] #Empty cause the user has not added any task yet, still fresh

def save_tasks():
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(task +"\n")

def load_tasks():
    try:
        with open("tasks.txt", "r") as f:
            for line in f:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass

def add_task(task): #This is the add tasks function
    tasks.append(task)
    save_tasks()

def show_tasks():
    if len(tasks) == 0:
        print("No tasks yet, Please add a task")
    else:
        for number, task in enumerate(tasks,1):
            print(f"{number}. {task}")

def edit_task(number, new_text):
    if number >= 1 and number <= len(tasks):
        index = number - 1
        old_text = tasks[index]
        tasks[index] = new_text
        save_tasks()
        return old_text
    else: 
        print("Invalid task number")
        return None
    

def remove_task(number):
    if number < 1 or number > len(tasks):
        print("Invalid task number")
        return None
    index = number - 1
    removed = tasks.pop(index)
    save_tasks()
    return removed 

load_tasks()

while True:
    print("\n1. Add a task")
    print("2. Show tasks")
    print("3. Remove task")
    print("4. Edit Task ")
    print("5. Quit")
    print("\n")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Task: ").strip()
        if task:
            add_task(task)
        else:
            print("Task can't be empty")
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        try:
            num = int(input("Enter task number: "))
            removed = remove_task(num)
            if removed is not None:
                print(f"Removed: {removed}")
        except ValueError: 
            print("Please type a number")
    elif choice == "4":
        try:
            num = int(input("Enter task number: "))
            if num < 1 or num > len(tasks):
                print("Invalid task number")
            else: 
                new_text = input("New text: ").strip()
                if new_text:
                    old = edit_task(num, new_text)
                    print(f"Updated: {old} -> {new_text}")
                else:
                    print("Task can't be empty")
        except ValueError:
            print("Please type a number")
    elif choice == "5":
        print("Goodbye")
        break
    else: 
        print("Invalid choice")

