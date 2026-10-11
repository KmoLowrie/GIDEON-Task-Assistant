#GIDEON v0.1 - Base functionality = Creating the base functionality of GIDEON, including a command-line interface and basic commands
#GIDEON v0.2 - Task Storage = Adding task storage and management functionality to GIDEON
#GIDEON v0.3 - Task Engine = Adding task storage memory to GIDEON, allowing it to remember tasks between sessions
#GIDEON core v0.4 - Context Engine = Adding a context engine to GIDEON, allowing it to remember the context of the conversation and provide more relevant responses.
#GIDEON v0.5 - Recommendation Engine - Giving a recommendation score and explaining WHY it is recommended rather than provieding an unexplained score. Also adding a deleted task history archive.

#Global Data
import json
import uuid     #Universial Unique Identifier
from pathlib import Path
from datetime import datetime, date
from unicodedata import category

task = []
TASK_FILE = Path(__file__).resolve().parent / "tasks.json"

print("GIDEON System")
print("Guided Intelligence for Decision, Execution & Operational Network")
print()

user_name = input("What is your name? ")

print()
print(f"Welcome, {user_name}!")
print("GIDEON core v0.4 initialized...")
print()


tasks = []

task_file = Path(__file__).resolve().parent / "tasks.json"

#Save tasks to the JSON File:
def save_tasks():
    global tasks

    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

#Load tasks from the JSON File:
def load_tasks():
    global tasks

    try:
        with open(TASK_FILE, "r") as file:
            tasks = json.load(file)

            for task in tasks:
                if "id" not in task:
                    task["id"] = str(uuid.uuid4())

        save_tasks()

    except FileNotFoundError:
        tasks = []

    except json.JSONDecodeError:
        tasks = []
        print("Warning: Task memory file was empty or corrupted.")


# Task Functions

#Add task function:
def add_task():
    task_name = input("Task_name: ").strip()

    while True:
        priority = input("Priority (low / medium / high): ").lower().strip()

        if priority in ["low", "medium", "high"]:
            break

        print("Please enter high, medium, or low for the priority.")

    category = input("Category (optional):").strip()

    if category == "":
        category = "Uncategorized"

    while True:
        due_date = input("Due date (YYYY-MM-DD) or leave blank: ").strip()

        if due_date == "":
            break

        try:
            datetime.strptime(due_date, "%Y-%m-%d")
            break

        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")

    task_id = str(uuid.uuid4())

    task = {
        "id": task_id,
        "name": task_name,
        "priority": priority,
        "category": category,
        "status": "active",
        "due_date": due_date,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    tasks.append(task)
    save_tasks()

    print(f"Task added: {task_name}")

#Show Tasks Function:
def show_tasks(task_list=None):

    if task_list is None:
        task_list = tasks

    if len(task_list) == 0:
        print("You currently have no tasks available.")
        return

    print()
    print("Your Tasks:")

    for number, task in enumerate(task_list, start=1):
        name = task.get("name", "Unnamed Task")
        priority = task.get("priority", "unknown").upper()
        category = task.get("category", "Uncategorized")
        status = task.get("status", "Unknown").upper()
        due_date = task.get("due_date", "No due date")
        due_status = get_due_status(due_date)

        if due_date == "":
            due_date = "No due date"

        print(
            f"{number}. [{priority}] {name} "
            f"| Category: {category} "
            f"| Status: {status} "
            f"| Due: {due_date} "
            f"| Deadline: {due_status}"
        )

    print()

load_tasks()

#Complete Task Function:
def complete_task():
    if len(tasks) == 0:
        print("You currently have no tasks available.")
        return

    show_tasks()

    try:
        task_number = int(input("Which task number did you complete? "))

        if 1 <= task_number <= len(tasks):
            completed_task = tasks[task_number - 1]
            completed_task["status"] = "Completed"

            save_tasks()

            print(f"Task completed: {completed_task['name']}")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid task number.")

#Delete Task Function:
def delete_task():
    if len(tasks) == 0:
        print("You currently have no tasks.")
        return

#Show task Loop: 

    show_tasks()
    
    try:
        task_number = int(input("Which task number would you like to delete? "))

        if 1 <= task_number <= len(tasks):
            deleted_task = tasks.pop(task_number - 1)
            save_tasks()

            print(f"Task deleted: {deleted_task['name']}")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid task number.")

#Context Engine

#Filter Tasks Function
def filter_tasks(filter_value):
    filtered_tasks = []

    filter_value = filter_value.lower()

    for task in tasks:
        priority = task.get("priority", "Unknown").lower()
        status = task.get("status", "active").lower()
        category = task.get("category", "Uncategorized").lower()
        due_date = task.get("due_date", "")
        due_status = get_due_status(due_date).lower()

        if (
            priority == filter_value
            or status == filter_value
            or category == filter_value
            or due_status == filter_value
        ):
            filtered_tasks.append(task)

    return filtered_tasks

#Due Date Function
def get_due_status(due_date):
    if due_date == "":
        return "No Deadline"

    try:
        due = datetime.strptime(due_date, "%Y-%m-%d")  
        today = date.today()

        days_remaining = (due.date() - today).days

        if days_remaining < 0:
            return "Overdue"

        elif days_remaining == 0:
            return "Due Today"

        elif days_remaining == 1:
            return "Due Tomorrow"

        elif days_remaining <= 7:
            return "Due Soon"

        else:
            return "Upcoming"

    except ValueError:
        return "Invalid Date"

#Recommendation Engine

#Recommendation Function
def calculate_task_score(task):
    status = task.get("status", "active").lower()

    if status == "completed":
        return None
    score = 0

    priority = task.get("priority", "Unknown").lower()

    if priority == "high":
        score += 3

    elif priority == "medium":
        score += 2

    elif priority == "low":
        score += 1

    due_date = task.get("due_date", "")
    due_status = get_due_status(due_date).lower()

    if due_status == "overdue":
        score += 5

    elif due_status == "due today":
        score += 4

    elif due_status == "due tomorrow":
        score += 3

    elif due_status == "due soon":
        score += 2

    elif due_status == "upcoming":
        score += 1


    return score

#Recommendation Task
def recommend_task():
    best_task = []
    best_score = -1

    for task in tasks:
        score = calculate_task_score(task)

        if score is None:
            continue

        if score > best_score:
            best_score = score
            best_task = [task]

        elif score == best_score:
            best_task.append(task)

    return best_task, best_score

#Recommendation Explination
def explain_recommendation(task):
    reasons = []

    priority = task.get("priority", "unknown").lower()
    due_date = task.get("due_date", "")
    due_status = get_due_status(due_date)

    if priority == "high":
        reasons.append("It is a High-priority task.")

    elif priority == "medium":
        reasons.append("It is a Medium-priority task.")

    elif priority == "low":
        reasons.append("It is a Low-priority task.")

    if due_status == "Overdue":
        reasons.append("It is currently overdue.")

    elif due_status == "Due Today":
        reasons.append("It is due today")

    return reasons

    
# Main GIDEON command Loop                            
while True:
    command = input("GIDEON > ").lower().strip()

    if command == "hello":
        print(f"Hello, {user_name}. How can I assist you?")


    elif command == "status":
        print("GIDEON Core systems are operational.")

    elif command == "help":
        print("Available commands:")
        print("- Hello")
        print("- Status")
        print("- Help")
        print("- Exit")
        print("- Add_task")
        print("- Tasks")
        print("- Complete_tasks")
        print("- Delete_task")

    elif command == "add task":
        add_task()

    elif command == "tasks":
        show_tasks()

    elif command.startswith("tasks "):
        filter_value = command[6:].strip().lower()
        filtered_tasks = filter_tasks(filter_value)

        show_tasks(filtered_tasks)

    elif command == "exit":
        print(f"Shutting down GIDEON. Goodbye, {user_name}.")
        break

    elif command == "complete task":
        complete_task()

    elif command == "delete task":
        delete_task()

    elif command == "recommend":
        recommended_tasks, recommended_score = recommend_task()

        if len(recommended_tasks) == 0:
            print("You currently have no active task to recommend.")

        elif len(recommended_tasks) == 1:
            recommended_task = recommended_tasks[0]
            reasons = explain_recommendation(recommended_task)

            print()
            print("GIDEON RECOMMENDATION")
            print(f"Task: {recommended_task['name']}")
            print(f"Priority: {recommended_task['priority'].upper()}")
            print(f"Score: {recommended_score}")

            print("Reasons:")

            for reasons in reasons:
                print(f"- {reasons}")

            print()  

        else:
            print()
            print("GIDEON FOUND MULTIPLE RECOMMENDATIONS.")
            print(f"These tasks share the highest score of {recommended_score}:")

            for number, task in enumerate(recommended_tasks, start=1):
                reasons = explain_recommendation(task)

                print(f"{number}. {task['name']}")
                print(f"    Priority: {task['priority'].upper()}")
                print(f"    Deadline: {get_due_status(task['due_date'])}")
                print(f"    Score: {recommended_score}")
                print("    Reasons:")

                for reason in reasons:
                    print(f"    - {reason}")

                print()

            print("These tasks currently have equal urgency based on the available information")
            print()

    else:
        print("I don't understand that command yet.")


