import uuid
from datetime import datetime
from recommendations import recommend_task, explain_recommendation
from storage import load_tasks, save_tasks

def main():
    tasks = load_tasks()

    while True:
        print("\nGIDEON TASK INTELLIGENCE")
        print("-----------------------")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Get Recommendations")
        print("5. Exit")

        try:
            choice = input("\nSelect an option: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nShutting down GIDEON. Goodbye!")
            break

        if choice == "1":
            if not tasks:
                print("\nNo tasks found.")
            else:
                print(f"\nYou currently have {len(tasks)} tasks.")

                for task in tasks:
                    print(
                        f"\nID: {task['id']}"
                        f"\nTask: {task['name']}"
                        f"\nPriority: {task['priority']}"
                        f"\nStatus: {task['status']}"
                    )

        elif choice == "2":
            name = input("Task name: ").strip()
            priority = input("Priority (low/medium/high): ").strip()
            category = input("Category (optional): ").strip()
            due_date = input("Due date (YYYY-MM-DD, optional): ").strip()

            try:
                task = create_task(name, priority, category, due_date)
                tasks.append(task)

                try:
                    save_tasks(tasks)
                except OSError as exc:
                    tasks.pop()
                    print(f"\nError saving task: {exc}")
                else:
                    print(f"\nTask '{task['name']}' added successfully.")

            except ValueError as exc:
                print(f"\nError: {exc}")

        elif choice == "3":
            if not tasks:
                print("\nNo tasks found to complete.")
            else:
                task_id = input("Enter the task ID to complete: ").strip()
                try:
                    task = next(
                        (item for item in tasks if item["id"] == task_id),
                        None,
                    )
                    if task is None:
                        raise ValueError("Task ID not found.")

                    original_status = task.get("status", "active")
                    complete_task(tasks, task_id)
                    try:
                        save_tasks(tasks)
                    except OSError as exc:
                        task["status"] = original_status
                        print(f"\nError saving task completion: {exc}")
                    else:
                        print(f"\nTask '{task['name']}' completed successfully.")
                except ValueError as exc:
                    print(f"\nError: {exc}")

        elif choice == "4":
            if not tasks:
                print("\nNo tasks available for recommendations.")
            else:
                recommendations = get_task_recommendations(tasks)
                if not recommendations:
                    print("\nNo active tasks available for recommendations.")
                else:
                    print("\nRecommended tasks:")
                    for recommendation in recommendations:
                        print(f"- {recommendation['name']} (Score: {recommendation['score']})")
                        for reason in recommendation["reasons"]:
                            print(f"  • {reason}")

        elif choice == "5":
            print("Shutting down GIDEON. Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


def create_task(name, priority, category, due_date):
    # Validate the task name
    name = name.strip()
    if not name:
        raise ValueError("Task name cannot be empty.")

    # Validate priority
    priority = priority.strip().lower()

    if priority not in ("low", "medium", "high"):
        raise ValueError("Invalid priority.")

    # Handle optional category
    category = category.strip()

    if not category:
        category = "Uncategorized"

    # Validate the due date
    due_date = due_date.strip()
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            raise ValueError(
                "Invalid due date. Please use YYYY-MM-DD."
            )

    # Build the task dictionary
    task = {
        "id": str(uuid.uuid4()),
        "name": name,
        "priority": priority,
        "category": category,
        "due_date": due_date,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "active",
    }

    # Return the completed task
    return task


def complete_task(tasks, task_id):
    active_tasks = [
        task for task in tasks
        if task.get("status", "active").lower() != "completed"
    ]
    if not active_tasks:
        print("\nNo active tasks available to complete.")

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "Completed"
            return task
    raise ValueError("Task ID not found.")


def get_task_recommendations(tasks):
    recommended_tasks, highest_score = recommend_task(tasks)

    recommendations = []

    for task in recommended_tasks:
        explanation = explain_recommendation(task)

        recommendation = {
            "name": task["name"],
            "score": highest_score,
            "reasons": explanation
        }

        recommendations.append(recommendation)

    return recommendations



if __name__ == "__main__":
    main()