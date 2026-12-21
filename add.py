import datetime
from load_tasks import load_tasks
from save_tasks import save_tasks

def add(file_path, description):
    tasks = load_tasks(file_path)

    max_number = float("-inf")
    if tasks == []:
        new_id = 1
    else:
        for task in tasks:
            if task['id'] > max_number:
                max_number = task['id']
        new_id = max_number + 1

    task_description = description
    status = 'todo'
    createdAt = datetime.datetime.now().isoformat()
    updatedAt = datetime.datetime.now().isoformat()

    new_task = {
            'id': new_id,
            'description': task_description,
            'status': status,
            'createdAt': createdAt,
            'updatedAt': updatedAt,
            }
    tasks.append(new_task)
    save_tasks(file_path, tasks)
    return tasks
