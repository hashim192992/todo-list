# To-Do List (Python) - Unit 3 Project

A small command-line to-do list written in Python.
You can add tasks, mark them as done and show the list. The project was built as the
**Unit 3 "From Issue to Release"** homework: every change goes through an issue, a branch,
commits, a pull request with a partner review, a merge and a tagged release.

**Current version:** `v0.1.0`

---

## Table of contents

- [Features](#features)
- [Requirements](#requirements)
- [How to run](#how-to-run)
- [Example session](#example-session)
- [Project structure](#project-structure)
- [Functions](#functions)
- [Input validation](#input-validation)
- [Running the tests](#running-the-tests)
- [Development workflow](#development-workflow)
- [Release history](#release-history)
- [Known limitations](#known-limitations)

---

## Features

- Add a task with a title.
- Mark a task as done by its number.
- Show all tasks with their status (`[ ]` open, `[x]` done).
- Friendly error messages instead of crashes:
  - an empty task title is rejected;
  - a task number that does not exist is rejected;
  - a non-number typed as a task number is asked again.
- Unit tests for every core function.

## Requirements

- Python 3.8 or newer.
- No external packages. Only the Python standard library is used.

## How to run

1. Download or clone the repository:

   ```
   git clone https://github.com/hashim192992/todo-list.git
   cd todo-list
   ```

2. Start the program:

   ```
   python todo.py
   ```

3. Choose an option from the menu:

   | Option | What it does |
   |--------|--------------|
   | `1` | Add a task (you type the title) |
   | `2` | Complete a task (you type its number) |
   | `3` | Show all tasks |
   | `0` | Exit |

## Example session

```
=== To-Do List ===

1) Add task  2) Complete task  3) Show tasks  0) Exit
Choose: 1
Task title: Study Python

1) Add task  2) Complete task  3) Show tasks  0) Exit
Choose: 1
Task title: Buy milk

1) Add task  2) Complete task  3) Show tasks  0) Exit
Choose: 3
1. [ ] Study Python
2. [ ] Buy milk

1) Add task  2) Complete task  3) Show tasks  0) Exit
Choose: 2
Task number: 1

1) Add task  2) Complete task  3) Show tasks  0) Exit
Choose: 3
1. [x] Study Python
2. [ ] Buy milk

1) Add task  2) Complete task  3) Show tasks  0) Exit
Choose: 2
Task number: 9
Error: Task 9 does not exist.
```

## Project structure

```
todo-list/
├── todo.py          # the program: core functions and the menu
├── test_todo.py     # unit tests
├── README.md        # this file
└── .gitignore       # files Git should ignore (Python template)
```

## Functions

| Function | Description |
|----------|-------------|
| `add_task(tasks, title)` | Adds a task to the list and returns it. Removes extra spaces around the title. Raises `ValueError` if the title is empty. |
| `complete_task(tasks, number)` | Marks task `number` (starting at 1) as done and returns it. Raises `ValueError` if the task does not exist. |
| `format_tasks(tasks)` | Returns the list as printable text, or `No tasks yet.` when it is empty. |
| `read_number(prompt)` | Asks the user for a whole number and asks again until the input is valid. |
| `main()` | Shows the menu and connects the user's choices to the functions above. |

A task is a dictionary: `{"title": "Study Python", "done": False}`.

## Input validation

| Situation | What the program does |
|-----------|-----------------------|
| Empty (or spaces-only) title | Prints `Error: Task title cannot be empty.` and keeps running |
| Task number that does not exist (`0`, negative, or too large) | Prints `Error: Task N does not exist.` and keeps running |
| Text instead of a task number | Prints `Please enter a valid number.` and asks again |
| Unknown menu option | Prints `Invalid choice.` |

The functions raise `ValueError` instead of returning `None` or a wrong value.
This makes problems visible to the caller, and `main()` catches the error and shows
a clear message to the user.

## Running the tests

```
python -m unittest -v
```

The tests cover:

- adding a task;
- rejecting an empty title;
- completing a task;
- rejecting a task number that does not exist;
- formatting the list (empty and non-empty).

## Development workflow

This project follows the Unit 3 workflow:

1. **Issue:** [#1](../../issues/1) describes the problem and the acceptance check.
2. **Branch:** `feature/1-validate-input`, created from the recorded baseline commit.
3. **Commits:** small commits that mention the issue number (`#1`).
4. **Pull request:** [#2](../../pull/2) with a description of what changed and how to test it.
5. **Review:** a partner reviews the changed lines and approves the pull request.
6. **Merge and conflict:** a README conflict was resolved by combining both versions of the title.
7. **Release:** the tag `v0.1.0` marks the merged result on `main`.

## Release history

### v0.1.0 - First release

**Features**
- Command-line to-do list: add tasks, complete tasks, show the list.

**Fixed**
- Empty task titles are rejected (#1).
- A missing task number no longer crashes the program (#1).
- Non-number input is asked again (#1).

**Tests**
- Added unit tests (`test_todo.py`).

## Known limitations

- Tasks are kept in memory only. They are lost when the program exits.
- Tasks cannot be edited or deleted yet.

Ideas for future versions: saving tasks to a file, deleting tasks, and due dates.
