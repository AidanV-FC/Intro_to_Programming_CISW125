#To-Do List Final Project by Aidan Valenta

#just a simple to-do list program that adds, removes, and reads tasks from the to-do list text file.


def add_task(): #Adds a task to the to-do list
    task = input("Enter a task to add: > ")
    priority = input("Enter the priority of the task\n 1.) high\n 2.) medium\n 3.) low): > ") #I originally wanted to use a time-based sorting system, but figured it would be too complex to figure out, so I used priority instead. 
    if priority == "1":
        priority = "high"
    elif priority == "2":
        priority = "medium"
    elif priority == "3":
        priority = "low"
    else:
        print("Invalid input. Please enter 1, 2, or 3.")
        add_task()
        return #added this return statement so the function wouldn't continue after an invalid input
    with open("Final Project/to-do_list.txt", "a") as file:
        file.write(f"- {task} ({priority})\n")
    menu()

def remove_task(): #removes a task from the to-do list
    remove = input("Enter the task you want to remove: > ")
    with open("Final Project/to-do_list.txt", "r") as file:
        lines = file.readlines()
    with open("Final Project/to-do_list.txt", "w") as file:
        for line in lines:
            if remove not in line:
                file.write(line)
    menu()

def read_file(): #reads the to-do list file and displays it sorted by priority
    with open("Final Project/to-do_list.txt", "r") as file:
        lines = file.readlines()
        lines.sort(key=lambda x: ("high" in x, "medium" in x, "low" in x), reverse=True) #this kinda stumped me at first. I ended up having to look up how to sort a list of strings by a specific word in the string. I ended up finding this short video: https://www.youtube.com/watch?v=HQNiSfb795A. the information I used is at the 4:10 mark, but I did have to change it up a bit for it to work with the file reading.  
        content = "".join(lines)
        print("TO-DO LIST:") #I used to have this in the text file, but it would be the last line printed when sorted, so I removed it from the txt and printed it before the sorted txt content.
        print("=====================")
        print(content)
    return_to_menu = input("Press any key to return to the menu: > ")
    menu()

def exit_program(): #exits the program, as the name suggests
    user_input = input("Do you want to exit? (y/n): > ")
    if user_input.lower() == "y":
        print("Exiting program...")
        exit()
    elif user_input.lower() == "n":
        menu()
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
        exit_program()

def menu(): #Displays the menu
    for i in range(1):  #I was originally going to use a while loop, but changed it since it created more issues. I turned it into a function that uses a for loop instead.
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