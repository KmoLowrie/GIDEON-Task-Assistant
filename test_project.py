import pytest
from project import complete_task, create_task, get_task_recommendations
import storage
import project


def test_task_storage(tmp_path, monkeypatch):
    test_file = tmp_path / "tasks.json"

    monkeypatch.setattr(storage, "TASK_FILE", test_file)

    task = create_task(
        "Test JSON Storage",
        "high",
        "Programming",
        ""
    )

    tasks = [task]

    storage.save_tasks(tasks)
    loaded_tasks = storage.load_tasks()

    assert loaded_tasks == tasks
    assert test_file.exists()


def test_create_task():
    task = create_task(
        "Finish CS50P",
        "high",
        "Programming",
        "2026-12-19"
    )

    assert task["name"] == "Finish CS50P"
    assert task["priority"] == "high"
    assert task["category"] == "Programming"
    assert task["due_date"] == "2026-12-19"
    assert task["status"] == "active"
    assert "id" in task
    assert "created" in task

def test_invalid_name():
    with pytest.raises(ValueError):
        create_task("", "high", "Programming", "2026-12-19")


def test_invalid_priority():
    with pytest.raises(ValueError):
        create_task("Finish CS50P", "urgent", "Programming", "2026-12-19")

def test_invalid_due_date():
    with pytest.raises(ValueError):
        create_task(
            "Finish CS50P",
            "high",
            "Programming",
            "2026-02-30"
        )

def test_confirm_task_completion():
    task = create_task(
        "Finish CS50P",
        "high",
        "Programming",
        "2026-12-19"
    )

    tasks = [task]

    result = complete_task(tasks, task["id"])

    assert result["status"] == "Completed"
    assert tasks[0]["status"] == "Completed"


def test_unknown_task_id():
    tasks = [
        create_task("Finish CS50P", "high", "Programming", "2026-12-19")
    ]
    with pytest.raises(ValueError):
        complete_task(tasks, "non-existent-id")


def test_recommend_high_score():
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
        }
    ]

    recommendations = get_task_recommendations(tasks)

    assert len(recommendations) == 1
    assert recommendations[0]["name"] == "High priority task"
    assert recommendations[0]["score"] == 3


def test_recommend_completed_task():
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

    recommendations = get_task_recommendations(tasks)

    assert len(recommendations) == 1
    assert recommendations[0]["name"] == "Active task"
    assert recommendations[0]["score"] == 1

def test_recommend_empty():
    recommendations = get_task_recommendations([])

    assert recommendations == []


def test_tied_recommendations():
    tasks = [
        {
            "name": "Study Python",
            "priority": "high",
            "status": "active",
            "due_date": ""
        },
        {
            "name": "Develop GIDEON",
            "priority": "high",
            "status": "active",
            "due_date": ""
        }
    ]

    recommendations = get_task_recommendations(tasks)

    assert len(recommendations) == 2
    assert all(task["score"] == 3 for task in recommendations)
    assert {task["name"] for task in recommendations} == {
        "Study Python",
        "Develop GIDEON"
    }


def test_add_task_save_failure(monkeypatch, capsys):
    inputs = iter([
        "2",
        "Test Failed Save",
        "high",
        "Programming",
        "",
        "5"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt="": next(inputs)
    )

    tasks = []

    monkeypatch.setattr(project, "load_tasks", lambda: tasks)

    def fake_save_tasks(tasks):
        raise OSError("Simulated disk error")

    monkeypatch.setattr(
        project,
        "save_tasks",
        fake_save_tasks
    )

    project.main()

    output = capsys.readouterr().out

    assert "Error saving task" in output
    assert len(tasks) == 0


def test_complete_task_save_failure(monkeypatch, capsys):
    task = create_task(
        "Test Completion Rollback",
        "high",
        "Programming",
        ""
    )

    tasks = [task]

    inputs = iter([
        "3",
        task["id"],
        "5"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt="": next(inputs)
    )

    monkeypatch.setattr(
        project,
        "load_tasks",
        lambda: tasks
    )

    def fake_save_tasks(task_list):
        raise OSError("Simulated disk failure")

    monkeypatch.setattr(
        project,
        "save_tasks",
        fake_save_tasks
    )

    project.main()

    output = capsys.readouterr().out

    assert "Error saving task completion" in output
    assert task["status"] == "active"


def test_atomic_save_failure(tmp_path, monkeypatch):
    import json
    import storage

    test_file = tmp_path / "tasks.json"

    original_tasks = [
        {"id": "123", "name": "Original Task", "status": "active"}
    ]

    test_file.write_text(
        json.dumps(original_tasks),
        encoding="utf-8"
    )

    monkeypatch.setattr(storage, "TASK_FILE", test_file)

    def failing_dump(tasks, file, indent=4):
        file.write('{"incomplete":')
        raise OSError("Simulated write failure")

    monkeypatch.setattr(storage.json, "dump", failing_dump)

    with pytest.raises(OSError):
        storage.save_tasks([
            {"id": "456", "name": "New Task", "status": "active"}
        ])

    saved_tasks = json.loads(
        test_file.read_text(encoding="utf-8")
    )

    assert saved_tasks == original_tasks
    assert list(tmp_path.glob("*.tmp")) == []
