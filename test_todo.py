import unittest
from datetime import date

from todo import add_task, complete_task, count_overdue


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

    def test_count_overdue(self):
        today = date(2026, 12, 8)
        tasks = []
        add_task(tasks, "昨日まで", due=date(2026, 12, 7))
        add_task(tasks, "今日まで", due=date(2026, 12, 8))
        add_task(tasks, "期限なし")
        add_task(tasks, "終わった", due=date(2026, 12, 1))
        complete_task(tasks, "終わった")
        self.assertEqual(count_overdue(tasks, today), 2)


if __name__ == "__main__":
    unittest.main()
