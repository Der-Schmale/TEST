# Python Games & Utilities

A collection of simple Python applications including a TODO list manager and a classic Pong game.

## Applications

### 1. TODO List Manager

A simple command-line TODO list manager written in Python.

#### Features

- Add new TODO items
- List all TODO items
- Mark items as completed
- Delete TODO items

#### Usage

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

#### Data Storage

TODO items are stored in a `todos.json` file in the same directory.

#### Future Enhancements

- Filter todos by completion status
- Add priority levels for todos

### 2. Pong Game

A classic two-player Pong game with AI opponent built using Pygame.

#### Features

- Player vs AI gameplay
- Smooth paddle and ball physics
- Collision detection and scoring
- Pause and restart functionality
- Simple AI opponent that follows the ball

#### Controls

- **W** or **Up Arrow**: Move paddle up
- **S** or **Down Arrow**: Move paddle down
- **SPACE**: Pause/Resume game
- **R**: Restart game
- **ESC**: Quit game

#### Installation

Before running the game, install the required dependencies:

```bash
pip install -r requirements.txt
```

#### Usage

```bash
python pong.py
```

## Requirements

- Python 3.7+
- pygame (for Pong game only)
