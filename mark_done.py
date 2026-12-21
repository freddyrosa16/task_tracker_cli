import datetime
from load_tasks import load_tasks
from save_tasks import save_tasks

def mark_done(file_path, arg):
    tasks = load_tasks(file_path)
    for task in tasks:
        if int(task['id']) == int(arg):
            task['status'] = 'done'
            task['updatedAt'] = datetime.datetime.now().isoformat()
    save_tasks(file_path, tasks)
    return tasks
