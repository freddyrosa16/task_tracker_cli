import datetime
from save_tasks import save_tasks

def add(file_path, description):
    
    new_id = 
    task_description = description
    status = 'Todo'
    createdAt = datetime.datetime.now().isoformat()
    updatedAt = datetime.datetime.now().isoformat()
    
    new_task = {
            'id' = new_id,
            'description' = task_description,
            'status' = status,
            'createdAt' = createdAt,
            'updatedAt' = updatedAt,
            }
    file_path.append(new_task)
    save_tasks(file_path)
