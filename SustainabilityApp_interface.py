import tkinter as tk
from tkinter import messagebox
from SustainabilityApp_data import load_data, save_data
from SustainabilityApp_calculation import alltime_score, daily_score
from SustainabilityApp_memory import read_data
from datetime import datetime
data = load_data()

#this module creates an interface for our app using tkinter

#main app window
root = tk.Tk()
root.title("Sustainability Tracker")
root.geometry("600x450")
root.configure(bg="#EAF3E8")

title = tk.Label(root, text="SUSTAINABILITY TRACKER", font=("Times New Roman", 22, "bold"), bg="#EAF3E8", fg="#285943")
title.pack(pady=25)

#This is a message to introduce the user to the app
intro = tk.Label(root, text="How Ecofriendly are you?", font=("Times New Roman", 12), bg="#EAF3E8")
intro.pack(pady=10)

#here we recongifure the main.py code to work for an actual user interface
def enter_action():
    action_window = tk.Toplevel(root)
    action_window.title("Enter Action")
    action_window.geometry("500x400")
    action_window.configure(bg="#EAF3E8")

    tk.Label(action_window, text="RECORD A NEW ACTION", font=("Times New Roman", 16, "bold"), bg="#EAF3E8").pack(pady=15)

    category_var = tk.StringVar(value="positive")

    tk.Label(action_window, text="Choose Action Type:", bg="#EAF3E8").pack()

    category_menu = tk.OptionMenu(action_window, category_var, "positive", "negative")
    category_menu.pack(pady=5)

    tk.Label(action_window, text="Choose an action:", bg="#EAF3E8").pack(pady=5)

    action_var = tk.StringVar()

    action_menu = tk.OptionMenu(action_window, action_var, "")
    action_menu.pack(pady=5)

    def update_actions(*args):
        if category_var.get() == "positive":
            actions = data["positive_actions"]
        else:
            actions = data["negative_actions"]

        menu = action_menu["menu"]
        menu.delete(0, "end")

        action_names = list(actions.keys())

        for action in action_names:
            menu.add_command(label=action, command=lambda a=action: action_var.set(a))

        if action_names:
            action_var.set(action_names[0])
        else:
            action_var.set("")

    category_var.trace_add("write", update_actions)
    update_actions()

    tk.Label(action_window, text="Enter date (YYYY-MM-DD):", bg="#EAF3E8").pack(pady=5)

    date_entry = tk.Entry(action_window)
    date_entry.pack()

    def submit_action():
        action = action_var.get()
        category = category_var.get()
        date = date_entry.get().strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Invalid Date", "Please enter the date as YYYY-MM-DD.")
            return

        if not action:
            messagebox.showerror("Error", "Please select an action.")
            return

        save_action_record(data, action, category, date)

        messagebox.showinfo("Success", "Your action has been recorded!")

        action_window.destroy()

    tk.Button(action_window,text="Record Action",command=submit_action).pack(pady=20)


def save_action_record(data, action, category, date):

    if category == "positive":
        points = data["positive_actions"][action]
    else:
        points = data["negative_actions"][action]

    new_record = {"action": action, "category": category, "date": date, "points": points}

    data["action_log"].append(new_record)

    save_data(data)


def view_history():
    history_window = tk.Toplevel(root)
    history_window.title("Action History")
    history_window.geometry("500x400")
    history_window.configure(bg="#EAF3E8")

    tk.Label(history_window, text="ACTION HISTORY", font=("Times New Roman", 18, "bold"), bg="#EAF3E8", fg="#285943").pack(pady=15)

    action_log = data["action_log"]

    if len(action_log) == 0:
        tk.Label(history_window, text="No recorded actions.", bg="#EAF3E8").pack(pady=20)

    else:
        for record in action_log:
            details = ("Action: " + record["action"] + "\nCategory: " + record["category"] + "\nDate: " + record["date"] + "\nPoints: " + str(record["points"]))

            tk.Label(history_window, text=details, bg="#EAF3E8", justify="left", relief="groove", padx=10, pady=8).pack(fill="x", padx=15, pady=5)

    tk.Button(history_window, text="Back", command=history_window.destroy).pack(pady=15)


def view_score():
    score_window = tk.Toplevel(root)
    score_window.title("Sustainability Score")
    score_window.geometry("400x300")
    score_window.configure(bg="#EAF3E8")

    tk.Label(score_window, text="SUSTAINABILITY SCORE", font=("Times New Roman", 18, "bold"), bg="#EAF3E8", fg="#285943").pack(pady=20)

    def show_alltime():
        score = alltime_score(data)

        if score is None:
            messagebox.showinfo("Score", "You haven't begun recording actions.")
        else:
            messagebox.showinfo("All-Time Score", f"Your sustainability score is {score:.2f}%")

    def show_daily():
        date_window = tk.Toplevel(score_window)
        date_window.title("Daily Score")
        date_window.geometry("300x180")
        date_window.configure(bg="#EAF3E8")

        tk.Label(date_window, text="Enter Date (YYYY-MM-DD):", bg="#EAF3E8").pack(pady=10)

        date_entry = tk.Entry(date_window)
        date_entry.pack()

        def calculate():
            date = date_entry.get().strip()

            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Invalid Date", "Enter in YYYY-MM-DD format.")
                return

            score = daily_score(data, date)

            if score is None:
                messagebox.showinfo("Daily Score", "No actions recorded on this date.")
            else:
                messagebox.showinfo("Daily Score", f"Your score for {date} is {score:.2f}%")

            date_window.destroy()

        tk.Button(date_window, text="Calculate Score", command=calculate).pack(pady=15)

    tk.Button(score_window, text="View All-Time Score", width=25, command=show_alltime).pack(pady=10)

    tk.Button(score_window, text="View Daily Score", width=25, command=show_daily).pack(pady=10)

    tk.Button(score_window, text="Back", command=score_window.destroy).pack(pady=10)


def view_actions():
    action_window = tk.Toplevel(root)
    action_window.title("Action Lists")
    action_window.geometry("500x400")
    action_window.configure(bg="#EAF3E8")

    tk.Label(action_window, text="POSITIVE ACTIONS", font=("Times New Roman", 16, "bold"), bg="#EAF3E8", fg="#285943").pack(pady=10)

    for action, points in data["positive_actions"].items():
        tk.Label(action_window, text=action + " - " + str(points) + " points", bg="#EAF3E8").pack()

    tk.Label(action_window, text="NEGATIVE ACTIONS", font=("Times New Roman", 16, "bold"), bg="#EAF3E8", fg="#285943").pack(pady=10)

    for action, points in data["negative_actions"].items():
        tk.Label(action_window, text=action + " - " + str(points) + " points", bg="#EAF3E8").pack()

    tk.Button(action_window, text="Back", command=action_window.destroy).pack(pady=15)


tk.Button(root, text="Enter Action", width=25, command=enter_action).pack(pady=8)

tk.Button(root, text="View Action List", width=25, command=view_actions).pack(pady=8)

tk.Button(root, text="View Sustainability Score", width=25, command=view_score).pack(pady=8)

tk.Button(root, text="View Action History", width=25, command=view_history).pack(pady=8)

tk.Button(root, text="Exit", width=25, command=root.destroy).pack(pady=8)

root.mainloop()
