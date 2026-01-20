#!/usr/bin/env python3
"""
Simple TODO list manager
"""
import json
import os
from datetime import datetime

TODO_FILE = "todos.json"


def load_todos():
    """Load todos from file"""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r') as f:
            return json.load(f)
    return []


def save_todos(todos):
    """Save todos to file"""
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)


def add_todo(description):
    """Add a new todo item"""
    todos = load_todos()
    todo = {
        'id': len(todos) + 1,
        'description': description,
        'completed': False,
        'created_at': datetime.now().isoformat()
    }
    todos.append(todo)
    save_todos(todos)
    print(f"Added todo #{todo['id']}: {description}")


def list_todos():
    """List all todos"""
    todos = load_todos()
    if not todos:
        print("No todos found!")
        return

    print("\nYour TODOs:")
    print("-" * 50)
    for todo in todos:
        status = "✓" if todo['completed'] else " "
        print(f"[{status}] #{todo['id']}: {todo['description']}")
    print("-" * 50)


def complete_todo(todo_id):
    """Mark a todo as completed"""
    todos = load_todos()
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = True
            save_todos(todos)
            print(f"Completed todo #{todo_id}")
            return
    print(f"Todo #{todo_id} not found!")


def delete_todo(todo_id):
    """Delete a todo item"""
    todos = load_todos()
    original_count = len(todos)
    todos = [todo for todo in todos if todo['id'] != todo_id]

    if len(todos) < original_count:
        save_todos(todos)
        print(f"Deleted todo #{todo_id}")
    else:
        print(f"Todo #{todo_id} not found!")


# TODO: Add ability to filter todos by completion status
# TODO: Add priority levels for todos


def main():
    """Main function"""
    import sys

    if len(sys.argv) < 2:
        print("Usage:")
        print("  todo.py add <description>  - Add a new todo")
        print("  todo.py list              - List all todos")
        print("  todo.py done <id>         - Mark todo as completed")
        print("  todo.py delete <id>       - Delete a todo")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Please provide a description")
            return
        description = " ".join(sys.argv[2:])
        add_todo(description)
    elif command == "list":
        list_todos()
    elif command == "done":
        if len(sys.argv) < 3:
            print("Please provide a todo ID")
            return
        try:
            todo_id = int(sys.argv[2])
            complete_todo(todo_id)
        except ValueError:
            print("Invalid todo ID")
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Please provide a todo ID")
            return
        try:
            todo_id = int(sys.argv[2])
            delete_todo(todo_id)
        except ValueError:
            print("Invalid todo ID")
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
