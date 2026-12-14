#the sustainability score can be read as a percent of positive actions
#ex. 80% because 80 percent of the total points earned were positive points
#the function below will calculate as such: ((pos pts)/(pos+neg pts))*100
from datetime import datetime

def alltime_score(data):
    pos_pts = 0
    neg_pts = 0
    
    for record in data["action_log"]:
        if record["category"] == "positive":
            pos_pts += record["points"]
        elif record["category"] == "negative":
            neg_pts += record["points"]
            
    tot_pts = pos_pts + neg_pts
    
    if tot_pts == 0:
        return None
    score = (pos_pts / tot_pts) * 100
    
    return score

def daily_score(data, date):
    pos_pts = 0
    neg_pts = 0
    
    for record in data["action_log"]:
        if record["date"] == date:
            if record ["category"] == "positive":
                pos_pts += record["points"]
            elif record["category"] == "negative":
                neg_pts += record["points"]
    tot_pts = pos_pts + neg_pts
    
    if tot_pts == 0:
        return None
    score = (pos_pts / tot_pts) * 100
    return score

def display_score(data):
    print("Sustainability Score Options")
    print("\n1. Alltime Score")
    print("2. Daily Score")
    
    while True:
        choice = input("\nChoose a score type to view: ")
        
        if choice == "1":
            score = alltime_score(data)
            if score is None:
                print("\nTry again when you've recorded some actions!")
            else:
                print("\nAlltime Sustainability Score:")
                print(f"{score:.2f}%")
                
            break
            
        elif choice == "2":
             while True:
                date = input(
                     "\nEnter the date (YYYY-MM-DD)"
                )
                    
                try:
                        
                    datetime.strptime(date, "%Y-%m-%d")
                    break
                    
                except ValueError:
                        print("Error. Enter the date in YYYY-MM-DD format.")
                        
                score = calc_daily(data, date)
                
                if score is None:
                    print("\nNo actions took place on this day.")
                    
                else:
                    print("\nSustainfability Score for", date)
                    print(f"{score:.2f}%")
                    
                    break
        else:
            print("Error. Enter 1 or 2.")
                    
                    
    

            
    
        
        
        