from datetime import date
 
PRIORITES = ("basse", "normale", "haute")
 
 
def add_task(tasks, title, priority="normale"):
    """Ajoute une tâche à la liste et la retourne."""
    if not title.strip():
        raise ValueError("Le titre ne peut pas être vide")
    if priority not in PRIORITES:
        raise ValueError("Priorité invalide")
    new_id = max((t["id"] for t in tasks), default=0) + 1
    task = {
        "id": new_id,
        "title": title.strip(),
        "priority": priority,
        "done": False,
        "created": date.today().isoformat(),
    }
    tasks.append(task)
    return task
 
 
def list_tasks(tasks, only_pending=False):
    """Retourne les tâches, éventuellement seulement celles à faire."""
    if only_pending:
        return [t for t in tasks if not t["done"]]
    return list(tasks)
 
 
def complete_task(tasks, task_id):
    """Mark a task as completed and return it."""
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            return t

    raise KeyError(f"Tâche {task_id} introuvable")
 
 
def delete_task(tasks, task_id):
    """Delete a task and return it."""
    for t in tasks:
        if t["id"] == task_id:
            tasks.remove(t)
            return t

    raise KeyError(f"Tâche {task_id} introuvable")
 
 
def search_tasks(tasks, keyword):
    """Find tasks by title, ignoring uppercase/lowercase."""
    kw = keyword.lower()
    return [
        t for t in tasks
        if kw in t["title"].lower()
    ]

 
 
def stats(tasks):
    """Return task statistics."""
    done = sum(1 for t in tasks if t["done"])

    return {
        "total": len(tasks),
        "done": done,
        "pending": len(tasks) - done
    }
