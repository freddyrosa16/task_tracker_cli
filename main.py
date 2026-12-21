import sys
from add import add
import mark_in_progress
from update import update
from delete import delete
from mark_in_progress import mark_in_progress
from mark_done import mark_done
from listings import listing

def main():
    file_path = 'tasks.json'
    args = sys.argv[1:]
    if len(sys.argv) < 2:
        print('Missing arguments.')
        sys.exit(1)

    if args[0] == 'add':
        print(add(file_path, args[1]))
        print('Task has been created')
    elif args[0] == 'update':
        print(update(file_path, args[2], args[1]))
        print('Task has been updated')
    elif args[0] == 'delete':
        print(delete(file_path, args[1]))
        print('Task has been deleted')
    elif args[0] == 'mark-in-progress':
        print(mark_in_progress(file_path, args[1]))
        print('Task status now in "in status"')
    elif args[0] == 'mark-done':
        print(mark_done(file_path, args[1]))
        print('Task status now in "Done"')
    elif args[0] == 'list':
        print(listing(file_path, args))
    else:
        print('Write the correct command: add, update, delete, mark-in-progress, mark-done, list, list <status>.')


if __name__ == '__main__':
    main()
