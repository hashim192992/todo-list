import unittest

from todo import add_task, complete_task, format_tasks


class TestTodo(unittest.TestCase):
    def test_add_task(self):
        tasks = []
        add_task(tasks, "Study")
        self.assertEqual(tasks, [{"title": "Study", "done": False}])

    def test_add_empty_task(self):
        with self.assertRaises(ValueError):
            add_task([], "   ")

    def test_complete_task(self):
        tasks = []
        add_task(tasks, "Study")
        complete_task(tasks, 1)
        self.assertTrue(tasks[0]["done"])

    def test_complete_missing_task(self):
        with self.assertRaises(ValueError):
            complete_task([], 1)

    def test_format_tasks(self):
        tasks = []
        add_task(tasks, "Study")
        complete_task(tasks, 1)
        self.assertEqual(format_tasks(tasks), "1. [x] Study")
        self.assertEqual(format_tasks([]), "No tasks yet.")


if __name__ == "__main__":
    unittest.main()
