import argparse
import json

def new(tasks, name, description, priority, status):
    if not name in tasks:
        tasks[name] = {"description": description, "priority": priority, "status": status}
        with open('tasks.json', 'w') as file:
            json.dump(tasks, file, indent=3)
    else:
        print(f'Task "{name}" already exists. Task not saved.')

def edit(tasks, name, description, priority, status):
    new_description = description if description is not None else tasks.get(name, {}).get("description", "")
    new_priority = priority if priority is not None else tasks.get(name, {}).get("priority", 1)
    new_status = status if status is not None else tasks.get(name, {}).get("status", "Not Started")
    tasks[name] = {"description": new_description, "priority": new_priority, "status": new_status}
    confirm=input(f'Editing task: {name}, Description: {new_description}, Priority: {new_priority}, Status: {new_status}. Type Y and Enter to save changes. ')
    if confirm.lower() == 'y':
        with open('tasks.json', 'w') as file:
            json.dump(tasks, file, indent=3)
    else:
        print('Changes not saved.')

def complete(tasks, name):
    tasks[name]["status"] = "Complete"
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent=3)

def delete(tasks, name):
    if name in tasks:
        del tasks[name]
        with open('tasks.json', 'w') as file:
            json.dump(tasks, file, indent=3)
    else:
        print(f'Task "{name}" not found.')

def list(tasks, name=None):
    if name:
        task = tasks.get(name)
        if task:
            print(f'Task: {name}, Description: {task["description"]}, Priority: {task["priority"]}, Status: {task["status"]}')
        else:
            print(f'Task "{name}" not found.')
    else:
        for name, details in tasks.items():
            print(f'Task: {name}, Description: {details["description"]}, Priority: {details["priority"]}, Status: {details["status"]}')

def main():
    try:
        with open('tasks.json', 'r') as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        tasks = {}

    parser = argparse.ArgumentParser(description='A task management system made in Python. Created by VKN.')
    meg = parser.add_mutually_exclusive_group()
    meg.add_argument('--new', help='Create a new task', action="store_true")
    meg.add_argument('--edit', help='Edit an existing task', action="store_true")
    meg.add_argument('--complete','-c', help='Mark task as complete', action="store_true")
    meg.add_argument('--delete','-dl', help='Delete a task', action="store_true")
    meg.add_argument('--list', help='List all tasks', action="store_true")
    parser.add_argument('-n','--name', type=str, help='Task Name')
    parser.add_argument('-d','--description', type=str, help='Task Description')
    parser.add_argument('-p','--priority', type=int, help='Task Priority')
    parser.add_argument('-s','--status', type=str, help='Task Status')

    args = parser.parse_args()
    if args.new:
        new(tasks, args.name, args.description, args.priority, args.status)
    elif args.edit:
        edit(tasks, args.name, args.description, args.priority, args.status)
    elif args.complete:
        complete(tasks, args.name)
    elif args.delete:
        delete(tasks, args.name)
    elif args.list:
        list(tasks, args.name)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()