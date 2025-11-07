import argparse
import json
from datetime import datetime


class Tasks:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1
        self.load_tasks()

    def load_tasks(self):
        try:
            try:
                with open("tasks.json", "r", encoding="utf-8") as file:
                    data = json.load(file)
                    self.tasks = data["tasks"]
                    self.next_id = data["next_id"]

            except json.JSONDecodeError:
                self.tasks = {}
                self.next_id = 1
                self.save_tasks()

        except FileNotFoundError:
            self.tasks = {}
            self.next_id = 1
            self.save_tasks()

    def save_tasks(self):
        data = {"tasks": self.tasks, "next_id": self.next_id}

        with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def list_tasks(self, status=None):
        found = False
        for k, v in self.tasks.items():
            if status is None or v.get("status") == status:
                found = True
                print(f"{k}: {v.get('description','')}")
        if not found:
            print("No tasks found.")

    def add_task(self, description):
        new_task = {
            "id": self.next_id,
            "description": description,
            "status": "todo",
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "updated_at": None,
        }
        self.tasks[str(self.next_id)] = new_task
        self.next_id += 1
        self.save_tasks()

        return new_task["id"]

    def update_task(self, id, description):
        current_task = self.tasks[str(id)]
        current_task["description"] = description
        current_task["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.save_tasks()

        return id

    def delete_task(self, id):
        del self.tasks[str(id)]

        self.save_tasks()

    def mark_in_progress(self, id):
        self.tasks[str(id)]["status"] = "in-progress"

        self.save_tasks()

    def mark_done(self, id):
        self.tasks[str(id)]["status"] = "done"

        self.save_tasks()


def setup_parser():
    parser = argparse.ArgumentParser(description="Task Manager")
    subparsers = parser.add_subparsers(dest="command", help="Command")

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("task", type=str, help="Task descrption")

    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("index", type=int, help="Task index")
    update_parser.add_argument("task", type=str, help="Task description")

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("index", type=int, help="Task index")

    mark_in_progress = subparsers.add_parser(
        "mark-in-progress", help="Mark a task in progress"
    )
    mark_in_progress.add_argument("index", type=int, help="Task index")

    mark_done = subparsers.add_parser("mark-done", help="Mark task as done")
    mark_done.add_argument("index", type=int, help="Task index")

    show_list = subparsers.add_parser("list", help="Show list")
    show_list.add_argument(
        "status",
        nargs="?",
        type=str,
        help="Show list by status",
        choices=["done", "todo", "in-progress"],
    )

    return parser


def main():
    parser = setup_parser()
    args = parser.parse_args()
    tasks = Tasks()

    if args.command == "add":
        task_id = tasks.add_task(args.task)
        print(f"Task added succesfully! (Id: {task_id})")
    elif args.command == "list":
        tasks.list_tasks(args.status)
    elif args.command == "update":
        task_id = tasks.update_task(args.index, args.task)
        print(f"Updating task with Id: {task_id}")
    elif args.command == "delete":
        tasks.delete_task(args.index)
    elif args.command == "mark-in-progress":
        tasks.mark_in_progress(args.index)
    elif args.command == "mark-done":
        tasks.mark_done(args.index)


if __name__ == "__main__":
    main()
