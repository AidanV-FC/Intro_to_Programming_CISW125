#To-do list final project

with open("Final Project/to-do_list.txt", "w") as file:
    file.write("TO-DO LIST:\n")

def add_task():

def remove_task():

def read_file():
    with open("Final Project/to-do_list.txt", "r") as file:
        content = file.read()
        print(content)

def exit_program():
    user_input = input("Do you want to exit? (y/n): > ")
    if user_input.lower() == "y":
        print("Exiting the program...")
        exit()
    else:
        print()
    exit()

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
