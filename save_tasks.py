import json

def save_tasks(file_path):
    with open(file_path, 'w') as file:
        json.dumps(file)
