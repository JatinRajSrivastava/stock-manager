from datetime import date

habits = []  # Holds all habits while the program runs


def update_streak(habit, today):
    if habit["last_done"] is None:
        habit["streak"] = 1  # First time ever
    else:
        gap = (today - habit["last_done"]).days
        if gap == 1:
            habit["streak"] += 1  # Done yesterday too — chain grows
        elif gap == 0:
            pass  # Already done today, no change
        else:
            habit["streak"] = 1  # Missed a day — chain resets

    habit["last_done"] = today
    return habit


def add_habit():
    name = input("Habit name: ")
    habits.append({"name": name, "streak": 0, "last_done": None})
    print("Added.")


def view_habits():
    for h in habits:
        print(h["name"], "- streak:", h["streak"])


def mark_done():
    name = input("Which habit? ")
    for h in habits:
        if h["name"] == name:
           
            update_streak(h, date.today())
            print(h["name"], "marked done. Streak:", h["streak"])
            return
    print("No habit with that name.")


while True:
    print("\n1. Add habit")
    print("2. Mark done")
    print("3. View habits")
    print("4. Quit")
    choice = input("Choose: ")

    if choice == "1":
        add_habit()
    elif choice == "2":
        mark_done()
    elif choice == "3":
        view_habits()
    elif choice == "4":
        break