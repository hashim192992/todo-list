"""Simple to-do list - a small command-line program."""


def add_task(tasks, title):
    """Add a new task and return it. Raise ValueError if the title is empty."""
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")
    task = {"title": title, "done": False}
    tasks.append(task)
    return task


def complete_task(tasks, number):
    """Mark task number (starting at 1) as done. Raise ValueError if it does not exist."""
    if number < 1 or number > len(tasks):
        raise ValueError(f"Task {number} does not exist.")
    tasks[number - 1]["done"] = True
    return tasks[number - 1]


def format_tasks(tasks):
    """Return the task list as a printable string."""
    if not tasks:
        return "No tasks yet."
    lines = []
    for i, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        lines.append(f"{i}. [{mark}] {task['title']}")
    return "\n".join(lines)


def read_number(prompt):
    """Ask the user for a whole number until a valid one is entered."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    tasks = []
    print("=== To-Do List ===")
    while True:
        print("\n1) Add task  2) Complete task  3) Show tasks  0) Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        try:
            if choice == "1":
                add_task(tasks, input("Task title: "))
            elif choice == "2":
                complete_task(tasks, read_number("Task number: "))
            elif choice == "3":
                print(format_tasks(tasks))
            else:
                print("Invalid choice.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
