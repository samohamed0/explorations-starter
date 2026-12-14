
from SustainabilityApp_data import load_data, save_data
from SustainabilityApp_memory import read_data, view_history
from SustainabilityApp_calculation import display_score


#gives users the main menu options
def display_menu():
    print("SUSTAINABILITY TRACKER")
    print("1. Enter Action")
    print("2. View Action List")
    print("3. Edit Action List")
    print("4. View Sustainability Score")
    print("5. View Action History")
    print("6. Exit")



#the system determines if the user chose a valid option
def user_input():

    while True:
        choice = input("\nEnter your choice: ")
        if choice in ["1", "2", "3", "4", "5", "6"]:
            return choice

        else:
            print("Invalid selection. Please enter a number from 1 to 6.")


#
def view_act(data):

    print("\nAvailable Actions:")

    print("\nPositive Action List:")
    for action, points in data["positive_actions"].items():
        print(action + " - " + str(points) + " points")

    print("\nNegative Action List:")
    for action, points in data["negative_actions"].items():
        print(action + " - " + str(points) + " points")

   

#this function lets the user append the action lists
def add_action(data, category):

    if category == "positive":
        actions = data["positive_actions"]
    else:
        actions = data["negative_actions"]
    action_name = input("\nEnter the name of the new action: ").strip()

    #this makes sure the user doesn't enter an empty or repeated action
    if action_name == "":
        print("Action name cannot be empty.")
        return

    if action_name in actions:
        print("This action already exists.")
        return

    #this adds the actions weright (or point value) to it's identity
    while True:

        try:
            points = int(input("Enter the point value (1-10): "))
            if points >= 1 and points <= 10:
                break

            else:
                print("Points must be between 1 and 10.")
        except ValueError:
            print("Please enter a valid number.")

    
    actions[action_name] = points
    save_data(data)
    print("\nAction successfully added!")


#this adds positive actions
def add_posact(data):
    print("\nAdd Positive Action")
    add_action(data, "positive")


#this adds negative actions
def add_negact(data):
    print("\nAdd Negative Action")
    add_action(data, "negative")


def edit_actions(data):

    print("\nActions (Editing Mode)")

    print("1. Edit Positive Actions")
    print("2. Edit Negative Actions")
    print("3. Delete an Action")
    print("4. Return to Main Menu")

    choice = input("\nPick an action: ")

    if choice == "1":
        actions = data["positive_actions"]
    elif choice == "2":
        actions = data["negative_actions"]
    elif choice == "3":
        delete_action(data)
        return
    elif choice == "4":
        return
    else:
        print("Error, pick 1, 2, 3, or 4.")
        return

    if len(actions) == 0:
        print("There are no actions to edit.")
        return

    action_list = list(actions.keys())

    for i in range(len(action_list)):

        print(
            str(i + 1) + ". " +
            action_list[i] + " - " +
            str(actions[action_list[i]]) + " points"
        )

    #users can select an action 
    while True:

        try:

            selection = int(input("\nSelect an action number: "))

            if selection >= 1 and selection <= len(action_list):

                break

            else:

                print("Invalid action number.")

        except ValueError:

            print("Please enter a number.")

    old_name = action_list[selection - 1]

    print("\nSelected action:", old_name)

    new_name = input("Enter the new action name: ").strip()

    if new_name == "":

        print("Action name cannot be empty.")
        return

    if new_name != old_name and new_name in actions:

        print("An action with this name already exists.")
        return

    #this updates the point value
    while True:
        try:

            new_points = int(input("Enter the new point value (1-10): "))
            if new_points >= 1 and new_points <= 10:
                break

            else:
                print("Points must be between 1 and 10.")

        except ValueError:
            print("Please enter a valid number.")

    
    del actions[old_name]
    actions[new_name] = new_points
    save_data(data)
    print("\nAction successfully updated!")



def delete_action(data):

    print("\nWhich list would you like to delete from?")

    print("1. Positive Actions")
    print("2. Negative Actions")

    choice = input("Enter your choice: ")

    if choice == "1":
        actions = data["positive_actions"]

    elif choice == "2":
        actions = data["negative_actions"]

    else:
        print("Invalid choice.")
        return

    if len(actions) == 0:
        print("There are no actions to delete.")
        return

    action_list = list(actions.keys())

  
    for i in range(len(action_list)):
        print(str(i + 1) + ". " + action_list[i])

    while True:
        try:
            selection = int(input("\nSelect an action to delete: "))
            if selection >= 1 and selection <= len(action_list):

                break

            else:
                print("Invalid selection.")

        except ValueError:

            print("Please enter a number.")
    action_name = action_list[selection - 1]

    confirmation = input(
        "Are you sure you want to delete " +
        action_name + "? (yes/no): "
    ).lower()

    if confirmation == "yes":
        del actions[action_name]
        save_data(data)
        print("\nAction successfully deleted!")
    else:
        print("\nDeletion cancelled.")


#this tells the program to run until the user exits and calls all other relevant functions
def main():
    data = load_data()
    print("\nWelcome to the Sustainability Tracker!")

    while True:

        display_menu()

        choice = user_input()
        if choice == "1":
            read_data(data)
        elif choice == "2":
            view_act(data)
        elif choice == "3":
            edit_actions(data)
        elif choice == "4":
            display_score(data)
        elif choice == "5":
            view_history(data)
        elif choice == "6":
            print("\nThank you for using the Sustainability Tracker!")
            print("Keep making sustainable choices!")

            save_data(data)

            break


# Starts the program
if __name__ == "__main__":
    main()
