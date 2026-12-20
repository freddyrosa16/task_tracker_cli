import sys
from add import add
from update import update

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



if __name__ == '__main__':
    main()
