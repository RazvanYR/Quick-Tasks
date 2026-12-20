"""Command-line interface for QuickTasks."""

import argparse
import sys

from .storage import default_data_path, load_tasks, save_tasks


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="quicktasks",
        description="A small, local task manager. Your tasks stay on your device.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a task")
    add_parser.add_argument("title", help="Task description")

    subparsers.add_parser("list", help="List all tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task as complete")
    done_parser.add_argument("task_id", type=int, help="Task ID")

    remove_parser = subparsers.add_parser("remove", help="Remove a task")
    remove_parser.add_argument("task_id", type=int, help="Task ID")

    return parser


def run(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    path = default_data_path()

    try:
        tasks = load_tasks(path)

        if args.command == "add":
            title = args.title.strip()
            if not title:
                parser.error("task title cannot be empty")
            next_id = max((task["id"] for task in tasks), default=0) + 1
            tasks.append({"id": next_id, "title": title, "done": False})
            save_tasks(path, tasks)
            print(f"Added task #{next_id}: {title}")

        elif args.command == "list":
            if not tasks:
                print("No tasks yet. Add one with: quicktasks add \"My task\"")
            else:
                for task in tasks:
                    marker = "x" if task["done"] else " "
                    print(f"[{marker}] #{task['id']} {task['title']}")

        elif args.command == "done":
            task = next((item for item in tasks if item["id"] == args.task_id), None)
            if task is None:
                print(f"Task #{args.task_id} was not found.", file=sys.stderr)
                return 1
            task["done"] = True
            save_tasks(path, tasks)
            print(f"Completed task #{args.task_id}.")

        elif args.command == "remove":
            remaining = [item for item in tasks if item["id"] != args.task_id]
            if len(remaining) == len(tasks):
                print(f"Task #{args.task_id} was not found.", file=sys.stderr)
                return 1
            save_tasks(path, remaining)
            print(f"Removed task #{args.task_id}.")

        return 0
    except (OSError, ValueError) as exc:
        print(f"quicktasks: {exc}", file=sys.stderr)
        return 1


def main() -> None:
    raise SystemExit(run())
