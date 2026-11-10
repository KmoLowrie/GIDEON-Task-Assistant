#GIDEON v0.1 - Base functionality = Creating the base functionality of GIDEON, including a command-line interface and basic commands
#GIDEON v0.2 - Task Storage = Adding task storage and management functionality to GIDEON
#GIDEON v0.3 - Task Engine = Adding task storage memory to GIDEON, allowing it to remember tasks between sessions
#GIDEON core v0.4 - Context Engine = Adding a context engine to GIDEON, allowing it to remember the context of the conversation and provide more relevant responses.
#GIDEON v0.5 - Recommendation Engine - Giving a recommendation score and explaining WHY it is recommended rather than provieding an unexplained score. Also adding a deleted task history archive.

#Global Data
from storage import load_tasks, save_tasks
import json
import uuid     #Universial Unique Identifier
from pathlib import Path
from datetime import datetime, date
from unicodedata import category
from recommendations import (
    calculate_task_score,
    recommend_task,
    explain_recommendation,
    get_due_status
)

tasks = load_tasks()

print("GIDEON System")
print("Guided Intelligence for Decision, Execution & Operational Network")
print()

user_name = input("What is your name? ")

print()
print(f"Welcome, {user_name}!")
print("GIDEON core v0.4 initialized...")
print()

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
    try:
        save_tasks(tasks)
    except OSError as exc:
        tasks.remove(task)
        print(f"Error saving tasks: {exc}")
        return

    print(f"\nTask '{task_name}' added successfully.")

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

#Complete Task Function:
def complete_task():
    if len(tasks) == 0:
        print("You currently have no tasks available.")
        return

    show_tasks(tasks)

    try:
        task_number = int(input("Which task number did you complete? "))

        if 1 <= task_number <= len(tasks):
            completed_task = tasks[task_number - 1]
            completed_task["status"] = "Completed"

            save_tasks(tasks)

            print(f"Task completed: {completed_task['name']}")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid task number.")

#Delete Task Function:
def delete_task():
    if len(tasks) == 0:
        print("You currently have no tasks available.")
        return

    show_tasks(tasks)

    try:
        task_number = int(input("Which task number would you like to delete? "))

        if 1 <= task_number <= len(tasks):
            index = task_number - 1
            deleted_task = tasks.pop(index)

            try:
                save_tasks(tasks)
            except OSError as exc:
                tasks.insert(index, deleted_task)
                print(f"Error deleting task: {exc}")
                return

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
        show_tasks(tasks)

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
        recommended_tasks, recommended_score = recommend_task(tasks)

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


