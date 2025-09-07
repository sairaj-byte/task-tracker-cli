import sys # For command-line arguments
import os # For file operations
import json # For JSON handling
from datetime import datetime # For timestamps

File_name = "tasks.json"

def load_tasks():
    if not os.path.exists(File_name):
        return []
    with open(File_name, 'r') as f:
        try: 
            return json.load(f)
        except json.JSONDecodeError:
            return []
        
def save_tasks(tasks):
    with open(File_name, "w") as f:
        json.dump(tasks, f, indent=2)

def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def add_task(description):
    tasks = load_tasks()
    task_id = 1 if not tasks else tasks[-1]["id"] + 1
    task = {
        "id": task_id,
        "description": description,
        "status": "todo",
        "createdAt": get_timestamp(),
        "updatedAt": get_timestamp()
}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task {task}")

def update_task(task_id, new_desc):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_desc
            task["updatedAt"] = get_timestamp()
            save_tasks(tasks)
            print(f"Task {task_id} updated.")
            return
    print("Task not found.")


def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [task for task in tasks if task["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print("Task not found.")
    else:
        save_tasks(new_tasks)
        print(f"Task {task_id} deleted.")

def mark_status(task_id, status):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = get_timestamp()
            save_tasks(tasks)
            print(f"Task {task_id} marked as {status}.")
            return
    print("Task not found.")

def list_tasks(filter_status=None):
    tasks = load_tasks()
    for task in tasks:
        if filter_status is None or task["status"] == filter_status:
            print(f"[{task['id']}] {task['description']} - {task['status']}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python task.py <command> [args...]")
        return
    
    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Usage: python task.py add \"description\"")
            return
        add_task(" ".join(sys.argv[2:]))

    elif command == "update":
        if len(sys.argv) < 4:
            print("Usage: python task.py update <id> \"new description\"")
            return
        update_task(int(sys.argv[2]), " ".join(sys.argv[3:]))

    elif command == "delete":
        if len(sys.argv) < 3:
            print("Usage: python task.py delete <id>")
            return
        delete_task(int(sys.argv[2]))

    elif command == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Usage: python task.py mark-in-progress <id>")
            return
        mark_status(int(sys.argv[2]), "in-progress")

    elif command == "mark-done":
        if len(sys.argv) < 3:
            print("Usage: python task.py mark-done <id>")
            return
        mark_status(int(sys.argv[2]), "done")

    elif command == "list":
        if len(sys.argv) == 2:
            list_tasks()
        else:
            status = sys.argv[2]
            if status in ["done", "todo", "in-progress"]:
                list_tasks(status)
            else:
                print("Invalid status. Use: done, todo, in-progress")

    else:
        print("Unknown command.")

if __name__ == "__main__":
    main()