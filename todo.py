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
