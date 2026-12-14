#importing JSON so we can hold user data

import json
import os

DATABASE_FILE = "sustainabledata.json"

#this defines the original positive and negative action lists, the goal is that users should be able to view this list and then add new actions 
def original_lists():
    data = {
        "positive_actions": {
            "ex. action": 5, #the weight that this action has in the users score (higher = more eco friendly
        },
        
        "negative_actions": {
            "ex. action": 2
        },
        
        "action_log": []
    }
    
    return data
#the code below sets up JSON so it can check if a database exits, write new information onto a JSON file, and save the changes
def load_data():
    
    if not os.path.exists(DATABASE_FILE):
        data = original_lists()
        save_data(data)
        
        return data
    
    try:
        with open(DATABASE_FILE, "r") as file:
            data = json.load(file)
            
        return data
    
    except json.JSONDecodeError:
        
        print("Error: File is corrupt.")
        print("New database created.")
        
        data = original_lists()
        save_data(data)
        
        return data
    
def save_data(data):
        
    with open(DATABASE_FILE, "w") as file:
                  
        json.dump(data, file, indent=4)
                  
def update_data(data):
        
    save_data(data)
        