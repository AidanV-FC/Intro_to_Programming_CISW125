#Planet Creator Final Project by Aidan Valenta

#This is just a simple program that allows a user to create, delete, and view planets. 2 Test planets are included.
#note: due to the time constraints and the complexity of astronomy, the math (for calculating size and mass) will be very basic and VERY not accurate. Besides, this is a fun program where you create your own planets. Scientific accuracy be damned!

def create_planet(): #create a planet and save it to the planets.txt file
    name = input("Enter the name of the planet: > ")
    planet_type = input("What type of planet is it?\n 1.) Terrestrial\n 2.) Gas Giant\n 3.) Ice Giant\n > ") #Didn't include dwarf planets because they are just regular planets. Pluto will always be the 9th planet and I am dying on that hill.
    if planet_type == "1":
        planet_type = "Terrestrial"
    elif planet_type == "2":
        planet_type = "Gas Giant"
    elif planet_type == "3":
        planet_type = "Ice Giant"
    else:
        print("Invalid input. Please enter 1, 2, or 3.")
        create_planet()
        return
    size = int(input("Enter the size/radius of the planet (in km): > "))
    a = float(input("Enter the planet's gravitational pull (in m/s^2): > ")) #I know this looks kinda scary, but if you want to make an earth-like planet, just enter 9.8.
    g = 6.67430e-11 #gravitational constant
    mass = (a * size**2) / g #this will roughly calculate the mass of the planet.
    colors = input("What color(s) is the planet? > ")
    rings = input("Does the planet have rings? (y/n): > ")
    if rings.lower() == "y":
        rings = "with rings"
    elif rings.lower() == "n":
        rings = ""
    else:   
        print("Invalid input. Please enter 'y' or 'n'.")
        create_planet()
        return
    moons = int(input("How many moons does the planet have? > "))
    description = input("Enter a brief description of the planet (this is optional): > ")
    with open("Final Project/planets.txt", "a") as file:
        file.write(f"Planet Name: {name}\nType: {planet_type} {rings}\nColors: {colors}\nSize: {size} km\nMass: {mass} kg\nMoons: {moons}\nDescription: {description}\n=====================\n")
    menu()

def delete_planet(): #delete a planet and its data from the planets.txt file. Why would you want to do that tho? :(
    delete = input("Enter the name of the planet you want to delete: > ")
    with open("Final Project/planets.txt", "r") as file:
        lines = file.readlines()
    with open("Final Project/planets.txt", "w") as file:
        planet_data = False
        for line in lines: #This was pretty tricky to figure out at first, but was actually pretty simple. This loop checks for the planet name and continously deletes lines until reaching the divider line.
            if "Planet Name: " in line and delete in line: #added "Planet Name: " to line to prevent people from accidentally partially deleting a planet.
                planet_data = True
                continue
            if planet_data and line.strip() == "=====================":
                planet_data = False
                continue
            if not planet_data:
                file.write(line)  
    menu()

def view_planets(): #view the planets from the planets.txt file
    with open("Final Project/planets.txt", "r") as file:
        content = file.read()
        print(content)
    return_to_menu = input("Press any key to return to the menu: > ")
    menu()

def exit_program(): #exits the program
    user_input = input("Do you want to exit? (y/n): > ")
    if user_input.lower() == "y":
        print("Exiting program...")
        exit()
    elif user_input.lower() == "n":
        menu()
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
        exit_program()

def menu(): #just a simple lil menu
    for i in range(1):
        print("Planet Generator")
        print("=====================")
        print("1.) Create Planet")
        print("2.) Delete Planet")
        print("3.) View Planets")
        print("4.) Exit")

    selector = input("Make selection (1-4): >")

    if selector == "1":
        create_planet()
    elif selector == "2":
        delete_planet()
    elif selector == "3":
        view_planets()
    elif selector == "4":
        exit_program()
menu()