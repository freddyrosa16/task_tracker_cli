from load_tasks import load_tasks

def listing(file_path, arg):
    list_status = []
    tasks = load_tasks(file_path)
    if len(arg) == 1:
        return tasks
    else:
        for task in tasks:
            if task['status'] == 'Done':
                list_status.append(task)
                return list_status
            elif task['status'] == 'In Progress':
                list_status.append(task)
                return list_status
            elif task['status'] == 'Todo':
                list_status.append(task)
                return list_status
