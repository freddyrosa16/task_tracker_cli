import sys
from add import add
import mark_in_progress
from update import update
from delete import delete
from mark_in_progress import mark_in_progress
from mark_done import mark_done

def main():
    file_path = 'tasks.json'
    args = sys.argv[1:]
    if len(sys.argv) < 2:
        print('Missing arguments.')
        sys.exit(1)

    if args[0] == 'add':
        add(file_path, args[1])
        print("Task has been created")
    if args[0] == 'update':
        update(file_path, args[2], args[1])
        print("Task has been updated")
    if args[0] == 'delete':
        delete(file_path, args[1])
        print('Task has been deleted')
    if args[0] == "mark-in-progress":
        mark_in_progress(file_path, args[1])
        print('Task status now in "in status"')
    if args[0] == "mark-done":
        mark_done(file_path, args[1])
        print('Task status now in "Done"')



if __name__ == '__main__':
    main()
