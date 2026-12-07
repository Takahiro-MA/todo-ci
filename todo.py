from datetime import date


def add_task(tasks, title, due=None):
    """タスクを追加する。期限を省略したら今日にする。"""
    if due is None:
        due = date.today()
    tasks.append({"title": title, "due": due, "done": False})
    return tasks


def complete_task(tasks, title):
    """タイトルが一致するタスクを完了にする。見つかれば True を返す。"""
    for task in tasks:
        if task["title"] == title:
            task["done"] = True
            return True
    return False


def count_overdue(tasks, today):
    """期限切れのタスクの数を返す。"""
    count = 0
    for task in tasks:
        if task["due"] and task["due"] <= today:
            count += 1
    return count
