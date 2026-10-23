from datetime import datetime, date

PRIORITY_WEIGHTS = {
    "high": 3,
    "medium": 2,
    "low": 1
}

DEADLINE_WEIGHTS = {
    "overdue": 5,
    "due today": 4,
    "due tomorrow": 3,
    "due soon": 2,
    "upcoming": 1,
    "no deadline": 0
}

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
    
def get_score_breakdown(task):
    status = task.get("status", "active").lower()

    if status == "completed":
        return None

    priority = task.get("priority", "unknown").lower()
    due_date = task.get("due_date", "")
    due_status = get_due_status(due_date).strip().lower()

    priority_points = PRIORITY_WEIGHTS.get(priority, 0)
    deadline_points = DEADLINE_WEIGHTS.get(due_status, 0)

    total_score = priority_points + deadline_points

    return {
        "priority": priority,
        "due_status": due_status,
        "priority_points": priority_points,
        "deadline_points": deadline_points,
        "total_score": total_score
    }



#Recommendation Engine

#Recommendation Function
def calculate_task_score(task):
    breakdown = get_score_breakdown(task)

    if breakdown is None:
        return None

    return breakdown["total_score"]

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
    breakdown = get_score_breakdown(task)

    if breakdown is None:
        return []

    reasons = []

    priority_points = breakdown["priority_points"]
    deadline_points = breakdown["deadline_points"]

    if priority_points > 0:
        priority = breakdown["priority"].capitalize()
        unit = "point" if priority_points == 1 else "points"

        reasons.append(
            f"{priority} priority: +{priority_points} {unit}."
        )

    if deadline_points > 0:
        due_status = breakdown["due_status"].title()
        unit = "point" if deadline_points == 1 else "points"

        reasons.append(
            f"{due_status}: +{deadline_points} {unit}."
        )

    reasons.append(
        f"Total recommendation score: {breakdown['total_score']}"
    )

    return reasons