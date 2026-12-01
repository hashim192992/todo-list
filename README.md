# To-Do List (Python)

A simple to-do list that runs in the terminal.
You can add tasks, mark them as done, and see your list.

## What can it do?

- Add a task
- Mark a task as done
- Show all tasks (`[ ]` = not done, `[x]` = done)
- Show a clear error message instead of crashing when you type something wrong

## How to run

You need Python 3 installed. Then run:

```
python todo.py
```

Pick an option from the menu:

| Option | What it does |
|--------|--------------|
| `1` | Add a task |
| `2` | Mark a task as done |
| `3` | Show all tasks |
| `0` | Exit |

## Example

```
1) Add task  2) Complete task  3) Show tasks  0) Exit
Choose: 1
Task title: Study Python

Choose: 3
1. [ ] Study Python

Choose: 2
Task number: 1

Choose: 3
1. [x] Study Python
```

## Files

- `todo.py` - the program
- `test_todo.py` - tests that check the program works

## Run the tests

```
python -m unittest -v
```

## What happens if I type something wrong?

- Empty task title: `Error: Task title cannot be empty.`
- A task number that does not exist: `Error: Task 9 does not exist.`
- Letters instead of a number: `Please enter a valid number.`

## Version

`v0.1.0` - first release.

Note: tasks are only kept while the program is running. When you close it, they are gone.
