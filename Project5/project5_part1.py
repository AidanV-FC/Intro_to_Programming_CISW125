#weapons-inventory

weapon_hotbar = []

while True:
    print("Weapons Inventory Menu")
    print("======================")
    print("1. Add a weapon")
    print("2. Drop a weapon")
    print("3. View weapons")
    print("4. Exit")

    choice = input("Please select an option (1-4): > ")

    if choice == "1":
        weapon = input("Enter the name of the weapon to add: > ")
        if len(weapon_hotbar) == 7:
            print("Inventory full. Please drop a weapon before adding a new one.")
        else:
            weapon_hotbar.append(weapon)
            print(f"{weapon} has been added to your inventory.")


    if choice == "2":
        if len(weapon_hotbar) == 0:
            print("Inventory empty. There are no weapons to drop.")
        else:
            weapon = input("Enter the name of the weapon to drop: > ")
            if weapon in weapon_hotbar:
                weapon_hotbar.remove(weapon)
                print(f"{weapon} has been dropped from your inventory.")
            else:
                print(f"{weapon} is not in your inventory.")

    if choice == "3":
        if len(weapon_hotbar) == 0:
            print("Inventory empty. There are no weapons to view.")
        else:
            print("Weapons in your inventory:")
            for weapon in weapon_hotbar:
                print(f"- {weapon}")

    if choice == "4":
        print("Exiting program...")
        break





