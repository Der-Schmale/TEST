# TODO List Manager

A simple command-line TODO list manager written in Python.

## Features

- Add new TODO items
- List all TODO items
- Mark items as completed
- Delete TODO items

## Usage

```bash
# Add a new todo
python todo.py add "Buy groceries"

# List all todos
python todo.py list

# Mark a todo as completed
python todo.py done 1

# Delete a todo
python todo.py delete 1
```

## Data Storage

TODO items are stored in a `todos.json` file in the same directory.

## Future Enhancements

- Filter todos by completion status
- Add priority levels for todos
