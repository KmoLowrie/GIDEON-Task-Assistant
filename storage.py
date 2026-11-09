import json
import uuid
from pathlib import Path
import os
import tempfile

TASK_FILE = Path(__file__).resolve().parent / "tasks.json"


def save_tasks(tasks):
    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=TASK_FILE.parent,
            suffix=".tmp",
            delete=False
        ) as file:
            temporary_path = Path(file.name)
            json.dump(tasks, file, indent=4)

        os.replace(temporary_path, TASK_FILE)

    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)

    with open(TASK_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def load_tasks():
    """Load tasks from the JSON file."""

    try:
        with open(TASK_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            print("Warning: Invalid task data.")
            return []

        if not all(isinstance(task, dict) for task in tasks):
            print("Warning: Invalid task records.")
            return []

        changed = False

        for task in tasks:
            if "id" not in task:
                task["id"] = str(uuid.uuid4())
                changed = True

        if changed:
            save_tasks(tasks)

        return tasks

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Warning: Task memory file was corrupted.")
        return []