
import json
import uuid
from datetime import datetime
from pathlib import Path


TASK_DIR = Path("tasks")
TASK_DIR.mkdir(exist_ok=True)


def create_task(task_type, parameters=None):
    """Registra una nueva tarea."""
    task = {
        "id": str(uuid.uuid4()),
        "type": task_type,
        "parameters": parameters or {},
        "status": "pending",
        "created_at": datetime.now().isoformat(),
        "result": None,
        "error": None
    }

    save_task(task)
    return task


def save_task(task):
    """Guarda una tarea en formato JSON."""
    path = TASK_DIR / f"{task['id']}.json"

    with open(path, "w", encoding="utf-8") as file:
        json.dump(task, file, indent=4, ensure_ascii=False)


def get_task(task_id):
    """Recupera una tarea."""
    path = TASK_DIR / f"{task_id}.json"

    if not path.exists():
        raise FileNotFoundError(task_id)

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def update_task(task, status, result=None, error=None):
    """Actualiza el estado de una tarea."""
    task["status"] = status
    task["result"] = result
    task["error"] = error
    task["updated_at"] = datetime.now().isoformat()

    save_task(task)
    return task


def list_tasks():
    """Lista las tareas registradas."""
    tasks = []

    for path in TASK_DIR.glob("*.json"):
        with open(path, "r", encoding="utf-8") as file:
            tasks.append(json.load(file))

    return tasks
  
