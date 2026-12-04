#To-do list final project

with open("Final Project/to-do_list.txt", "w") as file:
    file.write("TO-DO LIST:\n")

def add_task():
    task = input("Enter a task to add: > ")
    piority = input("Enter the priority of the task\n 1.) high\n 2.) medium\n 3.) low): > ")
    if piority == "1":
        piority = "high"
    elif piority == "2":
        piority = "medium"
    elif piority == "3":
        piority = "low"
    else:
        print("Invalid input. Please enter 1, 2, or 3.")
        add_task()
        return
    with open("Final Project/to-do_list.txt", "a") as file:
        file.write(f"- {task} ({piority})\n")
    menu()

def remove_task():
    remove = input("Enter the task you want to remove: > ")
    with open("Final Project/to-do_list.txt", "r") as file:
        lines = file.readlines()
    with open("Final Project/to-do_list.txt", "w") as file:
        for line in lines:
            if remove not in line:
                file.write(line)
    menu()

def read_file():
    with open("Final Project/to-do_list.txt", "r") as file:
        content = file.read()
        print(content)
    return_to_menu = input("Press any key to return to the menu: > ")
    menu()

def exit_program():
    user_input = input("Do you want to exit? (y/n): > ")
    if user_input.lower() == "y":
        print("Exiting the program...")
        exit()
    elif user_input.lower() == "n":
        menu()
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
        exit()

def menu():
    for _ in range(1):  # This will run the loop once
        print("To-Do List Menu:")
        print("=====================")
        print()
        print("Please select a option:")
        print("1.) Add a task")
        print("2.) Remove a task")
        print("3.) Read file")
        print("4.) Exit")
        print()

    selector = input("Enter your selection (1-4): >")

    if selector == "1":
        add_task()
    elif selector == "2":
        remove_task()
    elif selector == "3":
        read_file()
    elif selector == "4":
        exit_program()

menu()