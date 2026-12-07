def add_task(tasks, title, due=None):
    """タスクを追加する。due は期限（datetime.date）。なければ None。"""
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
    """期限を過ぎていて、まだ終わっていないタスクの数を返す。"""
    count = 0
    for task in tasks:
        if task["due"] is not None and task["due"] < today and not task["done"]:
            count += 1
    return count
