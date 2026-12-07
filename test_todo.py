import unittest

from todo import add_task, complete_task


class TestTodo(unittest.TestCase):
    def test_add_task_without_due(self):
        tasks = add_task([], "牛乳を買う")
        self.assertEqual(tasks[0]["due"], None)
        self.assertFalse(tasks[0]["done"])

    def test_complete_task(self):
        tasks = add_task([], "牛乳を買う")
        self.assertTrue(complete_task(tasks, "牛乳を買う"))
        self.assertTrue(tasks[0]["done"])

    def test_complete_unknown_task(self):
        self.assertFalse(complete_task([], "存在しない"))


if __name__ == "__main__":
    unittest.main()
