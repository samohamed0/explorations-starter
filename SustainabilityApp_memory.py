#this module is where we collect user information
from datetime import datetime
from SustainabilityApp_data import save_data

def log_act(data):
    
    print("\nAction types are listed below")
    print("1. Positive")
    print("2. Negative")
#the code will first determine what list to access from user input
    while True:
    
        type = input("Pick your action type to record.")
    
        if type == "1":
            category = "positive"
            actions = data["positive_actions"]
            break
    
        elif type == "2":
            category = "negative"
            actions = data["negative_actions"]
            break
    
        else:
            print("Error. Pick an action type, 1 or 2.")
#next, the user will be shown the actions in the selected list
        
    print("\nAvailable Actions:")

    action_list = list(actions.keys())

    for i in range(len(action_list)):
        print(str(i + 1) + ". " + action_list[i])
    
#below the user will be able to select an item from the action list
    while True:
    
        try:
            choice = int(input("\n Select an action from the list: "))
            if choice >= 1 and choice <= len(action_list):
            
                action = action_list[choice - 1]
                points = actions[action]
            
                return action, category, points
            else:
                print("Error. Select a number within list range.")
        except ValueError:
            print("Enter a number.")
#next, users will be able to log a date associated with the action they are logging
def date_entry():
    while True:
        date = input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Error. Enter the date in YYYY-MM-DD format.")
            
#the system will print all the information the user entered so they can check for errors and confirm that the action has been logged
def read_data(data):
    
    print("\nACTION LOGGED")
    
    action, category, points = log_act(data)
    
    date = date_entry()
    
    new_record = {
        "action":action, "category": category, "date": date,"points": points
        }
    
    data["action_log"].append(new_record)
    
    save_data(data)
    
    print("\nAction Recorded:")
    print("Action:", action)
    print("Category:", category)
    print("Date:", date)
    print("Points:", points)
    
#this function lets the user check their action history
    
def view_history(data):
    print("\nACTION HISTORY")
    action_log = data["action_log"]
    
    if len(action_log) == 0:
        print("No history.")
        return
    for record in action_log:
        print("\nAction:", record["action"])
        print("Category:", record["category"])
        print("Date:", record["date"])
        print("Points:", record["points"])
        
    
        