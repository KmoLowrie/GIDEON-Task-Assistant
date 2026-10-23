from datetime import datetime, date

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
def recommend_task(tasks):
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

    