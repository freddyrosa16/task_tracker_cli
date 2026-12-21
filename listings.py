from load_tasks import load_tasks

def listing(file_path, arg):
    list_status = []
    tasks = load_tasks(file_path)
    if len(arg) == 1 and arg[0] == 'list':
        return tasks
    for task in tasks:
        if task['status'] == arg[1]:
            list_status.append(task)
    return list_status
