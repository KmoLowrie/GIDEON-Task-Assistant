from recommendations import calculate_task_score, recommend_task
from datetime import date, timedelta

def test_completed_task_not_scored():
    task = {
        "name": "Finish Python lesson",
        "priority": "high",
        "status": "Completed",
        "due_date": ""
    }

    result = calculate_task_score(task)

    assert result is None

def test_high_priority_scores_higher():
    high_task = {
        "name": "High priority task",
        "priority": "high",
        "status": "active",
        "due_date": ""
    }

    low_task = {
        "name": "Low priority task",
        "priority": "low",
        "status": "active",
        "due_date": ""
    }

    high_score = calculate_task_score(high_task)
    low_score = calculate_task_score(low_task)

    assert high_score > low_score

def test_overdue_task_scores_higher():
    yesterday = date.today() - timedelta(days=1)

    overdue_task = {
        "name": "Overdue task",
        "priority": "high",
        "status": "active",
        "due_date": yesterday.isoformat()
    }

    no_deadline_task = {
        "name": "No deadline task",
        "priority": "high",
        "status": "active",
        "due_date": ""
    }

    overdue_score = calculate_task_score(overdue_task)
    no_deadline_score = calculate_task_score(no_deadline_task)

    assert overdue_score > no_deadline_score

def test_completed_task_not_recommended():
    tasks = [
        {
            "name": "Completed important task",
            "priority": "high",
            "status": "Completed",
            "due_date": ""
        },
        {
            "name": "Active task",
            "priority": "low",
            "status": "active",
            "due_date": ""
        }
    ]

    recommended_task, score = recommend_task(tasks)

    assert len(recommended_task) == 1
    assert recommended_task[0]["name"] == "Active task"

def test_highest_scoring_task_recommended():
    tasks = [
        {
            "name": "Low priority task",
            "priority": "low",
            "status": "active",
            "due_date": ""
        },
        {
            "name": "High priority task",
            "priority": "high",
            "status": "active",
            "due_date": ""
        },
        {
            "name": "Medium priority task",
            "priority": "medium",
            "status": "active",
            "due_date": ""
        }
    ]

    recommended_tasks, highest_score = recommend_task(tasks)

    assert len(recommended_tasks) == 1
    assert recommended_tasks[0]["name"] == "High priority task"

    assert highest_score == calculate_task_score(tasks[1])

def test_equal_scoring_tasks():
    tasks = [
        {
            "name": "Continue Python",
            "priority": "high",
            "status": "active",
            "due_date": ""
        },
        {
            "name": "Work on GIDEON",
            "priority": "high",
            "status": "active",
            "due_date": ""
        },
        {
            "name": "Organize Files",
            "priority": "low",
            "status": "active",
            "due_date": ""
        }
    ]

    recommended_tasks, highest_score = recommend_task(tasks)

    assert len(recommended_tasks) == 2

    recommended_names = [
        task["name"] for task in recommended_tasks
    ]

    assert "Continue Python" in recommended_names
    assert "Work on GIDEON" in recommended_names
    assert "Organize Files" not in recommended_names

    assert highest_score == calculate_task_score(tasks[0])