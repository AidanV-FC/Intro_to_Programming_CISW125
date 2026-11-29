#Small solar systems


def return_to_menu():
    input("Press any key to return to the menu...")
    menu()

def proxima_centauri():
    p_info = {
        "Name": "Proxima Centauri",
        "Distance": "4.24 light years",
        "Type": "Red Dwarf",
        "Planets": "2 confirmed planets (Proxima Centauri b and Proxima Centauri c)",
    }
    print(p_info)
    return_to_menu()

def barnards_star():
    b_info = {
        "Name": "Barnard's Star",
        "Distance": "5.96 light years",
        "Type": "Red Dwarf",
        "Planets": "1 confirmed planet (Barnard's Star b)",
    }
    print(b_info)
    return_to_menu()

def trappist_1():
    t_info = {
        "Name": "TRAPPIST-1",
        "Distance": "39.6 light years",
        "Type": "Red Dwarf",
        "Planets": "7 confirmed planets (TRAPPIST-1b through TRAPPIST-1i)",
    }
    print(t_info)
    return_to_menu()

    def exit_program():
        print("Exiting the program...")
        exit()

def menu():
    print("Small Solar Systems Menu")
    print("=====================")
    print("1. View Proxima Centauri")
    print("2. View Barnard's Star")
    print("3. View TRAPPIST-1")
    print("4. Exit")
    selection = input("Please select an option (1-4): > ")
    if selection == "1":
        proxima_centauri()
    elif selection == "2":
        barnards_star()
    elif selection == "3":
        trappist_1()
    elif selection == "4":
        exit_program()
    else:
         print("Invalid selection. Please try again.")
         menu()
             
            


